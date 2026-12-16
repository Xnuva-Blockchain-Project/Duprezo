# Copyright (c) 2023-present The Bitcoin Core developers
# Distributed under the MIT software license, see the accompanying
# file COPYING or https://opensource.org/license/mit/.

include(AddWindowsResources)

configure_file(${PROJECT_SOURCE_DIR}/cmake/xnuva-build-config.h.in xnuva-build-config.h USE_SOURCE_PERMISSIONS @ONLY)
file(CONFIGURE OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/bitcoin-build-config.h"
  CONTENT "#pragma once\n#include <xnuva-build-config.h>\n" @ONLY)
file(CONFIGURE OUTPUT "${CMAKE_CURRENT_BINARY_DIR}/bitcoin-build-info.h"
  CONTENT "#pragma once\n#include <xnuva-build-info.h>\n" @ONLY)
include_directories(${CMAKE_CURRENT_BINARY_DIR} ${CMAKE_CURRENT_SOURCE_DIR})

#=============================
# Subprojects
#=============================
# Subprojects include subdirectories that do or could have tests
# and/or benchmark binaries, such as all subtrees and univalue.
# These need to be included before CMAKE_*_OUTPUT_DIRECTORY variables
# are set, so output locations of subproject tests and libraries are
# not overridden.
include(../cmake/crc32c.cmake)
include(../cmake/leveldb.cmake)
include(../cmake/minisketch.cmake)
add_subdirectory(univalue)

# Xnuva: exact pinned RandomX v2.0.1 git-archive export.
add_subdirectory(randomx EXCLUDE_FROM_ALL)
if(DUPREZO_NATIVE_CPU_MINING OR DUPREZO_TEST_SHARED_RANDOMX)
  # The central engine must reuse the existing verified vendor target.
  function(duprezo_add_shared_randomx)
    set(BUILD_TESTING OFF)
    set(RANDOMX_FOUNDATION_SOURCE_DIR "${PROJECT_SOURCE_DIR}/src/randomx")
    add_subdirectory("${duprezo_randomx_source}"
      "${CMAKE_CURRENT_BINARY_DIR}/shared-randomx" EXCLUDE_FROM_ALL)
  endfunction()
  duprezo_add_shared_randomx()
endif()

if (ENABLE_IPC AND NOT WITH_EXTERNAL_LIBMULTIPROCESS)
  include(../cmake/libmultiprocess.cmake)
  add_libmultiprocess(ipc/libmultiprocess)
endif()
include(../cmake/secp256k1.cmake)
add_secp256k1(secp256k1)

# Set top-level target output locations.
if(NOT CMAKE_RUNTIME_OUTPUT_DIRECTORY)
  set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${PROJECT_BINARY_DIR}/bin)
endif()
if(NOT CMAKE_LIBRARY_OUTPUT_DIRECTORY)
  set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${PROJECT_BINARY_DIR}/lib)
endif()
if(NOT CMAKE_ARCHIVE_OUTPUT_DIRECTORY)
  set(CMAKE_ARCHIVE_OUTPUT_DIRECTORY ${PROJECT_BINARY_DIR}/lib)
endif()

add_custom_target(generate_build_info
  BYPRODUCTS ${PROJECT_BINARY_DIR}/src/xnuva-build-info.h
  COMMAND ${CMAKE_COMMAND} -DBUILD_INFO_HEADER_PATH=${PROJECT_BINARY_DIR}/src/xnuva-build-info.h -DSOURCE_DIR=${PROJECT_SOURCE_DIR} -P ${PROJECT_SOURCE_DIR}/cmake/script/GenerateBuildInfo.cmake
  COMMENT "Generating xnuva-build-info.h"
  VERBATIM
)
add_library(xnuva_core_clientversion STATIC
  clientversion.cpp
)
add_library(xnuva::core_clientversion ALIAS xnuva_core_clientversion)
add_library(bitcoin_clientversion ALIAS xnuva_core_clientversion)
if(XNUVA_LEGACY_ARCHIVE_NAMES)
  set_target_properties(xnuva_core_clientversion PROPERTIES OUTPUT_NAME bitcoin_clientversion)
