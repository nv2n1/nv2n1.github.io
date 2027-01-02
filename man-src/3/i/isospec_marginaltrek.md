---
title: "IsoSpec_MarginalTrek(3)"
name: "isospec_marginaltrek"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_marginaltrek/"
description: "IsoSpec::MarginalTrek – The marginal distribution class (a subisotopologue)."
---

<p>IsoSpec::MarginalTrek – The marginal distribution class (a subisotopologue).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;marginalTrek++.h&gt;</code></pre><p>Inherits IsoSpec::Marginal.</p><h3>Public Member Functions</h3><p>MarginalTrek (Marginal &amp;&amp;m, int tabSize=1000, int hashSize=1000) Move constructor: specializes the Marginal class. MarginalTrek (const MarginalTrek &amp;other)=delete MarginalTrek &amp; operator= (const MarginalTrek &amp;other)=delete bool probeConfigurationIdx (int idx) Check if the table of computed subisotopologues does not have to be extended. double getModeLProb () const Get the log-probability of the mode subisotopologue. const pod_vector&lt; double &gt; &amp; conf_lprobs () const const pod_vector&lt; double &gt; &amp; conf_masses () const const pod_vector&lt; Conf &gt; &amp; confs () const</p><pre><code>Public Member Functions inherited from IsoSpec::Marginal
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
<p>The marginal distribution class (a subisotopologue).</p>
<p>Definition at line <b>183</b> of file <b>marginalTrek++.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>IsoSpec::MarginalTrek::MarginalTrek (<b>Marginal</b> &amp;&amp; m, int tabSize = 1000, int hashSize = 1000)</h3>
<p>Move constructor: specializes the <b>Marginal</b> class.</p>
<p><b>Parameters</b></p>
<p><i>tabSize</i> The size of the table used to store configurations in the allocator.
<br/>
<i>hashSize</i> The size of the hash table used to store visited subisotopologues.</p>
<p>Definition at line <b>329</b> of file <b>marginalTrek++.cpp</b>.</p> <h3>IsoSpec::MarginalTrek::~MarginalTrek () [virtual]</h3>
<p>Definition at line <b>440</b> of file <b>marginalTrek++.cpp</b>.</p> <h2>Member Function Documentation</h2> <h3>const <b>pod_vector</b>&lt; double &gt; &amp; IsoSpec::MarginalTrek::conf_lprobs () const [inline]</h3>
<p>Definition at line <b>241</b> of file <b>marginalTrek++.h</b>.</p> <h3>const <b>pod_vector</b>&lt; double &gt; &amp; IsoSpec::MarginalTrek::conf_masses () const [inline]</h3>
<p>Definition at line <b>242</b> of file <b>marginalTrek++.h</b>.</p> <h3>const <b>pod_vector</b>&lt; Conf &gt; &amp; IsoSpec::MarginalTrek::confs () const [inline]</h3>
<p>Definition at line <b>243</b> of file <b>marginalTrek++.h</b>.</p> <h3>double IsoSpec::MarginalTrek::getModeLProb () const [inline]</h3>
<p>Get the log-probability of the mode subisotopologue.</p>
<p><b>Returns</b></p>
<p>The log-probability of a/the most probable subisotopologue.</p>
<p>Definition at line <b>238</b> of file <b>marginalTrek++.h</b>.</p> <h3>bool IsoSpec::MarginalTrek::probeConfigurationIdx (int idx) [inline]</h3>
<p>Check if the table of computed subisotopologues does not have to be extended. This function checks if the idx-th most probable subisotopologue was memoized and if not, computes it and memoizes it.</p>

<p><b>Parameters</b></p>
<p><i>idx</i> The number of the idx-th most probable subisotopologue.</p>
<p><b>Returns</b></p>
<p>Returns false if it the provided idx exceeds the total number of subisotopologues.</p>
<p>Definition at line <b>226</b> of file <b>marginalTrek++.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
