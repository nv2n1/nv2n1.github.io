---
title: "IsoSpec_PrecalculatedMarginal(3)"
name: "isospec_precalculatedmarginal"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_precalculatedmarginal/"
description: "IsoSpec::PrecalculatedMarginal – Precalculated Marginal class."
---

<p>IsoSpec::PrecalculatedMarginal – Precalculated <b>Marginal</b> class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;marginalTrek++.h&gt;</code></pre><p>Inherits IsoSpec::Marginal.</p><h3>Public Member Functions</h3><p>PrecalculatedMarginal (Marginal &amp;&amp;m, double lCutOff, bool sort=true, int tabSize=1000, int hashSize=1000) The move constructor (disowns the Marginal). PrecalculatedMarginal (const PrecalculatedMarginal &amp;other)=delete PrecalculatedMarginal &amp; operator= (const PrecalculatedMarginal &amp;other)=delete virtual ~PrecalculatedMarginal () Destructor. bool inRange (unsigned int idx) const Is there a subisotopologue with a given number? const double &amp; get_lProb (int idx) const Get the log-probability of the idx-th subisotopologue. const double &amp; get_prob (int idx) const Get the probability of the idx-th subisotopologue. const double &amp; get_mass (int idx) const Get the mass of the idx-th subisotopologue. const double * get_lProbs_ptr () const Get the table of the log-probabilities of subisotopologues. const double * get_masses_ptr () const Get the table of the masses of subisotopologues. const Conf &amp; get_conf (int idx) const Get the counts of isotopes that define the subisotopologue. unsigned int get_no_confs () const Get the number of precomputed subisotopologues. double getModeLProb () const Get the log-probability of the mode subisotopologue.</p><pre><code>Public Member Functions inherited from IsoSpec::Marginal
Marginal (const double *_masses, const double *_probs, int _isotopeNo, int _atomCnt)
Class constructor. Marginal &amp; operator= (const Marginal &amp;other)=delete
Marginal (const Marginal &amp;other)
Copy constructor. Marginal (Marginal &amp;&amp;other)
Move constructor. virtual ~Marginal ()
Destructor. int get_isotopeNo () const
Get the number of isotopes of the investigated element. const double * get_lProbs () const
double getLightestConfMass () const
Get the mass of the lightest subisotopologue. double getHeaviestConfMass () const
Get the mass of the heaviest subisotopologue. double getMonoisotopicConfMass () const
Get the mass of the monoisotopic subisotopologue. size_t getMonoisotopicAtomIndex () const
Get the index of the monoisotopic (most probable) atom. double getModeMass ()
The the mass of the mode subisotopologue. double getModeLProb ()
Get the log-probability of the mode subisotopologue. double fastGetModeLProb ()
Get the log-probability of the mode subisotopologue. Results undefined if ensureModeConf() wasn't called before. Conf computeModeConf () const
The the probability of the mode subisotopologue. double getSmallestLProb () const
The the log-probability of the lightest subisotopologue. double getAtomAverageMass () const
The average mass of a single atom. double getTheoreticalAverageMass () const
The theoretical average mass of the molecule. double variance () const
Calculate the variance of the theoretical distribution describing the subisotopologue. double getLogSizeEstimate (double logEllipsoidRadius) const
Return estimated logarithm of size of the marginal at a given ellipsoid radius. void ensureModeConf ()</code></pre><h3>Protected Attributes</h3><p>pod_vector&lt; Conf &gt; configurations Conf * confs unsigned int no_confs double * masses pod_vector&lt; double &gt; lProbs double * probs Allocator&lt; int &gt; allocator</p><p>Protected Attributes inherited from IsoSpec::Marginal const unsigned int isotopeNo const unsigned int atomCnt const double *const atom_lProbs const double *const atom_masses const double loggamma_nominator Conf mode_conf double mode_lprob</p><h3>Additional Inherited Members</h3><p>Protected Member Functions inherited from IsoSpec::Marginal ISOSPEC_FORCE_INLINE double unnormalized_logProb (Conf conf) const Calculate the log-probability of a given subisotopologue. ISOSPEC_FORCE_INLINE double logProb (Conf conf) const</p><h2>Detailed Description</h2>
<p>Precalculated <b>Marginal</b> class.</p>
<p>This class serves to calculate a set of isotopologues that is defined by the minimal probability threshold.</p>