endif()
target_link_libraries(xnuva_core_clientversion
  PRIVATE
    core_interface
)
add_dependencies(xnuva_core_clientversion generate_build_info)

add_subdirectory(crypto)
add_subdirectory(util)

# Portable RandomX v2 correctness/reference layer.
# Consensus validation does not use this target yet.
add_library(xnuva_randomx_adapter STATIC EXCLUDE_FROM_ALL
  crypto/pow/randomx.cpp
  crypto/pow/randomx_context.cpp
  consensus/pow/pow_seed_tracker.cpp
  consensus/pow/pow_validation.cpp
)
add_library(xnuva::randomx_adapter ALIAS xnuva_randomx_adapter)
add_library(xnuva_randomx ALIAS xnuva_randomx_adapter)
if(XNUVA_LEGACY_ARCHIVE_NAMES)
  set_target_properties(xnuva_randomx_adapter PROPERTIES OUTPUT_NAME xnuva_randomx)
endif()
target_include_directories(xnuva_randomx_adapter
  PRIVATE
    ${RANDOMX_INCLUDE}
)
target_link_libraries(xnuva_randomx_adapter
  PRIVATE
    core_interface
    randomx
)
if(ENABLE_IPC)
  add_subdirectory(ipc)
endif()

add_library(xnuva_core_consensus STATIC EXCLUDE_FROM_ALL
  arith_uint256.cpp
  consensus/merkle.cpp
  consensus/tx_check.cpp
  hash.cpp
  primitives/block.cpp
  primitives/transaction.cpp
  pubkey.cpp
  script/interpreter.cpp
  script/script.cpp
  script/script_error.cpp
  uint256.cpp
)
add_library(xnuva::core_consensus ALIAS xnuva_core_consensus)
add_library(bitcoin_consensus ALIAS xnuva_core_consensus)
if(XNUVA_LEGACY_ARCHIVE_NAMES)
  set_target_properties(xnuva_core_consensus PROPERTIES OUTPUT_NAME bitcoin_consensus)
endif()
target_link_libraries(xnuva_core_consensus
  PRIVATE
    core_interface
    xnuva_core_crypto
    secp256k1
)

if(WITH_ZMQ)
  add_subdirectory(zmq)
endif()

# Home for common functionality shared by different executables and libraries.
# Similar to `xnuva_core_util` library, but higher-level.
add_library(xnuva_core_common STATIC EXCLUDE_FROM_ALL
  addresstype.cpp
  base58.cpp
  bech32.cpp
  chain.cpp
  chainparams.cpp
  chainparamsbase.cpp
  coins.cpp
  common/args.cpp
  common/bloom.cpp
  common/config.cpp
  common/init.cpp
  common/interfaces.cpp
  common/messages.cpp
  common/netif.cpp
  common/pcp.cpp
  common/run_command.cpp
  common/settings.cpp
  common/signmessage.cpp
  common/system.cpp
  common/url.cpp
  compressor.cpp
  core_io.cpp
  deploymentinfo.cpp
  external_signer.cpp
  init/common.cpp
  kernel/chainparams.cpp
  key.cpp
  key_io.cpp
  merkleblock.cpp
  musig.cpp
  net_permissions.cpp
  net_types.cpp
  netaddress.cpp
  netbase.cpp
  outputtype.cpp
  policy/feerate.cpp
  policy/policy.cpp
  pow.cpp
  protocol.cpp
  psbt.cpp
  rpc/rawtransaction_util.cpp
  rpc/request.cpp
  rpc/util.cpp
  scheduler.cpp
  script/descriptor.cpp
  script/miniscript.cpp
  script/parsing.cpp
  script/sign.cpp
  script/signingprovider.cpp
  script/solver.cpp
)
add_library(xnuva::core_common ALIAS xnuva_core_common)
add_library(bitcoin_common ALIAS xnuva_core_common)
if(XNUVA_LEGACY_ARCHIVE_NAMES)
  set_target_properties(xnuva_core_common PROPERTIES OUTPUT_NAME bitcoin_common)
