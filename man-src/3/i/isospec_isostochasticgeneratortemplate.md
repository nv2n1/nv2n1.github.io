---
title: "IsoSpec_IsoStochasticGeneratorTemplate(3)"
name: "isospec_isostochasticgeneratortemplate"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_isostochasticgeneratortemplate/"
description: "IsoSpec::IsoStochasticGeneratorTemplate< IsoType >"
---

<p>IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoType &gt;</p> <h2>SYNOPSIS</h2>
<p>Inherits IsoSpec::IsoGenerator.</p><h3>Public Member Functions</h3><pre><code>IsoStochasticGeneratorTemplate (Iso &amp;&amp;iso, size_t no_molecules, double precision=0.9999, double beta_bias=5.0, std::mt19937 &amp;rdvariate_gen=random_gen)
ISOSPEC_FORCE_INLINE size_t count () const
ISOSPEC_FORCE_INLINE double mass () const override final
Get the mass of the current isotopologue. ISOSPEC_FORCE_INLINE double prob () const override final
Get the probability of the current isotopologue. ISOSPEC_FORCE_INLINE double lprob () const override final
Get the log-probability of the current isotopologue. ISOSPEC_FORCE_INLINE void get_conf_signature (int *space) const override final
Write the signature of configuration into target memory location. It must be large enough to accomodate it. ISOSPEC_FORCE_INLINE bool advanceToNextConfiguration () override final
Advance to the next, not yet visited, most probable isotopologue. ISOSPEC_FORCE_INLINE void get_indexes (int *space)</code></pre><p>Public Member Functions inherited from IsoSpec::IsoGenerator IsoGenerator (Iso &amp;&amp;iso, bool alloc_partials=true) Move constructor. virtual ~IsoGenerator () Destructor.</p><p>Public Member Functions inherited from IsoSpec::Iso Iso (int _dimNumber, const int *_isotopeNumbers, const int *_atomCounts, const double *_isotopeMasses, const double *_isotopeProbabilities) General constructror. Iso (int _dimNumber, const int *_isotopeNumbers, const int *_atomCounts, const double *const *_isotopeMasses, const double *const *_isotopeProbabilities) Iso (const char *formula, bool use_nominal_masses=false) Constructor from the formula object. Iso (const std::string &amp;formula, bool use_nominal_masses=false) Constructor from C++ std::string chemical formula. Iso (Iso &amp;&amp;other) The move constructor. Iso &amp; operator= (const Iso &amp;other)=delete Iso (const Iso &amp;other, bool fullcopy) The copy constructor. virtual ~Iso () Destructor. double getLightestPeakMass () const Get the mass of the lightest peak in the isotopic distribution. double getHeaviestPeakMass () const Get the mass of the heaviest peak in the isotopic distribution. double getMonoisotopicPeakMass () const double getModeLProb () const Get the log-probability of the mode-configuration (if there are many modes, they share this value). double getUnlikeliestPeakLProb () const Get the logprobability of the least probable subisotopologue. double getModeMass () const Get the mass of the mode-configuration (if there are many modes, it is undefined which one will be selected). double getTheoreticalAverageMass () const Get the theoretical average mass of the molecule. double variance () const Get the theoretical variance of the distribution. double stddev () const Get the standard deviation of the theoretical distribution. int getDimNumber () const Get the number of elements in the chemical formula of the molecule. int getAllDim () const Get the total number of isotopes of elements present in a chemical formula. void addElement (int atomCount, int noIsotopes, const double *isotopeMasses, const double *isotopeProbabilities) Add an element to the molecule. Note: this method can only be used BEFORE Iso is used to construct an IsoGenerator instance. void saveMarginalLogSizeEstimates (double *priorities, double target_total_prob) const Save estimates of logarithms of target sizes of marginals using Gaussian approximation into argument array. Array priorities must have length equal to dimNumber.</p><h3>Additional Inherited Members</h3><p>Static Public Member Functions inherited from IsoSpec::Iso static Iso FromFASTA (const char *fasta, bool use_nominal_masses=false, bool add_water=true) Constructor (named) from aminoacid FASTA sequence as C string. static Iso FromFASTA (const std::string &amp;fasta, bool use_nominal_masses=false, bool add_water=true) Constructor (named) from aminoacid FASTA sequence as C++ std::string. See above for details.</p><p>Public Attributes inherited from IsoSpec::IsoGenerator const double mode_lprob</p><p>Protected Member Functions inherited from IsoSpec::Iso bool doMarginalsNeedSorting () const</p><p>Protected Attributes inherited from IsoSpec::IsoGenerator double * partialLProbs double * partialMasses double * partialProbs</p><p>Protected Attributes inherited from IsoSpec::Iso int dimNumber int * isotopeNumbers int * atomCounts unsigned int confSize int allDim Marginal ** marginals</p><h2>Detailed Description</h2> <h3>template&lt;typename IsoType&gt;</h3>
<p>class IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoType &gt;&quot;</p>
<p>Definition at line <b>586</b> of file <b>isoSpec++.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename IsoType&gt; <b>IsoSpec::IsoStochasticGeneratorTemplate</b>&lt; IsoType &gt;::IsoStochasticGeneratorTemplate (<b>Iso</b> &amp;&amp; iso, size_t no_molecules, double precision = 0.9999, double beta_bias = 5.0, std::mt19937 &amp; rdvariate_gen = random_gen)</h3>
<p>Definition at line <b>930</b> of file <b>isoSpec++.cpp</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename IsoType&gt; ISOSPEC_FORCE_INLINE bool <b>IsoSpec::IsoStochasticGeneratorTemplate</b>&lt; IsoType &gt;::advanceToNextConfiguration () [inline], [final], [override], [virtual]</h3>
<p>Advance to the next, not yet visited, most probable isotopologue.</p>
<p><b>Returns</b></p>
<p>Return false if it is not possible to advance.</p>
<p>Implements <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>610</b> of file <b>isoSpec++.h</b>.</p> <h3>template&lt;typename IsoType&gt; ISOSPEC_FORCE_INLINE size_t <b>IsoSpec::IsoStochasticGeneratorTemplate</b>&lt; IsoType &gt;::count () const [inline]</h3>
<p>Definition at line <b>600</b> of file <b>isoSpec++.h</b>.</p> <h3>template&lt;typename IsoType&gt; ISOSPEC_FORCE_INLINE void <b>IsoSpec::IsoStochasticGeneratorTemplate</b>&lt; IsoType &gt;::get_conf_signature (int * space) const [inline], [final], [override], [virtual]</h3>
<p>Write the signature of configuration into target memory location. It must be large enough to accomodate it.</p>
<p>Implements <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>608</b> of file <b>isoSpec++.h</b>.</p> <h3>template&lt;typename IsoType&gt; ISOSPEC_FORCE_INLINE void <b>IsoSpec::IsoStochasticGeneratorTemplate</b>&lt; IsoType &gt;::get_indexes (int * space) [inline]</h3>
<p>Definition at line <b>685</b> of file <b>isoSpec++.h</b>.</p> <h3>template&lt;typename IsoType&gt; ISOSPEC_FORCE_INLINE double <b>IsoSpec::IsoStochasticGeneratorTemplate</b>&lt; IsoType &gt;::lprob () const [inline], [final], [override], [virtual]</h3>
<p>Get the log-probability of the current isotopologue.</p>
<p><b>Returns</b></p>
<p>The log-probability of the current isotopologue.</p>
<p>Reimplemented from <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>606</b> of file <b>isoSpec++.h</b>.</p> <h3>template&lt;typename IsoType&gt; ISOSPEC_FORCE_INLINE double <b>IsoSpec::IsoStochasticGeneratorTemplate</b>&lt; IsoType &gt;::mass () const [inline], [final], [override], [virtual]</h3>
<p>Get the mass of the current isotopologue.</p>
<p><b>Returns</b></p>
<p>The mass of the current isotopologue.</p>
<p>Reimplemented from <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>602</b> of file <b>isoSpec++.h</b>.</p> <h3>template&lt;typename IsoType&gt; ISOSPEC_FORCE_INLINE double <b>IsoSpec::IsoStochasticGeneratorTemplate</b>&lt; IsoType &gt;::prob () const [inline], [final], [override], [virtual]</h3>
<p>Get the probability of the current isotopologue.</p>
<p><b>Returns</b></p>
<p>The probability of the current isotopologue.</p>
<p>Reimplemented from <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>604</b> of file <b>isoSpec++.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
