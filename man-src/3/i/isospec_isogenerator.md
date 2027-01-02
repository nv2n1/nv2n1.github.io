---
title: "IsoSpec_IsoGenerator(3)"
name: "isospec_isogenerator"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_isogenerator/"
description: "IsoSpec::IsoGenerator – The generator of isotopologues."
---

<p>IsoSpec::IsoGenerator – The generator of isotopologues.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;isoSpec++.h&gt;</code></pre><p>Inherits IsoSpec::Iso.</p><p>Inherited by IsoSpec::IsoLayeredGeneratorTemplate&lt; LayeredMarginal &gt;, IsoSpec::IsoOrderedGeneratorTemplate&lt; MarginalTrek &gt;, IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoLayeredGenerator &gt;, IsoSpec::IsoLayeredGeneratorTemplate&lt; MarginalType &gt;, IsoSpec::IsoOrderedGeneratorTemplate&lt; MarginalType &gt;, IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoType &gt;, and IsoSpec::IsoThresholdGenerator.</p><h3>Public Member Functions</h3><p>virtual bool advanceToNextConfiguration ()=0 Advance to the next, not yet visited, most probable isotopologue. virtual double lprob () const Get the log-probability of the current isotopologue. virtual double mass () const Get the mass of the current isotopologue. virtual double prob () const Get the probability of the current isotopologue. virtual void get_conf_signature (int *space) const =0 Write the signature of configuration into target memory location. It must be large enough to accomodate it. IsoGenerator (Iso &amp;&amp;iso, bool alloc_partials=true) Move constructor. virtual ~IsoGenerator () Destructor.</p><p>Public Member Functions inherited from IsoSpec::Iso Iso (int _dimNumber, const int *_isotopeNumbers, const int *_atomCounts, const double *_isotopeMasses, const double *_isotopeProbabilities) General constructror. Iso (int _dimNumber, const int *_isotopeNumbers, const int *_atomCounts, const double *const *_isotopeMasses, const double *const *_isotopeProbabilities) Iso (const char *formula, bool use_nominal_masses=false) Constructor from the formula object. Iso (const std::string &amp;formula, bool use_nominal_masses=false) Constructor from C++ std::string chemical formula. Iso (Iso &amp;&amp;other) The move constructor. Iso &amp; operator= (const Iso &amp;other)=delete Iso (const Iso &amp;other, bool fullcopy) The copy constructor. virtual ~Iso () Destructor. double getLightestPeakMass () const Get the mass of the lightest peak in the isotopic distribution. double getHeaviestPeakMass () const Get the mass of the heaviest peak in the isotopic distribution. double getMonoisotopicPeakMass () const double getModeLProb () const Get the log-probability of the mode-configuration (if there are many modes, they share this value). double getUnlikeliestPeakLProb () const Get the logprobability of the least probable subisotopologue. double getModeMass () const Get the mass of the mode-configuration (if there are many modes, it is undefined which one will be selected). double getTheoreticalAverageMass () const Get the theoretical average mass of the molecule. double variance () const Get the theoretical variance of the distribution. double stddev () const Get the standard deviation of the theoretical distribution. int getDimNumber () const Get the number of elements in the chemical formula of the molecule. int getAllDim () const Get the total number of isotopes of elements present in a chemical formula. void addElement (int atomCount, int noIsotopes, const double *isotopeMasses, const double *isotopeProbabilities) Add an element to the molecule. Note: this method can only be used BEFORE Iso is used to construct an IsoGenerator instance. void saveMarginalLogSizeEstimates (double *priorities, double target_total_prob) const Save estimates of logarithms of target sizes of marginals using Gaussian approximation into argument array. Array priorities must have length equal to dimNumber.</p><h3>Public Attributes</h3><p>const double mode_lprob</p><h3>Protected Attributes</h3><p>double * partialLProbs double * partialMasses double * partialProbs</p><p>Protected Attributes inherited from IsoSpec::Iso int dimNumber int * isotopeNumbers int * atomCounts unsigned int confSize int allDim Marginal ** marginals</p><h3>Additional Inherited Members</h3><p>Static Public Member Functions inherited from IsoSpec::Iso static Iso FromFASTA (const char *fasta, bool use_nominal_masses=false, bool add_water=true) Constructor (named) from aminoacid FASTA sequence as C string. static Iso FromFASTA (const std::string &amp;fasta, bool use_nominal_masses=false, bool add_water=true) Constructor (named) from aminoacid FASTA sequence as C++ std::string. See above for details.</p><p>Protected Member Functions inherited from IsoSpec::Iso bool doMarginalsNeedSorting () const</p><h2>Detailed Description</h2>
<p>The generator of isotopologues.</p>
<p>This class provides the common interface for all isotopic generators.</p>
<p>Definition at line <b>184</b> of file <b>isoSpec++.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>IsoSpec::IsoGenerator::IsoGenerator (Iso &amp;&amp; iso, bool alloc_partials = true)</h3>
<p>Move constructor.</p>
<p>Definition at line <b>442</b> of file <b>isoSpec++.cpp</b>.</p> <h3>IsoSpec::IsoGenerator::~IsoGenerator () [virtual]</h3>
<p>Destructor.</p>
<p>Definition at line <b>460</b> of file <b>isoSpec++.cpp</b>.</p> <h2>Member Function Documentation</h2> <h3>virtual bool IsoSpec::IsoGenerator::advanceToNextConfiguration () [pure virtual]</h3>
<p>Advance to the next, not yet visited, most probable isotopologue.</p>
<p><b>Returns</b></p>
<p>Return false if it is not possible to advance.</p>
<p>Implemented in <b>IsoSpec::IsoLayeredGeneratorTemplate&lt; MarginalType &gt;</b>, <b>IsoSpec::IsoLayeredGeneratorTemplate&lt; LayeredMarginal &gt;</b>, <b>IsoSpec::IsoOrderedGeneratorTemplate&lt; MarginalType &gt;</b>, <b>IsoSpec::IsoOrderedGeneratorTemplate&lt; MarginalTrek &gt;</b>, <b>IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoType &gt;</b>, <b>IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoLayeredGenerator &gt;</b>, and <b>IsoSpec::IsoThresholdGenerator</b>.</p> <h3>virtual void IsoSpec::IsoGenerator::get_conf_signature (int * space) const [pure virtual]</h3>
<p>Write the signature of configuration into target memory location. It must be large enough to accomodate it.</p>
<p>Implemented in <b>IsoSpec::IsoLayeredGeneratorTemplate&lt; MarginalType &gt;</b>, <b>IsoSpec::IsoLayeredGeneratorTemplate&lt; LayeredMarginal &gt;</b>, <b>IsoSpec::IsoOrderedGeneratorTemplate&lt; MarginalType &gt;</b>, <b>IsoSpec::IsoOrderedGeneratorTemplate&lt; MarginalTrek &gt;</b>, <b>IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoType &gt;</b>, <b>IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoLayeredGenerator &gt;</b>, and <b>IsoSpec::IsoThresholdGenerator</b>.</p> <h3>virtual double IsoSpec::IsoGenerator::lprob () const [inline], [virtual]</h3>
<p>Get the log-probability of the current isotopologue.</p>
<p><b>Returns</b></p>
<p>The log-probability of the current isotopologue.</p>
<p>Reimplemented in <b>IsoSpec::IsoLayeredGeneratorTemplate&lt; MarginalType &gt;</b>, <b>IsoSpec::IsoLayeredGeneratorTemplate&lt; LayeredMarginal &gt;</b>, <b>IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoType &gt;</b>, <b>IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoLayeredGenerator &gt;</b>, and <b>IsoSpec::IsoThresholdGenerator</b>.</p>
<p>Definition at line <b>205</b> of file <b>isoSpec++.h</b>.</p> <h3>virtual double IsoSpec::IsoGenerator::mass () const [inline], [virtual]</h3>
<p>Get the mass of the current isotopologue.</p>
<p><b>Returns</b></p>
<p>The mass of the current isotopologue.</p>
<p>Reimplemented in <b>IsoSpec::IsoLayeredGeneratorTemplate&lt; MarginalType &gt;</b>, <b>IsoSpec::IsoLayeredGeneratorTemplate&lt; LayeredMarginal &gt;</b>, <b>IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoType &gt;</b>, <b>IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoLayeredGenerator &gt;</b>, and <b>IsoSpec::IsoThresholdGenerator</b>.</p>
<p>Definition at line <b>211</b> of file <b>isoSpec++.h</b>.</p> <h3>virtual double IsoSpec::IsoGenerator::prob () const [inline], [virtual]</h3>
<p>Get the probability of the current isotopologue.</p>
<p><b>Returns</b></p>
<p>The probability of the current isotopologue.</p>
<p>Reimplemented in <b>IsoSpec::IsoLayeredGeneratorTemplate&lt; MarginalType &gt;</b>, <b>IsoSpec::IsoLayeredGeneratorTemplate&lt; LayeredMarginal &gt;</b>, <b>IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoType &gt;</b>, <b>IsoSpec::IsoStochasticGeneratorTemplate&lt; IsoLayeredGenerator &gt;</b>, and <b>IsoSpec::IsoThresholdGenerator</b>.</p>
<p>Definition at line <b>217</b> of file <b>isoSpec++.h</b>.</p> <h2>Member Data Documentation</h2> <h3>const double IsoSpec::IsoGenerator::mode_lprob</h3>
<p>Definition at line <b>187</b> of file <b>isoSpec++.h</b>.</p> <h3>double* IsoSpec::IsoGenerator::partialLProbs [protected]</h3>
<p>The prefix sum of the log-probabilities of the current isotopologue.</p>
<p>Definition at line <b>190</b> of file <b>isoSpec++.h</b>.</p> <h3>double* IsoSpec::IsoGenerator::partialMasses [protected]</h3>
<p>The prefix sum of the masses of the current isotopologue.</p>
<p>Definition at line <b>191</b> of file <b>isoSpec++.h</b>.</p> <h3>double* IsoSpec::IsoGenerator::partialProbs [protected]</h3>
<p>The prefix product of the probabilities of the current isotopologue.</p>
<p>Definition at line <b>192</b> of file <b>isoSpec++.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