endif()
target_link_libraries(xnuva_core_common
  PRIVATE
    core_interface
    xnuva_core_consensus
    xnuva_core_util
    univalue
    secp256k1
    Boost::headers
    $<TARGET_NAME_IF_EXISTS:USDT::headers>
    $<$<PLATFORM_ID:Windows>:ws2_32>
)

include(InstallBinaryComponent)

if(ENABLE_WALLET)
  add_subdirectory(wallet)

  if(BUILD_WALLET_TOOL)
    add_executable(xnuva_wallet_tool
      wallet_tool_main.cpp
      init/wallet_tool.cpp
      wallet/wallettool.cpp
    )
    add_windows_resources(xnuva_wallet_tool bitcoin-wallet-res.rc)
    add_windows_application_manifest(xnuva_wallet_tool)
    target_link_libraries(xnuva_wallet_tool
      core_interface
      xnuva_core_wallet
      xnuva_core_common
      xnuva_core_util
      Boost::headers
    )
    install_binary_component(bitcoin-wallet TARGET xnuva_wallet_tool HAS_MANPAGE)
  endif()
endif()


# P2P and RPC server functionality used by `xnuva_daemon` and `xnuva_wallet_gui` executables.
add_library(xnuva_core_node STATIC EXCLUDE_FROM_ALL
  addrdb.cpp
  addrman.cpp
  banman.cpp
  bip324.cpp
  blockencodings.cpp
  blockfilter.cpp
  consensus/tx_verify.cpp
  dbwrapper.cpp
  deploymentstatus.cpp
  flatfile.cpp
  headerssync.cpp
  httprpc.cpp
  httpserver.cpp
  i2p.cpp
  index/base.cpp
  index/blockfilterindex.cpp
  index/coinstatsindex.cpp
  index/txindex.cpp
  index/txospenderindex.cpp
  init.cpp
  kernel/chain.cpp
  kernel/checks.cpp
  kernel/coinstats.cpp
  kernel/context.cpp
  kernel/cs_main.cpp
  kernel/disconnected_transactions.cpp
  kernel/mempool_removal_reason.cpp
  mapport.cpp
  net.cpp
  net_processing.cpp
  netgroup.cpp
  node/abort.cpp
  node/blockmanager_args.cpp
  node/blockstorage.cpp
  node/caches.cpp
  node/chainstate.cpp
  node/chainstatemanager_args.cpp
  node/coin.cpp
  node/coins_view_args.cpp
  node/connection_types.cpp
  node/context.cpp
  node/database_args.cpp
  node/eviction.cpp
  node/interface_ui.cpp
  node/interfaces.cpp
  node/kernel_notifications.cpp
  node/mempool_args.cpp
  node/mempool_persist.cpp
  node/mempool_persist_args.cpp
  node/miner.cpp
  node/mini_miner.cpp
  node/minisketchwrapper.cpp
  node/peerman_args.cpp
  node/psbt.cpp
  node/timeoffsets.cpp
  node/transaction.cpp
  node/txdownloadman_impl.cpp
  node/txorphanage.cpp
  node/txreconciliation.cpp
  node/utxo_snapshot.cpp
  node/warnings.cpp
  noui.cpp
  policy/ephemeral_policy.cpp
  policy/fees/block_policy_estimator.cpp
  policy/fees/block_policy_estimator_args.cpp
  policy/packages.cpp
  policy/rbf.cpp
  policy/settings.cpp
  policy/truc_policy.cpp
  private_broadcast.cpp
  rest.cpp
  rpc/blockchain.cpp
  rpc/external_signer.cpp
  rpc/fees.cpp
  rpc/mempool.cpp
  rpc/mining.cpp
  rpc/net.cpp
  rpc/node.cpp
  rpc/output_script.cpp
  rpc/rawtransaction.cpp
  rpc/server.cpp
  rpc/server_util.cpp
  rpc/signmessage.cpp
  rpc/txoutproof.cpp
  script/sigcache.cpp
  signet.cpp
  torcontrol.cpp
  txdb.cpp
  txgraph.cpp
  txmempool.cpp
  txrequest.cpp
  validation.cpp
  validationinterface.cpp
  versionbits.cpp
  $<$<TARGET_EXISTS:xnuva_core_wallet>:wallet/init.cpp>
  $<$<NOT:$<TARGET_EXISTS:xnuva_core_wallet>>:dummywallet.cpp>
)
add_library(xnuva::core_node ALIAS xnuva_core_node)
add_library(bitcoin_node ALIAS xnuva_core_node)
if(XNUVA_LEGACY_ARCHIVE_NAMES)
  set_target_properties(xnuva_core_node PROPERTIES OUTPUT_NAME bitcoin_node)
