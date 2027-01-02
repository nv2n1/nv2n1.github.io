---
title: "RsbMatrix(3)"
name: "rsbmatrix"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsbmatrix/"
description: "RsbMatrix – Represent a sparse matrix in RSB format by means of librsb."
---

<p>RsbMatrix – Represent a sparse matrix in RSB format by means of librsb.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rsb.hpp&gt;</code></pre><h3>Public Types</h3><p>enum RsbSym { IsGen = RSB_FLAG_NOFLAGS, IsHer = RSB_FLAG_HERMITIAN, IsSym = RSB_FLAG_SYMMETRIC, IsTri = RSB_FLAG_TRIANGULAR } enum RsbOp { Sum }</p><h3>Public Member Functions</h3><pre><code>RsbMatrix (rsb_coo_idx_t nrA, rsb_coo_idx_t ncA, const RsbSym sym=IsGen)
RsbMatrix (rsb_coo_idx_t nrA, const rsb_coo_idx_t *RP, const rsb_coo_idx_t *JA, const NT *VA, const RsbSym sym=IsGen)
RsbMatrix (const rsb_coo_idx_t *IA, const rsb_coo_idx_t *JA, const NT *VA, rsb_nnz_idx_t nnzA, const rsb_flags_t flagsA=RSB_FLAG_NOFLAGS)
RsbMatrix (const rsb_char_t *filename, const RsbSym sym=IsGen)
RsbMatrix (const RsbMatrix &amp;A_Rsb, bool do_trans=false, rsb_flags_t flagsA=RSB_FLAG_NOFLAGS)
RsbMatrix (RsbMatrix &amp;&amp;other)
~RsbMatrix (void)
RSBP_RVT RSBP_DEPRECATED Err_t _add (rsb_coo_idx_t i, rsb_coo_idx_t j, NT val)
RSBP_RVT Err_t close (void)
RSBP_RVT RSBP_DEPRECATED Err_t _close (void)
RSBP_RVT RSBP_DEPRECATED Err_t spmv (rsb_trans_t transA, const NT *alphap, const NT *Xp, rsb_coo_idx_t incX, const NT *betap, NT *Yp, rsb_coo_idx_t incY) const
RSBP_RVT Err_t spmv (rsb_trans_t transA, const NT alpha, const NT *Xp, rsb_coo_idx_t incX, const NT beta, NT *Yp, rsb_coo_idx_t incY) const
RSBP_RVT Err_t spmv (rsb_trans_t transA, const NT alpha, const NT *Xp, const NT beta, NT *Yp) const
RSBP_RVT Err_t spmv (NT *y, const NT *x, bool do_trans=false) const
RSBP_RVT RSBP_DEPRECATED Err_t spmm (rsb_trans_t transA, const NT *alphap, rsb_coo_idx_t nrhs, rsb_flags_t order, const NT *Bp, rsb_nnz_idx_t ldB, const NT *betap, NT *Cp, rsb_nnz_idx_t ldC) const
RSBP_RVT Err_t spmm (rsb_trans_t transA, const NT alpha, rsb_coo_idx_t nrhs, rsb_flags_t order, const NT *Bp, rsb_nnz_idx_t ldB, const NT beta, NT *Cp, rsb_nnz_idx_t ldC) const
RSBP_RVT Err_t spmm (rsb_trans_t transA, const NT alpha, rsb_coo_idx_t nrhs, rsb_flags_t order, const NT *Bp, const NT beta, NT *Cp) const
RSBP_RVT RSBP_DEPRECATED Err_t spsm (rsb_trans_t transT, const NT *alphap, rsb_coo_idx_t nrhs, rsb_flags_t order, const NT *betap, const NT *Bp, rsb_nnz_idx_t ldB, NT *Cp, rsb_nnz_idx_t ldC) const
RSBP_RVT Err_t spsm (rsb_trans_t transT, const NT alpha, rsb_coo_idx_t nrhs, rsb_flags_t order, const NT beta, const NT *Bp, rsb_nnz_idx_t ldB, NT *Cp, rsb_nnz_idx_t ldC) const
RSBP_RVT Err_t spsm (rsb_trans_t transT, const NT alpha, rsb_coo_idx_t nrhs, const NT *Bp, NT *Cp) const
RSBP_RVT Err_t spsm (NT *y, const NT *x, rsb_coo_idx_t nrhs, bool do_trans=false) const
RSBP_RVT Err_t spsm (NT *y, rsb_coo_idx_t nrhs, bool do_trans=false) const
RSBP_RVT RSBP_DEPRECATED Err_t spsv (rsb_trans_t transT, const NT *alphap, const NT *Xp, rsb_coo_idx_t incX, NT *Yp, rsb_coo_idx_t incY) const
RSBP_RVT Err_t spsv (rsb_trans_t transT, const NT alpha, const NT *Xp, NT *Yp) const
RSBP_RVT Err_t spsv (NT *y, const NT *x, bool do_trans=false) const
RSBP_RVT Err_t spsv (NT *y, bool do_trans=false) const
size_t get_info_size_t (enum rsb_mif_t mif) const
rsb_flags_t get_info_rsb_flags_t (enum rsb_mif_t mif) const
rsb_blk_idx_t get_info_blk_t (enum rsb_mif_t mif) const
rsb_nnz_idx_t get_info_nnz_t (enum rsb_mif_t mif) const
rsb_flags_t get_flags_t (enum rsb_mif_t mif) const
rsb_type_t get_type_t (enum rsb_mif_t mif) const
rsb_coo_idx_t get_info_coo_t (enum rsb_mif_t mif) const
size_t _get_index_storage_bytes (void) const
size_t _get_storage_bytes (void) const
rsb_nnz_idx_t nnz (void) const
rsb_blk_idx_t blocks (void) const
rsb_coo_idx_t rows (void) const
rsb_coo_idx_t cols (void) const
RSBP_RVT Err_t get_vals (NT *VA, const rsb_coo_idx_t *IA, const rsb_coo_idx_t *JA, rsb_nnz_idx_t nnz, rsb_flags_t flags) const
NT get_val (const rsb_coo_idx_t i, const rsb_coo_idx_t j, rsb_flags_t flags=RSB_FLAG_NOFLAGS) const
RSBP_RVT Err_t set_val (const NT val, const rsb_coo_idx_t i, const rsb_coo_idx_t j, rsb_flags_t flags=RSB_FLAG_NOFLAGS)
RSBP_RVT Err_t set_vals (const NT *VA, const rsb_coo_idx_t *IA, const rsb_coo_idx_t *JA, rsb_nnz_idx_t nnz, rsb_flags_t flags)
RSBP_RVT Err_t get_vec (NT *Dp, enum rsb_extff_t flags) const
RSBP_RVT RSBP_DEPRECATED Err_t get_coo (rsb_trans_t transA, NT *VA, rsb_coo_idx_t *IA, rsb_coo_idx_t *JA, rsb_flags_t flags) const
RSBP_RVT RSBP_DEPRECATED Err_t get_csr (rsb_trans_t transA, NT *VA, rsb_coo_idx_t *RP, rsb_coo_idx_t *JA, rsb_flags_t flags) const
RSBP_RVT RSBP_DEPRECATED Err_t get_rows_sparse (rsb_trans_t transA, const NT *alphap, NT *VA, rsb_coo_idx_t *IA, rsb_coo_idx_t *JA, rsb_coo_idx_t frA, rsb_coo_idx_t lrA, rsb_nnz_idx_t *rnzp, rsb_flags_t flags) const
RSBP_RVT Err_t upd_vals (enum rsb_elopf_t elop_flags, const NT &amp;omega)
RSBP_RVT Err_t upd_vals (enum rsb_elopf_t elop_flags, const NT *omegap)
RSBP_RVT Err_t get_nrm (NT *Np, enum rsb_extff_t flags) const
rsb_type_t rsbtype (void) const
rsb_flags_t rsbflags (void) const
rsb_string_t get_info_str (const char *key) const
RSBP_RVT Err_t get_info (enum rsb_mif_t miflags, void *minfop) const
rsb_string_t _info (void) const
RSBP_RVT RSBP_DEPRECATED Err_t tune_spsm_threads (rsb_real_t *sfp=RSBP_NULL, rsb_int_t *tnp=RSBP_NULL, rsb_int_t maxr=0, rsb_time_t maxt=0, rsb_trans_t transA=RSB_TRANSPOSITION_N, const NT *alphap=RSBP_NULL, rsb_coo_idx_t nrhs=1, rsb_flags_t order=RSB_FLAG_WANT_COLUMN_MAJOR_ORDER, const NT *Bp=RSBP_NULL, rsb_nnz_idx_t ldB=0, const NT *betap=RSBP_NULL, NT *Cp=RSBP_NULL, rsb_nnz_idx_t ldC=0) const
RSBP_RVT RSBP_DEPRECATED Err_t tune_spmm_threads (rsb_real_t *sfp=RSBP_NULL, rsb_int_t *tnp=RSBP_NULL, rsb_int_t maxr=0, rsb_time_t maxt=0, rsb_trans_t transA=RSB_TRANSPOSITION_N, const NT *alphap=RSBP_NULL, rsb_coo_idx_t nrhs=1, rsb_flags_t order=RSB_FLAG_WANT_COLUMN_MAJOR_ORDER, const NT *Bp=RSBP_NULL, rsb_nnz_idx_t ldB=0, const NT *betap=RSBP_NULL, NT *Cp=RSBP_NULL, rsb_nnz_idx_t ldC=0) const
RSBP_RVT RSBP_DEPRECATED Err_t tune_spmm (rsb_real_t *sfp, rsb_int_t *tnp, rsb_int_t maxr, rsb_time_t maxt, rsb_trans_t transA, const NT *alphap, rsb_coo_idx_t nrhs, rsb_flags_t order, const NT *Bp, rsb_nnz_idx_t ldB, const NT *betap, NT *Cp, rsb_nnz_idx_t ldC)
RSBP_RVT RSBP_DEPRECATED Err_t tune_spmm (rsb_real_t *sfp, rsb_int_t *tnp, rsb_int_t maxr, rsb_time_t maxt, rsb_trans_t transA, const NT alpha, rsb_coo_idx_t nrhs, rsb_flags_t order, const NT *Bp, rsb_nnz_idx_t ldB, const NT beta, NT *Cp, rsb_nnz_idx_t ldC)
RSBP_RVT Err_t tune_spmm (rsb_real_t &amp;sf, rsb_trans_t transA, const NT alpha, rsb_coo_idx_t nrhs, rsb_flags_t order, const NT *Bp, const NT beta, NT *Cp)
RSBP_RVT RSBP_DEPRECATED Err_t tune_spsm (rsb_real_t *sfp, rsb_int_t *tnp, rsb_int_t maxr, rsb_time_t maxt, rsb_trans_t transA, const NT *alphap, rsb_coo_idx_t nrhs, rsb_flags_t order, const NT *Bp, rsb_nnz_idx_t ldB, const NT *betap, NT *Cp, rsb_nnz_idx_t ldC)
RSBP_RVT Err_t file_save (const rsb_char_t *filename=RSBP_NULL) const
RsbMatrix &amp; operator= (const RsbMatrix &amp;A_Rsb)
bool _is_complex (void) const
bool operator== (const RsbMatrix &amp;B_Rsb) const
bool operator!= (const RsbMatrix &amp;B_Rsb) const
NT normOne (void) const
NT normInf (void) const
RSBP_RVT Err_t rndr (const rsb_char_t *filename=RSBP_NULL, rsb_coo_idx_t pmWidth=512, rsb_coo_idx_t pmHeight=512, rsb_marf_t rflags=RSB_MARF_EPS) const
RsbMatrix (rsb_trans_t transA, NT alpha, const RsbMatrix &amp;mtxA, rsb_trans_t transB, NT beta, const RsbMatrix &amp;mtxB, RsbOp op)
RsbMatrix (const RsbMatrix &amp;mtxA, const RsbMatrix &amp;mtxB, RsbOp op)</code></pre><h2>Detailed Description</h2> <h3>template&lt;RSBP_Scalar_t NT&gt;</h3>
<p>class RsbMatrix&lt; NT &gt;&quot;Represent a sparse matrix in RSB format by means of librsb<b>.</b></p>
<p>Manage construction, destruction, and std::move of numerical matrices. <br/> Most of the member functions here translate directly to a single function call to librsb<b> (</b><b>rsb.h</b><b></b><b>), and pass the parameters as they are, so the error checking is done by librsb</b><b>.</b> <br/> While most of librsb<b> C</b> functions use void*<b> pointers instead of numerical data, </b><b>RsbMatrix</b><b></b><b> is templated by a type parameter. This introduces type safety at compile time.</b></p>
<p>Users of member functions can choose among several overloads. So in additional to the more direct overloads passing e.g. $ alpha $ and $ beta $ by reference, here a user can pass them by value.</p>
<p><b>Parameters</b></p>
<p><i>NT</i> the numerical type, at least for the four canonical ones (float<i>, double</i>, std::complex&lt;float&gt;<i>, std::complex&lt;double&gt;</i>); see <b>matrix_supported_numerical_types_section</b> and <b>rsb_type_t</b> for more.</p>
<p><b>Note</b></p>
<p>Default error propagation is by exception throw for all constructors and most member functions.
<br/>
Functions declared to return Err_t can be specialized in rsb_err_t so not to throw exceptions, but to return an error code instead.
<br/>
Exceptions thrown by member functions (not constructors) can be deactivated at build time by defining <b>RSBP_NOTHROW</b> before including &lt;<b>rsb.hpp</b>&gt;<b>.</b></p><p>One may turn on return error value as default at build time by defining <b>RSBP_WANT_REV=1</b> .</p> <p><b>Warning</b></p>
<p>The error model is work in progress and subject to change.</p>
<p><b>Todo</b></p>
<p>While the <b>rsb.h</b><b> interface is stable, the </b><b>rsb.hpp</b><b></b><b> interface is neither stable, nor complete: early users' feedback is very welcome.</b>
<br/>
Shall all $ alpha $ and $ beta $ be passed by values only? This is natural and fits C++. But <b>rsb_tune_spmm()</b> / <b>rsb_tune_spsm()</b> have more parameters with a nullptr-like `default' value: how to deal with them in <b>RsbMatrix::tune_spmm()</b> / <b>RsbMatrix::tune_spsm()</b> without introducing too many special cases ?
<br/>
Similarly for the consistency of <b>RsbMatrix::get_flags_t()</b>, <b>RsbMatrix::get_type_t()</b>, <b>RsbMatrix::get_info_coo_t()</b>, and similar: shall they throw an exception if given a flag not matching the return type ?
<br/>
Or maybe keeping only <b>RsbMatrix::get_info()</b>, with per-type reference overloads ?
<br/>
Furthermore: if working under C++20, shall <b></b><b>RsbLib</b><b></b><b> avoid pointer-based interfaces completely (using std::span</b><b> only)?</b></p> <h2>Member Enumeration Documentation</h2> <h3>template&lt;RSBP_Scalar_t NT&gt; enum <b>RsbMatrix::RsbOp</b></h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>Sum </i><b></b><i></i></dt> 

</dl> <h3>template&lt;RSBP_Scalar_t NT&gt; enum <b>RsbMatrix::RsbSym</b></h3>
<p>Matrix structure: either general, symmetric, hermitian, or triangular (also see <b>rsb_flags_t</b>).</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>IsGen </i><b></b><i></i></dt> 
<dd>General matrix, no triangle structure or symmetry assumed.</dd> 
<dt><b></b><i>IsHer </i><b></b><i></i></dt> 
<dd>Hermitian ( $ A == A^H $). Please pass only lower/upper triangle.</dd> 
<dt><b></b><i>IsSym </i><b></b><i></i></dt> 
<dd>Symmetric ( $ A == A^T $). Please pass only lower/upper triangle.</dd> 
<dt><b></b><i>IsTri </i><b></b><i></i></dt> 
<dd>Triangular (required for <b>spsv/</b> spsm).</dd>
</dl> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RsbMatrix</b>&lt; NT &gt;<b>::RsbMatrix</b> (<b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, const <b>RsbSym</b> sym = <b>IsGen</b><b>) [inline]</b></h3>
<p>Begin assembling a sparse matrix of given dimensions and type. <br/> Then you can use <b>set_val()</b> or <b>set_vals()</b> repeatedly to populate the matrix. <br/> After populating the matrix, use <b>close()</b> to terminate its assembly. <br/> Example snip from <b>examples/assemble.cpp</b>:</p>

<pre>  const rsb_coo_idx_t nrA { 4 }, ncA { 4 };
  RsbMatrix&lt;double&gt; mtx(nrA,ncA); // begin matrix assembly
  // insert elements of a tridiagonal matrix, one by one
  for (auto i = 0; i &lt; nrA; ++i )
    for (auto j = i-1; j &lt;= i+1; ++j )
      if ( i &gt;= 0 &amp;&amp; i &lt; nrA )
        if ( j &gt;= 0 &amp;&amp; j &lt; ncA )
          mtx.set_val((i+1)*100+(j+1),i,j); // add entry
  mtx.close(); // finish matrix assembly
  assert(mtx.nnz() == 3 * nrA - 2);
</pre>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_alloc_from_coo_begin()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RsbMatrix</b>&lt; NT &gt;<b>::RsbMatrix</b> (<b>rsb_coo_idx_t</b> nrA, const <b>rsb_coo_idx_t</b> * RP, const <b>rsb_coo_idx_t</b> * JA, const NT * VA, const <b>RsbSym</b> sym = <b>IsGen</b><b>) [inline]</b></h3>
<p>Assemble a sparse matrix given CSR input. <br/> <b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_alloc_from_csr_const()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RsbMatrix</b>&lt; NT &gt;<b>::RsbMatrix</b> (const <b>rsb_coo_idx_t</b> * IA, const <b>rsb_coo_idx_t</b> * JA, const NT * VA, <b>rsb_nnz_idx_t</b> nnzA, const <b>rsb_flags_t</b> flagsA = <b>RSB_FLAG_NOFLAGS</b><b>) [inline]</b></h3>
<p>Assemble a sparse matrix given COO input. <br/> Example snip from <b>examples/misc.cpp</b>:</p>

<pre>    const rsb_nnz_idx_t nnzA { 7 };
    const rsb_coo_idx_t nrA { 6 }, ncA { 6 }, nrhs { 1 };
    const std::vector&lt;rsb_coo_idx_t&gt; IA {0,1,2,3,4,5,1}, JA {0,1,2,3,4,5,0};
    const std::vector&lt;double&gt; VA {1,1,1,1,1,1,2}, X(ncA,1);
    RsbMatrix&lt;double&gt; mtx(IA.data(),JA.data(),VA.data(),nnzA);
</pre>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_alloc_from_coo_const()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RsbMatrix</b>&lt; NT &gt;<b>::RsbMatrix</b> (const <b>rsb_char_t</b> * filename, const <b>RsbSym</b> sym = <b>IsGen</b><b>) [inline]</b></h3>
<p>Assemble a sparse matrix given filename input. <br/> <b>Note</b></p>
<p>Directly based on C function <b>rsb_file_mtx_load()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RsbMatrix</b>&lt; NT &gt;<b>::RsbMatrix</b> (const <b>RsbMatrix</b>&lt; NT &gt; &amp; A_Rsb, bool do_trans = false<b>, </b><b>rsb_flags_t</b><b> flagsA = </b><b>RSB_FLAG_NOFLAGS</b><b></b><b>) [inline]</b><b></b></h3>
<p>Copy a sparse matrix given example input. <br/> Can either clone it, or transpose it or change flags (structure) in the process.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RsbMatrix</b>&lt; NT &gt;<b>::RsbMatrix</b> (<b>RsbMatrix</b>&lt; NT &gt; &amp;&amp; other) [inline]<b></b></h3>
<p>Move constructor. <br/> The moved matrix object will be invalid afterwards. <br/> Example snip from <b>examples/misc.cpp</b>:</p>

<pre>  assert( mtx1.nnz() == nnzA );
  RsbMatrix&lt;double&gt; mtx3 { std::move(mtx1) };
  assert( mtx3.nnz() == nnzA );
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RsbMatrix</b>&lt; NT &gt;::~<b>RsbMatrix</b> (void) [inline]<b></b></h3>
<p>Destructor. <br/> Frees matrix object memory. <br/> <b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_free()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RsbMatrix</b>&lt; NT &gt;<b>::RsbMatrix</b> (<b>rsb_trans_t</b> transA, NT alpha, const <b>RsbMatrix</b>&lt; NT &gt; &amp; mtxA, <b>rsb_trans_t</b> transB, NT beta, const <b>RsbMatrix</b>&lt; NT &gt; &amp; mtxB, <b>RsbOp</b> op) [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_sppsp()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RsbMatrix</b>&lt; NT &gt;<b>::RsbMatrix</b> (const <b>RsbMatrix</b>&lt; NT &gt; &amp; mtxA, const <b>RsbMatrix</b>&lt; NT &gt; &amp; mtxB, <b>RsbOp</b> op) [inline]<b></b></h3> <h2>Member Function Documentation</h2> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::_add (<b>rsb_coo_idx_t</b> i, <b>rsb_coo_idx_t</b> j, NT val) [inline]<b></b></h3>
<p><b>Deprecated</b></p>
<p>Use <b>set_val()</b> and <b>set_vals()</b> instead.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::_close (void) [inline]<b></b></h3>
<p><b>Deprecated</b></p>
<p>Use <b>close()</b> instead.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; size_t <b>RsbMatrix</b>&lt; NT &gt;::_get_index_storage_bytes (void) const [inline]<b></b></h3>
<p><b>Warning</b></p>
<p>The name of this member function is expected to change.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; size_t <b>RsbMatrix</b>&lt; NT &gt;::_get_storage_bytes (void) const [inline]<b></b></h3>
<p><b>Warning</b></p>
<p>The name of this member function is expected to change.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; rsb_string_t <b>RsbMatrix</b>&lt; NT &gt;::_info (void) const [inline]<b></b></h3>
<p><b>Warning</b></p>
<p>The name of this member function is expected to change.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; bool <b>RsbMatrix</b>&lt; NT &gt;::_is_complex (void) const [inline]<b></b></h3>
<p><b>Warning</b></p>
<p>The name of this member function is expected to change.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_blk_idx_t</b> <b>RsbMatrix</b>&lt; NT &gt;::blocks (void) const [inline]<b></b></h3> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::close (void) [inline]<b></b></h3>
<p>Terminate assembly of a previously started and populated matrix. <br/> Shall be called once.</p>
<p>Example snip from <b>examples/assemble.cpp</b>:</p>

<pre>  const rsb_coo_idx_t nrA { 4 }, ncA { 4 };
  RsbMatrix&lt;double&gt; mtx(nrA,ncA); // begin matrix assembly
  // insert elements of a tridiagonal matrix, one by one
  for (auto i = 0; i &lt; nrA; ++i )
    for (auto j = i-1; j &lt;= i+1; ++j )
      if ( i &gt;= 0 &amp;&amp; i &lt; nrA )
        if ( j &gt;= 0 &amp;&amp; j &lt; ncA )
          mtx.set_val((i+1)*100+(j+1),i,j); // add entry
  mtx.close(); // finish matrix assembly
  assert(mtx.nnz() == 3 * nrA - 2);
</pre>
<p><b>See also</b></p>
<p><b>RsbMatrix::RsbMatrix</b>(<b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, const <b>RsbSym</b> sym = <b>IsGen</b> );</p>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_alloc_from_coo_end()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_coo_idx_t</b> <b>RsbMatrix</b>&lt; NT &gt;::cols (void) const [inline]<b></b></h3>
<p>Example snip from <b>examples/twonnz.cpp</b>:</p>

<pre>     std::cout &lt;&lt; &quot;# Matrix sized &quot; &lt;&lt; mtx.rows() &lt;&lt; &quot;x&quot; &lt;&lt; mtx.cols() &lt;&lt; &quot;, &quot; &lt;&lt; nnzA &lt;&lt; &quot; nnz  built in &quot; &lt;&lt; dt &lt;&lt; &quot; s and occupies &quot; &lt;&lt; mtxocc &lt;&lt; &quot; bytes &quot; &lt;&lt; std::endl;
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::file_save (const <b>rsb_char_t</b> * filename = RSBP_NULL<b>) const [inline]</b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_file_mtx_save()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p>Example snip from <b>examples/misc.cpp</b>:</p>

<pre>    mtx.file_save(); // print to stdout
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::get_coo (<b>rsb_trans_t</b> transA, NT * VA, <b>rsb_coo_idx_t</b> * IA, <b>rsb_coo_idx_t</b> * JA, <b>rsb_flags_t</b> flags) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_coo()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p><b>Warning</b></p>
<p>Only transA=RSB_TRANSPOSITION_N<b> currently supported.</b></p>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::get_csr (<b>rsb_trans_t</b> transA, NT * VA, <b>rsb_coo_idx_t</b> * RP, <b>rsb_coo_idx_t</b> * JA, <b>rsb_flags_t</b> flags) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_csr()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p><b>Warning</b></p>
<p>Only transA=RSB_TRANSPOSITION_N<b> currently supported.</b></p>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_flags_t</b> <b>RsbMatrix</b>&lt; NT &gt;::get_flags_t (enum <b>rsb_mif_t</b> mif) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_info()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::get_info (enum <b>rsb_mif_t</b> miflags, void * minfop) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_info()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_blk_idx_t</b> <b>RsbMatrix</b>&lt; NT &gt;::get_info_blk_t (enum <b>rsb_mif_t</b> mif) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_info()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_coo_idx_t</b> <b>RsbMatrix</b>&lt; NT &gt;::get_info_coo_t (enum <b>rsb_mif_t</b> mif) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_info()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_nnz_idx_t</b> <b>RsbMatrix</b>&lt; NT &gt;::get_info_nnz_t (enum <b>rsb_mif_t</b> mif) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_info()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_flags_t</b> <b>RsbMatrix</b>&lt; NT &gt;::get_info_rsb_flags_t (enum <b>rsb_mif_t</b> mif) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_info()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; size_t <b>RsbMatrix</b>&lt; NT &gt;::get_info_size_t (enum <b>rsb_mif_t</b> mif) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_info()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; rsb_string_t <b>RsbMatrix</b>&lt; NT &gt;::get_info_str (const char * key) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_info_str()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::get_nrm (NT * Np, enum <b>rsb_extff_t</b> flags) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_nrm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::get_rows_sparse (<b>rsb_trans_t</b> transA, const NT * alphap, NT * VA, <b>rsb_coo_idx_t</b> * IA, <b>rsb_coo_idx_t</b> * JA, <b>rsb_coo_idx_t</b> frA, <b>rsb_coo_idx_t</b> lrA, <b>rsb_nnz_idx_t</b> * rnzp, <b>rsb_flags_t</b> flags) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_rows_sparse()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_type_t</b> <b>RsbMatrix</b>&lt; NT &gt;::get_type_t (enum <b>rsb_mif_t</b> mif) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_info()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; NT <b>RsbMatrix</b>&lt; NT &gt;::get_val (const <b>rsb_coo_idx_t</b> i, const <b>rsb_coo_idx_t</b> j, <b>rsb_flags_t</b> flags = <b>RSB_FLAG_NOFLAGS</b><b>) const [inline]</b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_vals()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::get_vals (NT * VA, const <b>rsb_coo_idx_t</b> * IA, const <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnz, <b>rsb_flags_t</b> flags) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_vals()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::get_vec (NT * Dp, enum <b>rsb_extff_t</b> flags) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_get_vec()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_nnz_idx_t</b> <b>RsbMatrix</b>&lt; NT &gt;::nnz (void) const [inline]<b></b></h3> <h3>template&lt;RSBP_Scalar_t NT&gt; NT <b>RsbMatrix</b>&lt; NT &gt;::normInf (void) const [inline]<b></b></h3> <h3>template&lt;RSBP_Scalar_t NT&gt; NT <b>RsbMatrix</b>&lt; NT &gt;::normOne (void) const [inline]<b></b></h3> <h3>template&lt;RSBP_Scalar_t NT&gt; bool <b>RsbMatrix</b>&lt; NT &gt;::operator!= (const <b>RsbMatrix</b>&lt; NT &gt; &amp; B_Rsb) const [inline]<b></b></h3>
<p>Example snip from <b>examples/misc.cpp</b>:</p>

<pre>  assert(   mtx1 == mtx2  );
  assert( !(mtx1 != mtx2) );
</pre>
<p><b>See also</b></p>
<p><b>RsbMatrix::operator==(const RsbMatrix &amp; B_Rsb) const</b>;</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RsbMatrix</b> &amp; <b>RsbMatrix</b>&lt; NT &gt;::operator= (const <b>RsbMatrix</b>&lt; NT &gt; &amp; A_Rsb) [inline]<b></b></h3>
<p>A copy constructor. Will clone the input matrix contents.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; bool <b>RsbMatrix</b>&lt; NT &gt;::operator== (const <b>RsbMatrix</b>&lt; NT &gt; &amp; B_Rsb) const [inline]<b></b></h3>
<p>Deep comparison: compare if the two matrices have same dimensions, nonzeroes count, nonzeroes pattern and value. Meant for very sporadic use. Inefficient: it can involve matrices copying.</p>
<p>Example snip from <b>examples/misc.cpp</b>:</p>

<pre>  assert(   mtx1 == mtx2  );
  assert( !(mtx1 != mtx2) );
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::rndr (const <b>rsb_char_t</b> * filename = RSBP_NULL<b>, </b><b>rsb_coo_idx_t</b><b> pmWidth = 512</b><b>, </b><b>rsb_coo_idx_t</b><b> pmHeight = 512</b><b>, </b><b>rsb_marf_t</b><b> rflags = </b><b>RSB_MARF_EPS</b><b></b><b>) const [inline]</b><b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_rndr()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p>Example snip from <b>examples/render.cpp</b>:</p>

<pre>            mtx.rndr(psfilename.c_str());
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_coo_idx_t</b> <b>RsbMatrix</b>&lt; NT &gt;::rows (void) const [inline]<b></b></h3>
<p>Example snip from <b>examples/twonnz.cpp</b>:</p>

<pre>     std::cout &lt;&lt; &quot;# Matrix sized &quot; &lt;&lt; mtx.rows() &lt;&lt; &quot;x&quot; &lt;&lt; mtx.cols() &lt;&lt; &quot;, &quot; &lt;&lt; nnzA &lt;&lt; &quot; nnz  built in &quot; &lt;&lt; dt &lt;&lt; &quot; s and occupies &quot; &lt;&lt; mtxocc &lt;&lt; &quot; bytes &quot; &lt;&lt; std::endl;
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_flags_t</b> <b>RsbMatrix</b>&lt; NT &gt;::rsbflags (void) const [inline]<b></b></h3> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>rsb_type_t</b> <b>RsbMatrix</b>&lt; NT &gt;::rsbtype (void) const [inline]<b></b></h3>
<p>Example snip from <b>examples/twonnz.cpp</b>:</p>

<pre>                std::cout &lt;&lt; &quot;# type=&quot; &lt;&lt; mtx.rsbtype() &lt;&lt; &quot; nt=1,&quot; &lt;&lt; rnt &lt;&lt; &quot; n=&quot; &lt;&lt; n &lt;&lt; &quot; nrhs=&quot; &lt;&lt; nrhs &lt;&lt; &quot; order=&quot; &lt;&lt; oc &lt;&lt; &quot; alpha=&quot; &lt;&lt; alpha &lt;&lt; &quot; beta=&quot; &lt;&lt; beta &lt;&lt; &quot; dt=&quot; &lt;&lt; dta[0] &lt;&lt; &quot;..&quot; &lt;&lt; dta[1] &lt;&lt; &quot; spmm-scalability=&quot; &lt;&lt; dta[0]/dta[1] &lt;&lt; &quot; nnz/s=&quot; &lt;&lt; nnzA/dta[0] &lt;&lt; &quot;..&quot; &lt;&lt; nnzA/dta[1] &lt;&lt; &quot; flops=&quot; &lt;&lt; flops_c/dta[0] &lt;&lt; &quot;..&quot; &lt;&lt; flops_c/dta[1] &lt;&lt; &quot; occ.=&quot; &lt;&lt; opocc &lt;&lt; &quot; &quot; &lt;&lt; std::endl;
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::set_val (const NT val, const <b>rsb_coo_idx_t</b> i, const <b>rsb_coo_idx_t</b> j, <b>rsb_flags_t</b> flags = <b>RSB_FLAG_NOFLAGS</b><b>) [inline]</b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_set_vals()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p>Example snip from <b>examples/assemble.cpp</b>:</p>

<pre>  const rsb_coo_idx_t nrA { 4 }, ncA { 4 };
  RsbMatrix&lt;double&gt; mtx(nrA,ncA); // begin matrix assembly
  // insert elements of a tridiagonal matrix, one by one
  for (auto i = 0; i &lt; nrA; ++i )
    for (auto j = i-1; j &lt;= i+1; ++j )
      if ( i &gt;= 0 &amp;&amp; i &lt; nrA )
        if ( j &gt;= 0 &amp;&amp; j &lt; ncA )
          mtx.set_val((i+1)*100+(j+1),i,j); // add entry
  mtx.close(); // finish matrix assembly
  assert(mtx.nnz() == 3 * nrA - 2);
</pre>
<p><b>See also</b></p>
<p><b>set_vals()</b>.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::set_vals (const NT * VA, const <b>rsb_coo_idx_t</b> * IA, const <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnz, <b>rsb_flags_t</b> flags) [inline]<b></b></h3>
<p>Add a single entry during the assembly of a matrix created empty. <br/> Use <b>close()</b> to terminate matrix assembly.</p>
<p>Example snip from <b>examples/assemble.cpp</b>:</p>

<pre>  const rsb_coo_idx_t nrA { 4 }, ncA { 4 };
  RsbMatrix&lt;double&gt; mtx(nrA,ncA); // begin matrix assembly
  // insert elements of a tridiagonal matrix, one by one
  for (auto i = 0; i &lt; nrA; ++i )
    for (auto j = i-1; j &lt;= i+1; ++j )
      if ( i &gt;= 0 &amp;&amp; i &lt; nrA )
        if ( j &gt;= 0 &amp;&amp; j &lt; ncA )
          mtx.set_val((i+1)*100+(j+1),i,j); // add entry
  mtx.close(); // finish matrix assembly
  assert(mtx.nnz() == 3 * nrA - 2);
</pre>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_set_vals()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spmm (<b>rsb_trans_t</b> transA, const NT * alphap, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, const NT * betap, NT * Cp, <b>rsb_nnz_idx_t</b> ldC) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_spmm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spmm (<b>rsb_trans_t</b> transA, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, const NT beta, NT * Cp) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spmm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spmm (<b>rsb_trans_t</b> transA, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, const NT beta, NT * Cp, <b>rsb_nnz_idx_t</b> ldC) const [inline]<b></b></h3>
<p>Example snip from <b>examples/bench.cpp</b>:</p>

<pre>                      mtx.spmm(transA,&amp;alpha,nrhs,order,B.data(),ldB,&amp;beta,C.data(),ldC);
</pre>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spmm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spmv (NT * y, const NT * x, bool do_trans = false<b>) const [inline]</b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spmv()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p>Example snip from <b>examples/span.cpp</b>:</p>

<pre>  mtx.tune_spmm(nullptr,&amp;tn,0,0.0,RSB_TRANSPOSITION_N,alpha,nrhs,RSB_FLAG_WANT_COLUMN_MAJOR_ORDER,X,ncA,beta,Y,nrA);
  mtx.spmv(RSB_TRANSPOSITION_N, alpha, X, beta, Y);
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spmv (<b>rsb_trans_t</b> transA, const NT * alphap, const NT * Xp, <b>rsb_coo_idx_t</b> incX, const NT * betap, NT * Yp, <b>rsb_coo_idx_t</b> incY) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_spmv()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spmv (<b>rsb_trans_t</b> transA, const NT alpha, const NT * Xp, const NT beta, NT * Yp) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spmv()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p>Example snip from <b>examples/span.cpp</b>:</p>

<pre>  mtx.tune_spmm(nullptr,&amp;tn,0,0.0,RSB_TRANSPOSITION_N,alpha,nrhs,RSB_FLAG_WANT_COLUMN_MAJOR_ORDER,X,ncA,beta,Y,nrA);
  mtx.spmv(RSB_TRANSPOSITION_N, alpha, X, beta, Y);
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spmv (<b>rsb_trans_t</b> transA, const NT alpha, const NT * Xp, <b>rsb_coo_idx_t</b> incX, const NT beta, NT * Yp, <b>rsb_coo_idx_t</b> incY) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spmv()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p>Example snip from <b>examples/span.cpp</b>:</p>

<pre>  mtx.tune_spmm(nullptr,&amp;tn,0,0.0,RSB_TRANSPOSITION_N,alpha,nrhs,RSB_FLAG_WANT_COLUMN_MAJOR_ORDER,X,ncA,beta,Y,nrA);
  mtx.spmv(RSB_TRANSPOSITION_N, alpha, X, beta, Y);
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spsm (NT * y, const NT * x, <b>rsb_coo_idx_t</b> nrhs, bool do_trans = false<b>) const [inline]</b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spsm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spsm (NT * y, <b>rsb_coo_idx_t</b> nrhs, bool do_trans = false<b>) const [inline]</b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spsm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spsm (<b>rsb_trans_t</b> transT, const NT * alphap, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * betap, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, NT * Cp, <b>rsb_nnz_idx_t</b> ldC) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_spsm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spsm (<b>rsb_trans_t</b> transT, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, const NT * Bp, NT * Cp) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spsm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spsm (<b>rsb_trans_t</b> transT, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT beta, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, NT * Cp, <b>rsb_nnz_idx_t</b> ldC) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spsm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spsv (NT * y, bool do_trans = false<b>) const [inline]</b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spsv()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spsv (NT * y, const NT * x, bool do_trans = false<b>) const [inline]</b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spsv()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spsv (<b>rsb_trans_t</b> transT, const NT * alphap, const NT * Xp, <b>rsb_coo_idx_t</b> incX, NT * Yp, <b>rsb_coo_idx_t</b> incY) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_spsv()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::spsv (<b>rsb_trans_t</b> transT, const NT alpha, const NT * Xp, NT * Yp) const [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_spsv()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::tune_spmm (<b>rsb_real_t</b> &amp; sf, <b>rsb_trans_t</b> transA, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, const NT beta, NT * Cp) [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_tune_spmm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p>Example snip from <b>examples/autotune.cpp</b>:</p>

<pre>                 tt = -rsb_time();
                        mtx.tune_spmm(&amp;sf,&amp;tn,maxr,tmax,transA,&amp;alpha,nrhs,order,B.data(),ldB,&amp;beta,C.data(),ldC);
                        tt += rsb_time();
                        auto nnsmA {mtx.blocks()};
                        std::cout &lt;&lt; &quot;Tuning took &quot; &lt;&lt; tt &lt;&lt; &quot; s ( &quot; &lt;&lt; tt / dt &lt;&lt; &quot; ops ) and changed &quot; &lt;&lt; nsmA &lt;&lt; &quot; to &quot; &lt;&lt; nnsmA &lt;&lt; &quot; blocks&quot; &lt;&lt; std::endl;
                        mtx.spmm(transA,&amp;alpha,nrhs,order,B.data(),ldB,&amp;beta,C.data(),ldC); // caches warmup
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::tune_spmm (<b>rsb_real_t</b> * sfp, <b>rsb_int_t</b> * tnp, <b>rsb_int_t</b> maxr, <b>rsb_time_t</b> maxt, <b>rsb_trans_t</b> transA, const NT * alphap, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, const NT * betap, NT * Cp, <b>rsb_nnz_idx_t</b> ldC) [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_tune_spmm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p>Example snip from <b>examples/autotune.cpp</b>:</p>

<pre>                 tt = -rsb_time();
                        mtx.tune_spmm(&amp;sf,&amp;tn,maxr,tmax,transA,&amp;alpha,nrhs,order,B.data(),ldB,&amp;beta,C.data(),ldC);
                        tt += rsb_time();
                        auto nnsmA {mtx.blocks()};
                        std::cout &lt;&lt; &quot;Tuning took &quot; &lt;&lt; tt &lt;&lt; &quot; s ( &quot; &lt;&lt; tt / dt &lt;&lt; &quot; ops ) and changed &quot; &lt;&lt; nsmA &lt;&lt; &quot; to &quot; &lt;&lt; nnsmA &lt;&lt; &quot; blocks&quot; &lt;&lt; std::endl;
                        mtx.spmm(transA,&amp;alpha,nrhs,order,B.data(),ldB,&amp;beta,C.data(),ldC); // caches warmup
</pre>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::tune_spmm (<b>rsb_real_t</b> * sfp, <b>rsb_int_t</b> * tnp, <b>rsb_int_t</b> maxr, <b>rsb_time_t</b> maxt, <b>rsb_trans_t</b> transA, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, const NT beta, NT * Cp, <b>rsb_nnz_idx_t</b> ldC) [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Indirectly based on C function <b>rsb_tune_spmm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p>Example snip from <b>examples/autotune.cpp</b>:</p>

<pre>                       tt = -rsb_time();
                        mtx.tune_spmm(&amp;sf,&amp;tn,maxr,tmax,transA,&amp;alpha,nrhs,order,B.data(),ldB,&amp;beta,C.data(),ldC);
                        tt += rsb_time();
                        auto nnsmA {mtx.blocks()};
                        std::cout &lt;&lt; &quot;Tuning took &quot; &lt;&lt; tt &lt;&lt; &quot; s ( &quot; &lt;&lt; tt / dt &lt;&lt; &quot; ops ) and changed &quot; &lt;&lt; nsmA &lt;&lt; &quot; to &quot; &lt;&lt; nnsmA &lt;&lt; &quot; blocks&quot; &lt;&lt; std::endl;
                        mtx.spmm(transA,&amp;alpha,nrhs,order,B.data(),ldB,&amp;beta,C.data(),ldC); // caches warmup
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::tune_spmm_threads (<b>rsb_real_t</b> * sfp = RSBP_NULL<b>, </b><b>rsb_int_t</b><b> * tnp = RSBP_NULL</b><b>, </b><b>rsb_int_t</b><b> maxr = 0</b><b>, </b><b>rsb_time_t</b><b> maxt = 0</b><b>, </b><b>rsb_trans_t</b><b> transA = </b><b>RSB_TRANSPOSITION_N</b><b></b><b>, const NT * alphap = RSBP_NULL</b><b>, </b><b>rsb_coo_idx_t</b><b> nrhs = 1</b><b>, </b><b>rsb_flags_t</b><b> order = </b><b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b><b></b><b>, const NT * Bp = RSBP_NULL</b><b>, </b><b>rsb_nnz_idx_t</b><b> ldB = 0</b><b>, const NT * betap = RSBP_NULL</b><b>, NT * Cp = RSBP_NULL</b><b>, </b><b>rsb_nnz_idx_t</b><b> ldC = 0</b><b>) const [inline]</b><b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_tune_spmm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p>Example snip from <b>examples/autotune.cpp</b>:</p>

<pre>                      tt = -rsb_time();
                        mtx.tune_spmm(&amp;sf,&amp;tn,maxr,tmax,transA,&amp;alpha,nrhs,order,B.data(),ldB,&amp;beta,C.data(),ldC);
                        tt += rsb_time();
                        auto nnsmA {mtx.blocks()};
                        std::cout &lt;&lt; &quot;Tuning took &quot; &lt;&lt; tt &lt;&lt; &quot; s ( &quot; &lt;&lt; tt / dt &lt;&lt; &quot; ops ) and changed &quot; &lt;&lt; nsmA &lt;&lt; &quot; to &quot; &lt;&lt; nnsmA &lt;&lt; &quot; blocks&quot; &lt;&lt; std::endl;
                        mtx.spmm(transA,&amp;alpha,nrhs,order,B.data(),ldB,&amp;beta,C.data(),ldC); // caches warmup
</pre>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::tune_spsm (<b>rsb_real_t</b> * sfp, <b>rsb_int_t</b> * tnp, <b>rsb_int_t</b> maxr, <b>rsb_time_t</b> maxt, <b>rsb_trans_t</b> transA, const NT * alphap, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, const NT * betap, NT * Cp, <b>rsb_nnz_idx_t</b> ldC) [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_tune_spsm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::tune_spsm_threads (<b>rsb_real_t</b> * sfp = RSBP_NULL<b>, </b><b>rsb_int_t</b><b> * tnp = RSBP_NULL</b><b>, </b><b>rsb_int_t</b><b> maxr = 0</b><b>, </b><b>rsb_time_t</b><b> maxt = 0</b><b>, </b><b>rsb_trans_t</b><b> transA = </b><b>RSB_TRANSPOSITION_N</b><b></b><b>, const NT * alphap = RSBP_NULL</b><b>, </b><b>rsb_coo_idx_t</b><b> nrhs = 1</b><b>, </b><b>rsb_flags_t</b><b> order = </b><b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b><b></b><b>, const NT * Bp = RSBP_NULL</b><b>, </b><b>rsb_nnz_idx_t</b><b> ldB = 0</b><b>, const NT * betap = RSBP_NULL</b><b>, NT * Cp = RSBP_NULL</b><b>, </b><b>rsb_nnz_idx_t</b><b> ldC = 0</b><b>) const [inline]</b><b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_tune_spsm()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::upd_vals (enum <b>rsb_elopf_t</b> elop_flags, const NT &amp; omega) [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_upd_vals()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p>Example snip from <b>examples/bench.cpp</b>:</p>

<pre>    mtx.upd_vals(RSB_ELOPF_POW,nt_t{0.0}); // set matrix values to ones
</pre> <h3>template&lt;RSBP_Scalar_t NT&gt; <b>RSBP_RVT</b> Err_t <b>RsbMatrix</b>&lt; NT &gt;::upd_vals (enum <b>rsb_elopf_t</b> elop_flags, const NT * omegap) [inline]<b></b></h3>
<p><b>Note</b></p>
<p>Directly based on C function <b>rsb_mtx_upd_vals()</b> from &lt;<b>rsb.h</b>&gt;<b>.</b></p>
<p><b>Deprecated</b></p>
<p>This function overload is deprecated: use the corresponding overload without the C-style pointers-to-scalar, or request one if non existing yet.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for librsb from the source code.</p>
