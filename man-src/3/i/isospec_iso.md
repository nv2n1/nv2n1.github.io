---
title: "IsoSpec_Iso(3)"
name: "isospec_iso"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_iso/"
description: "IsoSpec::Iso – The Iso class for the calculation of the isotopic distribution."
---

<p>IsoSpec::Iso – The <b>Iso</b> class for the calculation of the isotopic distribution.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;isoSpec++.h&gt;</code></pre><p>Inherited by IsoSpec::IsoGenerator.</p><h3>Public Member Functions</h3><p>Iso (int _dimNumber, const int *_isotopeNumbers, const int *_atomCounts, const double *_isotopeMasses, const double *_isotopeProbabilities) General constructror. Iso (int _dimNumber, const int *_isotopeNumbers, const int *_atomCounts, const double *const *_isotopeMasses, const double *const *_isotopeProbabilities) Iso (const char *formula, bool use_nominal_masses=false) Constructor from the formula object. Iso (const std::string &amp;formula, bool use_nominal_masses=false) Constructor from C++ std::string chemical formula. Iso (Iso &amp;&amp;other) The move constructor. Iso &amp; operator= (const Iso &amp;other)=delete Iso (const Iso &amp;other, bool fullcopy) The copy constructor. virtual ~Iso () Destructor. double getLightestPeakMass () const Get the mass of the lightest peak in the isotopic distribution. double getHeaviestPeakMass () const Get the mass of the heaviest peak in the isotopic distribution. double getMonoisotopicPeakMass () const double getModeLProb () const Get the log-probability of the mode-configuration (if there are many modes, they share this value). double getUnlikeliestPeakLProb () const Get the logprobability of the least probable subisotopologue. double getModeMass () const Get the mass of the mode-configuration (if there are many modes, it is undefined which one will be selected). double getTheoreticalAverageMass () const Get the theoretical average mass of the molecule. double variance () const Get the theoretical variance of the distribution. double stddev () const Get the standard deviation of the theoretical distribution. int getDimNumber () const Get the number of elements in the chemical formula of the molecule. int getAllDim () const Get the total number of isotopes of elements present in a chemical formula. void addElement (int atomCount, int noIsotopes, const double *isotopeMasses, const double *isotopeProbabilities) Add an element to the molecule. Note: this method can only be used BEFORE Iso is used to construct an IsoGenerator instance. void saveMarginalLogSizeEstimates (double *priorities, double target_total_prob) const Save estimates of logarithms of target sizes of marginals using Gaussian approximation into argument array. Array priorities must have length equal to dimNumber.</p><h3>Static Public Member Functions</h3><p>static Iso FromFASTA (const char *fasta, bool use_nominal_masses=false, bool add_water=true) Constructor (named) from aminoacid FASTA sequence as C string. static Iso FromFASTA (const std::string &amp;fasta, bool use_nominal_masses=false, bool add_water=true) Constructor (named) from aminoacid FASTA sequence as C++ std::string. See above for details.</p><h3>Protected Member Functions</h3><p>bool doMarginalsNeedSorting () const</p><h3>Protected Attributes</h3><p>int dimNumber int * isotopeNumbers int * atomCounts unsigned int confSize int allDim Marginal ** marginals</p><h2>Detailed Description</h2>
<p>The <b>Iso</b> class for the calculation of the isotopic distribution.</p>
<p>It contains full description of the molecule for which one would like to calculate the isotopic distribution.</p>
<p>Definition at line <b>50</b> of file <b>isoSpec++.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>IsoSpec::Iso::Iso ()</h3>
<p>Definition at line <b>50</b> of file <b>isoSpec++.cpp</b>.</p> <h3>IsoSpec::Iso::Iso (int _dimNumber, const int * _isotopeNumbers, const int * _atomCounts, const double * _isotopeMasses, const double * _isotopeProbabilities)</h3>
<p>General constructror.</p>
<p><b>Parameters</b></p>
<p><i>_dimNumber</i> The number of elements in the formula, e.g. for C100H202 it would be 2, as there are only carbon and hydrogen atoms.
<br/>
<i>_isotopeNumbers</i> A table with numbers of isotopes for each element, e.g. for C100H202 it would be {2, 2}, because both C and H have two stable isotopes.
<br/>
<i>_atomCounts</i> Number of atoms of each element in the formula, e.g. for C100H202 corresponds to {100, 202}.
<br/>
<i>_isotopeMasses</i> A table of tables of masses of isotopes of the elements in the chemical formula, e.g. {{12.0, 13.003355}, {1.007825, 2.014102}} for C100H202.
<br/>
<i>_isotopeProbabilities</i> A table of tables of isotope frequencies of the elements in the chemical formula, e.g. {{.989212, .010788}, {.999885, .000115}} for C100H202.</p>
<p>Definition at line <b>109</b> of file <b>isoSpec++.cpp</b>.</p> <h3>IsoSpec::Iso::Iso (int _dimNumber, const int * _isotopeNumbers, const int * _atomCounts, const double *const * _isotopeMasses, const double *const * _isotopeProbabilities)</h3>
<p>Definition at line <b>61</b> of file <b>isoSpec++.cpp</b>.</p> <h3>IsoSpec::Iso::Iso (const char * formula, bool use_nominal_masses = false)</h3>
<p>Constructor from the formula object.</p>
<p>Definition at line <b>310</b> of file <b>isoSpec++.cpp</b>.</p> <h3>IsoSpec::Iso::Iso (const std::string &amp; formula, bool use_nominal_masses = false) [inline]</h3>
<p>Constructor from C++ std::string chemical formula.</p>
<p>Definition at line <b>103</b> of file <b>isoSpec++.h</b>.</p> <h3>IsoSpec::Iso::Iso (Iso &amp;&amp; other)</h3>
<p>The move constructor.</p>
<p>Definition at line <b>140</b> of file <b>isoSpec++.cpp</b>.</p> <h3>IsoSpec::Iso::Iso (const Iso &amp; other, bool fullcopy)</h3>
<p>The copy constructor.</p>
<p><b>Parameters</b></p>
<p><i>other</i> The other instance of the <b>Iso</b> class.
<br/>
<i>fullcopy</i> If false, copy only the number of atoms in the formula, the size of the configuration, the total number of isotopes, and the probability of the mode isotopologue.</p>
<p>Definition at line <b>153</b> of file <b>isoSpec++.cpp</b>.</p> <h3>IsoSpec::Iso::~Iso () [virtual]</h3>
<p>Destructor.</p>
<p>Definition at line <b>221</b> of file <b>isoSpec++.cpp</b>.</p> <h2>Member Function Documentation</h2> <h3>void IsoSpec::Iso::addElement (int atomCount, int noIsotopes, const double * isotopeMasses, const double * isotopeProbabilities)</h3>
<p>Add an element to the molecule. Note: this method can only be used BEFORE <b>Iso</b> is used to construct an <b>IsoGenerator</b> instance.</p>
<p>Definition at line <b>324</b> of file <b>isoSpec++.cpp</b>.</p> <h3>bool IsoSpec::Iso::doMarginalsNeedSorting () const [protected]</h3>
<p>Definition at line <b>232</b> of file <b>isoSpec++.cpp</b>.</p> <h3>Iso IsoSpec::Iso::FromFASTA (const char * fasta, bool use_nominal_masses = false, bool add_water = true) [static]</h3>
<p>Constructor (named) from aminoacid FASTA sequence as C string.</p>
<p><b>Parameters</b></p>
<p><i>fasta</i> An aminoacid FASTA sequence. May be upper/lower/mixed case, may contain selenocystein (U) or xleucine (J). Other characters, including FASTA codes of indeterminate chemical formula (X, *, -, B, ...) are silently ignored. That means &quot;AEDA&quot;, &quot;AE-DA&quot;, &quot;EAXXDA&quot;, &quot;AE DA&quot; will all result in the same chemical formula. Subisotopologues will be in order: CHNOS, possibly with Se added at an end if present. \use_nominal_masses Whether to use nucleon number instead of the real mass of each isotope during calculations. \add_water Whether the chain should have the terminating -H and -OH groups at the N and C terminus, respectively.</p>
<p>Definition at line <b>169</b> of file <b>isoSpec++.cpp</b>.</p> <h3>Iso IsoSpec::Iso::FromFASTA (const std::string &amp; fasta, bool use_nominal_masses = false, bool add_water = true) [inline], [static]</h3>
<p>Constructor (named) from aminoacid FASTA sequence as C++ std::string. See above for details.</p>
<p>Definition at line <b>117</b> of file <b>isoSpec++.h</b>.</p> <h3>int IsoSpec::Iso::getAllDim () const [inline]</h3>
<p>Get the total number of isotopes of elements present in a chemical formula.</p>
<p>Definition at line <b>170</b> of file <b>isoSpec++.h</b>.</p> <h3>int IsoSpec::Iso::getDimNumber () const [inline]</h3>
<p>Get the number of elements in the chemical formula of the molecule.</p>
<p>Definition at line <b>167</b> of file <b>isoSpec++.h</b>.</p> <h3>double IsoSpec::Iso::getHeaviestPeakMass () const</h3>
<p>Get the mass of the heaviest peak in the isotopic distribution.</p>
<p>Definition at line <b>253</b> of file <b>isoSpec++.cpp</b>.</p> <h3>double IsoSpec::Iso::getLightestPeakMass () const</h3>
<p>Get the mass of the lightest peak in the isotopic distribution.</p>
<p>Definition at line <b>245</b> of file <b>isoSpec++.cpp</b>.</p> <h3>double IsoSpec::Iso::getModeLProb () const</h3>
<p>Get the log-probability of the mode-configuration (if there are many modes, they share this value).</p>
<p>Definition at line <b>285</b> of file <b>isoSpec++.cpp</b>.</p> <h3>double IsoSpec::Iso::getModeMass () const</h3>
<p>Get the mass of the mode-configuration (if there are many modes, it is undefined which one will be selected).</p>
<p>Definition at line <b>277</b> of file <b>isoSpec++.cpp</b>.</p> <h3>double IsoSpec::Iso::getMonoisotopicPeakMass () const</h3>
<p>Get the mass of the monoisotopic peak in the isotopic distribution. Monoisotopc molecule is defined as consisting only of the most frequent isotopes of each element. These are often (but not always) the lightest ones, making this often (but again, not always) equal to <b>getLightestPeakMass()</b></p>
<p>Definition at line <b>261</b> of file <b>isoSpec++.cpp</b>.</p> <h3>double IsoSpec::Iso::getTheoreticalAverageMass () const</h3>
<p>Get the theoretical average mass of the molecule.</p>
<p>Definition at line <b>293</b> of file <b>isoSpec++.cpp</b>.</p> <h3>double IsoSpec::Iso::getUnlikeliestPeakLProb () const</h3>
<p>Get the logprobability of the least probable subisotopologue.</p>
<p>Definition at line <b>269</b> of file <b>isoSpec++.cpp</b>.</p> <h3>void IsoSpec::Iso::saveMarginalLogSizeEstimates (double * priorities, double target_total_prob) const</h3>
<p>Save estimates of logarithms of target sizes of marginals using Gaussian approximation into argument array. Array priorities must have length equal to dimNumber.</p>
<p>Definition at line <b>335</b> of file <b>isoSpec++.cpp</b>.</p> <h3>double IsoSpec::Iso::stddev () const [inline]</h3>
<p>Get the standard deviation of the theoretical distribution.</p>
<p>Definition at line <b>164</b> of file <b>isoSpec++.h</b>.</p> <h3>double IsoSpec::Iso::variance () const</h3>
<p>Get the theoretical variance of the distribution.</p>
<p>Definition at line <b>301</b> of file <b>isoSpec++.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>int IsoSpec::Iso::allDim [protected]</h3>
<p>The total number of isotopes of elements present in a chemical formula, e.g. for H2O (water) it is 2+3=5.</p>
<p>Definition at line <b>68</b> of file <b>isoSpec++.h</b>.</p> <h3>int* IsoSpec::Iso::atomCounts [protected]</h3>
<p>A table with numbers of isotopes for each element.</p>
<p>Definition at line <b>66</b> of file <b>isoSpec++.h</b>.</p> <h3>unsigned int IsoSpec::Iso::confSize [protected]</h3>
<p>The number of bytes needed to represent the counts of isotopes present in the extended chemical formula.</p>
<p>Definition at line <b>67</b> of file <b>isoSpec++.h</b>.</p> <h3>int IsoSpec::Iso::dimNumber [protected]</h3>
<p>The number of elements in the chemical formula of the molecule.</p>
<p>Definition at line <b>64</b> of file <b>isoSpec++.h</b>.</p> <h3>int* IsoSpec::Iso::isotopeNumbers [protected]</h3>
<p>A table with numbers of isotopes for each element.</p>
<p>Definition at line <b>65</b> of file <b>isoSpec++.h</b>.</p> <h3><b>Marginal</b>** IsoSpec::Iso::marginals [protected]</h3>
<p>The table of pointers to the distributions of individual subisotopologues.</p>
<p>Definition at line <b>69</b> of file <b>isoSpec++.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