endif()
target_link_libraries(xnuva_core_node
  PRIVATE
    xnuva_randomx_adapter
    core_interface
    xnuva_core_common
    xnuva_core_util
    $<TARGET_NAME_IF_EXISTS:bitcoin_zmq>
    leveldb
    minisketch
    univalue
    Boost::headers
    $<TARGET_NAME_IF_EXISTS:libevent::core>
    $<TARGET_NAME_IF_EXISTS:libevent::extra>
    $<TARGET_NAME_IF_EXISTS:libevent::pthreads>
    $<TARGET_NAME_IF_EXISTS:USDT::headers>
)
if(WITH_EMBEDDED_ASMAP)
  target_compile_definitions(xnuva_core_node PRIVATE ENABLE_EMBEDDED_ASMAP=1)
  include(TargetDataSources)
  target_raw_data_sources(xnuva_core_node NAMESPACE node::data
    node/data/ip_asn.dat
  )
endif()

# Bitcoin wrapper executable that can call other executables.
if(BUILD_BITCOIN_BIN)
  add_executable(xnuva_command command_main.cpp)
  add_windows_resources(xnuva_command bitcoin-res.rc)
  add_windows_application_manifest(xnuva_command)
  target_link_libraries(xnuva_command core_interface xnuva_core_common xnuva_core_util)
  install_binary_component(bitcoin TARGET xnuva_command HAS_MANPAGE)
endif()

# Bitcoin Core bitcoind.
if(BUILD_DAEMON)
  add_executable(xnuva_daemon
    daemon_main.cpp
    init/daemon.cpp
  )
  add_windows_resources(xnuva_daemon bitcoind-res.rc)
  add_windows_application_manifest(xnuva_daemon)
  target_link_libraries(xnuva_daemon
    core_interface
    xnuva_core_node
    $<TARGET_NAME_IF_EXISTS:xnuva_core_wallet>
  )
  install_binary_component(bitcoind TARGET xnuva_daemon HAS_MANPAGE)
endif()
if(ENABLE_IPC AND BUILD_DAEMON)
  add_executable(xnuva_node_ipc
    daemon_main.cpp
    init/node_ipc.cpp
  )
  target_link_libraries(xnuva_node_ipc
    core_interface
    xnuva_core_node
    bitcoin_ipc
    $<TARGET_NAME_IF_EXISTS:xnuva_core_wallet>
  )
  install_binary_component(bitcoin-node TARGET xnuva_node_ipc INTERNAL)
endif()


