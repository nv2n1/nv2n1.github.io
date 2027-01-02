---
title: "IsoSpec(3)"
name: "isospec"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec/"
description: "IsoSpec"
---

<p>IsoSpec</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class Allocator struct ProbAndConfPtr class DirtyAllocator class FixedEnvelope class Iso The Iso class for the calculation of the isotopic distribution. class IsoGenerator The generator of isotopologues. class IsoOrderedGeneratorTemplate The generator of isotopologues sorted by their probability of occurrence. class IsoThresholdGenerator The generator of isotopologues above a given threshold value. class IsoLayeredGeneratorTemplate class IsoStochasticGeneratorTemplate class Marginal The marginal distribution class (a subisotopologue). class MarginalTrek The marginal distribution class (a subisotopologue). class PrecalculatedMarginal Precalculated Marginal class. class LayeredMarginal LayeredMarginal class. class SingleAtomMarginal class LoggingMarginal class KeyHasher class ConfEqual class ConfOrder class ConfOrderMarginal class ConfOrderMarginalDescending class ReverseOrder class TableOrder class OrderMarginalsBySizeDecresing class SSummator class Summator class TSummator</p><h3>Typedefs</h3><pre><code>typedef double RealType
typedef int64_t IntType
typedef int * Conf
using IsoOrderedGenerator = IsoOrderedGeneratorTemplate&lt;MarginalTrek&gt;
using IsoLayeredGenerator = IsoLayeredGeneratorTemplate&lt;LayeredMarginal&gt;
using IsoStochasticGenerator = IsoStochasticGeneratorTemplate&lt;IsoLayeredGenerator&gt;</code></pre><h3>Functions</h3><pre><code>template&lt;typename T&gt; void copyConf (const T *source, T *destination, int dim)
IntType btrd (IntType _t, RealType p, IntType m, std::mt19937 &amp;urng=random_gen)
IntType invert (IntType t, RealType p, std::mt19937 &amp;urng=random_gen)
IntType boost_binomial_distribution_variate (IntType t_arg, RealType p_arg, std::mt19937 &amp;urng=random_gen)
void parse_fasta (const char *fasta, int atomCounts[6])
Count elemental composition of an unmodificed sequence of amino acids, resulting in CHNOSSe counts. void parse_fasta_full (const char *fasta, int atomCounts[6])
Turn an input FASTA aminoacid sequence into atom counts, in CHNOSSe order. template&lt;typename T&gt; void reorder_array (T *arr, size_t *order, size_t size, bool can_destroy=false)
double AbyssalWassersteinDistanceGrad (FixedEnvelope *const *envelopes, const double *scales, double *ret_gradient, size_t N, double abyss_depth_exp, double abyss_depth_the)
void release_g_lfact_table ()
double * alloc_lfact_table ()
double RationalApproximation (double t)
double NormalCDFInverse (double p)
double NormalCDFInverse (double p, double mean, double stdev)
double NormalCDF (double x, double mean, double stdev)
double NormalPDF (double x, double mean, double stdev)
double LowerIncompleteGamma2 (int a, double x)
double InverseLowerIncompleteGamma2 (int a, double x)
std::mt19937 random_gen (std::random_device{}())
std::uniform_real_distribution&lt; double &gt; stdunif (0.0, 1.0)
size_t rdvariate_binom (size_t tries, double succ_prob, std::mt19937 &amp;rgen)
double InverseChiSquareCDF2 (int k, double x)
double rdvariate_beta_1_b (double b, std::mt19937 &amp;rgen=random_gen)
unsigned int parse_formula (const char *formula, std::vector&lt; double &gt; &amp;isotope_masses, std::vector&lt; double &gt; &amp;isotope_probabilities, int **isotopeNumbers, int **atomCounts, unsigned int *confSize, bool use_nominal_masses)
void writeInitialConfiguration (const int atomCnt, const int isotopeNo, const double *lprobs, int *res)
Find one of the most probable subisotopologues. double * getMLogProbs (const double *probs, int isoNo)
double get_loggamma_nominator (int x)
int verify_atom_cnt (int atomCnt)
void * quickselect (void **array, size_t n, size_t start, size_t end)
double combinedSum (const int *conf, const std::vector&lt; double &gt; **valuesContainer, int dimNumber)
double combinedSum (const int *conf, const pod_vector&lt; double &gt; **valuesContainer, int dimNumber)
int * getConf (void *conf)
double getLProb (void *conf)
double unnormalized_logProb (const int *conf, const double *logProbs, int dim)
double calc_mass (const int *conf, const double *masses, int dim)
template&lt;typename T&gt; void printArray (const T *array, size_t size, const char *prefix='')
template&lt;typename T&gt; void printVector (const std::vector&lt; T &gt; &amp;vec)
template&lt;typename T&gt; void printVector (const pod_vector&lt; T &gt; &amp;vec)
template&lt;typename T&gt; void printOffsets (const T **array, size_t size, const T *offset, const char *prefix='')
template&lt;typename T&gt; void printNestedArray (const T **array, const int *shape, size_t size)
void * quickselect (const void **array, size_t n, size_t start, size_t end)
Quickly select the n'th positional statistic, including the weights. template&lt;typename T&gt; void dealloc_table (T *tbl, int dim)
template&lt;typename T&gt; void realloc_append (T **array, T what, size_t old_array_size)
template&lt;typename T&gt; size_t * get_order (T *order_array, size_t N)
template&lt;typename T&gt; size_t * get_inverse_order (T *order_array, size_t N)
template&lt;typename TA, typename TB&gt; void impose_order (size_t *O, size_t N, TA *A, TB *B)</code></pre><h3>Variables</h3><p>const ::size_t isospec_number_of_isotopic_entries = ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES const int elem_table_ID [ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES] const int elem_table_atomicNo [ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES] const double elem_table_mass [ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES] const double elem_table_massNo [ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES] const int elem_table_extraNeutrons [ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES] const char * elem_table_element [ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES] const char * elem_table_symbol [ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES] const bool elem_table_Radioactive [ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES] const double elem_table_probability [ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES] const double elem_table_log_probability [ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES] const int aa_isotope_numbers [6] = {2, 2, 2, 3, 4, 6} const double aa_elem_masses [19] const double aa_elem_nominal_masses [19] const double aa_elem_probabilities [19] const int aa_symbol_to_elem_counts [256 *6] double * g_lfact_table = alloc_lfact_table() const double sqrt_pi = 1.772453850905516027298167483341145182798 const double pi = 3.14159265358979323846264338328 const double logpi = 1.144729885849400174143427351353058711647294812915311571513623071472137769884826079783623270275489708 std::mt19937 random_gen std::uniform_real_distribution&lt; double &gt; stdunif</p><h2>Detailed Description</h2>
<p>Copyright (C) 2015-2020 Mateusz Łącki and Michał Startek.</p>