<p>This works faster than if you did not know the threshold. If you have no idea about the threshold, you would need to call us, to change encode the layered version of the marginal.</p>
<p>Definition at line <b>259</b> of file <b>marginalTrek++.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>IsoSpec::PrecalculatedMarginal::PrecalculatedMarginal (<b>Marginal</b> &amp;&amp; m, double lCutOff, bool sort = true, int tabSize = 1000, int hashSize = 1000)</h3>
<p>The move constructor (disowns the <b>Marginal</b>). This constructor memoizes all subisotopologues with log-probability above the provided threshold lCutOff</p>
<p><b>Parameters</b></p>
<p><i></i><b>Marginal</b><i></i><b> An instance of the </b><b>Marginal</b><b> class this class is about to disown.</b>
<br/>
<i>lCutOff</i> The lower limit on the log-probability of the precomputed subisotopologues.
<br/>
<i>sort</i> Should the subisotopologues be stored with descending probability ?</p>
<p><b>Returns</b></p>
<p>An instance of the <b>PrecalculatedMarginal</b> class.</p>
<p>Definition at line <b>449</b> of file <b>marginalTrek++.cpp</b>.</p> <h3>IsoSpec::PrecalculatedMarginal::~PrecalculatedMarginal () [virtual]</h3>
<p>Destructor.</p>
<p>Definition at line <b>548</b> of file <b>marginalTrek++.cpp</b>.</p> <h2>Member Function Documentation</h2> <h3>const Conf &amp; IsoSpec::PrecalculatedMarginal::get_conf (int idx) const [inline]</h3>
<p>Get the counts of isotopes that define the subisotopologue.</p>
<p><b>Parameters</b></p>
<p><i>idx</i> The number of the considered subisotopologue.</p>
<p><b>Returns</b></p>
<p>The counts of isotopes that define the subisotopologue.</p>
<p>Definition at line <b>337</b> of file <b>marginalTrek++.h</b>.</p> <h3>const double &amp; IsoSpec::PrecalculatedMarginal::get_lProb (int idx) const [inline]</h3>
<p>Get the log-probability of the idx-th subisotopologue.</p>
<p><b>Parameters</b></p>
<p><i>idx</i> The number of the considered subisotopologue.</p>
<p><b>Returns</b></p>
<p>The log-probability of the idx-th subisotopologue.</p>
<p>Definition at line <b>303</b> of file <b>marginalTrek++.h</b>.</p> <h3>const double * IsoSpec::PrecalculatedMarginal::get_lProbs_ptr () const [inline]</h3>
<p>Get the table of the log-probabilities of subisotopologues.</p>
<p><b>Returns</b></p>
<p>Pointer to the first element in the table storing log-probabilities of subisotopologues.</p>
<p>Definition at line <b>323</b> of file <b>marginalTrek++.h</b>.</p> <h3>const double &amp; IsoSpec::PrecalculatedMarginal::get_mass (int idx) const [inline]</h3>
<p>Get the mass of the idx-th subisotopologue.</p>
<p><b>Parameters</b></p>
<p><i>idx</i> The number of the considered subisotopologue.</p>
<p><b>Returns</b></p>
<p>The mass of the idx-th subisotopologue.</p>
<p>Definition at line <b>317</b> of file <b>marginalTrek++.h</b>.</p> <h3>const double * IsoSpec::PrecalculatedMarginal::get_masses_ptr () const [inline]</h3>
<p>Get the table of the masses of subisotopologues.</p>
<p><b>Returns</b></p>
<p>Pointer to the first element in the table storing masses of subisotopologues.</p>
<p>Definition at line <b>329</b> of file <b>marginalTrek++.h</b>.</p> <h3>unsigned int IsoSpec::PrecalculatedMarginal::get_no_confs () const [inline]</h3>
<p>Get the number of precomputed subisotopologues.</p>
<p><b>Returns</b></p>
<p>The number of precomputed subisotopologues.</p>
<p>Definition at line <b>343</b> of file <b>marginalTrek++.h</b>.</p> <h3>const double &amp; IsoSpec::PrecalculatedMarginal::get_prob (int idx) const [inline]</h3>
<p>Get the probability of the idx-th subisotopologue.</p>
<p><b>Parameters</b></p>
<p><i>idx</i> The number of the considered subisotopologue.</p>
<p><b>Returns</b></p>
<p>The probability of the idx-th subisotopologue.</p>
<p>Definition at line <b>310</b> of file <b>marginalTrek++.h</b>.</p> <h3>double IsoSpec::PrecalculatedMarginal::getModeLProb () const [inline]</h3>
<p>Get the log-probability of the mode subisotopologue.</p>
<p><b>Returns</b></p>
<p>The log-probability of a/the most probable subisotopologue.</p>
<p>Definition at line <b>349</b> of file <b>marginalTrek++.h</b>.</p> <h3>bool IsoSpec::PrecalculatedMarginal::inRange (unsigned int idx) const [inline]</h3>
<p>Is there a subisotopologue with a given number?</p>
<p><b>Returns</b></p>
<p>Returns true if idx does not exceed the number of pre-computed configurations.</p>
<p>Definition at line <b>296</b> of file <b>marginalTrek++.h</b>.</p> <h2>Member Data Documentation</h2> <h3><b>Allocator</b>&lt;int&gt; IsoSpec::PrecalculatedMarginal::allocator [protected]</h3>
<p>Definition at line <b>268</b> of file <b>marginalTrek++.h</b>.</p> <h3><b>pod_vector</b>&lt;Conf&gt; IsoSpec::PrecalculatedMarginal::configurations [protected]</h3>
<p>Definition at line <b>262</b> of file <b>marginalTrek++.h</b>.</p> <h3>Conf* IsoSpec::PrecalculatedMarginal::confs [protected]</h3>
<p>Definition at line <b>263</b> of file <b>marginalTrek++.h</b>.</p> <h3><b>pod_vector</b>&lt;double&gt; IsoSpec::PrecalculatedMarginal::lProbs [protected]</h3>
<p>Definition at line <b>266</b> of file <b>marginalTrek++.h</b>.</p> <h3>double* IsoSpec::PrecalculatedMarginal::masses [protected]</h3>
<p>Definition at line <b>265</b> of file <b>marginalTrek++.h</b>.</p> <h3>unsigned int IsoSpec::PrecalculatedMarginal::no_confs [protected]</h3>
<p>Definition at line <b>264</b> of file <b>marginalTrek++.h</b>.</p> <h3>double* IsoSpec::PrecalculatedMarginal::probs [protected]</h3>
<p>Definition at line <b>267</b> of file <b>marginalTrek++.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