add_library(xnuva_core_cli STATIC EXCLUDE_FROM_ALL
  compat/stdin.cpp
  rpc/client.cpp
)
add_library(xnuva::core_cli ALIAS xnuva_core_cli)
add_library(bitcoin_cli ALIAS xnuva_core_cli)
if(XNUVA_LEGACY_ARCHIVE_NAMES)
  set_target_properties(xnuva_core_cli PROPERTIES OUTPUT_NAME bitcoin_cli)
endif()
target_link_libraries(xnuva_core_cli
  PUBLIC
    core_interface
    univalue
)


# Bitcoin Core RPC client
if(BUILD_CLI)
  add_executable(xnuva_rpc_cli rpc_cli_main.cpp)
  add_windows_resources(xnuva_rpc_cli bitcoin-cli-res.rc)
  add_windows_application_manifest(xnuva_rpc_cli)
  target_link_libraries(xnuva_rpc_cli
    core_interface
    xnuva_core_cli
    xnuva_core_common
    xnuva_core_util
    libevent::core
    libevent::extra
  )
  install_binary_component(bitcoin-cli TARGET xnuva_rpc_cli HAS_MANPAGE)
endif()


if(BUILD_TX)
  add_executable(xnuva_transaction_tool transaction_tool_main.cpp)
  add_windows_resources(xnuva_transaction_tool bitcoin-tx-res.rc)
  add_windows_application_manifest(xnuva_transaction_tool)
  target_link_libraries(xnuva_transaction_tool
    core_interface
    xnuva_core_common
    xnuva_core_util
    univalue
  )
  install_binary_component(bitcoin-tx TARGET xnuva_transaction_tool HAS_MANPAGE)
endif()


if(BUILD_UTIL)
  add_executable(xnuva_utility utility_main.cpp)
  add_windows_resources(xnuva_utility bitcoin-util-res.rc)
  add_windows_application_manifest(xnuva_utility)
  target_link_libraries(xnuva_utility
    core_interface
    xnuva_core_common
    xnuva_core_util
  )
  install_binary_component(bitcoin-util TARGET xnuva_utility HAS_MANPAGE)
endif()


if(BUILD_GUI)
  add_subdirectory(qt)
endif()


if(BUILD_KERNEL_LIB)
  add_subdirectory(kernel)
  if (BUILD_KERNEL_TEST)
    add_subdirectory(test/kernel)
  endif()
  if(BUILD_UTIL_CHAINSTATE)
    add_executable(xnuva_chainstate_tool
      chainstate_tool_main.cpp
    )
    add_windows_application_manifest(xnuva_chainstate_tool)
    target_link_libraries(xnuva_chainstate_tool
      PRIVATE
        core_interface
        bitcoinkernel
    )
    install_binary_component(bitcoin-chainstate TARGET xnuva_chainstate_tool INTERNAL)
  endif()
endif()



if(DUPREZO_EXPERIMENTAL_BINARY_NAMES AND TARGET xnuva_command)
  target_compile_definitions(xnuva_command PRIVATE DUPREZO_EXPERIMENTAL_BINARY_NAMES)
endif()

add_subdirectory(test/util)
if(BUILD_BENCH)
  add_subdirectory(bench)
endif()

if(DUPREZO_NATIVE_CPU_MINING)
  target_sources(xnuva_core_node PRIVATE node/cpu_mining.cpp)
  target_link_libraries(xnuva_core_node PRIVATE xnuva::mining xnuva::randomx_foundation)
endif()

option(DUPREZO_ENABLE_QUANTUMSHIELD "Build native Quantum Shield consensus and wallet support" ON)
if(DUPREZO_ENABLE_QUANTUMSHIELD)
  if(NOT ENABLE_WALLET)
    message(FATAL_ERROR "Quantum Shield candidate requires wallet support")
  endif()
  include("${PROJECT_SOURCE_DIR}/cmake/DuprezoQuantumShield.cmake")
endif()

if(BUILD_TESTS)
  add_subdirectory(test)
endif()

if(BUILD_FUZZ_BINARY)
  add_subdirectory(test/fuzz)
endif()