<p>This file is part of <b>IsoSpec</b>.</p>

<p><b>IsoSpec</b> is free software: you can redistribute it and/or modify it under the terms of the Simplified (&quot;2-clause&quot;) BSD licence.</p>

<p><b>IsoSpec</b> is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

<p>You should have received a copy of the Simplified BSD Licence along with <b>IsoSpec</b>. If not, see https://opensource.org/licenses/BSD-2-Clause.</p> <h2>Typedef Documentation</h2> <h3>typedef int* IsoSpec::Conf</h3>
<p>Definition at line <b>22</b> of file <b>conf.h</b>.</p> <h3>typedef int64_t IsoSpec::IntType</h3>
<p>Definition at line <b>28</b> of file <b>btrd.h</b>.</p> <h3>using IsoSpec::IsoLayeredGenerator = <b>IsoLayeredGeneratorTemplate</b>&lt;<b>LayeredMarginal</b>&gt;</h3>
<p>Definition at line <b>583</b> of file <b>isoSpec++.h</b>.</p> <h3>using IsoSpec::IsoOrderedGenerator = <b>IsoOrderedGeneratorTemplate</b>&lt;<b>MarginalTrek</b>&gt;</h3>
<p>Definition at line <b>307</b> of file <b>isoSpec++.h</b>.</p> <h3>using IsoSpec::IsoStochasticGenerator = <b>IsoStochasticGeneratorTemplate</b>&lt;IsoLayeredGenerator&gt;</h3>
<p>Definition at line <b>691</b> of file <b>isoSpec++.h</b>.</p> <h3>typedef double IsoSpec::RealType</h3>
<p>Definition at line <b>27</b> of file <b>btrd.h</b>.</p> <h2>Function Documentation</h2> <h3>double * IsoSpec::alloc_lfact_table ()</h3>
<p>Definition at line <b>32</b> of file <b>isoMath.cpp</b>.</p> <h3>IntType IsoSpec::boost_binomial_distribution_variate (IntType t_arg, RealType p_arg, std::mt19937 &amp; urng = random_gen)</h3>
<p>Definition at line <b>189</b> of file <b>btrd.h</b>.</p> <h3>IntType IsoSpec::btrd (IntType _t, RealType p, IntType m, std::mt19937 &amp; urng = random_gen)</h3>
<p>Definition at line <b>77</b> of file <b>btrd.h</b>.</p> <h3>double IsoSpec::calc_mass (const int * conf, const double * masses, int dim) [inline]</h3>
<p>Definition at line <b>71</b> of file <b>misc.h</b>.</p> <h3>double IsoSpec::combinedSum (const int * conf, const <b>pod_vector</b>&lt; double &gt; ** valuesContainer, int dimNumber) [inline]</h3>
<p>Definition at line <b>38</b> of file <b>misc.h</b>.</p> <h3>double IsoSpec::combinedSum (const int * conf, const std::vector&lt; double &gt; ** valuesContainer, int dimNumber) [inline]</h3>
<p>Definition at line <b>29</b> of file <b>misc.h</b>.</p> <h3>template&lt;typename T&gt; void IsoSpec::copyConf (const T * source, T * destination, int dim) [inline]</h3>
<p>Definition at line <b>26</b> of file <b>allocator.h</b>.</p> <h3>template&lt;typename T&gt; void IsoSpec::dealloc_table (T * tbl, int dim)</h3>
<p>Definition at line <b>138</b> of file <b>misc.h</b>.</p> <h3>template&lt;typename T&gt; size_t * IsoSpec::get_inverse_order (T * order_array, size_t N)</h3>
<p>Definition at line <b>167</b> of file <b>misc.h</b>.</p> <h3>double IsoSpec::get_loggamma_nominator (int x)</h3>
<p>Definition at line <b>149</b> of file <b>marginalTrek++.cpp</b>.</p> <h3>template&lt;typename T&gt; size_t * IsoSpec::get_order (T * order_array, size_t N)</h3>
<p>Definition at line <b>156</b> of file <b>misc.h</b>.</p> <h3>int * IsoSpec::getConf (void * conf) [inline]</h3>
<p>Definition at line <b>47</b> of file <b>misc.h</b>.</p> <h3>double IsoSpec::getLProb (void * conf) [inline]</h3>
<p>Definition at line <b>54</b> of file <b>misc.h</b>.</p> <h3>double * IsoSpec::getMLogProbs (const double * probs, int isoNo)</h3>
<p>Here we order the processor to round the numbers up rather than down. Rounding down could result in the algorithm falling in an infinite loop because of the numerical instability of summing.</p>
<p>Definition at line <b>122</b> of file <b>marginalTrek++.cpp</b>.</p> <h3>template&lt;typename TA, typename TB&gt; void IsoSpec::impose_order (size_t * O, size_t N, TA * A, TB * B)</h3>
<p>Definition at line <b>178</b> of file <b>misc.h</b>.</p> <h3>double IsoSpec::InverseChiSquareCDF2 (int k, double x) [inline]</h3>
<p>Definition at line <b>68</b> of file <b>isoMath.h</b>.</p> <h3>double IsoSpec::InverseLowerIncompleteGamma2 (int a, double x)</h3>
<p>Definition at line <b>131</b> of file <b>isoMath.cpp</b>.</p> <h3>IntType IsoSpec::invert (IntType t, RealType p, std::mt19937 &amp; urng = random_gen)</h3>
<p>Definition at line <b>160</b> of file <b>btrd.h</b>.</p> <h3>double IsoSpec::LowerIncompleteGamma2 (int a, double x)</h3>
<p>Definition at line <b>104</b> of file <b>isoMath.cpp</b>.</p> <h3>double IsoSpec::NormalCDF (double x, double mean, double stdev)</h3>
<p>Definition at line <b>70</b> of file <b>isoMath.cpp</b>.</p> <h3>double IsoSpec::NormalCDFInverse (double p)</h3>
<p>Definition at line <b>57</b> of file <b>isoMath.cpp</b>.</p> <h3>double IsoSpec::NormalCDFInverse (double p, double mean, double stdev)</h3>
<p>Definition at line <b>65</b> of file <b>isoMath.cpp</b>.</p> <h3>double IsoSpec::NormalPDF (double x, double mean, double stdev)</h3>
<p>Definition at line <b>95</b> of file <b>isoMath.cpp</b>.</p> <h3>void IsoSpec::parse_fasta (const char * fasta, int atomCounts[6]) [inline]</h3>
<p>Count elemental composition of an unmodificed sequence of amino acids, resulting in CHNOSSe counts. WARNING!!! This function does not add the terminating H and OH groups, resulting in a residue backbone skeleton formula. If you don't know what that means, you should probably be using parse_fasta_full function.</p>
<p>Definition at line <b>38</b> of file <b>fasta.h</b>.</p> <h3>void IsoSpec::parse_fasta_full (const char * fasta, int atomCounts[6]) [inline]</h3>
<p>Turn an input FASTA aminoacid sequence into atom counts, in CHNOSSe order. Unlike parse_fasta, this function includes the H and OH groups at the N- and C- termini of the skeleton, resulting in a formula of a full (inert) molecule.</p>
<p>Definition at line <b>54</b> of file <b>fasta.h</b>.</p> <h3>unsigned int IsoSpec::parse_formula (const char * formula, std::vector&lt; double &gt; &amp; isotope_masses, std::vector&lt; double &gt; &amp; isotope_probabilities, int ** isotopeNumbers, int ** atomCounts, unsigned int * confSize, bool use_nominal_masses)</h3>
<p>Definition at line <b>355</b> of file <b>isoSpec++.cpp</b>.</p> <h3>template&lt;typename T&gt; void IsoSpec::printArray (const T * array, size_t size, const char * prefix = '')</h3>
<p>Definition at line <b>85</b> of file <b>misc.h</b>.</p> <h3>template&lt;typename T&gt; void IsoSpec::printNestedArray (const T ** array, const int * shape, size_t size)</h3>
<p>Definition at line <b>113</b> of file <b>misc.h</b>.</p> <h3>template&lt;typename T&gt; void IsoSpec::printOffsets (const T ** array, size_t size, const T * offset, const char * prefix = '')</h3>
<p>Definition at line <b>104</b> of file <b>misc.h</b>.</p> <h3>template&lt;typename T&gt; void IsoSpec::printVector (const <b>pod_vector</b>&lt; T &gt; &amp; vec)</h3>
<p>Definition at line <b>99</b> of file <b>misc.h</b>.</p> <h3>template&lt;typename T&gt; void IsoSpec::printVector (const std::vector&lt; T &gt; &amp; vec)</h3>
<p>Definition at line <b>94</b> of file <b>misc.h</b>.</p> <h3>void * IsoSpec::quickselect (void ** array, size_t n, size_t start, size_t end)</h3>
<p>Definition at line <b>28</b> of file <b>misc.cpp</b>.</p> <h3>double IsoSpec::RationalApproximation (double t)</h3>
<p>Definition at line <b>47</b> of file <b>isoMath.cpp</b>.</p> <h3>double IsoSpec::rdvariate_beta_1_b (double b, std::mt19937 &amp; rgen = random_gen) [inline]</h3>
<p>Definition at line <b>76</b> of file <b>isoMath.h</b>.</p> <h3>size_t IsoSpec::rdvariate_binom (size_t tries, double succ_prob, std::mt19937 &amp; rgen)</h3>
<p>Definition at line <b>152</b> of file <b>isoMath.cpp</b>.</p> <h3>template&lt;typename T&gt; void IsoSpec::realloc_append (T ** array, T what, size_t old_array_size)</h3>
<p>Definition at line <b>147</b> of file <b>misc.h</b>.</p> <h3>void IsoSpec::release_g_lfact_table ()</h3>
<p>Definition at line <b>23</b> of file <b>isoMath.cpp</b>.</p> <h3>template&lt;typename T&gt; void IsoSpec::reorder_array (T * arr, size_t * order, size_t size, bool can_destroy = false)</h3>
<p>Definition at line <b>135</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>double IsoSpec::unnormalized_logProb (const int * conf, const double * logProbs, int dim) [inline]</h3>
<p>Definition at line <b>61</b> of file <b>misc.h</b>.</p> <h3>int IsoSpec::verify_atom_cnt (int atomCnt)</h3>
<p>Definition at line <b>156</b> of file <b>marginalTrek++.cpp</b>.</p> <h3>void IsoSpec::writeInitialConfiguration (const int atomCnt, const int isotopeNo, const double * lprobs, int * res)</h3>
<p>Find one of the most probable subisotopologues. The algorithm uses the hill-climbing algorithm. It starts from a subisotopologue close to the mean of the underlying multinomial distribution. There might be more than one modes, in case of which this function will return only one of them, close to the mean.</p>

