---
title: "IsoSpec_LayeredMarginal(3)"
name: "isospec_layeredmarginal"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_layeredmarginal/"
description: "IsoSpec::LayeredMarginal – LayeredMarginal class."
---

<p>IsoSpec::LayeredMarginal – <b>LayeredMarginal</b> class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;marginalTrek++.h&gt;</code></pre><p>Inherits IsoSpec::Marginal.</p><h3>Public Member Functions</h3><p>LayeredMarginal (Marginal &amp;&amp;m, int tabSize=1000, int hashSize=1000) Move constructor: specializes the Marginal class. LayeredMarginal (const LayeredMarginal &amp;other)=delete LayeredMarginal &amp; operator= (const LayeredMarginal &amp;other)=delete bool extend (double new_threshold, bool do_sort=true) Extend the set of computed subisotopologues to those above the new threshold. double get_lProb (int idx) const get the log-probability of the idx-th subisotopologue, see details in PrecalculatedMarginal::get_lProb. double get_prob (int idx) const get the probability of the idx-th subisotopologue, see details in PrecalculatedMarginal::get_eProb. double get_mass (int idx) const get the mass of the idx-th subisotopologue, see details in PrecalculatedMarginal::get_mass. const double * get_lProbs_ptr () const get the pointer to lProbs array. Accessing index -1 is legal and returns a guardian of -inf. Warning: The pointer gets invalidated on calls to extend() const Conf &amp; get_conf (int idx) const get the counts of isotopes that define the subisotopologue, see details in PrecalculatedMarginal::get_conf. unsigned int get_no_confs () const Get the number of precomputed subisotopologues, see details in PrecalculatedMarginal::get_no_confs. double get_min_mass () const Get the minimal mass in current layer. double get_max_mass () const Get the maximal mass in current layer. double getModeLProb () const Get the log-probability of the mode subisotopologue. const pod_vector&lt; double &gt; &amp; conf_lprobs () const const pod_vector&lt; double &gt; &amp; conf_masses () const</p><pre><code>Public Member Functions inherited from IsoSpec::Marginal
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
Return estimated logarithm of size of the marginal at a given ellipsoid radius. void ensureModeConf ()</code></pre><h3>Additional Inherited Members</h3><p>Protected Member Functions inherited from IsoSpec::Marginal ISOSPEC_FORCE_INLINE double unnormalized_logProb (Conf conf) const Calculate the log-probability of a given subisotopologue. ISOSPEC_FORCE_INLINE double logProb (Conf conf) const</p><p>Protected Attributes inherited from IsoSpec::Marginal const unsigned int isotopeNo const unsigned int atomCnt const double *const atom_lProbs const double *const atom_masses const double loggamma_nominator Conf mode_conf double mode_lprob</p><h2>Detailed Description</h2>
<p><b>LayeredMarginal</b> class.</p>
<p>An extendable version of the <b>PrecalculatedMarginal</b>, where you can extend the threshold at will.</p>
<p>Definition at line <b>358</b> of file <b>marginalTrek++.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>IsoSpec::LayeredMarginal::LayeredMarginal (<b>Marginal</b> &amp;&amp; m, int tabSize = 1000, int hashSize = 1000)</h3>
<p>Move constructor: specializes the <b>Marginal</b> class.</p>
<p><b>Parameters</b></p>
<p><i>tabSize</i> The size of the table used to store configurations in the allocator.
<br/>
<i>hashSize</i> The size of the hash table used to store visited subisotopologues.</p>
<p>Definition at line <b>562</b> of file <b>marginalTrek++.cpp</b>.</p> <h2>Member Function Documentation</h2> <h3>const <b>pod_vector</b>&lt; double &gt; &amp; IsoSpec::LayeredMarginal::conf_lprobs () const [inline]</h3>
<p>Definition at line <b>420</b> of file <b>marginalTrek++.h</b>.</p> <h3>const <b>pod_vector</b>&lt; double &gt; &amp; IsoSpec::LayeredMarginal::conf_masses () const [inline]</h3>
<p>Definition at line <b>421</b> of file <b>marginalTrek++.h</b>.</p> <h3>bool IsoSpec::LayeredMarginal::extend (double new_threshold, bool do_sort = true)</h3>
<p>Extend the set of computed subisotopologues to those above the new threshold.</p>
<p><b>Parameters</b></p>
<p><i>new_threshold</i> The new log-probability limiting the subisotopologues from below.</p>
<p><b>Returns</b></p>
<p>Returns false, if there are no fringe-subisotopologues (subisotopologues that were neighbours of the previously calculated subisotopologues, with log-probability below the previous threshold).</p>
<p>Definition at line <b>573</b> of file <b>marginalTrek++.cpp</b>.</p> <h3>const Conf &amp; IsoSpec::LayeredMarginal::get_conf (int idx) const [inline]</h3>
<p>get the counts of isotopes that define the subisotopologue, see details in <b>PrecalculatedMarginal::get_conf</b>.</p>
<p>Definition at line <b>404</b> of file <b>marginalTrek++.h</b>.</p> <h3>double IsoSpec::LayeredMarginal::get_lProb (int idx) const [inline]</h3>
<p>get the log-probability of the idx-th subisotopologue, see details in <b>PrecalculatedMarginal::get_lProb</b>.</p>
<p>Definition at line <b>392</b> of file <b>marginalTrek++.h</b>.</p> <h3>const double * IsoSpec::LayeredMarginal::get_lProbs_ptr () const [inline]</h3>
<p>get the pointer to lProbs array. Accessing index -1 is legal and returns a guardian of -inf. Warning: The pointer gets invalidated on calls to <b>extend()</b></p>
<p>Definition at line <b>401</b> of file <b>marginalTrek++.h</b>.</p> <h3>double IsoSpec::LayeredMarginal::get_mass (int idx) const [inline]</h3>
<p>get the mass of the idx-th subisotopologue, see details in <b>PrecalculatedMarginal::get_mass</b>.</p>
<p>Definition at line <b>398</b> of file <b>marginalTrek++.h</b>.</p> <h3>double IsoSpec::LayeredMarginal::get_max_mass () const</h3>
<p>Get the maximal mass in current layer.</p>
<p>Definition at line <b>695</b> of file <b>marginalTrek++.cpp</b>.</p> <h3>double IsoSpec::LayeredMarginal::get_min_mass () const</h3>
<p>Get the minimal mass in current layer.</p>
<p>Definition at line <b>685</b> of file <b>marginalTrek++.cpp</b>.</p> <h3>unsigned int IsoSpec::LayeredMarginal::get_no_confs () const [inline]</h3>
<p>Get the number of precomputed subisotopologues, see details in <b>PrecalculatedMarginal::get_no_confs</b>.</p>
<p>Definition at line <b>407</b> of file <b>marginalTrek++.h</b>.</p> <h3>double IsoSpec::LayeredMarginal::get_prob (int idx) const [inline]</h3>
<p>get the probability of the idx-th subisotopologue, see details in <b>PrecalculatedMarginal::get_eProb</b>.</p>
<p>Definition at line <b>395</b> of file <b>marginalTrek++.h</b>.</p> <h3>double IsoSpec::LayeredMarginal::getModeLProb () const [inline]</h3>
<p>Get the log-probability of the mode subisotopologue.</p>
<p><b>Returns</b></p>
<p>The log-probability of a/the most probable subisotopologue.</p>
<p>Definition at line <b>419</b> of file <b>marginalTrek++.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
