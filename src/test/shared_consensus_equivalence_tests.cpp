// SPDX-License-Identifier: MIT
#include <consensus/amount.h>
#include <consensus/merkle.h>
#include <consensus/tx_check.h>
#include <consensus/tx_structure.h>
#include <consensus/validation.h>
#include <hash.h>
#include <primitives/transaction.h>
#include <script/script.h>
#include <test/util/setup_common.h>
#include <util/feefrac.h>
#include <boost/test/unit_test.hpp>
#include <limits>

namespace {
uint256 LegacyRoot(std::vector<uint256> hashes, bool* mutated)
{
    bool mutation=false;
    while (hashes.size()>1) {
        if (mutated) {
            for (size_t pos=0;pos+1<hashes.size();pos+=2)
                if (hashes[pos]==hashes[pos+1]) mutation=true;
        }
        if (hashes.size()&1) hashes.push_back(hashes.back());
        SHA256D64(hashes[0].begin(),hashes[0].begin(),hashes.size()/2);
        hashes.resize(hashes.size()/2);
    }
    if (mutated) *mutated=mutation;
    return hashes.empty()?uint256{}:hashes[0];
}
}
BOOST_FIXTURE_TEST_SUITE(shared_consensus_equivalence_tests, BasicTestingSetup)

BOOST_AUTO_TEST_CASE(native_output_limits_and_reject_precedence)
{
    const auto check=[](std::vector<CAmount> amounts, bool duplicate, const std::string& reason) {
        CMutableTransaction tx;
        tx.vin.emplace_back(COutPoint(Txid::FromUint256(uint256{1}),0));
        if (duplicate) tx.vin.push_back(tx.vin.front());
        for (auto value:amounts) tx.vout.emplace_back(value,CScript()<<OP_TRUE);
        TxValidationState state;
        BOOST_CHECK_EQUAL(CheckTransaction(CTransaction{tx},state),reason.empty());
        BOOST_CHECK_EQUAL(state.GetRejectReason(),reason);
    };
    check({0,MAX_MONEY},false,"");
    check({-1,MAX_MONEY+1},false,"bad-txns-vout-negative");
    check({MAX_MONEY+1,-1},false,"bad-txns-vout-toolarge");
    check({MAX_MONEY,1,-1},true,"bad-txns-txouttotal-toolarge");
    check({1},true,"bad-txns-inputs-duplicate");
    check({MAX_MONEY},false,"");
    constexpr auto limit=std::numeric_limits<CAmount>::max();
    BOOST_CHECK(!xnuva::amount::CheckedAdd(limit,1,limit));
    BOOST_CHECK(!xnuva::amount::CheckedSubtract(0,1,limit));
}

BOOST_AUTO_TEST_CASE(legacy_merkle_root_mutation_and_padding)
{
    for (unsigned count=0;count<65;++count) {
        std::vector<uint256> leaves;
        for (unsigned i=0;i<count;++i) {
            // Deterministic duplicate and nonduplicate patterns, including odd levels.
            uint256 h;
            h.begin()[0]=static_cast<unsigned char>(i%7);
            h.begin()[1]=static_cast<unsigned char>((i/11)%3);
            leaves.push_back(h);
        }
        for (unsigned pattern=0;pattern<3;++pattern) {
            auto candidate=leaves;
            if (pattern==1 && !candidate.empty()) candidate.push_back(candidate.back());
            if (pattern==2 && candidate.size()>1) candidate[1]=candidate[0];
            bool old_mutated=false,new_mutated=false;
            BOOST_CHECK(ComputeMerkleRoot(candidate,&new_mutated)==LegacyRoot(candidate,&old_mutated));
            BOOST_CHECK_EQUAL(new_mutated,old_mutated);
            BOOST_CHECK(ComputeMerkleRoot(candidate)==LegacyRoot(candidate,nullptr));
        }
    }
}

BOOST_AUTO_TEST_SUITE_END()
