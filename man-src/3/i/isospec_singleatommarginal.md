---
title: "IsoSpec_SingleAtomMarginal(3)"
name: "isospec_singleatommarginal"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_singleatommarginal/"
description: "IsoSpec::SingleAtomMarginal< add_guards >"
---

<p>IsoSpec::SingleAtomMarginal&lt; add_guards &gt;</p> <h2>SYNOPSIS</h2>
<p>Inherits IsoSpec::Marginal.</p><h3>Public Member Functions</h3><p>SingleAtomMarginal (Marginal &amp;&amp;m, int tabSize=1000, int hashSize=1000) Move constructor: specializes the Marginal class. SingleAtomMarginal (const SingleAtomMarginal &amp;other)=delete SingleAtomMarginal &amp; operator= (const SingleAtomMarginal &amp;other)=delete bool extend (double new_threshold, bool do_sort=true) Extend the set of computed subisotopologues to those above the new threshold. double get_lProb (int idx) const get the log-probability of the idx-th subisotopologue, see details in PrecalculatedMarginal::get_lProb. double get_prob (int idx) const get the probability of the idx-th subisotopologue, see details in PrecalculatedMarginal::get_eProb. double get_mass (int idx) const get the mass of the idx-th subisotopologue, see details in PrecalculatedMarginal::get_mass. const double * get_lProbs_ptr () const get the pointer to lProbs array. Accessing index -1 is legal and returns a guardian of -inf. Warning: The pointer gets invalidated on calls to extend() const Conf &amp; get_conf (int idx) const get the counts of isotopes that define the subisotopologue, see details in PrecalculatedMarginal::get_conf. unsigned int get_no_confs () const Get the number of precomputed subisotopologues, see details in PrecalculatedMarginal::get_no_confs. double get_min_mass () const Get the minimal mass in current layer. double get_max_mass () const Get the maximal mass in current layer. double getModeLProb () const Get the log-probability of the mode subisotopologue. bool probeConfigurationIdx (int idx) const pod_vector&lt; double &gt; &amp; conf_lprobs () const const pod_vector&lt; double &gt; &amp; conf_masses () const int get_original_position (int idx) const</p><pre><code>Public Member Functions inherited from IsoSpec::Marginal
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
Return estimated logarithm of size of the marginal at a given ellipsoid radius. void ensureModeConf ()</code></pre><h3>Additional Inherited Members</h3><p>Protected Member Functions inherited from IsoSpec::Marginal ISOSPEC_FORCE_INLINE double unnormalized_logProb (Conf conf) const Calculate the log-probability of a given subisotopologue. ISOSPEC_FORCE_INLINE double logProb (Conf conf) const</p><p>Protected Attributes inherited from IsoSpec::Marginal const unsigned int isotopeNo const unsigned int atomCnt const double *const atom_lProbs const double *const atom_masses const double loggamma_nominator Conf mode_conf double mode_lprob</p><h2>Detailed Description</h2> <h3>template&lt;bool add_guards&gt;</h3>
<p>class IsoSpec::SingleAtomMarginal&lt; add_guards &gt;&quot;</p>
<p>Definition at line <b>433</b> of file <b>marginalTrek++.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;bool add_guards&gt; template <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::SingleAtomMarginal (<b>Marginal</b> &amp;&amp; m, int tabSize = 1000, int hashSize = 1000)</h3>
<p>Move constructor: specializes the <b>Marginal</b> class.</p>
<p>Definition at line <b>707</b> of file <b>marginalTrek++.cpp</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;bool add_guards&gt; const <b>pod_vector</b>&lt; double &gt; &amp; <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::conf_lprobs () const [inline]</h3>
<p>Definition at line <b>508</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; const <b>pod_vector</b>&lt; double &gt; &amp; <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::conf_masses () const [inline]</h3>
<p>Definition at line <b>509</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; bool <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::extend (double new_threshold, bool do_sort = true) [inline]</h3>
<p>Extend the set of computed subisotopologues to those above the new threshold.</p>
<p><b>Parameters</b></p>
<p><i>new_threshold</i> The new log-probability limiting the subisotopologues from below.</p>
<p><b>Returns</b></p>
<p>Returns false, if there are no fringe-subisotopologues (subisotopologues that were neighbours of the previously calculated subisotopologues, with log-probability below the previous threshold).</p>
<p>Definition at line <b>458</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; const Conf &amp; <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::get_conf (int idx) const [inline]</h3>
<p>get the counts of isotopes that define the subisotopologue, see details in <b>PrecalculatedMarginal::get_conf</b>.</p>
<p>Definition at line <b>483</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; double <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::get_lProb (int idx) const [inline]</h3>
<p>get the log-probability of the idx-th subisotopologue, see details in <b>PrecalculatedMarginal::get_lProb</b>.</p>
<p>Definition at line <b>471</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; const double * <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::get_lProbs_ptr () const [inline]</h3>
<p>get the pointer to lProbs array. Accessing index -1 is legal and returns a guardian of -inf. Warning: The pointer gets invalidated on calls to <b>extend()</b></p>
<p>Definition at line <b>480</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; double <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::get_mass (int idx) const [inline]</h3>
<p>get the mass of the idx-th subisotopologue, see details in <b>PrecalculatedMarginal::get_mass</b>.</p>
<p>Definition at line <b>477</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; double <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::get_max_mass () const [inline]</h3>
<p>Get the maximal mass in current layer.</p>
<p>Definition at line <b>496</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; double <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::get_min_mass () const [inline]</h3>
<p>Get the minimal mass in current layer.</p>
<p>Definition at line <b>493</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; unsigned int <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::get_no_confs () const [inline]</h3>
<p>Get the number of precomputed subisotopologues, see details in <b>PrecalculatedMarginal::get_no_confs</b>.</p>
<p>Definition at line <b>486</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; int <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::get_original_position (int idx) const [inline]</h3>
<p>Definition at line <b>511</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; double <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::get_prob (int idx) const [inline]</h3>
<p>get the probability of the idx-th subisotopologue, see details in <b>PrecalculatedMarginal::get_eProb</b>.</p>
<p>Definition at line <b>474</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; double <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::getModeLProb () const [inline]</h3>
<p>Get the log-probability of the mode subisotopologue.</p>
<p><b>Returns</b></p>
<p>The log-probability of a/the most probable subisotopologue.</p>
<p>Definition at line <b>502</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;bool add_guards&gt; bool <b>IsoSpec::SingleAtomMarginal</b>&lt; add_guards &gt;::probeConfigurationIdx (int idx) [inline]</h3>
<p>Definition at line <b>504</b> of file <b>marginalTrek++.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
