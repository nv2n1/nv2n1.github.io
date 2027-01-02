---
title: "rsb.hpp(3)"
name: "rsb-hpp"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsb-hpp/"
description: "librsb – rsblib/rsb.hpp – Classes RsbLib and RsbMatrix provide native C++ access to librsb."
---

<p>librsb – rsblib/rsb.hpp - Classes <b>RsbLib</b><b> and </b>RsbMatrix<b> provide native C++ access to </b>librsb<b>.</b></p>  <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>class RsbLib Class initializing/finalizing librsb state.</p><h3>Macros</h3><pre><code>#define RSBP_DEPRECATED
Internal attribute specifier for deprecated member functions. #define RSBP_NODISCARD
Internal attribute. #define RSBP_WANT_REV 0
If this is defined to 1 before including &lt;rsb.hpp&gt;, rsb_err_t is the default return type. Otherwise the default is void. #define RSBP_RVT template &lt;typename Err_t=void&gt;
No return type. #define RSBP_MSLVRV 10201
Minimal supported librsb version (value of RSB_LIBRSB_VER, defined via rsb.h).</code></pre><h3>Enumerations</h3><p>enum RsbSym { IsGen = RSB_FLAG_NOFLAGS, IsHer = RSB_FLAG_HERMITIAN, IsSym = RSB_FLAG_SYMMETRIC, IsTri = RSB_FLAG_TRIANGULAR } enum RsbOp { Sum }</p><h3>Functions</h3><pre><code>RsbMatrix (rsb_coo_idx_t nrA, rsb_coo_idx_t ncA, const RsbSym sym=IsGen)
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
RsbMatrix (const RsbMatrix &amp;mtxA, const RsbMatrix &amp;mtxB, RsbOp op)</code></pre><h3>Variables</h3><p>rsb_mtx_t * mtxAp_ {RSBP_NULL} Represent a sparse matrix in RSB format by means of librsb.</p><h2>Detailed Description</h2>
<p>Classes <b>RsbLib</b><b> and </b>RsbMatrix<b> provide native C++ access to </b>librsb<b>.</b></p>
<p>Most of the librsb functionality is available via C++ classes <b>RsbLib</b><b> and </b>RsbMatrix<b>.</b> <br/> These classes are defined in header file &lt;<b>rsb.hpp</b>&gt;<b>, which wraps functionality of </b>librsb's<b> C interface </b>&lt;<b>rsb.h</b>&gt;<b>.</b> <br/> The RsbMatrix class can manipulate sparse matrices of several numerical types (same ones as librsb: <b>matrix_supported_numerical_types_section</b>). <br/> Before using RsbMatrix, the library must be initialized by having a <b>RsbLib</b><b> object.</b> <br/> To avoid problems when including this header, don't define preprocessor macros prefixed with RSB_ or RSBP_.</p>

<p>For a quick start, check out <b>examples/example.cpp</b> or other examples in its directory.</p>

<pre>/*
Copyright (C) 2020-2022 Michele Martone
This file is part of librsb.
librsb is free software; you can redistribute it and/or modify it
under the terms of the GNU Lesser General Public License as published
by the Free Software Foundation; either version 3 of the License, or
(at your option) any later version.
librsb is distributed in the hope that it will be useful, but WITHOUT
ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
FITNESS FOR A PARTICULAR PURPOSE.  See the GNU Lesser General Public
License for more details.
You should have received a copy of the GNU Lesser General Public
License along with librsb; see the file COPYING.
If not, see &lt;https://www.gnu.org/licenses/&gt;.
*/
/*!
 \ingroup rsb::examples
  @author Michele Martone
 @brief C++ example based on &lt;rsb.hpp&gt; using RsbMatrix.spmm().
 Using a a sblib does not differ conceptually much 
 Errors caught by ced and trigger an exception instead.
 Memory management of matrices and the library state itself follow the usual C++ RAII rules:
 the \c mtx object is freed first via RsbMatrix's destructor;
 then s finalized via RsbLib()'s destructor .
 \include example.cpp
 */