<p><b>Parameters</b></p>
<p><i>atomCnt</i></p>
<p>Here we perform hill climbing to the mode of the marginal distribution (the subisotopologue distribution). We start from the point close to the mean of the underlying multinomial distribution.</p>
<p>Definition at line <b>50</b> of file <b>marginalTrek++.cpp</b>.</p> <h2>Variable Documentation</h2> <h3>const double IsoSpec::aa_elem_masses</h3>
<p><b>Initial value:</b></p>
<pre>= {
    elem_table_mass[9], elem_table_mass[10],   
    elem_table_mass[0], elem_table_mass[1],    
    elem_table_mass[11], elem_table_mass[12],  
    elem_table_mass[13], elem_table_mass[14], elem_table_mass[15],  
    elem_table_mass[29], elem_table_mass[30], elem_table_mass[31], elem_table_mass[32],  
    elem_table_mass[85], elem_table_mass[86], elem_table_mass[87], elem_table_mass[88], elem_table_mass[89], elem_table_mass[90]  
}</pre>

<p>Definition at line <b>27</b> of file <b>fasta.cpp</b>.</p> <h3>const double IsoSpec::aa_elem_nominal_masses</h3>
<p><b>Initial value:</b></p>
<pre>= {
    elem_table_massNo[9], elem_table_massNo[10],   
    elem_table_massNo[0], elem_table_massNo[1],    
    elem_table_massNo[11], elem_table_massNo[12],  
    elem_table_massNo[13], elem_table_massNo[14], elem_table_massNo[15],  
    elem_table_massNo[29], elem_table_massNo[30], elem_table_massNo[31], elem_table_massNo[32],  
    elem_table_massNo[85], elem_table_massNo[86], elem_table_massNo[87], elem_table_massNo[88], elem_table_massNo[89], elem_table_massNo[90]  
}</pre>

