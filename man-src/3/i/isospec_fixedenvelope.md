---
title: "IsoSpec_FixedEnvelope(3)"
name: "isospec_fixedenvelope"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isospec_fixedenvelope/"
description: "IsoSpec::FixedEnvelope"
---

<p>IsoSpec::FixedEnvelope</p> <h2>SYNOPSIS</h2>
<h3>Public Member Functions</h3><pre><code>FixedEnvelope (const FixedEnvelope &amp;other)
FixedEnvelope (FixedEnvelope &amp;&amp;other)
FixedEnvelope (double *masses, double *probs, size_t confs_no, bool masses_sorted=false, bool probs_sorted=false, double _total_prob=NAN)
FixedEnvelope operator+ (const FixedEnvelope &amp;other) const
FixedEnvelope operator* (const FixedEnvelope &amp;other) const
size_t confs_no () const
int getAllDim () const
const double * masses () const
const double * probs () const
const int * confs () const
double * release_masses ()
double * release_probs ()
int * release_confs ()
void release_everything ()
double mass (size_t i) const
double prob (size_t i) const
const int * conf (size_t i) const
void sort_by_mass ()
void sort_by_prob ()
double get_total_prob ()
void scale (double factor)
void normalize ()
void shift_mass (double shift)
void resample (size_t ionic_current, double beta_bias=1.0)
double empiric_average_mass ()
double empiric_variance ()
double empiric_stddev ()
double WassersteinDistance (FixedEnvelope &amp;other)
double OrientedWassersteinDistance (FixedEnvelope &amp;other)
double AbyssalWassersteinDistance (FixedEnvelope &amp;other, double abyss_depth, double other_scale=1.0)
std::tuple&lt; double, double, double &gt; WassersteinMatch (FixedEnvelope &amp;other, double flow_distance, double other_scale=1.0)
FixedEnvelope bin (double bin_width=1.0, double middle=0.0)
template&lt;bool tgetConfs&gt; void threshold_init (Iso &amp;&amp;iso, double threshold, bool absolute)
template&lt;bool tgetConfs, typename GenType = IsoLayeredGenerator&gt; void addConfILG (const GenType &amp;generator)
template&lt;bool tgetConfs&gt; void total_prob_init (Iso &amp;&amp;iso, double target_prob, bool trim)
template&lt;bool tgetConfs&gt; void stochastic_init (Iso &amp;&amp;iso, size_t _no_molecules, double _precision, double _beta_bias)</code></pre><h3>Static Public Member Functions</h3><pre><code>static FixedEnvelope LinearCombination (const std::vector&lt; const FixedEnvelope * &gt; &amp;spectra, const std::vector&lt; double &gt; &amp;intensities)
static FixedEnvelope LinearCombination (const FixedEnvelope *const *spectra, const double *intensities, size_t size)
static FixedEnvelope FromThreshold (Iso &amp;&amp;iso, double threshold, bool absolute, bool tgetConfs=false)
static FixedEnvelope FromThreshold (const Iso &amp;iso, double _threshold, bool _absolute, bool tgetConfs=false)
static FixedEnvelope FromTotalProb (Iso &amp;&amp;iso, double target_total_prob, bool optimize, bool tgetConfs=false)
static FixedEnvelope FromTotalProb (const Iso &amp;iso, double _target_total_prob, bool _optimize, bool tgetConfs=false)
static FixedEnvelope FromStochastic (Iso &amp;&amp;iso, size_t _no_molecules, double _precision=0.9999, double _beta_bias=5.0, bool tgetConfs=false)
static FixedEnvelope FromStochastic (const Iso &amp;iso, size_t _no_molecules, double _precision=0.9999, double _beta_bias=5.0, bool tgetConfs=false)
static FixedEnvelope Binned (Iso &amp;&amp;iso, double target_total_prob, double bin_width, double bin_middle=0.0)
static FixedEnvelope Binned (const Iso &amp;iso, double target_total_prob, double bin_width, double bin_middle=0.0)</code></pre><h3>Protected Member Functions</h3><pre><code>template&lt;typename T, bool tgetConfs&gt; ISOSPEC_FORCE_INLINE void store_conf (const T &amp;generator)
ISOSPEC_FORCE_INLINE void store_conf (double _mass, double _prob)
template&lt;bool tgetConfs&gt; ISOSPEC_FORCE_INLINE void swap (size_t idx1, size_t idx2, ISOSPEC_MAYBE_UNUSED int *conf_swapspace)
template&lt;bool tgetConfs&gt; void reallocate_memory (size_t new_size)
void slow_reallocate_memory (size_t new_size)</code></pre><h3>Protected Attributes</h3><p>double * _masses double * _probs int * _confs size_t _confs_no int allDim bool sorted_by_mass bool sorted_by_prob double total_prob size_t current_size double * tmasses double * tprobs int * tconfs int allDimSizeofInt</p><h3>Friends</h3><pre><code>double AbyssalWassersteinDistanceGrad (FixedEnvelope *const *envelopes, const double *scales, double *ret_gradient, size_t N, double abyss_depth_exp, double abyss_depth_the)</code></pre><h2>Detailed Description</h2>
<p>Definition at line <b>40</b> of file <b>fixedEnvelopes.h</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>ISOSPEC_FORCE_INLINE IsoSpec::FixedEnvelope::FixedEnvelope () [inline]</h3>
<p>Definition at line <b>57</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>IsoSpec::FixedEnvelope::FixedEnvelope (const FixedEnvelope &amp; other)</h3>
<p>Definition at line <b>25</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>IsoSpec::FixedEnvelope::FixedEnvelope (FixedEnvelope &amp;&amp; other)</h3>
<p>Definition at line <b>36</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>IsoSpec::FixedEnvelope::FixedEnvelope (double * masses, double * probs, size_t confs_no, bool masses_sorted = false, bool probs_sorted = false, double _total_prob = NAN)</h3>
<p>Definition at line <b>53</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>virtual IsoSpec::FixedEnvelope::~FixedEnvelope () [inline], [virtual]</h3>
<p>Definition at line <b>75</b> of file <b>fixedEnvelopes.h</b>.</p> <h2>Member Function Documentation</h2> <h3>double IsoSpec::FixedEnvelope::AbyssalWassersteinDistance (FixedEnvelope &amp; other, double abyss_depth, double other_scale = 1.0)</h3>
<p>Definition at line <b>415</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>template&lt;bool tgetConfs, typename GenType = IsoLayeredGenerator&gt; void IsoSpec::FixedEnvelope::addConfILG (const GenType &amp; generator) [inline]</h3>
<p>Definition at line <b>172</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::bin (double bin_width = 1.0, double middle = 0.0)</h3>
<p>Definition at line <b>803</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::Binned (const <b>Iso</b> &amp; iso, double target_total_prob, double bin_width, double bin_middle = 0.0) [inline], [static]</h3>
<p>Definition at line <b>236</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::Binned (<b>Iso</b> &amp;&amp; iso, double target_total_prob, double bin_width, double bin_middle = 0.0) [static]</h3>
<p>Definition at line <b>1092</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>const int * IsoSpec::FixedEnvelope::conf (size_t i) const [inline]</h3>
<p>Definition at line <b>100</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>const int * IsoSpec::FixedEnvelope::confs () const [inline]</h3>
<p>Definition at line <b>90</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>size_t IsoSpec::FixedEnvelope::confs_no () const [inline]</h3>
<p>Definition at line <b>85</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>double IsoSpec::FixedEnvelope::empiric_average_mass ()</h3>
<p>Definition at line <b>1069</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>double IsoSpec::FixedEnvelope::empiric_stddev () [inline]</h3>
<p>Definition at line <b>113</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>double IsoSpec::FixedEnvelope::empiric_variance ()</h3>
<p>Definition at line <b>1079</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::FromStochastic (const <b>Iso</b> &amp; iso, size_t _no_molecules, double _precision = 0.9999, double _beta_bias = 5.0, bool tgetConfs = false) [inline], [static]</h3>
<p>Definition at line <b>230</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::FromStochastic (<b>Iso</b> &amp;&amp; iso, size_t _no_molecules, double _precision = 0.9999, double _beta_bias = 5.0, bool tgetConfs = false) [inline], [static]</h3>
<p>Definition at line <b>218</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::FromThreshold (const <b>Iso</b> &amp; iso, double _threshold, bool _absolute, bool tgetConfs = false) [inline], [static]</h3>
<p>Definition at line <b>194</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::FromThreshold (<b>Iso</b> &amp;&amp; iso, double threshold, bool absolute, bool tgetConfs = false) [inline], [static]</h3>
<p>Definition at line <b>183</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::FromTotalProb (const <b>Iso</b> &amp; iso, double _target_total_prob, bool _optimize, bool tgetConfs = false) [inline], [static]</h3>
<p>Definition at line <b>211</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::FromTotalProb (<b>Iso</b> &amp;&amp; iso, double target_total_prob, bool optimize, bool tgetConfs = false) [inline], [static]</h3>
<p>Definition at line <b>199</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>double IsoSpec::FixedEnvelope::get_total_prob ()</h3>
<p>Definition at line <b>193</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>int IsoSpec::FixedEnvelope::getAllDim () const [inline]</h3>
<p>Definition at line <b>86</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::LinearCombination (const FixedEnvelope *const * spectra, const double * intensities, size_t size) [static]</h3>
<p>Definition at line <b>272</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::LinearCombination (const std::vector&lt; const FixedEnvelope * &gt; &amp; spectra, const std::vector&lt; double &gt; &amp; intensities) [static]</h3>
<p>Definition at line <b>267</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>double IsoSpec::FixedEnvelope::mass (size_t i) const [inline]</h3>
<p>Definition at line <b>98</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>const double * IsoSpec::FixedEnvelope::masses () const [inline]</h3>
<p>Definition at line <b>88</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>void IsoSpec::FixedEnvelope::normalize ()</h3>
<p>Definition at line <b>211</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::operator* (const FixedEnvelope &amp; other) const</h3>
<p>Definition at line <b>85</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>FixedEnvelope IsoSpec::FixedEnvelope::operator+ (const FixedEnvelope &amp; other) const</h3>
<p>Definition at line <b>64</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>double IsoSpec::FixedEnvelope::OrientedWassersteinDistance (FixedEnvelope &amp; other)</h3>
<p>Definition at line <b>359</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>double IsoSpec::FixedEnvelope::prob (size_t i) const [inline]</h3>
<p>Definition at line <b>99</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>const double * IsoSpec::FixedEnvelope::probs () const [inline]</h3>
<p>Definition at line <b>89</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>template&lt;bool tgetConfs&gt; void IsoSpec::FixedEnvelope::reallocate_memory (size_t new_size) [protected]</h3>
<p>Definition at line <b>855</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>int * IsoSpec::FixedEnvelope::release_confs () [inline]</h3>
<p>Definition at line <b>94</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>void IsoSpec::FixedEnvelope::release_everything () [inline]</h3>
<p>Definition at line <b>95</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>double * IsoSpec::FixedEnvelope::release_masses () [inline]</h3>
<p>Definition at line <b>92</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>double * IsoSpec::FixedEnvelope::release_probs () [inline]</h3>
<p>Definition at line <b>93</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>void IsoSpec::FixedEnvelope::resample (size_t ionic_current, double beta_bias = 1.0)</h3>
<p>Definition at line <b>227</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>void IsoSpec::FixedEnvelope::scale (double factor)</h3>
<p>Definition at line <b>204</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>void IsoSpec::FixedEnvelope::shift_mass (double shift)</h3>
<p>Definition at line <b>221</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>void IsoSpec::FixedEnvelope::slow_reallocate_memory (size_t new_size) [protected]</h3>
<p>Definition at line <b>878</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>void IsoSpec::FixedEnvelope::sort_by_mass ()</h3>
<p>Definition at line <b>112</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>void IsoSpec::FixedEnvelope::sort_by_prob ()</h3>
<p>Definition at line <b>124</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>template&lt;bool tgetConfs&gt; template void IsoSpec::FixedEnvelope::stochastic_init&lt; false &gt; (<b>Iso</b> &amp;&amp; iso, size_t _no_molecules, double _precision, double _beta_bias)</h3>
<p>Definition at line <b>1053</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>template&lt;typename T, bool tgetConfs&gt; ISOSPEC_FORCE_INLINE void IsoSpec::FixedEnvelope::store_conf (const T &amp; generator) [inline], [protected]</h3>
<p>Definition at line <b>132</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>ISOSPEC_FORCE_INLINE void IsoSpec::FixedEnvelope::store_conf (double _mass, double _prob) [inline], [protected]</h3>
<p>Definition at line <b>139</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>template&lt;bool tgetConfs&gt; ISOSPEC_FORCE_INLINE void IsoSpec::FixedEnvelope::swap (size_t idx1, size_t idx2, ISOSPEC_MAYBE_UNUSED int * conf_swapspace) [inline], [protected]</h3>
<p>Definition at line <b>152</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>template&lt;bool tgetConfs&gt; template void IsoSpec::FixedEnvelope::threshold_init&lt; false &gt; (<b>Iso</b> &amp;&amp; iso, double threshold, bool absolute)</h3>
<p>Definition at line <b>901</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>template&lt;bool tgetConfs&gt; template void IsoSpec::FixedEnvelope::total_prob_init&lt; false &gt; (<b>Iso</b> &amp;&amp; iso, double target_prob, bool trim)</h3>
<p>Definition at line <b>931</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>double IsoSpec::FixedEnvelope::WassersteinDistance (FixedEnvelope &amp; other)</h3>
<p>Definition at line <b>300</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h3>std::tuple&lt; double, double, double &gt; IsoSpec::FixedEnvelope::WassersteinMatch (FixedEnvelope &amp; other, double flow_distance, double other_scale = 1.0)</h3>
<p>Definition at line <b>730</b> of file <b>fixedEnvelopes.cpp</b>.</p> <h2>Member Data Documentation</h2> <h3>int* IsoSpec::FixedEnvelope::_confs [protected]</h3>
<p>Definition at line <b>44</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>size_t IsoSpec::FixedEnvelope::_confs_no [protected]</h3>
<p>Definition at line <b>45</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>double* IsoSpec::FixedEnvelope::_masses [protected]</h3>
<p>Definition at line <b>42</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>double* IsoSpec::FixedEnvelope::_probs [protected]</h3>
<p>Definition at line <b>43</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>int IsoSpec::FixedEnvelope::allDim [protected]</h3>
<p>Definition at line <b>46</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>int IsoSpec::FixedEnvelope::allDimSizeofInt [protected]</h3>
<p>Definition at line <b>54</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>size_t IsoSpec::FixedEnvelope::current_size [protected]</h3>
<p>Definition at line <b>50</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>bool IsoSpec::FixedEnvelope::sorted_by_mass [protected]</h3>
<p>Definition at line <b>47</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>bool IsoSpec::FixedEnvelope::sorted_by_prob [protected]</h3>
<p>Definition at line <b>48</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>int* IsoSpec::FixedEnvelope::tconfs [protected]</h3>
<p>Definition at line <b>53</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>double* IsoSpec::FixedEnvelope::tmasses [protected]</h3>
<p>Definition at line <b>51</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>double IsoSpec::FixedEnvelope::total_prob [protected]</h3>
<p>Definition at line <b>49</b> of file <b>fixedEnvelopes.h</b>.</p> <h3>double* IsoSpec::FixedEnvelope::tprobs [protected]</h3>
<p>Definition at line <b>52</b> of file <b>fixedEnvelopes.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for IsoSpec from the source code.</p>