#include &lt;rsb.hpp&gt;
using namespace rsb;
#ifdef RSB_NUMERICAL_TYPE_DOUBLE
#if RSBP_WANT_CPP20
#include &lt;vector&gt;
#include &lt;array&gt;
/* If your compiler is C++20 compatible, the std::span-based interface is available like: */
auto main() -&gt; int {
  RsbLib rsblib;
  const rsb_nnz_idx_t nnzA { 7 };
  const rsb_coo_idx_t nrA { 6 }, ncA { 6 }, nrhs { 2 };
  const rsb_coo_idx_t IA [nnzA] {0,1,2,3,4,5,1};
  std::array&lt;rsb_coo_idx_t,7&gt; JA {0,1,2,3,4,5,0};
  std::vector&lt;double&gt; VA {1,1,1,1,1,1,2}, X(nrhs*ncA,1);
  std::vector&lt;double&gt; Y(nrhs*nrA,0);
  const double alpha {2}, beta {1};
  rsb_int_t tn {0};
  rsb_real_t sf {0}; // speedup factor (tune_spmm output)
  const rsb_flags_t order {RSB_FLAG_WANT_COLUMN_MAJOR_ORDER};
  // IA,JA,VA are respectively from a C array, std::vector, std::array;
  // here using the C++20's std::span interface:
  RsbMatrix&lt;double&gt; mtx(IA,JA,VA);
  mtx.file_save(); // rsb_file_mtx_save
  mtx.tune_spmm(sf,RSB_TRANSPOSITION_N,alpha,nrhs,order,X,beta,Y); // rsb_tune_spmm
  mtx.spmm(RSB_TRANSPOSITION_N,alpha,nrhs,order,X,beta,Y); // rsb_spmv
}
#else
#include &lt;vector&gt;
/* The pointer-based interface is available as well: */
auto main() -&gt; int {
  RsbLib rsblib;
  const rsb_nnz_idx_t nnzA { 7 };
  const rsb_coo_idx_t nrA { 6 }, ncA { 6 }, nrhs { 1 };
  const std::vector&lt;rsb_coo_idx_t&gt; IA {0,1,2,3,4,5,1}, JA {0,1,2,3,4,5,0};
  const std::vector&lt;double&gt; VA {1,1,1,1,1,1,2}, X(ncA,1);
  std::vector&lt;double&gt; Y(nrA,0);
  const double alpha {2}, beta {1};
  rsb_int_t tn {0};
  rsb_real_t sf {0}; // speedup factor (tune_spmm output)
  RsbMatrix&lt;double&gt; mtx(IA.data(),JA.data(),VA.data(),nnzA);
  mtx.file_save(nullptr); // rsb_file_mtx_save
  mtx.tune_spmm(&amp;sf,&amp;tn,0,0.0,RSB_TRANSPOSITION_N,alpha,nrhs,RSB_FLAG_WANT_COLUMN_MAJOR_ORDER,X.data(),ncA,beta,Y.data(),nrA); // rsb_tune_spmm
  mtx.spmv(RSB_TRANSPOSITION_N, alpha, X.data(), beta, Y.data()); // rsb_spmv
}
#endif
#else
auto main() { }
#endif</pre>
<p><b>Author</b></p>
<p>Michele Martone</p> <h2>Macro Definition Documentation</h2> <h3>#define RSBP_DEPRECATED</h3>
<p>Internal attribute specifier for deprecated member functions. Header-only (<b>rsb.hpp</b><b>) wrapper classes for librsb (http://librsb.sf.net).</b></p> <h3>#define RSBP_MSLVRV 10201</h3>
<p>Minimal supported librsb version (value of RSB_LIBRSB_VER, defined via <b>rsb.h</b>).</p> <h3>#define RSBP_NODISCARD</h3>
<p>Internal attribute.</p> <h3>#define RSBP_RVT template &lt;typename Err_t=void&gt;</h3>
<p>No return type.</p> <h3>#define RSBP_WANT_REV 0</h3>
<p>If this is defined to 1 before including &lt;<b>rsb.hpp</b>&gt;, <b>rsb_err_t</b> is the default return type. Otherwise the default is void.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>RsbOp</b></h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>Sum </i></b></dt> 

</dl> <h3>enum <b>RsbSym</b></h3>
<p>Matrix structure: either general, symmetric, hermitian, or triangular (also see <b>rsb_flags_t</b>).</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>IsGen </i></b></dt> 
<dd>General matrix, no triangle structure or symmetry assumed.</dd> 
<dt><b><i>IsHer </i></b></dt> 
<dd>Hermitian ( $ A == A^H $). Please pass only lower/upper triangle.</dd> 
<dt><b><i>IsSym </i></b></dt> 
<dd>Symmetric ( $ A == A^T $). Please pass only lower/upper triangle.</dd> 
<dt><b><i>IsTri </i></b></dt> 
<dd>Triangular (required for <b>spsv/</b> spsm).</dd>
</dl> <h2>Function Documentation</h2> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t _add (<b>rsb_coo_idx_t</b> i, <b>rsb_coo_idx_t</b> j, NT val)</h3>
<p><b>Deprecated</b></p>
<p>Use <b>set_val()</b> and <b>set_vals()</b> instead.</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t _close (void )</h3>
<p><b>Deprecated</b></p>
<p>Use <b>close()</b> instead.</p> <h3>size_t _get_index_storage_bytes (void ) const</h3>
<p>\rl_name_to_be_changed</p> <h3>size_t _get_storage_bytes (void ) const</h3>
<p>\rl_name_to_be_changed</p> <h3>rsb_string_t _info (void ) const</h3>
<p>\rl_name_to_be_changed</p> <h3>bool _is_complex (void ) const</h3>
<p>\rl_name_to_be_changed</p> <h3><b>rsb_blk_idx_t</b> blocks (void ) const</h3> <h3><b>RSBP_RVT</b> Err_t close (void )</h3>
<p>Terminate assembly of a previously started and populated matrix. <br/> Shall be called once.</p>

<p>sblib_asm_snip</p>

<p><b>See also</b></p>
<p>RsbMatrix::RsbMatrix(<b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, const <b>RsbSym</b> sym = <b>IsGen</b> ); sblib_based_on_pred <b>rsb_mtx_alloc_from_coo_end()</b> sblib_based_on_post</p> <h3><b>rsb_coo_idx_t</b> cols (void ) const</h3>
<p>sblib_dims_snip</p> <h3><b>RSBP_RVT</b> Err_t file_save (const <b>rsb_char_t</b> * filename = RSBP_NULL) const</h3>
<p>sblib_based_on_pred <b>rsb_file_mtx_save()</b> sblib_based_on_post</p>

<p>Example snip from <b>examples/misc.cpp</b>:</p>

<pre>    mtx.file_save(); // print to stdout
</pre> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t get_coo (<b>rsb_trans_t</b> transA, NT * VA, <b>rsb_coo_idx_t</b> * IA, <b>rsb_coo_idx_t</b> * JA, <b>rsb_flags_t</b> flags) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_coo()</b> sblib_based_on_post</p>

<p>\rl_no_transa \rl_deprecate</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t get_csr (<b>rsb_trans_t</b> transA, NT * VA, <b>rsb_coo_idx_t</b> * RP, <b>rsb_coo_idx_t</b> * JA, <b>rsb_flags_t</b> flags) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_csr()</b> sblib_based_on_post</p>

<p>\rl_no_transa \rl_deprecate</p> <h3><b>rsb_flags_t</b> get_flags_t (enum <b>rsb_mif_t</b> mif) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_info()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> Err_t get_info (enum <b>rsb_mif_t</b> miflags, void * minfop) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_info()</b> sblib_based_on_post</p> <h3><b>rsb_blk_idx_t</b> get_info_blk_t (enum <b>rsb_mif_t</b> mif) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_info()</b> sblib_based_on_post</p> <h3><b>rsb_coo_idx_t</b> get_info_coo_t (enum <b>rsb_mif_t</b> mif) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_info()</b> sblib_based_on_post</p> <h3><b>rsb_nnz_idx_t</b> get_info_nnz_t (enum <b>rsb_mif_t</b> mif) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_info()</b> sblib_based_on_post</p> <h3><b>rsb_flags_t</b> get_info_rsb_flags_t (enum <b>rsb_mif_t</b> mif) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_info()</b> sblib_based_on_post</p> <h3>size_t get_info_size_t (enum <b>rsb_mif_t</b> mif) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_info()</b> sblib_based_on_post</p> <h3>rsb_string_t get_info_str (const char * key) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_info_str()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> Err_t get_nrm (NT * Np, enum <b>rsb_extff_t</b> flags) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_nrm()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t get_rows_sparse (<b>rsb_trans_t</b> transA, const NT * alphap, NT * VA, <b>rsb_coo_idx_t</b> * IA, <b>rsb_coo_idx_t</b> * JA, <b>rsb_coo_idx_t</b> frA, <b>rsb_coo_idx_t</b> lrA, <b>rsb_nnz_idx_t</b> * rnzp, <b>rsb_flags_t</b> flags) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_rows_sparse()</b> sblib_based_on_post</p>

<p>\rl_deprecate</p> <h3><b>rsb_type_t</b> get_type_t (enum <b>rsb_mif_t</b> mif) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_info()</b> sblib_based_on_post</p> <h3>NT get_val (const <b>rsb_coo_idx_t</b> i, const <b>rsb_coo_idx_t</b> j, <b>rsb_flags_t</b> flags = <b>RSB_FLAG_NOFLAGS</b><b>) const</b></h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_vals()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> Err_t get_vals (NT * VA, const <b>rsb_coo_idx_t</b> * IA, const <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnz, <b>rsb_flags_t</b> flags) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_vals()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> Err_t get_vec (NT * Dp, enum <b>rsb_extff_t</b> flags) const</h3>
<p>sblib_based_on_pred <b>rsb_mtx_get_vec()</b> sblib_based_on_post</p> <h3><b>rsb_nnz_idx_t</b> nnz (void ) const</h3> <h3>NT normInf (void ) const</h3> <h3>NT normOne (void ) const</h3> <h3>bool operator!= (const <b>RsbMatrix</b> &amp; B_Rsb) const</h3>
<p>sblib__cmp_snip</p>

<p><b>See also</b></p>
<p>RsbMatrix::operator==(const RsbMatrix &amp; B_Rsb) const;</p> <h3><b>RsbMatrix</b> &amp; operator= (const <b>RsbMatrix</b> &amp; A_Rsb)</h3>
<p>A copy constructor. Will clone the input matrix contents.</p> <h3>bool operator== (const <b>RsbMatrix</b> &amp; B_Rsb) const</h3>
<p>Deep comparison: compare if the two matrices have same dimensions, nonzeroes count, nonzeroes pattern and value. Meant for very sporadic use. Inefficient: it can involve matrices copying.</p>

<p>sblib__cmp_snip</p> <h3><b>RSBP_RVT</b> Err_t rndr (const <b>rsb_char_t</b> * filename = RSBP_NULL, <b>rsb_coo_idx_t</b> pmWidth = 512, <b>rsb_coo_idx_t</b> pmHeight = 512, <b>rsb_marf_t</b> rflags = <b>RSB_MARF_EPS</b><b>) const</b></h3>
<p>sblib_based_on_pred <b>rsb_mtx_rndr()</b> sblib_based_on_post</p>

<p>sblib_rndr_snip</p> <h3><b>rsb_coo_idx_t</b> rows (void ) const</h3>
<p>sblib_dims_snip</p> <h3><b>rsb_flags_t</b> rsbflags (void ) const</h3> <h3>RsbMatrix (const <b>rsb_char_t</b> * filename, const <b>RsbSym</b> sym = <b>IsGen</b><b>)</b></h3>
<p>Assemble a sparse matrix given filename input. <br/> sblib_based_on_pred <b>rsb_file_mtx_load()</b> sblib_based_on_post</p> <h3>RsbMatrix (const <b>rsb_coo_idx_t</b> * IA, const <b>rsb_coo_idx_t</b> * JA, const NT * VA, <b>rsb_nnz_idx_t</b> nnzA, const <b>rsb_flags_t</b> flagsA = <b>RSB_FLAG_NOFLAGS</b><b>)</b></h3>
<p>Assemble a sparse matrix given COO input. <br/> sblib__asm_coo_snip <br/> sblib_based_on_pred <b>rsb_mtx_alloc_from_coo_const()</b> sblib_based_on_post</p> <h3>RsbMatrix (const RsbMatrix &amp; A_Rsb, bool do_trans = false, <b>rsb_flags_t</b> flagsA = <b>RSB_FLAG_NOFLAGS</b><b>)</b></h3>
<p>Copy a sparse matrix given example input. <br/> Can either clone it, or transpose it or change flags (structure) in the process.</p> <h3>RsbMatrix (const RsbMatrix &amp; mtxA, const RsbMatrix &amp; mtxB, <b>RsbOp</b> op)</h3> <h3>RsbMatrix (<b>rsb_coo_idx_t</b> nrA, const <b>rsb_coo_idx_t</b> * RP, const <b>rsb_coo_idx_t</b> * JA, const NT * VA, const <b>RsbSym</b> sym = <b>IsGen</b><b>)</b></h3>
<p>Assemble a sparse matrix given CSR input. <br/> sblib_based_on_pred <b>rsb_mtx_alloc_from_csr_const()</b> sblib_based_on_post</p> <h3>RsbMatrix (<b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, const <b>RsbSym</b> sym = <b>IsGen</b><b>)</b></h3>
<p>Begin assembling a sparse matrix of given dimensions and type. <br/> Then you can use <b>set_val()</b> or <b>set_vals()</b> repeatedly to populate the matrix. <br/> After populating the matrix, use <b>close()</b> to terminate its assembly. <br/> sblib_asm_snip</p>

<p>sblib_based_on_pred <b>rsb_mtx_alloc_from_coo_begin()</b> sblib_based_on_post</p> <h3>RsbMatrix (<b>rsb_trans_t</b> transA, NT alpha, const RsbMatrix &amp; mtxA, <b>rsb_trans_t</b> transB, NT beta, const RsbMatrix &amp; mtxB, <b>RsbOp</b> op)</h3>
<p>sblib_based_on_pred <b>rsb_sppsp()</b> sblib_based_on_post</p> <h3>RsbMatrix (RsbMatrix &amp;&amp; other)</h3>
<p>Move constructor. <br/> The moved matrix object will be invalid afterwards. <br/> Example snip from <b>examples/misc.cpp</b>:</p>

<pre>  assert( mtx1.nnz() == nnzA );
  RsbMatrix&lt;double&gt; mtx3 { std::move(mtx1) };
  assert( mtx3.nnz() == nnzA );
</pre> <h3><b>rsb_type_t</b> rsbtype (void ) const</h3>
<p>sblib_rsbtype_snip</p> <h3><b>RSBP_RVT</b> Err_t set_val (const NT val, const <b>rsb_coo_idx_t</b> i, const <b>rsb_coo_idx_t</b> j, <b>rsb_flags_t</b> flags = <b>RSB_FLAG_NOFLAGS</b><b>)</b></h3>
<p>sblib_based_on_pred <b>rsb_mtx_set_vals()</b> sblib_based_on_post</p>

<p>sblib_asm_snip</p>

<p><b>See also</b></p>
<p><b>set_vals()</b>.</p> <h3><b>RSBP_RVT</b> Err_t set_vals (const NT * VA, const <b>rsb_coo_idx_t</b> * IA, const <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnz, <b>rsb_flags_t</b> flags)</h3>
<p>Add a single entry during the assembly of a matrix created empty. <br/> Use <b>close()</b> to terminate matrix assembly.</p>

<p>sblib_asm_snip</p>

<p>sblib_based_on_pred <b>rsb_mtx_set_vals()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t spmm (<b>rsb_trans_t</b> transA, const NT * alphap, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, const NT * betap, NT * Cp, <b>rsb_nnz_idx_t</b> ldC) const</h3>
<p>sblib_based_on_pred <b>rsb_spmm()</b> sblib_based_on_post \rl_deprecate</p> <h3><b>RSBP_RVT</b> Err_t spmm (<b>rsb_trans_t</b> transA, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, const NT beta, NT * Cp) const</h3>
<p>sblib_based_on_prei <b>rsb_spmm()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> Err_t spmm (<b>rsb_trans_t</b> transA, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, const NT beta, NT * Cp, <b>rsb_nnz_idx_t</b> ldC) const</h3>
<p>sblib_spmm_snip</p>

<p>sblib_based_on_prei <b>rsb_spmm()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> Err_t spmv (NT * y, const NT * x, bool do_trans = false) const</h3>
<p>sblib_based_on_prei <b>rsb_spmv()</b> sblib_based_on_post</p>

<p>sblib_spmv_snip</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t spmv (<b>rsb_trans_t</b> transA, const NT * alphap, const NT * Xp, <b>rsb_coo_idx_t</b> incX, const NT * betap, NT * Yp, <b>rsb_coo_idx_t</b> incY) const</h3>
<p>sblib_based_on_pred <b>rsb_spmv()</b> sblib_based_on_post \rl_deprecate</p> <h3><b>RSBP_RVT</b> Err_t spmv (<b>rsb_trans_t</b> transA, const NT alpha, const NT * Xp, const NT beta, NT * Yp) const</h3>
<p>sblib_based_on_prei <b>rsb_spmv()</b> sblib_based_on_post</p>

<p>sblib_spmv_snip</p> <h3><b>RSBP_RVT</b> Err_t spmv (<b>rsb_trans_t</b> transA, const NT alpha, const NT * Xp, <b>rsb_coo_idx_t</b> incX, const NT beta, NT * Yp, <b>rsb_coo_idx_t</b> incY) const</h3>
<p>sblib_based_on_prei <b>rsb_spmv()</b> sblib_based_on_post</p>

<p>sblib_spmv_snip</p> <h3><b>RSBP_RVT</b> Err_t spsm (NT * y, const NT * x, <b>rsb_coo_idx_t</b> nrhs, bool do_trans = false) const</h3>
<p>sblib_based_on_prei <b>rsb_spsm()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> Err_t spsm (NT * y, <b>rsb_coo_idx_t</b> nrhs, bool do_trans = false) const</h3>
<p>sblib_based_on_prei <b>rsb_spsm()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t spsm (<b>rsb_trans_t</b> transT, const NT * alphap, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * betap, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, NT * Cp, <b>rsb_nnz_idx_t</b> ldC) const</h3>
<p>sblib_based_on_pred <b>rsb_spsm()</b> sblib_based_on_post \rl_deprecate</p> <h3><b>RSBP_RVT</b> Err_t spsm (<b>rsb_trans_t</b> transT, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, const NT * Bp, NT * Cp) const</h3>
<p>sblib_based_on_prei <b>rsb_spsm()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> Err_t spsm (<b>rsb_trans_t</b> transT, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT beta, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, NT * Cp, <b>rsb_nnz_idx_t</b> ldC) const</h3>
<p>sblib_based_on_prei <b>rsb_spsm()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> Err_t spsv (NT * y, bool do_trans = false) const</h3>
<p>sblib_based_on_prei <b>rsb_spsv()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> Err_t spsv (NT * y, const NT * x, bool do_trans = false) const</h3>
<p>sblib_based_on_prei <b>rsb_spsv()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t spsv (<b>rsb_trans_t</b> transT, const NT * alphap, const NT * Xp, <b>rsb_coo_idx_t</b> incX, NT * Yp, <b>rsb_coo_idx_t</b> incY) const</h3>
<p>sblib_based_on_pred <b>rsb_spsv()</b> sblib_based_on_post \rl_deprecate</p> <h3><b>RSBP_RVT</b> Err_t spsv (<b>rsb_trans_t</b> transT, const NT alpha, const NT * Xp, NT * Yp) const</h3>
<p>sblib_based_on_prei <b>rsb_spsv()</b> sblib_based_on_post</p> <h3><b>RSBP_RVT</b> Err_t tune_spmm (<b>rsb_real_t</b> &amp; sf, <b>rsb_trans_t</b> transA, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, const NT beta, NT * Cp)</h3>
<p>sblib_based_on_prei <b>rsb_tune_spmm()</b> sblib_based_on_post</p>

<p>sblib_autotune_snip</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t tune_spmm (<b>rsb_real_t</b> * sfp, <b>rsb_int_t</b> * tnp, <b>rsb_int_t</b> maxr, <b>rsb_time_t</b> maxt, <b>rsb_trans_t</b> transA, const NT * alphap, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, const NT * betap, NT * Cp, <b>rsb_nnz_idx_t</b> ldC)</h3>
<p>sblib_based_on_pred <b>rsb_tune_spmm()</b> sblib_based_on_post</p>

<p>sblib_autotune_snip</p>

<p>\rl_deprecate</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t tune_spmm (<b>rsb_real_t</b> * sfp, <b>rsb_int_t</b> * tnp, <b>rsb_int_t</b> maxr, <b>rsb_time_t</b> maxt, <b>rsb_trans_t</b> transA, const NT alpha, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, const NT beta, NT * Cp, <b>rsb_nnz_idx_t</b> ldC)</h3>
<p>sblib_based_on_prei <b>rsb_tune_spmm()</b> sblib_based_on_post</p>

<p>sblib_autotune_snip</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t tune_spmm_threads (<b>rsb_real_t</b> * sfp = RSBP_NULL, <b>rsb_int_t</b> * tnp = RSBP_NULL, <b>rsb_int_t</b> maxr = 0, <b>rsb_time_t</b> maxt = 0, <b>rsb_trans_t</b> transA = <b>RSB_TRANSPOSITION_N</b><b>, const NT * alphap = </b>RSBP_NULL<b>, </b><b>rsb_coo_idx_t</b><b> nrhs = </b>1<b>, </b><b>rsb_flags_t</b><b> order = </b><b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b><b>, const NT * Bp = </b>RSBP_NULL<b>, </b><b>rsb_nnz_idx_t</b><b> ldB = </b>0<b>, const NT * betap = </b>RSBP_NULL<b>, NT * Cp = </b>RSBP_NULL<b>, </b><b>rsb_nnz_idx_t</b><b> ldC = </b>0<b>) const</b></h3>
<p>sblib_based_on_pred <b>rsb_tune_spmm()</b> sblib_based_on_post</p>

<p>sblib_autotune_snip \rl_deprecate</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t tune_spsm (<b>rsb_real_t</b> * sfp, <b>rsb_int_t</b> * tnp, <b>rsb_int_t</b> maxr, <b>rsb_time_t</b> maxt, <b>rsb_trans_t</b> transA, const NT * alphap, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const NT * Bp, <b>rsb_nnz_idx_t</b> ldB, const NT * betap, NT * Cp, <b>rsb_nnz_idx_t</b> ldC)</h3>
<p>sblib_based_on_pred <b>rsb_tune_spsm()</b> sblib_based_on_post</p>

<p>\rl_deprecate</p> <h3><b>RSBP_RVT</b> <b>RSBP_DEPRECATED</b> Err_t tune_spsm_threads (<b>rsb_real_t</b> * sfp = RSBP_NULL, <b>rsb_int_t</b> * tnp = RSBP_NULL, <b>rsb_int_t</b> maxr = 0, <b>rsb_time_t</b> maxt = 0, <b>rsb_trans_t</b> transA = <b>RSB_TRANSPOSITION_N</b><b>, const NT * alphap = </b>RSBP_NULL<b>, </b><b>rsb_coo_idx_t</b><b> nrhs = </b>1<b>, </b><b>rsb_flags_t</b><b> order = </b><b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b><b>, const NT * Bp = </b>RSBP_NULL<b>, </b><b>rsb_nnz_idx_t</b><b> ldB = </b>0<b>, const NT * betap = </b>RSBP_NULL<b>, NT * Cp = </b>RSBP_NULL<b>, </b><b>rsb_nnz_idx_t</b><b> ldC = </b>0<b>) const</b></h3>
<p>sblib_based_on_pred <b>rsb_tune_spsm()</b> sblib_based_on_post</p>

<p>\rl_deprecate</p> <h3><b>RSBP_RVT</b> Err_t upd_vals (enum <b>rsb_elopf_t</b> elop_flags, const NT &amp; omega)</h3>
<p>sblib_based_on_pred <b>rsb_mtx_upd_vals()</b> sblib_based_on_post</p>

<p>sblib_upd_vals_snip</p> <h3><b>RSBP_RVT</b> Err_t upd_vals (enum <b>rsb_elopf_t</b> elop_flags, const NT * omegap)</h3>
<p>sblib_based_on_pred <b>rsb_mtx_upd_vals()</b> sblib_based_on_post</p>

<p>\rl_deprecate</p> <h3>~<b>RsbMatrix</b> (void )</h3>
<p>Destructor. <br/> Frees matrix object memory. <br/> sblib_based_on_pred <b>rsb_mtx_free()</b> sblib_based_on_post</p> <h2>Variable Documentation</h2> <h3>rsb_mtx_t* mtxAp_ {RSBP_NULL}</h3>
<p>Represent a sparse matrix in RSB format by means of librsb. Manage construction, destruction, and std::move of numerical matrices. <br/> Most of the member functions here translate directly to a single function call to librsb (<b>rsb.h</b><b>), and pass the parameters as they are, so the error checking is done by </b>librsb<b>.</b> <br/> While most of librsb C functions use void* pointers instead of numerical data, RsbMatrix is templated by a type parameter. This introduces type safety at compile time.</p>

<p>Users of member functions can choose among several overloads. So in additional to the more direct overloads passing e.g. $ alpha $ and $ beta $ by reference, here a user can pass them by value.</p>

<p><b>Parameters</b></p>
<p><i>NT</i> the numerical type, at least for the four canonical ones (float, double, std::complex&lt;float&gt;, std::complex&lt;double&gt;); see <b>matrix_supported_numerical_types_section</b> and <b>rsb_type_t</b> for more.</p>
<p><b>Note</b></p>
<p>Default error propagation is by exception throw for all constructors and most member functions.
<br/>
Functions declared to return Err_t can be specialized in <b>rsb_err_t</b> so not to throw exceptions, but to return an error code instead.
<br/>
Exceptions thrown by member functions (not constructors) can be deactivated at build time by defining <b>RSBP_NOTHROW</b> before including &lt;<b>rsb.hpp</b>&gt;<b>.</b></p>
<p>One may turn on return error value as default at build time by defining <b>RSBP_WANT_REV=1</b> .</p> <p><b>Warning</b></p>
<p>The error model is work in progress and subject to change.</p>
<p><b>Todo</b></p>
<p>While the <b>rsb.h</b><b> interface is stable, the </b><b>rsb.hpp</b><b> interface is neither stable, nor complete: early users' feedback is very welcome.</b>
<br/>
Shall all $ alpha $ and $ beta $ be passed by values only? This is natural and fits C++. But <b>rsb_tune_spmm()</b> / <b>rsb_tune_spsm()</b> have more parameters with a nullptr-like `default' value: how to deal with them in RsbMatrix::tune_spmm() / RsbMatrix::tune_spsm() without introducing too many special cases ?
<br/>
Similarly for the consistency of RsbMatrix::get_flags_t(), RsbMatrix::get_type_t(), RsbMatrix::get_info_coo_t(), and similar: shall they throw an exception if given a flag not matching the return type ?
<br/>
Or maybe keeping only RsbMatrix::get_info(), with per-type reference overloads ?
<br/>
Furthermore: if working under C++20, shall sblib avoid pointer-based interfaces completely (using std::span only)? */ template&lt;RSBP_Scalar_t NT&gt; class RsbMatrix { private:</p>
<p>/* RSBP_TESTING_ONLY</p> <h2>Author</h2>
<p>librsb was written by Michele Martone; this documentation has been generated by Doxygen.</p> <h2>SEE ALSO</h2>
<p><b>rsb-examples</b> <b>rsb-spblas.h</b> <b>rsb.h</b> <b>rsb.hpp</b></p>
