---
title: "IsoSpec_LoggingMarginal(3)"
name: "isospec_loggingmarginal"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_loggingmarginal/"
description: "IsoSpec::LoggingMarginal< T >"
---

<p>IsoSpec::LoggingMarginal&lt; T &gt;</p> <h2>SYNOPSIS</h2>
<p>Inherits IsoSpec::Marginal.</p><h3>Public Member Functions</h3><pre><code>LoggingMarginal (T &amp;&amp;m)
LoggingMarginal (T &amp;&amp;m, int tabSize, int hashSize)
LoggingMarginal (const LoggingMarginal &amp;other)=delete
LoggingMarginal &amp; operator= (const LoggingMarginal &amp;other)=delete
double getModeLProb () const
double get_lProb (int idx) const
double get_prob (int idx) const
double get_mass (int idx) const
const double * get_lProbs_ptr () const
const Conf &amp; get_conf (int idx) const
unsigned int get_no_confs () const
bool probeConfigurationIdx (int idx)
double get_min_mass () const
double get_max_mass () const
double getModeMass () const
double getLightestConfMass () const
double getHeaviestConfMass () const
double getMonoisotopicConfMass () const
double getAtomAverageMass () const
double variance () const
double getTheoreticalAverageMass () const
double getLogSizeEstimate (double logEllipsoidRadius) const
void ensureModeConf ()
const pod_vector&lt; double &gt; &amp; conf_lprobs () const
const pod_vector&lt; double &gt; &amp; conf_masses () const
int get_original_position (int idx) const
int get_isotopeNo () const
const double * get_lProbs () const
const double * get_masses () const
const double * get_atom_lProbs () const
const double * get_atom_masses () const
bool extend (double new_threshold, bool do_sort=true)
Public Member Functions inherited from IsoSpec::Marginal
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
Return estimated logarithm of size of the marginal at a given ellipsoid radius. void ensureModeConf ()</code></pre><h3>Additional Inherited Members</h3><p>Protected Member Functions inherited from IsoSpec::Marginal ISOSPEC_FORCE_INLINE double unnormalized_logProb (Conf conf) const Calculate the log-probability of a given subisotopologue. ISOSPEC_FORCE_INLINE double logProb (Conf conf) const</p><p>Protected Attributes inherited from IsoSpec::Marginal const unsigned int isotopeNo const unsigned int atomCnt const double *const atom_lProbs const double *const atom_masses const double loggamma_nominator Conf mode_conf double mode_lprob</p><h2>Detailed Description</h2> <h3>template&lt;typename T&gt;</h3>
<p>class IsoSpec::LoggingMarginal&lt; T &gt;&quot;</p>
<p>Definition at line <b>525</b> of file <b>marginalTrek++.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename T&gt; <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::LoggingMarginal (T &amp;&amp; m) [inline]</h3>
<p>Definition at line <b>532</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::LoggingMarginal (T &amp;&amp; m, int tabSize, int hashSize) [inline]</h3>
<p>Definition at line <b>533</b> of file <b>marginalTrek++.h</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename T&gt; const <b>pod_vector</b>&lt; double &gt; &amp; <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::conf_lprobs () const [inline]</h3>
<p>Definition at line <b>563</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; const <b>pod_vector</b>&lt; double &gt; &amp; <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::conf_masses () const [inline]</h3>
<p>Definition at line <b>564</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; void <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::ensureModeConf () [inline]</h3>
<p>Definition at line <b>562</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; bool <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::extend (double new_threshold, bool do_sort = true) [inline]</h3>
<p>Definition at line <b>571</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; const double * <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_atom_lProbs () const [inline]</h3>
<p>Definition at line <b>569</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; const double * <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_atom_masses () const [inline]</h3>
<p>Definition at line <b>570</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; const Conf &amp; <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_conf (int idx) const [inline]</h3>
<p>Definition at line <b>544</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; int <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_isotopeNo () const [inline]</h3>
<p>Definition at line <b>566</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_lProb (int idx) const [inline]</h3>
<p>Definition at line <b>540</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; const double * <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_lProbs () const [inline]</h3>
<p>Definition at line <b>567</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; const double * <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_lProbs_ptr () const [inline]</h3>
<p>Definition at line <b>543</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_mass (int idx) const [inline]</h3>
<p>Definition at line <b>542</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; const double * <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_masses () const [inline]</h3>
<p>Definition at line <b>568</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_max_mass () const [inline]</h3>
<p>Definition at line <b>548</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_min_mass () const [inline]</h3>
<p>Definition at line <b>547</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; unsigned int <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_no_confs () const [inline]</h3>
<p>Definition at line <b>545</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; int <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_original_position (int idx) const [inline]</h3>
<p>Definition at line <b>565</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::get_prob (int idx) const [inline]</h3>
<p>Definition at line <b>541</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::getAtomAverageMass () const [inline]</h3>
<p>Definition at line <b>553</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::getHeaviestConfMass () const [inline]</h3>
<p>Definition at line <b>551</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::getLightestConfMass () const [inline]</h3>
<p>Definition at line <b>550</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::getLogSizeEstimate (double logEllipsoidRadius) const [inline]</h3>
<p>Definition at line <b>556</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::getModeLProb () const [inline]</h3>
<p>Definition at line <b>539</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::getModeMass () const [inline]</h3>
<p>Definition at line <b>549</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::getMonoisotopicConfMass () const [inline]</h3>
<p>Definition at line <b>552</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::getTheoreticalAverageMass () const [inline]</h3>
<p>Definition at line <b>555</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; bool <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::probeConfigurationIdx (int idx) [inline]</h3>
<p>Definition at line <b>546</b> of file <b>marginalTrek++.h</b>.</p> <h3>template&lt;typename T&gt; double <b>IsoSpec::LoggingMarginal</b>&lt; T &gt;::variance () const [inline]</h3>
<p>Definition at line <b>554</b> of file <b>marginalTrek++.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