<p>Definition at line <b>37</b> of file <b>fasta.cpp</b>.</p> <h3>const double IsoSpec::aa_elem_probabilities</h3>
<p><b>Initial value:</b></p>
<pre>= {
    elem_table_probability[9], elem_table_probability[10],   
    elem_table_probability[0], elem_table_probability[1],    
    elem_table_probability[11], elem_table_probability[12],  
    elem_table_probability[13], elem_table_probability[14], elem_table_probability[15],  
    elem_table_probability[29], elem_table_probability[30], elem_table_probability[31], elem_table_probability[32],  
    elem_table_probability[85], elem_table_probability[86], elem_table_probability[87], elem_table_probability[88], elem_table_probability[89], elem_table_probability[90]  
}</pre>

<p>Definition at line <b>47</b> of file <b>fasta.cpp</b>.</p> <h3>const int IsoSpec::aa_isotope_numbers = {2, 2, 2, 3, 4, 6}</h3>
<p>Definition at line <b>25</b> of file <b>fasta.cpp</b>.</p> <h3>const int IsoSpec::aa_symbol_to_elem_counts</h3>
<p>Definition at line <b>57</b> of file <b>fasta.cpp</b>.</p> <h3>ISOSPEC_C_API const int IsoSpec::elem_table_atomicNo</h3>
<p>Definition at line <b>325</b> of file <b>element_tables.cpp</b>.</p> <h3>ISOSPEC_C_API const char * IsoSpec::elem_table_element</h3>
<p>Definition at line <b>1509</b> of file <b>element_tables.cpp</b>.</p> <h3>ISOSPEC_C_API const int IsoSpec::elem_table_extraNeutrons</h3>
<p>Definition at line <b>1213</b> of file <b>element_tables.cpp</b>.</p> <h3>ISOSPEC_C_API const int IsoSpec::elem_table_ID</h3>
<p>Definition at line <b>28</b> of file <b>element_tables.cpp</b>.</p> <h3>ISOSPEC_C_API const double IsoSpec::elem_table_log_probability</h3>
<p>Definition at line <b>2693</b> of file <b>element_tables.cpp</b>.</p> <h3>ISOSPEC_C_API const double IsoSpec::elem_table_mass</h3>
<p>Definition at line <b>621</b> of file <b>element_tables.cpp</b>.</p> <h3>ISOSPEC_C_API const double IsoSpec::elem_table_massNo</h3>
<p>Definition at line <b>917</b> of file <b>element_tables.cpp</b>.</p> <h3>ISOSPEC_C_API const double IsoSpec::elem_table_probability</h3>
<p>Definition at line <b>2397</b> of file <b>element_tables.cpp</b>.</p> <h3>ISOSPEC_C_API const bool IsoSpec::elem_table_Radioactive</h3>
<p>Definition at line <b>2101</b> of file <b>element_tables.cpp</b>.</p> <h3>ISOSPEC_C_API const char * IsoSpec::elem_table_symbol</h3>
<p>Definition at line <b>1805</b> of file <b>element_tables.cpp</b>.</p> <h3>double * IsoSpec::g_lfact_table = alloc_lfact_table()</h3>
<p>Definition at line <b>44</b> of file <b>isoMath.cpp</b>.</p> <h3>ISOSPEC_C_API const size_t IsoSpec::isospec_number_of_isotopic_entries = ISOSPEC_NUMBER_OF_ISOTOPIC_ENTRIES</h3>
<p>Definition at line <b>26</b> of file <b>element_tables.cpp</b>.</p> <h3>const double IsoSpec::logpi = 1.144729885849400174143427351353058711647294812915311571513623071472137769884826079783623270275489708</h3>
<p>Definition at line <b>54</b> of file <b>isoMath.h</b>.</p> <h3>const double IsoSpec::pi = 3.14159265358979323846264338328</h3>
<p>Definition at line <b>53</b> of file <b>isoMath.h</b>.</p> <h3>const double IsoSpec::sqrt_pi = 1.772453850905516027298167483341145182798</h3>
<p>Definition at line <b>102</b> of file <b>isoMath.cpp</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
