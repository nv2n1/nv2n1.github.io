---
title: "IsoSpec_IsoThresholdGenerator(3)"
name: "isospec_isothresholdgenerator"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_isothresholdgenerator/"
description: "IsoSpec::IsoThresholdGenerator – The generator of isotopologues above a given threshold value."
---

<p>IsoSpec::IsoThresholdGenerator – The generator of isotopologues above a given threshold value.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;isoSpec++.h&gt;</code></pre><p>Inherits IsoSpec::IsoGenerator.</p><h3>Public Member Functions</h3><pre><code>IsoThresholdGenerator (const IsoThresholdGenerator &amp;other)=delete
IsoThresholdGenerator &amp; operator= (const IsoThresholdGenerator &amp;other)=delete
void get_conf_signature (int *space) const override final
Write the signature of configuration into target memory location. It must be large enough to accomodate it. IsoThresholdGenerator (Iso &amp;&amp;iso, double _threshold, bool _absolute=true, int _tabSize=1000, int _hashSize=1000, bool reorder_marginals=true)
The move-constructor. ISOSPEC_FORCE_INLINE bool advanceToNextConfiguration () override final
Advance to the next, not yet visited, most probable isotopologue. ISOSPEC_FORCE_INLINE double lprob () const override final
Get the log-probability of the current isotopologue. ISOSPEC_FORCE_INLINE double mass () const override final
Get the mass of the current isotopologue. ISOSPEC_FORCE_INLINE double prob () const override final
Get the probability of the current isotopologue. void terminate_search ()
Block the subsequent search of isotopologues. void reset ()
size_t count_confs ()</code></pre><p>Public Member Functions inherited from IsoSpec::IsoGenerator IsoGenerator (Iso &amp;&amp;iso, bool alloc_partials=true) Move constructor. virtual ~IsoGenerator () Destructor.</p><p>Public Member Functions inherited from IsoSpec::Iso Iso (int _dimNumber, const int *_isotopeNumbers, const int *_atomCounts, const double *_isotopeMasses, const double *_isotopeProbabilities) General constructror. Iso (int _dimNumber, const int *_isotopeNumbers, const int *_atomCounts, const double *const *_isotopeMasses, const double *const *_isotopeProbabilities) Iso (const char *formula, bool use_nominal_masses=false) Constructor from the formula object. Iso (const std::string &amp;formula, bool use_nominal_masses=false) Constructor from C++ std::string chemical formula. Iso (Iso &amp;&amp;other) The move constructor. Iso &amp; operator= (const Iso &amp;other)=delete Iso (const Iso &amp;other, bool fullcopy) The copy constructor. virtual ~Iso () Destructor. double getLightestPeakMass () const Get the mass of the lightest peak in the isotopic distribution. double getHeaviestPeakMass () const Get the mass of the heaviest peak in the isotopic distribution. double getMonoisotopicPeakMass () const double getModeLProb () const Get the log-probability of the mode-configuration (if there are many modes, they share this value). double getUnlikeliestPeakLProb () const Get the logprobability of the least probable subisotopologue. double getModeMass () const Get the mass of the mode-configuration (if there are many modes, it is undefined which one will be selected). double getTheoreticalAverageMass () const Get the theoretical average mass of the molecule. double variance () const Get the theoretical variance of the distribution. double stddev () const Get the standard deviation of the theoretical distribution. int getDimNumber () const Get the number of elements in the chemical formula of the molecule. int getAllDim () const Get the total number of isotopes of elements present in a chemical formula. void addElement (int atomCount, int noIsotopes, const double *isotopeMasses, const double *isotopeProbabilities) Add an element to the molecule. Note: this method can only be used BEFORE Iso is used to construct an IsoGenerator instance. void saveMarginalLogSizeEstimates (double *priorities, double target_total_prob) const Save estimates of logarithms of target sizes of marginals using Gaussian approximation into argument array. Array priorities must have length equal to dimNumber.</p><h3>Additional Inherited Members</h3><p>Static Public Member Functions inherited from IsoSpec::Iso static Iso FromFASTA (const char *fasta, bool use_nominal_masses=false, bool add_water=true) Constructor (named) from aminoacid FASTA sequence as C string. static Iso FromFASTA (const std::string &amp;fasta, bool use_nominal_masses=false, bool add_water=true) Constructor (named) from aminoacid FASTA sequence as C++ std::string. See above for details.</p><p>Public Attributes inherited from IsoSpec::IsoGenerator const double mode_lprob</p><p>Protected Member Functions inherited from IsoSpec::Iso bool doMarginalsNeedSorting () const</p><p>Protected Attributes inherited from IsoSpec::IsoGenerator double * partialLProbs double * partialMasses double * partialProbs</p><p>Protected Attributes inherited from IsoSpec::Iso int dimNumber int * isotopeNumbers int * atomCounts unsigned int confSize int allDim Marginal ** marginals</p><h2>Detailed Description</h2>
<p>The generator of isotopologues above a given threshold value.</p>
<p>Attention: the calculated configurations are only partially ordeded and the user should not assume they will be ordered. This algorithm computes N isotopologues in O(N). It is a considerable advantage w.r.t. the IsoOrderedGenerator.</p>
<p>Definition at line <b>316</b> of file <b>isoSpec++.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>IsoSpec::IsoThresholdGenerator::IsoThresholdGenerator (<b>Iso</b> &amp;&amp; iso, double _threshold, bool _absolute = true, int _tabSize = 1000, int _hashSize = 1000, bool reorder_marginals = true)</h3>
<p>The move-constructor.</p>
<p><b>Parameters</b></p>
<p><i>iso</i> An instance of the <b>Iso</b> class.
<br/>
<i>_threshold</i> The threshold value.
<br/>
<i>_absolute</i> If true, the _threshold is interpreted as the absolute minimal peak height for the isotopologues. If false, the _threshold is the fraction of the heighest peak's probability.
<br/>
<i>tabSize</i> The size of the extension of the table with configurations.
<br/>
<i>hashSize</i> The size of the hash-table used to store subisotopologues and check if they have been already calculated.</p>
<p>Definition at line <b>478</b> of file <b>isoSpec++.cpp</b>.</p> <h3>IsoSpec::IsoThresholdGenerator::~IsoThresholdGenerator ()</h3>
<p>Definition at line <b>637</b> of file <b>isoSpec++.cpp</b>.</p> <h2>Member Function Documentation</h2> <h3>ISOSPEC_FORCE_INLINE bool IsoSpec::IsoThresholdGenerator::advanceToNextConfiguration () [inline], [final], [override], [virtual]</h3>
<p>Advance to the next, not yet visited, most probable isotopologue.</p>
<p><b>Returns</b></p>
<p>Return false if it is not possible to advance.</p>
<p>Implements <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>373</b> of file <b>isoSpec++.h</b>.</p> <h3>size_t IsoSpec::IsoThresholdGenerator::count_confs ()</h3>
<p>Count the number of configurations in the distribution. This can be used to pre-allocate enough memory to store it (e.g. std::vector's reserve() method - this is faster than depending on the vector's dynamic resizing, even though it means that the configuration space is walked through twice. This method has to be called before the first call to advanceToNextConfiguration and has undefined results (incl. segfaults) otherwise.</p>
<p>Definition at line <b>566</b> of file <b>isoSpec++.cpp</b>.</p> <h3>void IsoSpec::IsoThresholdGenerator::get_conf_signature (int * space) const [inline], [final], [override], [virtual]</h3>
<p>Write the signature of configuration into target memory location. It must be large enough to accomodate it.</p>
<p>Implements <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>336</b> of file <b>isoSpec++.h</b>.</p> <h3>ISOSPEC_FORCE_INLINE double IsoSpec::IsoThresholdGenerator::lprob () const [inline], [final], [override], [virtual]</h3>
<p>Get the log-probability of the current isotopologue.</p>
<p><b>Returns</b></p>
<p>The log-probability of the current isotopologue.</p>
<p>Reimplemented from <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>412</b> of file <b>isoSpec++.h</b>.</p> <h3>ISOSPEC_FORCE_INLINE double IsoSpec::IsoThresholdGenerator::mass () const [inline], [final], [override], [virtual]</h3>
<p>Get the mass of the current isotopologue.</p>
<p><b>Returns</b></p>
<p>The mass of the current isotopologue.</p>
<p>Reimplemented from <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>413</b> of file <b>isoSpec++.h</b>.</p> <h3>ISOSPEC_FORCE_INLINE double IsoSpec::IsoThresholdGenerator::prob () const [inline], [final], [override], [virtual]</h3>
<p>Get the probability of the current isotopologue.</p>
<p><b>Returns</b></p>
<p>The probability of the current isotopologue.</p>
<p>Reimplemented from <b>IsoSpec::IsoGenerator</b>.</p>
<p>Definition at line <b>414</b> of file <b>isoSpec++.h</b>.</p> <h3>void IsoSpec::IsoThresholdGenerator::reset ()</h3>
<p>Reset the generator to the beginning of the sequence. Allows it to be reused, eg. to go through the conf space once, calculate the amount of space needed to store configurations, then to allocate that memory, and go through it again, this time saving configurations (and <i>is</i> in fact faster than allocating a std::vector and depending on it to grow as needed. This is cheaper than throwing away the generator and making a new one too: marginal distributions don't need to be recalculated.</p>
<p>Definition at line <b>620</b> of file <b>isoSpec++.cpp</b>.</p> <h3>void IsoSpec::IsoThresholdGenerator::terminate_search ()</h3>
<p>Block the subsequent search of isotopologues.</p>
<p>Definition at line <b>555</b> of file <b>isoSpec++.cpp</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
