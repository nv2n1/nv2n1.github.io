---
title: "IsoSpec_IsoOrderedGeneratorTemplate(3)"
name: "isospec_isoorderedgeneratortemplate"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_isoorderedgeneratortemplate/"
description: "IsoSpec::IsoOrderedGeneratorTemplate< MarginalType > – The generator of isotopologues sorted by their probability of occurrence."
---

<p>IsoSpec::IsoOrderedGeneratorTemplate&lt; MarginalType &gt; – The generator of isotopologues sorted by their probability of occurrence.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;isoSpec++.h&gt;</code></pre><p>Inherits IsoSpec::IsoGenerator.</p><h3>Public Member Functions</h3><pre><code>IsoOrderedGeneratorTemplate (const IsoOrderedGeneratorTemplate &amp;other)=delete
IsoOrderedGeneratorTemplate &amp; operator= (const IsoOrderedGeneratorTemplate &amp;other)=delete
bool advanceToNextConfiguration () override final
Advance to the next, not yet visited, most probable isotopologue. void get_conf_signature (int *space) const override final
Save the counts of isotopes in the space. IsoOrderedGeneratorTemplate (Iso &amp;&amp;iso, int _tabSize=1000, int _hashSize=1000)
The move-contstructor. virtual ~IsoOrderedGeneratorTemplate ()
Destructor. void get_conf_by_indexes (int *space)</code></pre><p>Public Member Functions inherited from IsoSpec::IsoGenerator virtual double lprob () const Get the log-probability of the current isotopologue. virtual double mass () const Get the mass of the current isotopologue. virtual double prob () const Get the probability of the current isotopologue. IsoGenerator (Iso &amp;&amp;iso, bool alloc_partials=true) Move constructor. virtual ~IsoGenerator () Destructor.</p><p>Public Member Functions inherited from IsoSpec::Iso Iso (int _dimNumber, const int *_isotopeNumbers, const int *_atomCounts, const double *_isotopeMasses, const double *_isotopeProbabilities) General constructror. Iso (int _dimNumber, const int *_isotopeNumbers, const int *_atomCounts, const double *const *_isotopeMasses, const double *const *_isotopeProbabilities) Iso (const char *formula, bool use_nominal_masses=false) Constructor from the formula object. Iso (const std::string &amp;formula, bool use_nominal_masses=false) Constructor from C++ std::string chemical formula. Iso (Iso &amp;&amp;other) The move constructor. Iso &amp; operator= (const Iso &amp;other)=delete Iso (const Iso &amp;other, bool fullcopy) The copy constructor. virtual ~Iso () Destructor. double getLightestPeakMass () const Get the mass of the lightest peak in the isotopic distribution. double getHeaviestPeakMass () const Get the mass of the heaviest peak in the isotopic distribution. double getMonoisotopicPeakMass () const double getModeLProb () const Get the log-probability of the mode-configuration (if there are many modes, they share this value). double getUnlikeliestPeakLProb () const Get the logprobability of the least probable subisotopologue. double getModeMass () const Get the mass of the mode-configuration (if there are many modes, it is undefined which one will be selected). double getTheoreticalAverageMass () const Get the theoretical average mass of the molecule. double variance () const Get the theoretical variance of the distribution. double stddev () const Get the standard deviation of the theoretical distribution. int getDimNumber () const Get the number of elements in the chemical formula of the molecule. int getAllDim () const Get the total number of isotopes of elements present in a chemical formula. void addElement (int atomCount, int noIsotopes, const double *isotopeMasses, const double *isotopeProbabilities) Add an element to the molecule. Note: this method can only be used BEFORE Iso is used to construct an IsoGenerator instance. void saveMarginalLogSizeEstimates (double *priorities, double target_total_prob) const Save estimates of logarithms of target sizes of marginals using Gaussian approximation into argument array. Array priorities must have length equal to dimNumber.</p><h3>Additional Inherited Members</h3><p>Static Public Member Functions inherited from IsoSpec::Iso static Iso FromFASTA (const char *fasta, bool use_nominal_masses=false, bool add_water=true) Constructor (named) from aminoacid FASTA sequence as C string. static Iso FromFASTA (const std::string &amp;fasta, bool use_nominal_masses=false, bool add_water=true) Constructor (named) from aminoacid FASTA sequence as C++ std::string. See above for details.</p><p>Public Attributes inherited from IsoSpec::IsoGenerator const double mode_lprob</p><p>Protected Member Functions inherited from IsoSpec::Iso bool doMarginalsNeedSorting () const</p><p>Protected Attributes inherited from IsoSpec::IsoGenerator double * partialLProbs double * partialMasses double * partialProbs</p><p>Protected Attributes inherited from IsoSpec::Iso int dimNumber int * isotopeNumbers int * atomCounts unsigned int confSize int allDim Marginal ** marginals</p><h2>Detailed Description</h2> <h3>template&lt;typename MarginalType&gt;</h3>
<p>class IsoSpec::IsoOrderedGeneratorTemplate&lt; MarginalType &gt;&quot;The generator of isotopologues sorted by their probability of occurrence.</p>
<p>The subsequent isotopologues are generated with diminishing probability, starting from the mode. This algorithm take O(N*log(N)) to compute the N isotopologues because of using the Priority Queue data structure. Obtaining the N isotopologues can be achieved in O(N) if they are not required to be spit out in the descending order.</p>
<p>Definition at line <b>238</b> of file <b>isoSpec++.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename MarginalType&gt; <b>IsoSpec::IsoOrderedGeneratorTemplate</b>&lt; MarginalType &gt;::IsoOrderedGeneratorTemplate (<b>Iso</b> &amp;&amp; iso, int _tabSize = 1000, int _hashSize = 1000)</h3>
<p>The move-contstructor.</p>
<p>Definition at line <b>821</b> of file <b>isoSpec++.cpp</b>.</p> <h3>template&lt;typename MarginalType&gt; <b>IsoSpec::IsoOrderedGeneratorTemplate</b>&lt; MarginalType &gt;::~IsoOrderedGeneratorTemplate () [virtual]</h3>
<p>Destructor.</p>
<p>Definition at line <b>860</b> of file <b>isoSpec++.cpp</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename MarginalType&gt; bool <b>IsoSpec::IsoOrderedGeneratorTemplate</b>&lt; MarginalType &gt;::advanceToNextConfiguration () [final], [override], [virtual]</h3>
<p>Advance to the next, not yet visited, most probable isotopologue.</p>
<p><b>Returns</b></p>
<p>Return false if it is not possible to advance.</p>
<p>Implements <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>871</b> of file <b>isoSpec++.cpp</b>.</p> <h3>template&lt;typename MarginalType&gt; void <b>IsoSpec::IsoOrderedGeneratorTemplate</b>&lt; MarginalType &gt;::get_conf_by_indexes (int * space) [inline]</h3>
<p>Definition at line <b>291</b> of file <b>isoSpec++.h</b>.</p> <h3>template&lt;typename MarginalType&gt; void <b>IsoSpec::IsoOrderedGeneratorTemplate</b>&lt; MarginalType &gt;::get_conf_signature (int * space) const [inline], [final], [override], [virtual]</h3>
<p>Save the counts of isotopes in the space.</p>
<p><b>Parameters</b></p>
<p><i>space</i> An array where counts of isotopes shall be written. Must be as big as the overall number of isotopes.</p>
<p>Implements <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>263</b> of file <b>isoSpec++.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
