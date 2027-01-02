---
title: "rsb.h(3)"
name: "rsb-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsb-h/"
description: "librsb – rsb.h – The librsb library interface (rsb.h, optional ones rsb.hpp and rsb.F90)"
---

<p>librsb – rsb.h - The librsb library interface (rsb.h, optional ones rsb.hpp and rsb.F90)</p> <h2>DESCRIPTION</h2><p> - <br/> The reference documentation of the brary comes in both HTML and Unix man pages formats. <br/> The following sections/man pages are available: <b>The librsb library interface (rsb.h, optional ones rsb.hpp and rsb.F90)</b> ; <b>The Sparse BLAS interface to librsb (blas_sparse.h, rsb_blas_sparse.F90)</b> ; <b>Example programs and code</b>.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define RSB_SIZEOF(TYPE)</code></pre><h3>Enumerations</h3><p>enum rsb_opt_t { RSB_IO_WANT_VERBOSE_INIT =0x000001, RSB_IO_WANT_VERBOSE_EXIT =0x000002, RSB_IO_WANT_OUTPUT_STREAM =0x000003, RSB_IO_WANT_SORT_METHOD =0x000004, RSB_IO_WANT_CACHE_BLOCKING_METHOD =0x000005, RSB_IO_WANT_SUBDIVISION_MULTIPLIER =0x000006, RSB_IO_WANT_VERBOSE_ERRORS =0x000007, RSB_IO_WANT_BOUNDED_BOX_COMPUTATION =0x000008, RSB_IO_WANT_EXECUTING_THREADS =0x000009, RSB_IO_WANT_EXTRA_VERBOSE_INTERFACE =0x000010, RSB_IO_WANT_MEMORY_HIERARCHY_INFO_STRING =0x000011, RSB_IO_WANT_IS_INITIALIZED_MARKER =0x000012, RSB_IO_WANT_MEM_ALLOC_CNT =0x000013, RSB_IO_WANT_MEM_ALLOC_TOT =0x000014, RSB_IO_WANT_LEAF_LEVEL_MULTIVEC =0x000015, RSB_IO_WANT_MAX_MEMORY_ALLOCATIONS =0x000016, RSB_IO_WANT_MAX_MEMORY_ALLOCATED =0x000017, RSB_IO_WANT_LIBRSB_ETIME =0x000018, RSB_IO_WANT_VERBOSE_TUNING =0x000019 } library option values for e_lib_init_funcs. enum rsb_extff_t { RSB_EXTF_NORM_ONE =0x00001001, RSB_EXTF_NORM_TWO =0x00001002, RSB_EXTF_NORM_INF =0x00001003, RSB_EXTF_SUMS_ROW =0x00001004, RSB_EXTF_SUMS_COL =0x00001005, RSB_EXTF_ASUMS_ROW =0x00001006, RSB_EXTF_ASUMS_COL =0x00001007, RSB_EXTF_DIAG =0x00000004 } Extraction filter flags, to be used with rsb_mtx_get_nrm()/rsb_mtx_get_vec(). enum rsb_mif_t { RSB_MIF_INDEX_STORAGE_IN_BYTES__TO__SIZE_T =0x00000001, RSB_MIF_INDEX_STORAGE_IN_BYTES_PER_NNZ__TO__RSB_REAL_T =0x00000002, RSB_MIF_MATRIX_ROWS__TO__RSB_COO_INDEX_T =0x00000004, RSB_MIF_MATRIX_COLS__TO__RSB_COO_INDEX_T =0x00000008, RSB_MIF_MATRIX_NNZ__TO__RSB_NNZ_INDEX_T =0x00000010, RSB_MIF_TOTAL_SIZE__TO__SIZE_T =0x00000020, RSB_MIF_MATRIX_FLAGS__TO__RSB_FLAGS_T =0x00000040, RSB_MIF_MATRIX_TYPECODE__TO__RSB_TYPE_T =0x00000080, RSB_MIF_MATRIX_INFO__TO__CHAR_P =0x00000100, RSB_MIF_LEAVES_COUNT__TO__RSB_BLK_INDEX_T =0x00000200 } Flags for getting matrix information via rsb_mtx_get_info()/rsb_mtx_get_info_str(). enum rsb_elopf_t { RSB_ELOPF_MUL =0x00000001, RSB_ELOPF_DIV =0x00000002, RSB_ELOPF_POW =0x00000004, RSB_ELOPF_NEG =0x00000008, RSB_ELOPF_SCALE_ROWS =0x00000010, RSB_ELOPF_SCALE_COLS =0x00000020, RSB_ELOPF_SCALE_ROWS_REAL =0x00000040, RSB_ELOPF_SCALE_COLS_REAL =0x00000080 } Flags for specifying a particular elemental/row-wise operation with rsb_mtx_upd_vals().</p><h3>Functions</h3><pre><code>rsb_err_t rsb_lib_init (struct rsb_initopts *iop)
rsb_err_t rsb_lib_set_opt (enum rsb_opt_t iof, const void *iop)
rsb_err_t rsb_lib_get_opt (enum rsb_opt_t iof, void *iop)
rsb_err_t rsb_lib_set_opt_str (const rsb_char_t *opnp, const rsb_char_t *opvp)
rsb_err_t rsb_lib_reinit (struct rsb_initopts *iop)
rsb_err_t rsb_lib_exit (struct rsb_initopts *iop)
struct rsb_mtx_t * rsb_mtx_alloc_from_coo_const (const void *VA, const rsb_coo_idx_t *IA, const rsb_coo_idx_t *JA, rsb_nnz_idx_t nnzA, rsb_type_t typecode, rsb_coo_idx_t nrA, rsb_coo_idx_t ncA, rsb_blk_idx_t brA, rsb_blk_idx_t bcA, rsb_flags_t flagsA, rsb_err_t *errvalp)
struct rsb_mtx_t * rsb_mtx_alloc_from_coo_inplace (void *VA, rsb_coo_idx_t *IA, rsb_coo_idx_t *JA, rsb_nnz_idx_t nnzA, rsb_type_t typecode, rsb_coo_idx_t nrA, rsb_coo_idx_t ncA, rsb_blk_idx_t brA, rsb_blk_idx_t bcA, rsb_flags_t flagsA, rsb_err_t *errvalp)
struct rsb_mtx_t * rsb_mtx_free (struct rsb_mtx_t *mtxAp)
rsb_err_t rsb_mtx_clone (struct rsb_mtx_t **mtxBpp, rsb_type_t typecode, rsb_trans_t transA, const void *alphap, const struct rsb_mtx_t *mtxAp, rsb_flags_t flags)
rsb_err_t rsb_spmv (rsb_trans_t transA, const void *alphap, const struct rsb_mtx_t *mtxAp, const void *Xp, rsb_coo_idx_t incX, const void *betap, void *Yp, rsb_coo_idx_t incY)
rsb_err_t rsb_spsv (rsb_trans_t transT, const void *alphap, const struct rsb_mtx_t *mtxTp, const void *Xp, rsb_coo_idx_t incX, void *Yp, rsb_coo_idx_t incY)
rsb_err_t rsb_spsm (rsb_trans_t transT, const void *alphap, const struct rsb_mtx_t *mtxTp, rsb_coo_idx_t nrhs, rsb_flags_t order, const void *betap, const void *Bp, rsb_nnz_idx_t ldB, void *Cp, rsb_nnz_idx_t ldC)
rsb_err_t rsb_coo_sort (void *VA, rsb_coo_idx_t *IA, rsb_coo_idx_t *JA, rsb_nnz_idx_t nnzA, rsb_coo_idx_t nrA, rsb_coo_idx_t ncA, rsb_type_t typecode, rsb_flags_t flagsA)
rsb_err_t rsb_coo_cleanup (rsb_coo_idx_t *nnzp, void *VA, rsb_coo_idx_t *IA, rsb_coo_idx_t *JA, rsb_nnz_idx_t nnzA, rsb_coo_idx_t nrA, rsb_coo_idx_t ncA, rsb_type_t typecode, rsb_flags_t flagsA)
rsb_err_t rsb_file_mtx_get_dims (const char *filename, rsb_coo_idx_t *nrp, rsb_coo_idx_t *ncp, rsb_coo_idx_t *nzp, rsb_flags_t *flagsp)
rsb_err_t rsb_perror (void *stream, rsb_err_t errval)
rsb_err_t rsb_strerror_r (rsb_err_t errval, rsb_char_t *buf, size_t buflen)
rsb_err_t rsb_mtx_upd_vals (struct rsb_mtx_t *mtxAp, enum rsb_elopf_t elop_flags, const void *omegap)
rsb_err_t rsb_mtx_set_vals (struct rsb_mtx_t *mtxAp, const void *VA, const rsb_coo_idx_t *IA, const rsb_coo_idx_t *JA, rsb_nnz_idx_t nnz, rsb_flags_t flags)
rsb_err_t rsb_mtx_get_vals (const struct rsb_mtx_t *mtxAp, void *VA, const rsb_coo_idx_t *IA, const rsb_coo_idx_t *JA, rsb_nnz_idx_t nnz, rsb_flags_t flags)
rsb_err_t rsb_file_mtx_save (const struct rsb_mtx_t *mtxAp, const rsb_char_t *filename)
rsb_err_t rsb_file_vec_save (const rsb_char_t *filename, rsb_type_t typecode, const void *Yp, rsb_coo_idx_t yvl)
rsb_err_t rsb_file_vec_load (const rsb_char_t *filename, rsb_type_t typecode, void *Yp, rsb_coo_idx_t *yvlp)
struct rsb_mtx_t * rsb_file_mtx_load (const rsb_char_t *filename, rsb_flags_t flagsA, rsb_type_t typecode, rsb_err_t *errvalp)
struct rsb_mtx_t * rsb_sppsp (rsb_type_t typecode, rsb_trans_t transA, const void *alphap, const struct rsb_mtx_t *mtxAp, rsb_trans_t transB, const void *betap, const struct rsb_mtx_t *mtxBp, rsb_err_t *errvalp)
struct rsb_mtx_t * rsb_spmsp (rsb_type_t typecode, rsb_trans_t transA, const void *alphap, const struct rsb_mtx_t *mtxAp, rsb_trans_t transB, const void *betap, const struct rsb_mtx_t *mtxBp, rsb_err_t *errvalp)
rsb_err_t rsb_mtx_add_to_dense (const void *alphap, const struct rsb_mtx_t *mtxAp, rsb_nnz_idx_t ldB, rsb_nnz_idx_t nrB, rsb_nnz_idx_t ncB, rsb_bool_t rowmajorB, void *Bp)
rsb_trans_t rsb_psblas_trans_to_rsb_trans (const char psbtrans)
struct rsb_mtx_t * rsb_mtx_alloc_from_csr_const (const void *VA, const rsb_coo_idx_t *RP, const rsb_coo_idx_t *JA, rsb_nnz_idx_t nnzA, rsb_type_t typecode, rsb_coo_idx_t nrA, rsb_coo_idx_t ncA, rsb_blk_idx_t brA, rsb_blk_idx_t bcA, rsb_flags_t flagsA, rsb_err_t *errvalp)
struct rsb_mtx_t * rsb_mtx_alloc_from_csc_const (const void *VA, const rsb_coo_idx_t *IA, const rsb_coo_idx_t *CP, rsb_nnz_idx_t nnzA, rsb_type_t typecode, rsb_coo_idx_t nrA, rsb_coo_idx_t ncA, rsb_blk_idx_t brA, rsb_blk_idx_t bcA, rsb_flags_t flagsA, rsb_err_t *errvalp)
struct rsb_mtx_t * rsb_mtx_alloc_from_csr_inplace (void *VA, rsb_nnz_idx_t *RP, rsb_coo_idx_t *JA, rsb_nnz_idx_t nnzA, rsb_type_t typecode, rsb_coo_idx_t nrA, rsb_coo_idx_t ncA, rsb_blk_idx_t brA, rsb_blk_idx_t bcA, rsb_flags_t flagsA, rsb_err_t *errvalp)
rsb_err_t rsb_mtx_switch_to_csr (struct rsb_mtx_t *mtxAp, void **VAp, rsb_coo_idx_t **IAp, rsb_coo_idx_t **JAp, rsb_flags_t flags)
rsb_err_t rsb_mtx_get_coo (const struct rsb_mtx_t *mtxAp, void *VA, rsb_coo_idx_t *IA, rsb_coo_idx_t *JA, rsb_flags_t flags)
rsb_err_t rsb_mtx_get_csr (rsb_type_t typecode, const struct rsb_mtx_t *mtxAp, void *VA, rsb_nnz_idx_t *RP, rsb_coo_idx_t *JA, rsb_flags_t flags)
rsb_err_t rsb_mtx_get_rows_sparse (rsb_trans_t transA, const void *alphap, const struct rsb_mtx_t *mtxAp, void *VA, rsb_coo_idx_t *IA, rsb_coo_idx_t *JA, rsb_coo_idx_t frA, rsb_coo_idx_t lrA, rsb_nnz_idx_t *rnzp, rsb_flags_t flags)
rsb_err_t rsb_mtx_get_coo_block (const struct rsb_mtx_t *mtxAp, void *VA, rsb_coo_idx_t *IA, rsb_coo_idx_t *JA, rsb_coo_idx_t frA, rsb_coo_idx_t lrA, rsb_coo_idx_t fcA, rsb_coo_idx_t lcA, const rsb_coo_idx_t *IREN, const rsb_coo_idx_t *JREN, rsb_nnz_idx_t *rnzp, rsb_flags_t flags)
rsb_err_t rsb_spmm (rsb_trans_t transA, const void *alphap, const struct rsb_mtx_t *mtxAp, rsb_coo_idx_t nrhs, rsb_flags_t order, const void *Bp, rsb_nnz_idx_t ldB, const void *betap, void *Cp, rsb_nnz_idx_t ldC)
rsb_err_t rsb_spmsp_to_dense (rsb_type_t typecode, rsb_trans_t transA, const void *alphap, const struct rsb_mtx_t *mtxAp, rsb_trans_t transB, const void *betap, const struct rsb_mtx_t *mtxBp, rsb_nnz_idx_t ldC, rsb_nnz_idx_t nrC, rsb_nnz_idx_t ncC, rsb_bool_t rowmajorC, void *Cp)
rsb_err_t rsb_mtx_rndr (const char *filename, const struct rsb_mtx_t *mtxAp, rsb_coo_idx_t pmWidth, rsb_coo_idx_t pmHeight, rsb_marf_t rflags)
rsb_err_t rsb_file_mtx_rndr (void *pmp, const char *filename, rsb_coo_idx_t pmlWidth, rsb_coo_idx_t pmWidth, rsb_coo_idx_t pmHeight, rsb_marf_t rflags)
rsb_err_t rsb_mtx_switch_to_coo (struct rsb_mtx_t *mtxAp, void **VAp, rsb_coo_idx_t **IAp, rsb_coo_idx_t **JAp, rsb_flags_t flags)
rsb_err_t rsb_mtx_get_prec (void *opdp, const struct rsb_mtx_t *mtxAp, rsb_precf_t prec_flags, const void *ipdp)
rsb_err_t rsb_mtx_get_info (const struct rsb_mtx_t *mtxAp, enum rsb_mif_t miflags, void *minfop)
rsb_err_t rsb_mtx_get_info_str (const struct rsb_mtx_t *mtxAp, const rsb_char_t *mis, void *minfop, size_t buflen)
rsb_err_t rsb_mtx_get_nrm (const struct rsb_mtx_t *mtxAp, void *Np, enum rsb_extff_t flags)
rsb_err_t rsb_mtx_get_vec (const struct rsb_mtx_t *mtxAp, void *Dp, enum rsb_extff_t flags)
rsb_time_t rsb_time (void)
struct rsb_mtx_t * rsb_mtx_alloc_from_coo_begin (rsb_nnz_idx_t nnzA, rsb_type_t typecode, rsb_coo_idx_t nrA, rsb_coo_idx_t ncA, rsb_flags_t flagsA, rsb_err_t *errvalp)
rsb_err_t rsb_mtx_alloc_from_coo_end (struct rsb_mtx_t **mtxApp)
rsb_err_t rsb_tune_spmm (struct rsb_mtx_t **mtxOpp, rsb_real_t *sfp, rsb_int_t *tnp, rsb_int_t maxr, rsb_time_t maxt, rsb_trans_t transA, const void *alphap, const struct rsb_mtx_t *mtxAp, rsb_coo_idx_t nrhs, rsb_flags_t order, const void *Bp, rsb_nnz_idx_t ldB, const void *betap, void *Cp, rsb_nnz_idx_t ldC)
rsb_err_t rsb_tune_spsm (struct rsb_mtx_t **mtxOpp, rsb_real_t *sfp, rsb_int_t *tnp, rsb_int_t maxr, rsb_time_t maxt, rsb_trans_t transA, const void *alphap, const struct rsb_mtx_t *mtxAp, rsb_coo_idx_t nrhs, rsb_flags_t order, const void *Bp, rsb_nnz_idx_t ldB, const void *betap, void *Cp, rsb_nnz_idx_t ldC)</code></pre><h2>Detailed Description</h2><p> The reference documentation of the brary comes in both HTML and Unix man pages formats. <br/> The following sections/man pages are available: <b>The librsb library interface (rsb.h, optional ones rsb.hpp and rsb.F90)</b> ; <b>The Sparse BLAS interface to librsb (blas_sparse.h, rsb_blas_sparse.F90)</b> ; <b>Example programs and code</b>.</p>
<p>In general, users of this library are interested in high performance sparse matrix computations on cache based shared memory parallel computers. <br/> For this, ve C interface (here documented) and a Fortran one (in <b>rsb.F90</b>, equivalent to the C declaration headers from <b>rsb.h</b>), in addition to the Sparse BLAS one (both C and Fortran, documented). <br/> Please refer to optional &lt;<b>rsb.hpp</b>&gt; for the C++ API.</p>

<p>Configuration, build, and installation instructions are contained in the README file distributed in the sources archive.</p>

<p><b> Typical C program structure </b></p>

<ul> <li>initialize th <b>rsb_lib_init()</b></li> <li>(in any order) allocate matrices (e.g.: with <b>rsb_mtx_alloc_from_coo_inplace()</b> or others); do any computation with them (e.g.: <b>rsb_spmv()</b>, <b>rsb_spsv()</b> ); converting matrices (e.g.: with <b>rsb_mtx_switch_to_coo()</b> ); freeing matrices (<b>rsb_mtx_free()</b> )</li> <li>finalize th <b>rsb_lib_exit()</b></li>
</ul>
<p><b> Important usage notes </b></p>

<p><b> General C program structure </b> Before calling any on, a program is required to initialize nternal status. This is done by calling <b>rsb_lib_init()</b> . Afterwards, any on can be safely used. When ons are not intended to be called anymore, a program may call <b>rsb_lib_exit()</b> to free any resource. Then, <b>rsb_lib_init()</b> should be called for further usage of </p>

<p><b> Manipulating matrices and vectors </b> In order to use s not required to use explicitly any of r manipulation is to be performed by ons. Therefore, knowledge of x type (rsb_mtx_t) is not necessary at all: this structure is intended to be used as an opaque container.</p>

<p>On the contrary, arrays for numerical vectors (or more generally, dense matrices) are expected to be managed by the user: sh any specific vector type. Computational functions treat dense vectors/matrices are simple arrays of a specified type; see the <b>Example programs and code</b> .</p>

<p><b> Computational functions </b> This library can be configured at build time to support a custom subset of numerical types. To keep the programming interface compact, it has been decided to not replicate the computational functions to each numerical type. Instead, the type is expected to be specified by the user via a type flag. For instance, matrix assembly functions (e.g.: <b>rsb_mtx_alloc_from_coo_const()</b> ) accept a type information and keep it stored in the matrix structure. Therefore, computational functions (e.g.: <b>rsb_spmv()</b> ) can fetch this information from their rsb_mtx_t operand, and treat accordingly the other parameters (e.g.: <i>alphap</i>, <i>Xp</i>, ...). Mixed type operations are currently not supported.</p>

<p><b> Memory management </b></p>

<p>Matrix structures (rsb_mtx_t) allocated by a <b>rsb_mtx_free()</b> .</p>

<p><b> Benchmarking </b></p>

<p>If you want to benchmark this library, there are different possibilities:</p>

<pre>#!/bin/bash
set -e
set -x
# the benchmark command assumes A.mtx is a file in Matrix Market format
rsbench -oa -Ob --bench --nmb -f pd.mtx
# it has many (librsb development-oriented) options
rsbench -oa -Ob --help
# this is mostly a development tool so don't rely on much more than the above.</pre>
<p><b> Tuning and Customization </b></p>

<p>There are different ./configure options you may look at for tuning or customizing the library.</p> <h2>Macro Definition Documentation</h2> <h3>#define RSB_SIZEOF( TYPE)</h3>
<p><b>Value:</b></p>
<pre>RSB_NUMERICAL_TYPE_SIZE(TYPE)</pre>

<p>Use <b>RSB_SIZEOF</b> macro to get the size (in bytes) of a type supported by the library (e.g.: when allocating numerical vectors).</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rsb_elopf_t</b></h3>
<p>Flags for specifying a particular elemental/row-wise operation with <b>rsb_mtx_upd_vals()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RSB_ELOPF_MUL </i></b></dt> 
<dd>Elemental multiplication of the matrix by a specified scalar (usable with <b>rsb_mtx_upd_vals()</b>, binary operation).</dd> 
<dt><b><i>RSB_ELOPF_DIV </i></b></dt> 
<dd>Elemental division by a specified scalar (usable with <b>rsb_mtx_upd_vals()</b>, binary operation).</dd> 
<dt><b><i>RSB_ELOPF_POW </i></b></dt> 
<dd>Elemental power to a specified scalar (usable with <b>rsb_mtx_upd_vals()</b>, binary operation).</dd> 
<dt><b><i>RSB_ELOPF_NEG </i></b></dt> 
<dd>Elemental negation (usable with <b>rsb_mtx_upd_vals()</b>, unary operation).</dd> 
<dt><b><i>RSB_ELOPF_SCALE_ROWS </i></b></dt> 
<dd>Row wise scaling by a specified scaling vector (usable with <b>rsb_mtx_upd_vals()</b>, binary operation).</dd> 
<dt><b><i>RSB_ELOPF_SCALE_COLS </i></b></dt> 
<dd>Column wise scaling by a specified scaling vector (usable with <b>rsb_mtx_upd_vals()</b>, binary operation).</dd> 
<dt><b><i>RSB_ELOPF_SCALE_ROWS_REAL </i></b></dt> 
<dd>Row wise scaling by a specified scaling vector. If matrix is of a complex type, the argument is expected to be of the corresponding real type (assumed that that type has been enabled). (usable with <b>rsb_mtx_upd_vals()</b>, binary operation).</dd> 
<dt><b><i>RSB_ELOPF_SCALE_COLS_REAL </i></b></dt> 
<dd>Column wise scaling by a specified scaling vector. If matrix is of a complex type, the argument is expected to be of the corresponding real type (assumed that that type has been enabled). (usable with <b>rsb_mtx_upd_vals()</b>, binary operation).</dd>
</dl> <h3>enum <b>rsb_extff_t</b></h3>
<p>Extraction filter flags, to be used with <b>rsb_mtx_get_nrm()</b>/<b>rsb_mtx_get_vec()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RSB_EXTF_NORM_ONE </i></b></dt> 
<dd><b>rsb_mtx_get_nrm()</b> flag value for computing the one-norm.</dd> 
<dt><b><i>RSB_EXTF_NORM_TWO </i></b></dt> 
<dd><b>rsb_mtx_get_nrm()</b> flag value for computing the two-norm (Frobenius norm).</dd> 
<dt><b><i>RSB_EXTF_NORM_INF </i></b></dt> 
<dd><b>rsb_mtx_get_nrm()</b> flag value for computing the infinity-norm.</dd> 
<dt><b><i>RSB_EXTF_SUMS_ROW </i></b></dt> 
<dd><b>rsb_mtx_get_vec()</b> flag value for computing the sum along each row.</dd> 
<dt><b><i>RSB_EXTF_SUMS_COL </i></b></dt> 
<dd><b>rsb_mtx_get_vec()</b> flag value for computing the sum along each column.</dd> 
<dt><b><i>RSB_EXTF_ASUMS_ROW </i></b></dt> 
<dd><b>rsb_mtx_get_vec()</b> flag value for computing the absolute values sum, along each row.</dd> 
<dt><b><i>RSB_EXTF_ASUMS_COL </i></b></dt> 
<dd><b>rsb_mtx_get_vec()</b> flag value for computing the absolute values sum, along each column.</dd> 
<dt><b><i>RSB_EXTF_DIAG </i></b></dt> 
<dd><b>rsb_mtx_get_vec()</b> flag value for extracting the diagonal submatrix.</dd>
</dl> <h3>enum <b>rsb_mif_t</b></h3>
<p>Flags for getting matrix information via <b>rsb_mtx_get_info()</b>/<b>rsb_mtx_get_info_str()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RSB_MIF_INDEX_STORAGE_IN_BYTES__TO__SIZE_T </i></b></dt> 
<dd>Index storage occupation, in bytes. (size_t)</dd> 
<dt><b><i>RSB_MIF_INDEX_STORAGE_IN_BYTES_PER_NNZ__TO__RSB_REAL_T </i></b></dt> 
<dd>Index storage occupation per nnz, in bytes. (<b>rsb_real_t</b>)</dd> 
<dt><b><i>RSB_MIF_MATRIX_ROWS__TO__RSB_COO_INDEX_T </i></b></dt> 
<dd>Rows count(<b>rsb_coo_idx_t</b>)</dd> 
<dt><b><i>RSB_MIF_MATRIX_COLS__TO__RSB_COO_INDEX_T </i></b></dt> 
<dd>Columns count (<b>rsb_coo_idx_t</b>)</dd> 
<dt><b><i>RSB_MIF_MATRIX_NNZ__TO__RSB_NNZ_INDEX_T </i></b></dt> 
<dd>Nonzeroes count (<b>rsb_nnz_idx_t</b>)</dd> 
<dt><b><i>RSB_MIF_TOTAL_SIZE__TO__SIZE_T </i></b></dt> 
<dd>Total size, in bytes (size_t)</dd> 
<dt><b><i>RSB_MIF_MATRIX_FLAGS__TO__RSB_FLAGS_T </i></b></dt> 
<dd>Matrix flags (<b>rsb_flags_t</b>)</dd> 
<dt><b><i>RSB_MIF_MATRIX_TYPECODE__TO__RSB_TYPE_T </i></b></dt> 
<dd>Matrix type code (<b>rsb_type_t</b>)</dd> 
<dt><b><i>RSB_MIF_MATRIX_INFO__TO__CHAR_P </i></b></dt> 
<dd>Matrix info string, only for <b>rsb_mtx_get_info_str()</b> (<b>rsb_char_t</b>*)</dd> 
<dt><b><i>RSB_MIF_LEAVES_COUNT__TO__RSB_BLK_INDEX_T </i></b></dt> 
<dd>Leaf submatrices count (<b>rsb_blk_idx_t</b>)</dd>
</dl> <h3>enum <b>rsb_opt_t</b></h3>
<p>library option values for \see_lib_init_funcs.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RSB_IO_WANT_VERBOSE_INIT </i></b></dt> 
<dd><b>RSB_IO_WANT_VERBOSE_INIT</b> prompts for a verbose initialization of the library: messages will be written to the file descriptor (FILE*) pointed by the value pointer when calling <b>rsb_lib_init</b> or <b>rsb_lib_reinit</b>.</dd> 
<dt><b><i>RSB_IO_WANT_VERBOSE_EXIT </i></b></dt> 
<dd><b>RSB_IO_WANT_VERBOSE_EXIT</b> prompts for a verbose finalization of the library: messages will be written to the file descriptor (FILE*) pointed by the value pointer when calling <b>rsb_lib_exit</b>.</dd> 
<dt><b><i>RSB_IO_WANT_OUTPUT_STREAM </i></b></dt> 
<dd>Specifies the default output stream. Output (debug info) info will be written <br/> to the file descriptor (FILE*) pointed by the value pointer.</dd> 
<dt><b><i>RSB_IO_WANT_SORT_METHOD </i></b></dt> 
<dd>Specifies the default sorting method. Specified as a pointed integer (<b>rsb_int_t</b>) number, in {[0],1}. (internal)</dd> 
<dt><b><i>RSB_IO_WANT_CACHE_BLOCKING_METHOD </i></b></dt> 
<dd>Specifies the default cache blocking method. Specified as a pointed integer (<b>rsb_int_t</b>) number, in {-1,[0],1}. (internal)</dd> 
<dt><b><i>RSB_IO_WANT_SUBDIVISION_MULTIPLIER </i></b></dt> 
<dd>Specifies a multiplier for finer (if &gt;1.0) or coarser (if &lt;1.0) subdivisions. Specified as a pointed (<b>rsb_real_t</b>) number, in {..,[1.0],..}. (internal)</dd> 
<dt><b><i>RSB_IO_WANT_VERBOSE_ERRORS </i></b></dt> 
<dd>Prompts for a verbose error reporting: messages will be written to the file descriptor (FILE*) pointed by the value pointer. Only meaningful if an interface error verbosity greater than 0 was set at configure time.</dd> 
<dt><b><i>RSB_IO_WANT_BOUNDED_BOX_COMPUTATION </i></b></dt> 
<dd>Prompts for bounded box computation, for a smoother submatrices locking; pointed <b>rsb_int_t</b> in {0,[1]}. (internal).</dd> 
<dt><b><i>RSB_IO_WANT_EXECUTING_THREADS </i></b></dt> 
<dd>Specifies the number of desired executing threads; pointed <b>rsb_int_t</b> in {[0],1,..}.</dd> 
<dt><b><i>RSB_IO_WANT_EXTRA_VERBOSE_INTERFACE </i></b></dt> 
<dd>Specifies the level of interface verbosity; if setting, pointed <b>rsb_int_t</b> values should be in {[0],1,..}. Support may be enabled or disabled at build time via the --enable-internals-error-verbosity configure option. If disabled, only getting is supported and yields -1, but setting is not supported and the <b>RSB_ERR_NO_STREAM_OUTPUT_CONFIGURED_OUT</b> error will be returned.</dd> 
<dt><b><i>RSB_IO_WANT_MEMORY_HIERARCHY_INFO_STRING </i></b></dt> 
<dd>Specifies a custom memory hierarchy info string; pointed const <b>rsb_char_t</b>*; (may point to a NULL string pointer).</dd> 
<dt><b><i>RSB_IO_WANT_IS_INITIALIZED_MARKER </i></b></dt> 
<dd>Used for getting whether the library has been initialized (<b>RSB_BOOL_TRUE</b>) or not (<b>RSB_BOOL_FALSE</b>) ; pointed const <b>rsb_bool_t</b>*; (this is NOT for general users).</dd> 
<dt><b><i>RSB_IO_WANT_MEM_ALLOC_CNT </i></b></dt> 
<dd>Used for getting the count of memory allocations performed by librsb employing librsb's memory allocation wrapper (if disabled, will return zero); pointed const size_t*; (this is for debugging purposes).</dd> 
<dt><b><i>RSB_IO_WANT_MEM_ALLOC_TOT </i></b></dt> 
<dd>Used for getting the total amount of memory allocated by librsb employing librsb's memory allocation wrapper (if disabled, will return zero); pointed const size_t*; (this is for debugging purposes).</dd> 
<dt><b><i>RSB_IO_WANT_LEAF_LEVEL_MULTIVEC </i></b></dt> 
<dd>Specifies whether the default multi-vector ops shall act at a leaf level (default value of 0 is yes). Specified as a pointed integer (<b>rsb_int_t</b>) number, in {-1,[0]}. (internal)</dd> 
<dt><b><i>RSB_IO_WANT_MAX_MEMORY_ALLOCATIONS </i></b></dt> 
<dd>Specifies an upper limit to the count of allocated memory areas (default value of 0 means no limit). Specified as a pointed size_t. \rsb_configure_memwrap</dd> 
<dt><b><i>RSB_IO_WANT_MAX_MEMORY_ALLOCATED </i></b></dt> 
<dd>Specifies an upper limit to the amount of allocated memory (default value of 0 means no limit). Specified as a pointed size_t. \rsb_configure_memwrap</dd> 
<dt><b><i>RSB_IO_WANT_LIBRSB_ETIME </i></b></dt> 
<dd>Represents time spent in librsb. Specified as a pointed <b>rsb_time_t</b>. Only works if statistics collection (--enable-librsb-stats) was specified at configure time.</dd> 
<dt><b><i>RSB_IO_WANT_VERBOSE_TUNING </i></b></dt> 
<dd>Auto tuning verbosity level for rsb_tune_spmm/rsb_tune_spsm. If 0, no verbosity; if 1, verbose; if 2, verbose with trace files being dumped.</dd>
</dl> <h2>Function Documentation</h2> <h3><b>rsb_err_t</b> rsb_coo_cleanup (<b>rsb_coo_idx_t</b> * nnzp, void * VA, <b>rsb_coo_idx_t</b> * IA, <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnzA, <b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, <b>rsb_type_t</b> typecode, <b>rsb_flags_t</b> flagsA)</h3>
<p>Compacts the given COO input arrays representing a sparse matrix $A$. Will either sum together duplicates or use the last one, depending on whether <b>RSB_FLAG_DUPLICATES_KEEP_LAST</b> or <b>RSB_FLAG_DUPLICATES_SUM</b> is present in flagsA.</p>

<p>It is important that the input is sorted and flagsA shall contain RSB_FLAG_SORTED_INPUT, otherwise the algorithm's complexity will be quadratic.</p>

<p><b>Parameters</b></p>
<p><i>nnzp</i> Pointer to the number of nonzeroes after the cleanup.
<br/>
<i>VA,IA,JA</i> Output numerical values (VA) array; output row (IA) and column (JA) indices arrays.
<br/>
<i>nnzA</i> The number of nonzeroes in the input arrays representing matrix $A$.
<br/>
<i>nrA,ncA</i> The number of rows and columns of the sparse matrix $A$.
<br/>
<i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>flagsA</i> A valid combination of matrix storage flags. If unsure, use <b>RSB_FLAG_NOFLAGS</b>.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>See also</b></p>
<p><b>rsb_time</b>, <b>rsb_coo_sort</b></p>
<p><b>rsb_coo_sort</b></p> <p><b>Warning</b></p>
<p>This is an experimental librsb-1.3 function.</p>
<p><b>Note</b></p>
<p>By invoking with swapped IA and JA (and swapping nrA and ncA as well) one can obtain column major order.</p>
<p>Examples:</p>

<pre>        rsb_err_t errval = RSB_ERR_NO_ERROR;
        rsb_nnz_idx_t nnzA = 4;
        const rsb_coo_idx_t  nrA = 4;
        const rsb_coo_idx_t  ncA = 4;
        rsb_coo_idx_t    IA[] = { 1, 1, 1, 2 };
        rsb_coo_idx_t    JA[] = { 1, 1, 3, 2 };
        RSB_DEFAULT_TYPE VA[] = { 1, 10, 13, 22 };
        const rsb_type_t typecode = RSB_NUMERICAL_TYPE_DEFAULT;
        rsb_flags_t flagsA = RSB_FLAG_DUPLICATES_SUM | RSB_FLAG_SORTED_INPUT;
        // IA={1,1,1,2} JA={1,1,3,2} VA={1,10,13,22} nnzA=4 nrA=4 nca=4
        if((errval = rsb_lib_init(RSB_NULL_INIT_OPTIONS))
                        != RSB_ERR_NO_ERROR) goto err;
        errval = rsb_coo_cleanup(&amp;nnzA, VA, IA, JA,
                 nnzA, nrA, ncA, typecode, flagsA );
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_coo_cleanup!\n&quot;);
                goto err;
        }
        // IA={1,1,2} JA={1,3,2} VA={11,13,22} nnzA=3 nrA=4 nca=4
</pre>

<pre>        rsb_err_t errval = RSB_ERR_NO_ERROR;
        rsb_nnz_idx_t nnzA = 3;
        const rsb_coo_idx_t  nrA = 2;
        const rsb_coo_idx_t  ncA = 2;
        rsb_coo_idx_t    IA[] = { 1, 1, 1 };
        rsb_coo_idx_t    JA[] = { 2, 1, 1 };
        RSB_DEFAULT_TYPE VA[] = { 1, 2, 3 };
        const rsb_type_t typecode = RSB_NUMERICAL_TYPE_DEFAULT;
        const rsb_flags_t flagsA = RSB_FLAG_DUPLICATES_SUM 
                        | RSB_FLAG_SORTED_INPUT
                        | RSB_FLAG_FORTRAN_INDICES_INTERFACE;
        // IA={1,1,1} JA={2,1,1} VA={1,2,3} nnzA=3 nrA=2 nca=2
        errval =rsb_coo_sort(VA, IA, JA, nnzA, nrA, ncA,  typecode, flagsA);
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_coo_cleanup!\n&quot;);
                goto err;
        }
        // IA={1,1,1} JA={1,1,2} VA={2,3,1} nnzA=3 nrA=2 nca=2
        errval = rsb_coo_cleanup(&amp;nnzA, VA, IA, JA, nnzA,
                 nrA, ncA, typecode, flagsA );
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_coo_cleanup!\n&quot;);
                goto err;
        }
        // IA={1,1} JA={1,2} VA={5,1} nnzA=2 nrA=2 nca=2
</pre> <h3><b>rsb_err_t</b> rsb_coo_sort (void * VA, <b>rsb_coo_idx_t</b> * IA, <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnzA, <b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, <b>rsb_type_t</b> typecode, <b>rsb_flags_t</b> flagsA)</h3>
<p>Sorts row-major the given COO input arrays representing a sparse matrix $A$.</p>

<p><b>Parameters</b></p>
<p><i>VA,IA,JA</i> Output numerical values (VA) array; output row (IA) and column (JA) indices arrays.
<br/>
<i>nnzA</i> The number of nonzeroes in the input arrays representing matrix $A$.
<br/>
<i>nrA,ncA</i> The number of rows and columns of the sparse matrix $A$. If any of nrA or ncA is zero, no sort occurs.
<br/>
<i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>flagsA</i> A valid combination of matrix storage flags. If unsure, use <b>RSB_FLAG_NOFLAGS</b>.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>See also</b></p>
<p><b>rsb_time</b>, <b>rsb_coo_sort</b></p>
<p><b>Note</b></p>
<p>By invoking with swapped IA and JA (and swapping nrA and ncA as well) one can obtain column major order.</p> <h3><b>rsb_err_t</b> rsb_file_mtx_get_dims (const char * filename, <b>rsb_coo_idx_t</b> * nrp, <b>rsb_coo_idx_t</b> * ncp, <b>rsb_coo_idx_t</b> * nzp, <b>rsb_flags_t</b> * flagsp)</h3>
<p>Reads structural information (dimensions, structural flags) for a matrix file into user specified (and optionally NULL) variables.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The specified matrix file name (cannot be NULL).
<br/>
<i>nrp,ncp</i> Output pointers to rows and columns count variables (can be NULL).
<br/>
<i>nzp</i> Output pointer to the nonzeroes count variable (can be NULL).
<br/>
<i>flagsp</i> Output pointer to the detected structural flags variable. Will be a combination of <b>RSB_FLAG_LOWER</b>, <b>RSB_FLAG_UPPER</b>, <b>RSB_FLAG_SYMMETRIC</b>, <b>RSB_FLAG_HERMITIAN</b>.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error. If read dimensions are illegal (see <b>rsb_coo_idx_t</b>,<b>rsb_nnz_idx_t</b>), <b>RSB_ERR_LIMITS</b> will be returned.</p>
<p>Example getting dimensions of a sparse matrix stored in a Matrix Market file:</p>

<pre>        if(RSB_ERR_NO_ERROR!=(errval =
                rsb_file_mtx_get_dims(&quot;pd.mtx&quot;,&amp;nrA,&amp;ncA,&amp;nnzA,NULL)))
        {
                if(errval != RSB_ERR_UNSUPPORTED_FEATURE)
                        goto err; /* may have not configured what needed */
        }
</pre>
<p><b>Note</b></p>
<p>The only sparse matrix file format currently supported is Matrix Market. E.g.:</p>
<pre>%%MatrixMarket matrix coordinate real symmetric
%
% A Hilbert Matrix of order 3, so with 3 rows, 3 columns, and 6 nonzeroes.
%
3 3 6
1 1 1.0
2 1 0.5
2 2 0.33
3 1 0.33
3 2 0.25
3 3 0.2
</pre>
<p> <br/> In the above example header on the first line, you can specify either real or complex or pattern for the numerical type. Either general, symmetric, hermitian can be specified for the structure. In case of pattern matrices, only coordinate indices will be loaded (saving pattern matrices is not yet supported); in case of real matrices, also one coefficient value will be saved/loaded; in the case of complex matrices, both the real and imaginary parts will be saved/loaded in addition to the indices.</p>

<p>Upper/lower flags will not be reported; hermitiannes do.</p> <p><b>See also</b></p>
<p><b>rsb_mtx_get_coo</b>, <b>rsb_mtx_get_csr</b>, <b>rsb_mtx_get_rows_sparse</b>, <b>rsb_mtx_get_coo_block</b>, <b>rsb_mtx_get_prec</b>, <b>rsb_mtx_get_nrm</b>, <b>rsb_mtx_get_vec</b>, <b>rsb_file_mtx_get_dims</b>, <b>rsb_mtx_get_vals</b></p> <h3>struct rsb_mtx_t * rsb_file_mtx_load (const <b>rsb_char_t</b> * filename, <b>rsb_flags_t</b> flagsA, <b>rsb_type_t</b> typecode, <b>rsb_err_t</b> * errvalp)</h3>
<p>Loads a sparse matrix from the specified matrix file, assembling it in the format specified by flags, using the numerical type representation as specified by the user. Extra input errors or warnings verbosity can be enabled via the ./configure --enable-internals-error-verbosity option.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The specified matrix file name (cannot be NULL).
<br/>
<i>flagsA</i> A valid combination of matrix storage flags.
<br/>
<i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>errvalp</i> An optional (can be NULL) pointer to <b>rsb_err_t</b> where the error status will be written to.</p>
<p><b>Returns</b></p>
<p>On success, a valid pointer (struct rsb_mtx_t*) to the newly allocated matrix structure; on error, NULL.</p>
<p><b>Note</b></p>
<p>The only sparse matrix file format currently supported is Matrix Market. E.g.:</p>
<pre>%%MatrixMarket matrix coordinate real symmetric
%
% A Hilbert Matrix of order 3, so with 3 rows, 3 columns, and 6 nonzeroes.
%
3 3 6
1 1 1.0
2 1 0.5
2 2 0.33
3 1 0.33
3 2 0.25
3 3 0.2
</pre>
<p> <br/> In the above example header on the first line, you can specify either real or complex or pattern for the numerical type. Either general, symmetric, hermitian can be specified for the structure. In case of pattern matrices, only coordinate indices will be loaded (saving pattern matrices is not yet supported); in case of real matrices, also one coefficient value will be saved/loaded; in the case of complex matrices, both the real and imaginary parts will be saved/loaded in addition to the indices.</p> <p>Example loading a matrix from a Matrix Market file:</p>

<pre>        mtxAp = rsb_file_mtx_load(&quot;pd.mtx&quot;,
                RSB_FLAG_NOFLAGS,typecode,NULL);
        if(!mtxAp)
        {
                return EXIT_FAILURE;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_info</b>, <b>rsb_mtx_get_info_str</b>, <b>rsb_file_mtx_save</b>, <b>rsb_file_vec_load</b>, <b>rsb_file_mtx_load</b></p> <h3><b>rsb_err_t</b> rsb_file_mtx_rndr (void * pmp, const char * filename, <b>rsb_coo_idx_t</b> pmlWidth, <b>rsb_coo_idx_t</b> pmWidth, <b>rsb_coo_idx_t</b> pmHeight, <b>rsb_marf_t</b> rflags)</h3>
<p>Renders as pixel map the matrix contained in a matrix file.</p>

<p><b>Parameters</b></p>
<p><i>pmp</i> Pixel map array pointer.
<br/>
<i>filename</i> The specified matrix file name (cannot be NULL).
<br/>
<i>pmlWidth</i> stride between lines (in pixels; no less than pmWidth).
<br/>
<i>pmWidth</i> Pixel map width (in pixels or points).
<br/>
<i>pmHeight</i> Pixel map height (in pixels or points).
<br/>
<i>rflags</i> The color mode; only <b>RSB_MARF_RGB</b> is supported for now (1 byte per channel, 3 channels --- red, green, blue): this requires array pmp to be at least (3*pmlWidth*pmHeight) bytes large.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>Note</b></p>
<p>At the time being, pmlWidth is required to be equal to pmWidth.</p>
<p>Example rendering a matrix from a Matrix Market file to a pixelmap in memory:</p>

<pre>        /* matrices can be rendered from file to a pixelmap as well */
        {
                unsigned char pixmap[3*2*2];
                if(RSB_ERR_NO_ERROR!=(errval =
                rsb_file_mtx_rndr(pixmap,&quot;pd.mtx&quot;,2,2,2,RSB_MARF_RGB)))
                        goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_rndr</b>, <b>rsb_file_mtx_rndr</b></p> <h3><b>rsb_err_t</b> rsb_file_mtx_save (const struct rsb_mtx_t * mtxAp, const <b>rsb_char_t</b> * filename)</h3>
<p>Saves the given matrix to the specified matrix file.</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>filename</i> The specified output file name (if NULL or '' (the empty string), will write to standard output).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>Warning</b></p>
<p>Some structural info contained in the matrix structural flags may be lost in the output data.</p>
<p><b>Note</b></p>
<p>The only sparse matrix file format currently supported is Matrix Market. E.g.:</p>
<pre>%%MatrixMarket matrix coordinate real symmetric
%
% A Hilbert Matrix of order 3, so with 3 rows, 3 columns, and 6 nonzeroes.
%
3 3 6
1 1 1.0
2 1 0.5
2 2 0.33
3 1 0.33
3 2 0.25
3 3 0.2
</pre>
<p> <br/> In the above example header on the first line, you can specify either real or complex or pattern for the numerical type. Either general, symmetric, hermitian can be specified for the structure. In case of pattern matrices, only coordinate indices will be loaded (saving pattern matrices is not yet supported); in case of real matrices, also one coefficient value will be saved/loaded; in the case of complex matrices, both the real and imaginary parts will be saved/loaded in addition to the indices.</p> <p>Example, printing a matrix to standard output:</p>

<pre>        if(RSB_ERR_NO_ERROR!=(errval = rsb_file_mtx_save(mtxAp,NULL)))
        {
                if(errval != RSB_ERR_UNSUPPORTED_FEATURE)
                        goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_info</b>, <b>rsb_mtx_get_info_str</b>, <b>rsb_file_mtx_save</b>, <b>rsb_file_vec_load</b>, <b>rsb_file_mtx_load</b></p> <h3><b>rsb_err_t</b> rsb_file_vec_load (const <b>rsb_char_t</b> * filename, <b>rsb_type_t</b> typecode, void * Yp, <b>rsb_coo_idx_t</b> * yvlp)</h3>
<p>Loads a dense vector from the specified file, using the numerical type representation as specified by the user. This function is intended to be called in two steps: first with Yp=NULL, in order to write the vector length to *yvlp ; then, with yvlp=NULL, to get Yp written.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The specified vector file name (cannot be NULL).
<br/>
<i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>Yp</i> The input array vector.
<br/>
<i>yvlp</i> An optional pointer (can be NULL). If supplied, vector length will be written here, and no vector will be read.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Example loading vector matrix from file</p>

<pre>        /* also vectors can be loaded */
        if(RSB_ERR_NO_ERROR!=(errval = 
                rsb_file_vec_load(&quot;vf.mtx&quot;,typecode,NULL,&amp;vl )))
                goto err;
        /* we expect vf.mtx to be 6 rows long */
        if( vl != 6 )
        {
                goto err;
        }
        if(RSB_ERR_NO_ERROR!=(errval = 
                rsb_file_vec_load(&quot;vf.mtx&quot;,typecode,XV, NULL )))
                goto err;
</pre>
<p><b>Note</b></p>
<p>The only dense vector file format currently supported is Matrix Market. E.g.:</p>
<pre>%%MatrixMarket matrix array complex general
% Test MatrixMarket file with a complex vector.
% Note: a blank line like the following is OK.
6           1
11.000000000000000E+000 12.000000000000000E+000 
21.000000000000000E+000 22.000000000000000E+000 
31.000000000000000E+000 32.000000000000000E+000 
41.000000000000000E+000 42.000000000000000E+000 
51.000000000000000E+000 52.000000000000000E+000 
61.000000000000000E+000 62.000000000000000E+000 
</pre>
<p> <br/> In the above example header on the first line, you can specify either real or complex or pattern for the numerical type.</p> <p><b>See also</b></p>
<p><b>rsb_mtx_get_info</b>, <b>rsb_mtx_get_info_str</b>, <b>rsb_file_mtx_save</b>, <b>rsb_file_vec_load</b>, <b>rsb_file_mtx_load</b></p> <h3><b>rsb_err_t</b> rsb_file_vec_save (const <b>rsb_char_t</b> * filename, <b>rsb_type_t</b> typecode, const void * Yp, <b>rsb_coo_idx_t</b> yvl)</h3>
<p>Saves a dense vector to the specified file, using the numerical type representation as specified by the user. This function assumes Yp!=NULL and yvl&gt;0.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The specified vector file name (cannot be NULL).
<br/>
<i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>Yp</i> The output array vector.
<br/>
<i>yvl</i> Output vector length.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>Note</b></p>
<p>The only dense vector file format currently supported is Matrix Market. E.g.:</p>
<pre>%%MatrixMarket matrix array complex general
% Test MatrixMarket file with a complex vector.
% Note: a blank line like the following is OK.
6           1
11.000000000000000E+000 12.000000000000000E+000 
21.000000000000000E+000 22.000000000000000E+000 
31.000000000000000E+000 32.000000000000000E+000 
41.000000000000000E+000 42.000000000000000E+000 
51.000000000000000E+000 52.000000000000000E+000 
61.000000000000000E+000 62.000000000000000E+000 
</pre>
<p> <br/> In the above example header on the first line, you can specify either real or complex or pattern for the numerical type.</p> <p>Example printing to standard output:</p>

<pre>        errval = rsb_file_vec_save(NULL, typecode, X, nrA);
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error printing vector!\n&quot;);
                goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_info</b>, <b>rsb_mtx_get_info_str</b>, <b>rsb_file_mtx_save</b>, <b>rsb_file_vec_load</b>, <b>rsb_file_mtx_load</b></p> <h3><b>rsb_err_t</b> rsb_lib_exit (struct <b>rsb_initopts</b> * iop)</h3>
<p>Finalize librsb. <br/> <b>rsb_lib_exit</b> should be called after having freed all matrices. <br/> If not all of the data structures were properly deallocated before, this function may still attempt finalizing the library and return the <b>RSB_ERR_MEMORY_LEAK</b> error code (this depends on the --enable-allocator-wrapper configure time option). Any allocated memory will be lost (librsb does not keep track of allocated matrices). <br/> Internal library state will be cleared. After this call, it is legal to initialize the library again, by calling <b>rsb_lib_init()</b>. <br/> On an error, the library state may be inconsistent, so it is advisable to either terminate program execution (rather than forcing a new initialization with <b>rsb_lib_init()</b>). <br/> Parameter iop is reserved for future use; for now it is safe to pass <b>RSB_NULL_EXIT_OPTIONS</b>. <br/> It should be safe to call <b>rsb_lib_exit()</b> more than once.</p>

<p><b>Parameters</b></p>
<p><i>iop</i> A pointer to a <b>rsb_initopts</b> structure with library options. It may be NULL (or better, <b>RSB_NULL_INIT_OPTIONS</b>/<b>RSB_NULL_EXIT_OPTIONS</b>) for specifying default options.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>An example snippet declaring an error variable accumulator at program's beginning:</p>

<pre>        rsb_err_t errval = RSB_ERR_NO_ERROR;
</pre>
<p> <br/> and finalizing the library at program's end:</p>

<pre>        if((errval = rsb_lib_exit(RSB_NULL_EXIT_OPTIONS))
                        != RSB_ERR_NO_ERROR)
        {
                printf(&quot;Error finalizing the library!\n&quot;);
                goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_lib_init</b>, <b>rsb_lib_set_opt_str</b>, <b>rsb_lib_reinit</b>, <b>rsb_lib_exit</b>, <b>rsb_lib_get_opt</b>, <b>rsb_lib_set_opt</b>, or (deprecated) macros <b>RSB_REINIT_SINGLE_VALUE_GET</b>, <b>RSB_REINIT_SINGLE_VALUE_SET</b>, <b>RSB_REINIT_SINGLE_VALUE</b>, <b>RSB_REINIT_SINGLE_VALUE_C_IOP</b>..</p> <h3><b>rsb_err_t</b> rsb_lib_get_opt (enum <b>rsb_opt_t</b> iof, void * iop)</h3>
<p>Gets value of a library option. <br/> A value specified by the request flag iof will be fetched from the library internal state and *iop will be updated accordingly.</p>

<p><b>Parameters</b></p>
<p><i>iof</i> library options flags. See <b>rsb_opt_t</b> for a list of valid options.
<br/>
<i>iop</i> library options value output pointer (pointed location will be updated).</p>
<p><b>See also</b></p>
<p><b>RSB_REINIT_SINGLE_VALUE_GET</b>, <b>RSB_REINIT_SINGLE_VALUE_SET</b>, <b>RSB_REINIT_SINGLE_VALUE</b>, <b>RSB_REINIT_SINGLE_VALUE_C_IOP</b></p>
<p><b>rsb_lib_init</b>, <b>rsb_lib_set_opt_str</b>, <b>rsb_lib_reinit</b>, <b>rsb_lib_exit</b>, <b>rsb_lib_get_opt</b>, <b>rsb_lib_set_opt</b>, or (deprecated) macros <b>RSB_REINIT_SINGLE_VALUE_GET</b>, <b>RSB_REINIT_SINGLE_VALUE_SET</b>, <b>RSB_REINIT_SINGLE_VALUE</b>, <b>RSB_REINIT_SINGLE_VALUE_C_IOP</b>..</p> <h3><b>rsb_err_t</b> rsb_lib_init (struct <b>rsb_initopts</b> * iop)</h3>
<p>This is the library initialization function. <br/> It must be called only once before using any other library function. <br/> It is allowed to call it again after <b>rsb_lib_exit()</b>. <br/> To fine-tune the library behaviour, one may specify a number of options via the iop parameter. <br/> Options may be specified also after <b>rsb_lib_init()</b> by calling <b>rsb_lib_reinit()</b>. <br/> One may call <b>RSB_REINIT_SINGLE_VALUE_GET</b> with flag <b>RSB_IO_WANT_IS_INITIALIZED_MARKER</b> to verify whether the library has been initialized or not. <br/> If the RSB_NUM_THREADS environment variable is set, <b>rsb_lib_init()</b> uses it and sets the number of active threads, thus overriding what detected by the OpenMP runtime (e.g. OMP_NUM_THREADS).</p>

<p><b>Parameters</b></p>
<p><i>iop</i> A pointer to a <b>rsb_initopts</b> structure with library options. It may be NULL (or better, <b>RSB_NULL_INIT_OPTIONS</b>/<b>RSB_NULL_EXIT_OPTIONS</b>) for specifying default options.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>An example snippet declaring an error variable accumulator at program's beginning:</p>

<pre>        rsb_err_t errval = RSB_ERR_NO_ERROR;
</pre>
<p> <br/> and initializing the library soon thereafter:</p>

<pre>        if((errval = rsb_lib_init(RSB_NULL_INIT_OPTIONS)) != 
                        RSB_ERR_NO_ERROR)
        {
                printf(&quot;Error initializing the library!\n&quot;);
                goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_lib_init</b>, <b>rsb_lib_set_opt_str</b>, <b>rsb_lib_reinit</b>, <b>rsb_lib_exit</b>, <b>rsb_lib_get_opt</b>, <b>rsb_lib_set_opt</b>, or (deprecated) macros <b>RSB_REINIT_SINGLE_VALUE_GET</b>, <b>RSB_REINIT_SINGLE_VALUE_SET</b>, <b>RSB_REINIT_SINGLE_VALUE</b>, <b>RSB_REINIT_SINGLE_VALUE_C_IOP</b>..</p> <h3><b>rsb_err_t</b> rsb_lib_reinit (struct <b>rsb_initopts</b> * iop)</h3>
<p>Changes the library operation options which were set at initialization time either by a user or as defaults. <br/> Not all options may be supported, depending on build time library settings. <br/> If an unsupported option was specified, an appropriate error (e.g.: <b>RSB_ERR_UNSUPPORTED_OPERATION</b>) will be returned.</p>
<p>On the first error, option processing is interrupted and the remaining options (if any) are not processed. <br/> Program execution may continue safely even if an error code is returned (that is, library status should be consistent).</p>

<p><b>Parameters</b></p>
<p><i>iop</i> A pointer to a <b>rsb_initopts</b> structure with library options. It may be NULL (or better, <b>RSB_NULL_INIT_OPTIONS</b>/<b>RSB_NULL_EXIT_OPTIONS</b>) for specifying default options.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>

<pre>        rsb_err_t errval = RSB_ERR_NO_ERROR;
        struct rsb_initopts io;
        rsb_int_t ione={1};
        enum rsb_opt_t keys[]={RSB_IO_WANT_EXTRA_VERBOSE_INTERFACE};
        void*values[]={&amp;ione};
        io.action=RSB_IO_SPECIFIER_SET;
        io.keys=keys;
        io.values=values;
        io.n_pairs=1;
        if((errval = rsb_lib_init(RSB_NULL_INIT_OPTIONS))
                        != RSB_ERR_NO_ERROR) goto err;
        // won't print anything
        if((errval = rsb_lib_reinit(&amp;io))
                        != RSB_ERR_NO_ERROR) goto err;
        // may print verbose message (depends on configure)
        if((errval = rsb_lib_reinit(NULL))
                        != RSB_ERR_NO_ERROR) goto err;
        // may print verbose message (depends on configure)
        if((errval = rsb_lib_set_opt_str(
                &quot;RSB_IO_WANT_EXTRA_VERBOSE_INTERFACE&quot;,&quot;0&quot;))
                        != RSB_ERR_NO_ERROR) goto err;
        // won't print anything anymore
        if((errval = rsb_lib_exit(&amp;io))
                        != RSB_ERR_NO_ERROR) goto err;
</pre>
<p><b>See also</b></p>
<p><b>rsb_lib_init</b>, <b>rsb_lib_set_opt_str</b>, <b>rsb_lib_reinit</b>, <b>rsb_lib_exit</b>, <b>rsb_lib_get_opt</b>, <b>rsb_lib_set_opt</b>, or (deprecated) macros <b>RSB_REINIT_SINGLE_VALUE_GET</b>, <b>RSB_REINIT_SINGLE_VALUE_SET</b>, <b>RSB_REINIT_SINGLE_VALUE</b>, <b>RSB_REINIT_SINGLE_VALUE_C_IOP</b>..</p> <h3><b>rsb_err_t</b> rsb_lib_set_opt (enum <b>rsb_opt_t</b> iof, const void * iop)</h3>
<p>Sets value of a library option. <br/> A value specified by the request flag iof will be fetched from *iop and will be used to update the selected option in the library internal state.</p>

<p><b>Parameters</b></p>
<p><i>iof</i> library options flags. See <b>rsb_opt_t</b> for a list of valid options.
<br/>
<i>iop</i> library options value output pointer (pointed location will be updated).</p>
<p>Example snip:</p>

<pre>                rsb_int_t evi=1; 
                /* Setting a single optional library parameter. */
                errval = rsb_lib_set_opt(
                        RSB_IO_WANT_EXTRA_VERBOSE_INTERFACE, &amp;evi);
                if(errval != RSB_ERR_NO_ERROR)
                {
                       /*! [Copy error message to string] */
                        char errbuf[256];
                        rsb_strerror_r(errval,&amp;errbuf[0],sizeof(errbuf));
                        printf(&quot;Failed setting the&quot;
                        &quot; RSB_IO_WANT_EXTRA_VERBOSE_INTERFACE&quot;
                        &quot; library option (reason string:\n%s).\n&quot;,errbuf);
                       /*! [Copy error message to string] */
                        if(errval&amp;RSB_ERRS_UNSUPPORTED_FEATURES)
                        {
                          printf(&quot;This error may be safely ignored.\n&quot;);
                        }
                        else
                        {
                          printf(&quot;Some unexpected error occurred!\n&quot;);
                          goto err;
                        }
                }
                else
                {
                        printf(&quot;Setting back the &quot;
                                &quot;RSB_IO_WANT_EXTRA_VERBOSE_INTERFACE&quot;
                                &quot; library option.\n&quot;);
                        evi = 0;
                        errval = rsb_lib_set_opt(RSB_IO_WANT_EXTRA_VERBOSE_INTERFACE,
                                        &amp;evi);
                        errval = RSB_ERR_NO_ERROR;
                }
</pre>
<p><b>See also</b></p>
<p><b>RSB_REINIT_SINGLE_VALUE_GET</b>, <b>RSB_REINIT_SINGLE_VALUE_SET</b>, <b>RSB_REINIT_SINGLE_VALUE</b>, <b>RSB_REINIT_SINGLE_VALUE_C_IOP</b></p>
<p><b>rsb_lib_init</b>, <b>rsb_lib_set_opt_str</b>, <b>rsb_lib_reinit</b>, <b>rsb_lib_exit</b>, <b>rsb_lib_get_opt</b>, <b>rsb_lib_set_opt</b>, or (deprecated) macros <b>RSB_REINIT_SINGLE_VALUE_GET</b>, <b>RSB_REINIT_SINGLE_VALUE_SET</b>, <b>RSB_REINIT_SINGLE_VALUE</b>, <b>RSB_REINIT_SINGLE_VALUE_C_IOP</b>..</p> <h3><b>rsb_err_t</b> rsb_lib_set_opt_str (const <b>rsb_char_t</b> * opnp, const <b>rsb_char_t</b> * opvp)</h3>
<p>Specifies individual library options in order to fine-tune the library behaviour. <br/> Both the option name and the value shall be expressed as strings, identical to their preprocessor identifiers (see <b>rsb_opt_t</b> ). The opnp string will be translated internally to the corresponding request flag values, and the passed value will be parsed out of the opvp string.</p>

<p><b>Parameters</b></p>
<p><i>opnp</i> A pointer to a library option input name string (may not be NULL).
<br/>
<i>opvp</i> A pointer to a library option input value string (may not be NULL).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>

<pre>        rsb_err_t errval = RSB_ERR_NO_ERROR;
        struct rsb_initopts io;
        rsb_int_t ione={1};
        enum rsb_opt_t keys[]={RSB_IO_WANT_EXTRA_VERBOSE_INTERFACE};
        void*values[]={&amp;ione};
        io.action=RSB_IO_SPECIFIER_SET;
        io.keys=keys;
        io.values=values;
        io.n_pairs=1;
        if((errval = rsb_lib_init(RSB_NULL_INIT_OPTIONS))
                        != RSB_ERR_NO_ERROR) goto err;
        // won't print anything
        if((errval = rsb_lib_reinit(&amp;io))
                        != RSB_ERR_NO_ERROR) goto err;
        // may print verbose message (depends on configure)
        if((errval = rsb_lib_reinit(NULL))
                        != RSB_ERR_NO_ERROR) goto err;
        // may print verbose message (depends on configure)
        if((errval = rsb_lib_set_opt_str(
                &quot;RSB_IO_WANT_EXTRA_VERBOSE_INTERFACE&quot;,&quot;0&quot;))
                        != RSB_ERR_NO_ERROR) goto err;
        // won't print anything anymore
        if((errval = rsb_lib_exit(&amp;io))
                        != RSB_ERR_NO_ERROR) goto err;
</pre>
<p><b>See also</b></p>
<p><b>rsb_lib_init</b>, <b>rsb_lib_set_opt_str</b>, <b>rsb_lib_reinit</b>, <b>rsb_lib_exit</b>, <b>rsb_lib_get_opt</b>, <b>rsb_lib_set_opt</b>, or (deprecated) macros <b>RSB_REINIT_SINGLE_VALUE_GET</b>, <b>RSB_REINIT_SINGLE_VALUE_SET</b>, <b>RSB_REINIT_SINGLE_VALUE</b>, <b>RSB_REINIT_SINGLE_VALUE_C_IOP</b>..</p> <h3><b>rsb_err_t</b> rsb_mtx_add_to_dense (const void * alphap, const struct rsb_mtx_t * mtxAp, <b>rsb_nnz_idx_t</b> ldB, <b>rsb_nnz_idx_t</b> nrB, <b>rsb_nnz_idx_t</b> ncB, <b>rsb_bool_t</b> rowmajorB, void * Bp)</h3>
<p>Dense matrix B is updated by adding scaled sparse matrix ${A}$ to it: $B &lt;- B + alpha {A} $</p>

<p><b>Parameters</b></p>
<p><i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value (of the same type as matrix).
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>ldB</i> Leading dimension of Bp array.
<br/>
<i>nrB,ncB</i> The number of rows and columns for the dense matrix $B$.
<br/>
<i>rowmajorB</i> <b>RSB_BOOL_TRUE</b> if the dense matrix $B$ is considered stored as row major, or <b>RSB_BOOL_FALSE</b> if as column major.
<br/>
<i>Bp</i> Array representing the dense matrix $B$.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Example snip:</p>

<pre>        const rsb_nnz_idx_t ldB = 4, nrB = 3, ncB = 3;
        const rsb_bool_t rowmajorB = RSB_BOOL_TRUE;
        RSB_DEFAULT_TYPE Bp[ /*ldB*nrB*/ ] = {
                -1, -1, -1, -1,
                -1, -1, -1, -1,
                -1, -1, -1, -1
        };
        RSB_DEFAULT_TYPE *alphap = NULL;
        errval = rsb_mtx_add_to_dense(alphap, mtxAp, ldB,
                 nrB, ncB, rowmajorB, Bp);
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_mtx_add_to_dense!\n&quot;);
                goto err;
        }
</pre>
<p><b>Note</b></p>
<p>Please note that it suffices to 'transpose' Bp's description parameters to get $A$ transposed summed in.</p>
<p>Symmetry is currently not expanded.</p>

<p>Threaded, for large enough matrices.</p> <p><b>See also</b></p>
<p><b>rsb_spmsp_to_dense</b>, <b>rsb_sppsp</b>, <b>rsb_spmsp</b>, <b>rsb_mtx_add_to_dense</b></p> <h3>struct rsb_mtx_t * rsb_mtx_alloc_from_coo_begin (<b>rsb_nnz_idx_t</b> nnzA, <b>rsb_type_t</b> typecode, <b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, <b>rsb_flags_t</b> flagsA, <b>rsb_err_t</b> * errvalp)</h3>
<p>Creates an empty matrix structure in assembly state. The user then populates it using <b>rsb_mtx_set_vals()</b> repeatedly; then assembles it with <b>rsb_mtx_alloc_from_coo_end()</b>.</p>

<p><b>Parameters</b></p>
<p><i>nnzA</i> A rough estimate of the number of nonzeroes matrix $A$ will host (used for optimizing arrays allocation). If you do not know yet, you can specify zero.
<br/>
<i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>nrA,ncA</i> The number of rows and columns of the sparse matrix $A$.
<br/>
<i>flagsA</i> A valid combination of index conversion and matrix storage flags and other meaningful flags.
<br/> The encouraged base choice here is <b>RSB_FLAG_DEFAULT_RSB_MATRIX_FLAGS</b>. If Fortran (1 based) indices are being used for the IA, JA arrays, then the <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> flag should be added. If symmetric storage is desired, then <b>RSB_FLAG_SYMMETRIC</b> (or <b>RSB_FLAG_HERMITIAN</b>, for Hermitian matrices) is necessary, in combination with either <b>RSB_FLAG_LOWER</b> or <b>RSB_FLAG_UPPER</b>. If you intend to use this matrix for triangular solution (e.g.: <b>rsb_spsv()</b>/<b>rsb_spsm()</b>), it needs to be triangular and specified with either <b>RSB_FLAG_LOWER_TRIANGULAR</b> or <b>RSB_FLAG_UPPER_TRIANGULAR</b>, and not have <b>RSB_FLAG_LOWER_SYMMETRIC</b> or <b>RSB_FLAG_LOWER_HERMITIAN</b>. Nonzeroes non complying with the specified flags will be ignored. If a matrix is both <b>RSB_FLAG_LOWER_TRIANGULAR</b> and <b>RSB_FLAG_UPPER_TRIANGULAR</b> at the same time, then it's diagonal, for which shorthand: <b>RSB_FLAG_DIAGONAL</b> can be used. If <b>RSB_FLAG_UNIT_DIAG_IMPLICIT</b> is present, diagonal entries will be not represented but assumed to be unitary. If <b>RSB_FLAG_DUPLICATES_SUM</b> is present, duplicate entries will be summed together. If <b>RSB_FLAG_DISCARD_ZEROS</b> is present, zeroes will be discarded.
<br/>
<i>errvalp</i> An optional (can be NULL) pointer to <b>rsb_err_t</b> where the error status will be written to.</p>
<p><b>Returns</b></p>
<p>Pointer to a rsb_mtx_t matrix structure in assembly state, or NULL (on error).</p>
<p><b>Warning</b></p>
<p>This function has not been thoroughly tested.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_alloc_from_coo_const</b>, <b>rsb_mtx_alloc_from_coo_inplace</b>, <b>rsb_mtx_free</b>, <b>rsb_mtx_clone</b>, <b>rsb_mtx_alloc_from_csr_const</b>, <b>rsb_mtx_alloc_from_csc_const</b>, <b>rsb_mtx_alloc_from_csr_inplace</b>, <b>rsb_mtx_switch_to_csr</b>, <b>rsb_mtx_alloc_from_coo_begin</b>, <b>rsb_mtx_alloc_from_coo_end</b></p> <h3>struct rsb_mtx_t * rsb_mtx_alloc_from_coo_const (const void * VA, const <b>rsb_coo_idx_t</b> * IA, const <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnzA, <b>rsb_type_t</b> typecode, <b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, <b>rsb_blk_idx_t</b> brA, <b>rsb_blk_idx_t</b> bcA, <b>rsb_flags_t</b> flagsA, <b>rsb_err_t</b> * errvalp)</h3>
<p>Given as input COO arrays VA,IA,JA, allocates and assembles an RSB matrix using separate arrays.</p>

<p><b>Parameters</b></p>
<p><i>VA,IA,JA</i> Input numerical values (VA) array; row (IA) and column (JA) input indices arrays.
<br/>
<i>nnzA</i> The number of nonzeroes in the input arrays representing matrix $A$.
<br/>
<i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>nrA,ncA</i> The number of rows and columns of the sparse matrix $A$. If any of nrA or ncA is zero, it will be detected on the basis of the IA and JA arrays and flagsA.
<br/>
<i>brA,bcA</i> Blocking parameters: brA should be set to 1 or <b>RSB_DEFAULT_ROW_BLOCKING</b> (currently unused, reserved for future use); bcA should be set to 1 or <b>RSB_DEFAULT_ROW_BLOCKING</b> (currently unused, reserved for future use).
<br/>
<i>flagsA</i> A valid combination of index conversion and matrix storage flags and other meaningful flags.
<br/> The encouraged base choice here is <b>RSB_FLAG_DEFAULT_RSB_MATRIX_FLAGS</b>. If Fortran (1 based) indices are being used for the IA, JA arrays, then the <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> flag should be added. If symmetric storage is desired, then <b>RSB_FLAG_SYMMETRIC</b> (or <b>RSB_FLAG_HERMITIAN</b>, for Hermitian matrices) is necessary, in combination with either <b>RSB_FLAG_LOWER</b> or <b>RSB_FLAG_UPPER</b>. If you intend to use this matrix for triangular solution (e.g.: <b>rsb_spsv()</b>/<b>rsb_spsm()</b>), it needs to be triangular and specified with either <b>RSB_FLAG_LOWER_TRIANGULAR</b> or <b>RSB_FLAG_UPPER_TRIANGULAR</b>, and not have <b>RSB_FLAG_LOWER_SYMMETRIC</b> or <b>RSB_FLAG_LOWER_HERMITIAN</b>. Nonzeroes non complying with the specified flags will be ignored. If a matrix is both <b>RSB_FLAG_LOWER_TRIANGULAR</b> and <b>RSB_FLAG_UPPER_TRIANGULAR</b> at the same time, then it's diagonal, for which shorthand: <b>RSB_FLAG_DIAGONAL</b> can be used. If <b>RSB_FLAG_UNIT_DIAG_IMPLICIT</b> is present, diagonal entries will be not represented but assumed to be unitary. If <b>RSB_FLAG_DUPLICATES_SUM</b> is present, duplicate entries will be summed together. If <b>RSB_FLAG_DISCARD_ZEROS</b> is present, zeroes will be discarded.
<br/>
<i>errvalp</i> An optional (can be NULL) pointer to <b>rsb_err_t</b> where the error status will be written to.</p>
<p><b>Returns</b></p>
<p>On success, a valid pointer (struct rsb_mtx_t*) to the newly allocated matrix structure; on error, NULL.</p>
<p>Example snip:</p>

<pre>        mtxAp = rsb_mtx_alloc_from_coo_const(
                        VA,IA,JA,nnzA,typecode,nrA,ncA,
                        brA,bcA,RSB_FLAG_NOFLAGS,NULL);
        if(!mtxAp)
        {
                return EXIT_FAILURE;
        }
</pre>
<p> <br/> And another, with duplicate sum flags:</p>

<pre>        mtxAp = rsb_mtx_alloc_from_coo_const(
                VA,IA,JA,nnzA,typecode,nrA,ncA,brA,bcA,
                RSB_FLAG_NOFLAGS    /* default format will be chosen */
                |RSB_FLAG_DUPLICATES_SUM/* duplicates will be summed */
                        ,&amp;errval);
        if((!mtxAp) || (errval != RSB_ERR_NO_ERROR))
        {
                printf(&quot;Error while allocating the matrix!\n&quot;);
                goto err;
        }
</pre>
<p> <br/> And yet another, allocating a triangular matrix:</p>

<pre>        mtxAp = rsb_mtx_alloc_from_coo_const(
                VA,IA,JA,nnzA,typecode,nrA,ncA,brA,bcA,
                RSB_FLAG_DEFAULT_RSB_MATRIX_FLAGS /* force rsb */
                | RSB_FLAG_DUPLICATES_SUM/* sum dups */
                | RSB_FLAG_UNIT_DIAG_IMPLICIT/* ask diagonal implicit */
                | RSB_FLAG_TRIANGULAR /* need triangle for spsv */
                , &amp;errval);
        if((!mtxAp) || (errval != RSB_ERR_NO_ERROR))
        {
                printf(&quot;Error while allocating the matrix!\n&quot;);
                goto err;
        }
        printf(&quot;Correctly allocated a matrix with %ld nonzeroes.\n&quot;,
                (long int)nnzA);
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_alloc_from_coo_const</b>, <b>rsb_mtx_alloc_from_coo_inplace</b>, <b>rsb_mtx_free</b>, <b>rsb_mtx_clone</b>, <b>rsb_mtx_alloc_from_csr_const</b>, <b>rsb_mtx_alloc_from_csc_const</b>, <b>rsb_mtx_alloc_from_csr_inplace</b>, <b>rsb_mtx_switch_to_csr</b>, <b>rsb_mtx_alloc_from_coo_begin</b>, <b>rsb_mtx_alloc_from_coo_end</b></p> <h3><b>rsb_err_t</b> rsb_mtx_alloc_from_coo_end (struct rsb_mtx_t ** mtxApp)</h3>
<p>Assembles RSB arrays for a matrix in build state created with <b>rsb_mtx_alloc_from_coo_begin()</b> and populated with <b>rsb_mtx_set_vals()</b>. <br/> After assembly, any operation on the matrix is allowed.</p>

<p><b>Parameters</b></p>
<p><i>mtxApp</i> rsb_mtx_t pointer to an unassembled matrix address.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>Warning</b></p>
<p>This function has not been thoroughly tested.</p>
<p><b>Note</b></p>
<p>Note that the memory location of the matrix will be changed by this call, and the (old) *mtxApp address value will be not valid anymore.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_alloc_from_coo_const</b>, <b>rsb_mtx_alloc_from_coo_inplace</b>, <b>rsb_mtx_free</b>, <b>rsb_mtx_clone</b>, <b>rsb_mtx_alloc_from_csr_const</b>, <b>rsb_mtx_alloc_from_csc_const</b>, <b>rsb_mtx_alloc_from_csr_inplace</b>, <b>rsb_mtx_switch_to_csr</b>, <b>rsb_mtx_alloc_from_coo_begin</b>, <b>rsb_mtx_alloc_from_coo_end</b></p> <h3>struct rsb_mtx_t * rsb_mtx_alloc_from_coo_inplace (void * VA, <b>rsb_coo_idx_t</b> * IA, <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnzA, <b>rsb_type_t</b> typecode, <b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, <b>rsb_blk_idx_t</b> brA, <b>rsb_blk_idx_t</b> bcA, <b>rsb_flags_t</b> flagsA, <b>rsb_err_t</b> * errvalp)</h3>
<p>Given as input COO arrays VA,IA,JA, allocates and assembles an RSB matrix reusing input arrays. <br/> Assumes all three VA,IA,JA arrays are at least max(nnzA,nrA+1,ncA+1) sized. The user is expected NOT to use these arrays until the matrix has been destroyed with <b>rsb_mtx_free()</b>. Then, it is possible to use these arrays again.</p>

<p><b>Parameters</b></p>
<p><i>VA,IA,JA</i> Input/output numerical values array (VA); row (IA) and column (JA) indices arrays.
<br/>
<i>nnzA</i> The number of nonzeroes in the input arrays representing matrix $A$.
<br/>
<i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>nrA,ncA</i> The number of rows and columns of the sparse matrix $A$.
<br/>
<i>brA,bcA</i> Blocking parameters: brA should be set to 1 or <b>RSB_DEFAULT_ROW_BLOCKING</b> (currently unused, reserved for future use); bcA should be set to 1 or <b>RSB_DEFAULT_ROW_BLOCKING</b> (currently unused, reserved for future use).
<br/>
<i>flagsA</i> A valid combination of index conversion and matrix storage flags and other meaningful flags.
<br/> The encouraged base choice here is <b>RSB_FLAG_DEFAULT_RSB_MATRIX_FLAGS</b>. If Fortran (1 based) indices are being used for the IA, JA arrays, then the <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> flag should be added. If symmetric storage is desired, then <b>RSB_FLAG_SYMMETRIC</b> (or <b>RSB_FLAG_HERMITIAN</b>, for Hermitian matrices) is necessary, in combination with either <b>RSB_FLAG_LOWER</b> or <b>RSB_FLAG_UPPER</b>. If you intend to use this matrix for triangular solution (e.g.: <b>rsb_spsv()</b>/<b>rsb_spsm()</b>), it needs to be triangular and specified with either <b>RSB_FLAG_LOWER_TRIANGULAR</b> or <b>RSB_FLAG_UPPER_TRIANGULAR</b>, and not have <b>RSB_FLAG_LOWER_SYMMETRIC</b> or <b>RSB_FLAG_LOWER_HERMITIAN</b>. Nonzeroes non complying with the specified flags will be ignored. If a matrix is both <b>RSB_FLAG_LOWER_TRIANGULAR</b> and <b>RSB_FLAG_UPPER_TRIANGULAR</b> at the same time, then it's diagonal, for which shorthand: <b>RSB_FLAG_DIAGONAL</b> can be used. If <b>RSB_FLAG_UNIT_DIAG_IMPLICIT</b> is present, diagonal entries will be not represented but assumed to be unitary. If <b>RSB_FLAG_DUPLICATES_SUM</b> is present, duplicate entries will be summed together. If <b>RSB_FLAG_DISCARD_ZEROS</b> is present, zeroes will be discarded.
<br/>
<i>errvalp</i> An optional (can be NULL) pointer to <b>rsb_err_t</b> where the error status will be written to.</p>
<p><b>Returns</b></p>
<p>On success, a valid pointer (struct rsb_mtx_t*) to the newly allocated matrix structure; on error, NULL.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_alloc_from_coo_const</b>, <b>rsb_mtx_alloc_from_coo_inplace</b>, <b>rsb_mtx_free</b>, <b>rsb_mtx_clone</b>, <b>rsb_mtx_alloc_from_csr_const</b>, <b>rsb_mtx_alloc_from_csc_const</b>, <b>rsb_mtx_alloc_from_csr_inplace</b>, <b>rsb_mtx_switch_to_csr</b>, <b>rsb_mtx_alloc_from_coo_begin</b>, <b>rsb_mtx_alloc_from_coo_end</b></p> <h3>struct rsb_mtx_t * rsb_mtx_alloc_from_csc_const (const void * VA, const <b>rsb_coo_idx_t</b> * IA, const <b>rsb_coo_idx_t</b> * CP, <b>rsb_nnz_idx_t</b> nnzA, <b>rsb_type_t</b> typecode, <b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, <b>rsb_blk_idx_t</b> brA, <b>rsb_blk_idx_t</b> bcA, <b>rsb_flags_t</b> flagsA, <b>rsb_err_t</b> * errvalp)</h3>
<p>Given input read only CSC format arrays, allocates and assembles an RSB matrix (stored in separate arrays).</p>

<p><b>Parameters</b></p>
<p><i>VA,IA,CP</i> Input numerical values (VA) array, input row indices (IA) and compressed column (CP) indices arrays.
<br/>
<i>nnzA</i> The number of nonzeroes in the input arrays representing matrix $A$.
<br/>
<i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>nrA,ncA</i> The number of rows and columns of the sparse matrix $A$.
<br/>
<i>brA,bcA</i> Blocking parameters: brA should be set to 1 or <b>RSB_DEFAULT_ROW_BLOCKING</b> (currently unused, reserved for future use); bcA should be set to 1 or <b>RSB_DEFAULT_ROW_BLOCKING</b> (currently unused, reserved for future use).
<br/>
<i>flagsA</i> A valid combination of index conversion and matrix storage flags and other meaningful flags.
<br/> The encouraged base choice here is <b>RSB_FLAG_DEFAULT_RSB_MATRIX_FLAGS</b>. If Fortran (1 based) indices are being used for the IA, JA arrays, then the <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> flag should be added. If symmetric storage is desired, then <b>RSB_FLAG_SYMMETRIC</b> (or <b>RSB_FLAG_HERMITIAN</b>, for Hermitian matrices) is necessary, in combination with either <b>RSB_FLAG_LOWER</b> or <b>RSB_FLAG_UPPER</b>. If you intend to use this matrix for triangular solution (e.g.: <b>rsb_spsv()</b>/<b>rsb_spsm()</b>), it needs to be triangular and specified with either <b>RSB_FLAG_LOWER_TRIANGULAR</b> or <b>RSB_FLAG_UPPER_TRIANGULAR</b>, and not have <b>RSB_FLAG_LOWER_SYMMETRIC</b> or <b>RSB_FLAG_LOWER_HERMITIAN</b>. Nonzeroes non complying with the specified flags will be ignored. If a matrix is both <b>RSB_FLAG_LOWER_TRIANGULAR</b> and <b>RSB_FLAG_UPPER_TRIANGULAR</b> at the same time, then it's diagonal, for which shorthand: <b>RSB_FLAG_DIAGONAL</b> can be used. If <b>RSB_FLAG_UNIT_DIAG_IMPLICIT</b> is present, diagonal entries will be not represented but assumed to be unitary. If <b>RSB_FLAG_DUPLICATES_SUM</b> is present, duplicate entries will be summed together. If <b>RSB_FLAG_DISCARD_ZEROS</b> is present, zeroes will be discarded.
<br/>
<i>errvalp</i> An optional (can be NULL) pointer to <b>rsb_err_t</b> where the error status will be written to.</p>
<p><b>Returns</b></p>
<p>On success, a valid pointer (struct rsb_mtx_t*) to the newly allocated matrix structure; on error, NULL.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_alloc_from_coo_const</b>, <b>rsb_mtx_alloc_from_coo_inplace</b>, <b>rsb_mtx_free</b>, <b>rsb_mtx_clone</b>, <b>rsb_mtx_alloc_from_csr_const</b>, <b>rsb_mtx_alloc_from_csc_const</b>, <b>rsb_mtx_alloc_from_csr_inplace</b>, <b>rsb_mtx_switch_to_csr</b>, <b>rsb_mtx_alloc_from_coo_begin</b>, <b>rsb_mtx_alloc_from_coo_end</b></p>
<p>Example:</p>

<pre>        rsb_err_t errval = RSB_ERR_NO_ERROR;
        struct rsb_mtx_t *mtxAp = NULL;
        const rsb_blk_idx_t brA = RSB_DEFAULT_BLOCKING,
                            bcA = RSB_DEFAULT_BLOCKING;
        const rsb_nnz_idx_t nnzA = 4;
        const rsb_coo_idx_t  nrA = 3;
        const rsb_coo_idx_t  ncA = 3;
        const rsb_coo_idx_t    IA[] = { 0, 2, 1, 2 };
        const rsb_coo_idx_t    CP[] = { 0, 2, 3, 4 };
        const RSB_DEFAULT_TYPE VA[] = { 11, 31, 22, 33 };
        const rsb_type_t typecode = RSB_NUMERICAL_TYPE_DEFAULT;
        if(rsb_lib_init(RSB_NULL_INIT_OPTIONS)!=RSB_ERR_NO_ERROR)
        {
                return EXIT_FAILURE;
        }
        mtxAp = rsb_mtx_alloc_from_csc_const(
                        VA,IA,CP,nnzA,typecode,nrA,ncA,
                        brA,bcA,RSB_FLAG_NOFLAGS,NULL);
        if(!mtxAp)
        {
                return EXIT_FAILURE;
        }
        rsb_file_mtx_save(mtxAp, NULL);
</pre> <h3>struct rsb_mtx_t * rsb_mtx_alloc_from_csr_const (const void * VA, const <b>rsb_coo_idx_t</b> * RP, const <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnzA, <b>rsb_type_t</b> typecode, <b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, <b>rsb_blk_idx_t</b> brA, <b>rsb_blk_idx_t</b> bcA, <b>rsb_flags_t</b> flagsA, <b>rsb_err_t</b> * errvalp)</h3>
<p>Given input read only CSR format arrays, allocates and assembles an RSB matrix (stored in separate arrays).</p>

<p><b>Parameters</b></p>
<p><i>VA,RP,JA</i> Input numerical values (VA) array; compressed rows (RP) and column (JA) input indices arrays.
<br/>
<i>nnzA</i> The number of nonzeroes in the input arrays representing matrix $A$.
<br/>
<i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>nrA,ncA</i> The number of rows and columns of the sparse matrix $A$.
<br/>
<i>brA,bcA</i> Blocking parameters: brA should be set to 1 or <b>RSB_DEFAULT_ROW_BLOCKING</b> (currently unused, reserved for future use); bcA should be set to 1 or <b>RSB_DEFAULT_ROW_BLOCKING</b> (currently unused, reserved for future use).
<br/>
<i>flagsA</i> A valid combination of index conversion and matrix storage flags and other meaningful flags.
<br/> The encouraged base choice here is <b>RSB_FLAG_DEFAULT_RSB_MATRIX_FLAGS</b>. If Fortran (1 based) indices are being used for the IA, JA arrays, then the <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> flag should be added. If symmetric storage is desired, then <b>RSB_FLAG_SYMMETRIC</b> (or <b>RSB_FLAG_HERMITIAN</b>, for Hermitian matrices) is necessary, in combination with either <b>RSB_FLAG_LOWER</b> or <b>RSB_FLAG_UPPER</b>. If you intend to use this matrix for triangular solution (e.g.: <b>rsb_spsv()</b>/<b>rsb_spsm()</b>), it needs to be triangular and specified with either <b>RSB_FLAG_LOWER_TRIANGULAR</b> or <b>RSB_FLAG_UPPER_TRIANGULAR</b>, and not have <b>RSB_FLAG_LOWER_SYMMETRIC</b> or <b>RSB_FLAG_LOWER_HERMITIAN</b>. Nonzeroes non complying with the specified flags will be ignored. If a matrix is both <b>RSB_FLAG_LOWER_TRIANGULAR</b> and <b>RSB_FLAG_UPPER_TRIANGULAR</b> at the same time, then it's diagonal, for which shorthand: <b>RSB_FLAG_DIAGONAL</b> can be used. If <b>RSB_FLAG_UNIT_DIAG_IMPLICIT</b> is present, diagonal entries will be not represented but assumed to be unitary. If <b>RSB_FLAG_DUPLICATES_SUM</b> is present, duplicate entries will be summed together. If <b>RSB_FLAG_DISCARD_ZEROS</b> is present, zeroes will be discarded.
<br/>
<i>errvalp</i> An optional (can be NULL) pointer to <b>rsb_err_t</b> where the error status will be written to.</p>
<p><b>Returns</b></p>
<p>On success, a valid pointer (struct rsb_mtx_t*) to the newly allocated matrix structure; on error, NULL.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_alloc_from_coo_const</b>, <b>rsb_mtx_alloc_from_coo_inplace</b>, <b>rsb_mtx_free</b>, <b>rsb_mtx_clone</b>, <b>rsb_mtx_alloc_from_csr_const</b>, <b>rsb_mtx_alloc_from_csc_const</b>, <b>rsb_mtx_alloc_from_csr_inplace</b>, <b>rsb_mtx_switch_to_csr</b>, <b>rsb_mtx_alloc_from_coo_begin</b>, <b>rsb_mtx_alloc_from_coo_end</b></p> <h3>struct rsb_mtx_t * rsb_mtx_alloc_from_csr_inplace (void * VA, <b>rsb_nnz_idx_t</b> * RP, <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnzA, <b>rsb_type_t</b> typecode, <b>rsb_coo_idx_t</b> nrA, <b>rsb_coo_idx_t</b> ncA, <b>rsb_blk_idx_t</b> brA, <b>rsb_blk_idx_t</b> bcA, <b>rsb_flags_t</b> flagsA, <b>rsb_err_t</b> * errvalp)</h3>
<p>Given as input CSR arrays VA,RP,JA , allocates and assembles an RSB matrix reusing input arrays. <br/> Assumes all three VA,IA,JA arrays are at least max(nnzA,nrA+1,ncA+1) sized. The user is expected NOT to use these arrays until the matrix has been destroyed with <b>rsb_mtx_free()</b>. Then, it is possible to use these arrays again.</p>

<p><b>Parameters</b></p>
<p><i>VA,RP,JA</i> Input numerical values (VA) array; compressed rows (RP) and column (JA) input indices arrays. Will not be freed by <b>rsb_mtx_free()</b>.
<br/>
<i>nnzA</i> The number of nonzeroes in the input arrays representing matrix $A$.
<br/>
<i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>nrA,ncA</i> The number of rows and columns of the sparse matrix $A$.
<br/>
<i>brA,bcA</i> Blocking parameters: brA should be set to 1 or <b>RSB_DEFAULT_ROW_BLOCKING</b> (currently unused, reserved for future use); bcA should be set to 1 or <b>RSB_DEFAULT_ROW_BLOCKING</b> (currently unused, reserved for future use).
<br/>
<i>flagsA</i> A valid combination of index conversion and matrix storage flags and other meaningful flags.
<br/> The encouraged base choice here is <b>RSB_FLAG_DEFAULT_RSB_MATRIX_FLAGS</b>. If Fortran (1 based) indices are being used for the IA, JA arrays, then the <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> flag should be added. If symmetric storage is desired, then <b>RSB_FLAG_SYMMETRIC</b> (or <b>RSB_FLAG_HERMITIAN</b>, for Hermitian matrices) is necessary, in combination with either <b>RSB_FLAG_LOWER</b> or <b>RSB_FLAG_UPPER</b>. If you intend to use this matrix for triangular solution (e.g.: <b>rsb_spsv()</b>/<b>rsb_spsm()</b>), it needs to be triangular and specified with either <b>RSB_FLAG_LOWER_TRIANGULAR</b> or <b>RSB_FLAG_UPPER_TRIANGULAR</b>, and not have <b>RSB_FLAG_LOWER_SYMMETRIC</b> or <b>RSB_FLAG_LOWER_HERMITIAN</b>. Nonzeroes non complying with the specified flags will be ignored. If a matrix is both <b>RSB_FLAG_LOWER_TRIANGULAR</b> and <b>RSB_FLAG_UPPER_TRIANGULAR</b> at the same time, then it's diagonal, for which shorthand: <b>RSB_FLAG_DIAGONAL</b> can be used. If <b>RSB_FLAG_UNIT_DIAG_IMPLICIT</b> is present, diagonal entries will be not represented but assumed to be unitary. If <b>RSB_FLAG_DUPLICATES_SUM</b> is present, duplicate entries will be summed together. If <b>RSB_FLAG_DISCARD_ZEROS</b> is present, zeroes will be discarded.
<br/>
<i>errvalp</i> An optional (can be NULL) pointer to <b>rsb_err_t</b> where the error status will be written to.</p>
<p><b>Returns</b></p>
<p>On success, a valid pointer (struct rsb_mtx_t*) to the newly allocated matrix structure; on error, NULL.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_alloc_from_coo_const</b>, <b>rsb_mtx_alloc_from_coo_inplace</b>, <b>rsb_mtx_free</b>, <b>rsb_mtx_clone</b>, <b>rsb_mtx_alloc_from_csr_const</b>, <b>rsb_mtx_alloc_from_csc_const</b>, <b>rsb_mtx_alloc_from_csr_inplace</b>, <b>rsb_mtx_switch_to_csr</b>, <b>rsb_mtx_alloc_from_coo_begin</b>, <b>rsb_mtx_alloc_from_coo_end</b></p> <h3><b>rsb_err_t</b> rsb_mtx_clone (struct rsb_mtx_t ** mtxBpp, <b>rsb_type_t</b> typecode, <b>rsb_trans_t</b> transA, const void * alphap, const struct rsb_mtx_t * mtxAp, <b>rsb_flags_t</b> flags)</h3>
<p>This function clones a given matrix, allocating a fresh data structure or overwriting an existing one. <br/> Target type (specified by typecode) can be different from that in the matrix. If alphap=NULL, the cloned matrix will not be scaled. <br/> This new structure will be completely separated and independent from the original one. <br/> Examples:</p>

<pre>// will clone the matrix exactly
errval = rsb_mtx_clone(&amp;mtxBp,RSB_NUMERICAL_TYPE_SAME_TYPE,RSB_TRANSPOSITION_N,NULL,mtxAp,RSB_FLAG_IDENTICAL_FLAGS);
// will clone the transpose of the matrix
errval = rsb_mtx_clone(&amp;mtxBp,RSB_NUMERICAL_TYPE_SAME_TYPE,RSB_TRANSPOSITION_T,NULL,mtxAp,RSB_FLAG_IDENTICAL_FLAGS);
// will clone the lower triangle of the matrix
errval = rsb_mtx_clone(&amp;mtxBp,RSB_NUMERICAL_TYPE_SAME_TYPE,RSB_TRANSPOSITION_N,NULL,mtxAp,RSB_FLAG_TRIANGULAR|RSB_FLAG_LOWER);</pre>
<p><b>Parameters</b></p>
<p><i>mtxBpp</i> Valid rsb_mtx_t pointer to an address for matrix $B$. If *mtxBpp==NULL, a fresh clone will be assigned there; if not, the existing matrix structure will be freed and allocated to host the new one. The case *mtxBpp==mtxAp is supported.
<br/>
<i>typecode</i> A valid type code for the desired output matrix (see <b>matrix_type_symbols_section</b>).
<br/>
<i>transA</i> Transposition parameter for $A$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value for scaling the output. Of the type code of mtxAp.
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>flags</i> Either <b>RSB_FLAG_IDENTICAL_FLAGS</b> or a combination of other flags, e.g.: <b>RSB_FLAG_C_INDICES_INTERFACE</b>, <b>RSB_FLAG_SYMMETRIC</b>, <b>RSB_FLAG_HERMITIAN</b>, <b>RSB_FLAG_TRIANGULAR</b>, <b>RSB_FLAG_UPPER</b>, <b>RSB_FLAG_LOWER</b>, <b>RSB_FLAG_UNIT_DIAG_IMPLICIT</b>, <b>RSB_FLAG_DISCARD_ZEROS</b>. Flag <b>RSB_FLAG_EXTERNALLY_ALLOCATED_ARRAYS</b> is forbidden. Flag <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> is ignored.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Example snip:</p>

<pre>        if( RSB_ERR_NO_ERROR != (errval =
                rsb_mtx_clone(&amp;mtxAp,RSB_NUMERICAL_TYPE_SAME_TYPE,
                RSB_TRANSPOSITION_T,NULL,mtxAp,RSB_FLAG_IDENTICAL_FLAGS)))
        {
                goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_alloc_from_coo_const</b>, <b>rsb_mtx_alloc_from_coo_inplace</b>, <b>rsb_mtx_free</b>, <b>rsb_mtx_clone</b>, <b>rsb_mtx_alloc_from_csr_const</b>, <b>rsb_mtx_alloc_from_csc_const</b>, <b>rsb_mtx_alloc_from_csr_inplace</b>, <b>rsb_mtx_switch_to_csr</b>, <b>rsb_mtx_alloc_from_coo_begin</b>, <b>rsb_mtx_alloc_from_coo_end</b></p> <h3>struct rsb_mtx_t * rsb_mtx_free (struct rsb_mtx_t * mtxAp)</h3>
<p>Frees a previously allocated sparse matrix structure. <br/> In the case the matrix has the <b>RSB_FLAG_EXTERNALLY_ALLOCATED_ARRAYS</b> flag, the main three data arrays VA,IA,JA will not be freed by <b>rsb_mtx_free</b> (see <b>rsb_mtx_alloc_from_coo_inplace</b>,<b>rsb_mtx_alloc_from_csr_inplace</b>).</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.</p>
<p><b>Returns</b></p>
<p>Always NULL.</p>
<p>Example freeing a sparse matrix:</p>

<pre>        rsb_mtx_free(mtxAp);
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_alloc_from_coo_const</b>, <b>rsb_mtx_alloc_from_coo_inplace</b>, <b>rsb_mtx_free</b>, <b>rsb_mtx_clone</b>, <b>rsb_mtx_alloc_from_csr_const</b>, <b>rsb_mtx_alloc_from_csc_const</b>, <b>rsb_mtx_alloc_from_csr_inplace</b>, <b>rsb_mtx_switch_to_csr</b>, <b>rsb_mtx_alloc_from_coo_begin</b>, <b>rsb_mtx_alloc_from_coo_end</b></p> <h3><b>rsb_err_t</b> rsb_mtx_get_coo (const struct rsb_mtx_t * mtxAp, void * VA, <b>rsb_coo_idx_t</b> * IA, <b>rsb_coo_idx_t</b> * JA, <b>rsb_flags_t</b> flags)</h3>
<p>Returns the matrix converted in a coordinate storage format. <br/> Elements will be stored in no particular order. <br/> If there are structural or fill-in zero elements, these will be skipped. <br/> Writes as many entries as there are nonzeroes (use <b>rsb_mtx_get_info</b>(mtxAp,<b>RSB_MIF_MATRIX_NNZ__TO__RSB_NNZ_INDEX_T</b>,&amp;nnz)) to find out how many in order to allocate the arrays correctly.</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>VA,IA,JA</i> Output numerical values (VA) array; output row (IA) and column (JA) indices arrays.
<br/>
<i>flags</i> Either <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> or <b>RSB_FLAG_C_INDICES_INTERFACE</b> (see <b>flags_section</b> flags section).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_coo</b>, <b>rsb_mtx_get_csr</b>, <b>rsb_mtx_get_rows_sparse</b>, <b>rsb_mtx_get_coo_block</b>, <b>rsb_mtx_get_prec</b>, <b>rsb_mtx_get_nrm</b>, <b>rsb_mtx_get_vec</b>, <b>rsb_file_mtx_get_dims</b>, <b>rsb_mtx_get_vals</b></p> <h3><b>rsb_err_t</b> rsb_mtx_get_coo_block (const struct rsb_mtx_t * mtxAp, void * VA, <b>rsb_coo_idx_t</b> * IA, <b>rsb_coo_idx_t</b> * JA, <b>rsb_coo_idx_t</b> frA, <b>rsb_coo_idx_t</b> lrA, <b>rsb_coo_idx_t</b> fcA, <b>rsb_coo_idx_t</b> lcA, const <b>rsb_coo_idx_t</b> * IREN, const <b>rsb_coo_idx_t</b> * JREN, <b>rsb_nnz_idx_t</b> * rnzp, <b>rsb_flags_t</b> flags)</h3>
<p>Writes in COO format the specified submatrix. <br/> Works in two stages: first the user invokes it with VA,IA,JA set to NULL to get *rnzp. Then the VA,IA,JA arrays can be allocated, and the function called again, this time with rnzp=NULL but the VA,IA,JA arrays pointers non NULL (or at least, one of them).</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>VA,IA,JA</i> Output numerical values (VA) array; output row (IA) and column (JA) indices arrays.
<br/>
<i>frA,lrA</i> First and last row indices.
<br/>
<i>fcA,lcA</i> First and last column indices.
<br/>
<i>IREN,JREN</i> Renumbering arrays for IA and JA (respectively rows count and columns count sized). If NULL, no renumbering will be used.
<br/>
<i>rnzp</i> A pointer where the number of relevant nonzero elements will be written to.
<br/>
<i>flags</i> Either <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> or <b>RSB_FLAG_C_INDICES_INTERFACE</b> (see <b>flags_section</b> flags section).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Examples:</p>

<pre>        rsb_coo_idx_t nzi;
        rsb_coo_idx_t *IA = NULL;
        rsb_coo_idx_t *JA = NULL;
        const rsb_coo_idx_t IREN[]={0,1,2,3};
        const rsb_coo_idx_t JREN[]={3,2,1,0};
        RSB_DEFAULT_TYPE *VA = NULL;
        const size_t so = sizeof(RSB_DEFAULT_TYPE);
        const size_t si = sizeof(rsb_coo_idx_t);
        rsb_err_t errval;
        rsb_flags_t flagsA = RSB_FLAG_NOFLAGS;
        rsb_nnz_idx_t rnz = 0;
        rsb_coo_idx_t frA=0,lrA=1; // first two rows
        rsb_coo_idx_t fcA=0,lcA=4; // 5 (all) columns
        // get the nnz count only
        errval=rsb_mtx_get_coo_block
                (mtxAp,NULL,NULL,NULL,frA,lrA,fcA,lcA,NULL,NULL,&amp;rnz,flagsA);
        if(errval != RSB_ERR_NO_ERROR )
                goto err;
        // allocate VA, IA, JA to rnz elements
        IA = calloc(rnz, si);
        JA = calloc(rnz, si);
        VA = calloc(rnz, so);
        // get the  rnz  values then
        errval=rsb_mtx_get_coo_block
                (mtxAp,  VA,  IA,  JA,frA,lrA,fcA,lcA,NULL,NULL,NULL,flagsA);
        if(errval != RSB_ERR_NO_ERROR )
                goto err;
        for(nzi=0;nzi&lt;rnz;++nzi)
                printf(&quot;%d/%d  %d %d -&gt; %d\n&quot;,(int)nzi,(int)rnz,
                        (int)IA[nzi],(int)JA[nzi],(int)VA[nzi]);
        // get the  rnz  values again, renumbered
        errval=rsb_mtx_get_coo_block
                (mtxAp,  VA,  IA,  JA,frA,lrA,fcA,lcA,IREN,JREN,NULL,flagsA);
        if(errval != RSB_ERR_NO_ERROR )
                goto err;
        for(nzi=0;nzi&lt;rnz;++nzi)
                printf(&quot;%d/%d  %d %d -&gt; %d\n&quot;,(int)nzi,(int)rnz,
                        (int)IA[nzi],(int)JA[nzi],(int)VA[nzi]);
        free(VA);
        free(IA);
        free(JA);
</pre>

<pre>      And other examples:</pre>

<pre>// get nnz count first
errval=rsb_mtx_get_coo_block(mtxAp,NULL,NULL,NULL,frA,lrA,fcA,lcA,NULL,NULL,&amp;rnz,flags )
// allocate VA, IA, JA to rnz elements
...
// get the  rnz  values then
errval=rsb_mtx_get_coo_block(mtxAp,  VA,  IA,  JA,frA,lrA,fcA,lcA,NULL,NULL,NULL,flags )
</pre>
<p><b>Warning</b></p>
<p>Expect this function to change soon (e.g.: have scaling parameters, etc.). Contact the author if you intend to use it.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_coo</b>, <b>rsb_mtx_get_csr</b>, <b>rsb_mtx_get_rows_sparse</b>, <b>rsb_mtx_get_coo_block</b>, <b>rsb_mtx_get_prec</b>, <b>rsb_mtx_get_nrm</b>, <b>rsb_mtx_get_vec</b>, <b>rsb_file_mtx_get_dims</b>, <b>rsb_mtx_get_vals</b></p> <h3><b>rsb_err_t</b> rsb_mtx_get_csr (<b>rsb_type_t</b> typecode, const struct rsb_mtx_t * mtxAp, void * VA, <b>rsb_nnz_idx_t</b> * RP, <b>rsb_coo_idx_t</b> * JA, <b>rsb_flags_t</b> flags)</h3>
<p>Fills the given arrays with the matrix expressed in the CSR format.</p>

<p><b>Parameters</b></p>
<p><i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>VA,RP,JA</i> Output numerical values (VA) array, compressed row indices (RP) and column indices (JA) arrays.
<br/>
<i>flags</i> Either <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> or <b>RSB_FLAG_C_INDICES_INTERFACE</b> (see <b>flags_section</b> flags section).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_coo</b>, <b>rsb_mtx_get_csr</b>, <b>rsb_mtx_get_rows_sparse</b>, <b>rsb_mtx_get_coo_block</b>, <b>rsb_mtx_get_prec</b>, <b>rsb_mtx_get_nrm</b>, <b>rsb_mtx_get_vec</b>, <b>rsb_file_mtx_get_dims</b>, <b>rsb_mtx_get_vals</b></p> <h3><b>rsb_err_t</b> rsb_mtx_get_info (const struct rsb_mtx_t * mtxAp, enum <b>rsb_mif_t</b> miflags, void * minfop)</h3>
<p>Returns a specified matrix (numerical) property.</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>miflags</i> A valid value of matrix info flags (see <b>rsb_mif_t</b> for valid values).
<br/>
<i>minfop</i> Pointer to a variable of the right type, according to the matrix info flag specification (see <b>rsb_mif_t</b>).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Example snip:</p>

<pre>        rsb_real_t isopnnz;
        const enum rsb_mif_t miflags = 
                RSB_MIF_INDEX_STORAGE_IN_BYTES_PER_NNZ__TO__RSB_REAL_T;
        errval = rsb_mtx_get_info(mtxAp, miflags, &amp;isopnnz);
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_mtx_get_info!\n&quot;);
                goto err;
        }
        printf(&quot;RSB matrix uses %lf bytes per nnz.\n&quot;,(double)isopnnz);
        
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_info</b>, <b>rsb_mtx_get_info_str</b>, <b>rsb_file_mtx_save</b>, <b>rsb_file_vec_load</b>, <b>rsb_file_mtx_load</b></p> <h3><b>rsb_err_t</b> rsb_mtx_get_info_str (const struct rsb_mtx_t * mtxAp, const <b>rsb_char_t</b> * mis, void * minfop, size_t buflen)</h3>
<p>Returns a specified matrix (numerical) property, via a string form query.</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>mis</i> A string specifying any identifier among the matrix info ones. See <b>rsb_mif_t</b> for a list of valid identifiers that can be supplied in string form.
<br/>
<i>minfop</i> Pointer to a variable of the right type, according to the matrix info flag specification (see <b>rsb_mif_t</b>).
<br/>
<i>buflen</i> If greater than 0, minfop will be treated as a string of length buflen and filled with the desired value via the standard snprintf() function.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Example snip:</p>

<pre>        rsb_mtx_get_info_str(mtxAp,&quot;RSB_MIF_MATRIX_INFO__TO__CHAR_P&quot;,
                        ib,sizeof(ib));
        printf(&quot;%s&quot;,ib);
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_info</b>, <b>rsb_mtx_get_info_str</b>, <b>rsb_file_mtx_save</b>, <b>rsb_file_vec_load</b>, <b>rsb_file_mtx_load</b></p> <h3><b>rsb_err_t</b> rsb_mtx_get_nrm (const struct rsb_mtx_t * mtxAp, void * Np, enum <b>rsb_extff_t</b> flags)</h3>
<p>Computes a matrix norm (either infinite-norm or or 2-norm or 1-norm).</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>Np</i> Points to a scalar value which will be overwritten with the selected norm.
<br/>
<i>flags</i> Either <b>RSB_EXTF_NORM_ONE</b> or <b>RSB_EXTF_NORM_TWO</b> or <b>RSB_EXTF_NORM_INF</b>.</p>
<p>In case of a complex type, only the real part will be written to Np.</p>

<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_coo</b>, <b>rsb_mtx_get_csr</b>, <b>rsb_mtx_get_rows_sparse</b>, <b>rsb_mtx_get_coo_block</b>, <b>rsb_mtx_get_prec</b>, <b>rsb_mtx_get_nrm</b>, <b>rsb_mtx_get_vec</b>, <b>rsb_file_mtx_get_dims</b>, <b>rsb_mtx_get_vals</b></p> <h3><b>rsb_err_t</b> rsb_mtx_get_prec (void * opdp, const struct rsb_mtx_t * mtxAp, <b>rsb_precf_t</b> prec_flags, const void * ipdp)</h3>
<p>A function computing a simple preconditioner out of mtxAp.</p>

<p><b>Parameters</b></p>
<p><i>opdp</i> Preconditioner data pointer (output).
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>prec_flags</i> Valid preconditioner request flags (currently, only <b>RSB_PRECF_ILU0</b> is supported; for it, *opdp will be overwritten with two rsb_mtx_t pointers, respectively a lower and an upper matrix.).
<br/>
<i>ipdp</i> Preconditioner data pointer (input) (ignored at the moment).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Example:</p>

<pre>        struct rsb_mtx_t *mtxAp = NULL; /* matrix structure pointer */
        struct rsb_mtx_t *mtxLUp [2];   /* matrix structure pointer */
        rsb_precf_t prec_flags = RSB_PRECF_ILU0;
        if((errval = rsb_lib_init(RSB_NULL_INIT_OPTIONS)) != 
                        RSB_ERR_NO_ERROR)
        {
                printf(&quot;Error initializing the library!\n&quot;);
                goto err;
        }
        mtxAp = rsb_mtx_alloc_from_coo_const(
                VA,IA,JA,nnzA,typecode,nrA,ncA,brA,bcA,
                RSB_FLAG_DEFAULT_RSB_MATRIX_FLAGS /* force rsb */
                | RSB_FLAG_DUPLICATES_SUM /* sum dups */
                | RSB_FLAG_TRIANGULAR /* need triangle for spsv */
                , &amp;errval);
        if((!mtxAp) || (errval != RSB_ERR_NO_ERROR))
        {
                printf(&quot;Error while allocating the matrix!\n&quot;);
                goto err;
        }
        errval = rsb_mtx_get_prec(mtxLUp,mtxAp, prec_flags, NULL);
        if( errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error while calling rsb_mtx_get_prec!\n&quot;);
                goto err;
        }
        // ...
        
        rsb_mtx_free(mtxLUp[0]);
        rsb_mtx_free(mtxLUp[1]);
        rsb_mtx_free(mtxAp );
</pre>
<p><b>Note</b></p>
<p>Matrix should be square, have at least two rows, and have at least one nonzero.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_coo</b>, <b>rsb_mtx_get_csr</b>, <b>rsb_mtx_get_rows_sparse</b>, <b>rsb_mtx_get_coo_block</b>, <b>rsb_mtx_get_prec</b>, <b>rsb_mtx_get_nrm</b>, <b>rsb_mtx_get_vec</b>, <b>rsb_file_mtx_get_dims</b>, <b>rsb_mtx_get_vals</b></p> <h3><b>rsb_err_t</b> rsb_mtx_get_rows_sparse (<b>rsb_trans_t</b> transA, const void * alphap, const struct rsb_mtx_t * mtxAp, void * VA, <b>rsb_coo_idx_t</b> * IA, <b>rsb_coo_idx_t</b> * JA, <b>rsb_coo_idx_t</b> frA, <b>rsb_coo_idx_t</b> lrA, <b>rsb_nnz_idx_t</b> * rnzp, <b>rsb_flags_t</b> flags)</h3>
<p>Writes to the given COO arrays the specified submatrix.</p>

<p>Invoke with VA,IA,JA set to NULL in order to get the nonzeroes count written to *rnzp, and know how large the arrays should be.</p>

<p>IA can be NULL (in this case it will be ignored). The written rows are ordered.</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>VA,IA,JA</i> Output numerical values (VA) array; input row (IA) and column (JA) indices arrays.
<br/>
<i>frA,lrA</i> First and last row indices.
<br/>
<i>rnzp</i> A pointer where the number of relevant nonzero elements will be written to.
<br/>
<i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value (of the same type as matrix).
<br/>
<i>transA</i> Transposition parameter for $A$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>flags</i> Either <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> or <b>RSB_FLAG_C_INDICES_INTERFACE</b> (see <b>flags_section</b> flags section).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Example snip:</p>

<pre>        rsb_coo_idx_t    IA[] = { 0, 0, 0, 0 };
        rsb_coo_idx_t    JA[] = { 0, 0, 0, 0 };
        RSB_DEFAULT_TYPE VA[] = { -1, -1, -1, -1 };
        rsb_trans_t transA = RSB_TRANSPOSITION_N;
        const rsb_coo_idx_t frA = 2, lrA = 2;
        rsb_nnz_idx_t rnz;
        RSB_DEFAULT_TYPE *alphap = NULL;
        errval = rsb_mtx_get_rows_sparse(transA, NULL, mtxAp, NULL,
                 NULL, NULL, frA, lrA, &amp;rnz, RSB_FLAG_NOFLAGS);
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_mtx_get_rows_sparse!\n&quot;);
                goto err;
        }
        printf(&quot;Rows between %d and %d have %d nnz\n&quot;,
                (int)frA,(int)lrA,(int)rnz);
        errval = rsb_mtx_get_rows_sparse(transA, alphap, mtxAp,
                 VA, IA, JA, frA, lrA, &amp;rnz, RSB_FLAG_NOFLAGS);
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_mtx_get_vals!\n&quot;);
                goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_coo</b>, <b>rsb_mtx_get_csr</b>, <b>rsb_mtx_get_rows_sparse</b>, <b>rsb_mtx_get_coo_block</b>, <b>rsb_mtx_get_prec</b>, <b>rsb_mtx_get_nrm</b>, <b>rsb_mtx_get_vec</b>, <b>rsb_file_mtx_get_dims</b>, <b>rsb_mtx_get_vals</b></p> <h3><b>rsb_err_t</b> rsb_mtx_get_vals (const struct rsb_mtx_t * mtxAp, void * VA, const <b>rsb_coo_idx_t</b> * IA, const <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnz, <b>rsb_flags_t</b> flags)</h3>
<p>Gets the specified matrix elements, if found. Please note that unlike <b>rsb_mtx_set_vals</b>, the matrix has to be fully assembled here.</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>VA,IA,JA</i> Output numerical values (VA) array; input row (IA) and column (JA) indices arrays.
<br/>
<i>nnz</i> The number of nonzeroes in the input arrays.
<br/>
<i>flags</i> Either <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> or <b>RSB_FLAG_C_INDICES_INTERFACE</b> (see <b>flags_section</b> flags section).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Example snip:</p>

<pre>        const rsb_coo_idx_t    IA[] = { 2, 0, 2, 0 };
        const rsb_coo_idx_t    JA[] = { 2, 0, 0, 0 };
        RSB_DEFAULT_TYPE VA[] = { -1, -1, -1, -1 };
        errval = rsb_mtx_get_vals(mtxAp, VA, IA, JA, nnzA, RSB_FLAG_NOFLAGS);
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_mtx_get_vals!\n&quot;);
                goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_coo</b>, <b>rsb_mtx_get_csr</b>, <b>rsb_mtx_get_rows_sparse</b>, <b>rsb_mtx_get_coo_block</b>, <b>rsb_mtx_get_prec</b>, <b>rsb_mtx_get_nrm</b>, <b>rsb_mtx_get_vec</b>, <b>rsb_file_mtx_get_dims</b>, <b>rsb_mtx_get_vals</b></p> <h3><b>rsb_err_t</b> rsb_mtx_get_vec (const struct rsb_mtx_t * mtxAp, void * Dp, enum <b>rsb_extff_t</b> flags)</h3>
<p>Will overwrite a supplied array with a specific vector quantity.</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>Dp</i> A valid pointer to a numerical vector array $D$.
<br/>
<i>flags</i> Either one of the different extraction filter flags (e.g.: <b>RSB_EXTF_DIAG</b>, <b>RSB_EXTF_SUMS_ROW</b>, ...) .</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_coo</b>, <b>rsb_mtx_get_csr</b>, <b>rsb_mtx_get_rows_sparse</b>, <b>rsb_mtx_get_coo_block</b>, <b>rsb_mtx_get_prec</b>, <b>rsb_mtx_get_nrm</b>, <b>rsb_mtx_get_vec</b>, <b>rsb_file_mtx_get_dims</b>, <b>rsb_mtx_get_vals</b></p> <h3><b>rsb_err_t</b> rsb_mtx_rndr (const char * filename, const struct rsb_mtx_t * mtxAp, <b>rsb_coo_idx_t</b> pmWidth, <b>rsb_coo_idx_t</b> pmHeight, <b>rsb_marf_t</b> rflags)</h3>
<p>Renders a matrix to a file. Currently, only Encapsulated Postscript (EPS) is supported.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The specified output file name (if NULL or '' (the empty string), will write to standard output).
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>pmWidth</i> Pixel map width (in pixels or points).
<br/>
<i>pmHeight</i> Pixel map height (in pixels or points).
<br/>
<i>rflags</i> The color mode; only <b>RSB_MARF_RGB</b> is supported for now (1 byte per channel, 3 channels --- red, green, blue): this requires array pmp to be at least (3*pmlWidth*pmHeight) bytes large.</p>
<p>Example rendering a sparse matrix to Postscript:</p>

<pre>                if(RSB_ERR_NO_ERROR!=(errval =
                rsb_mtx_rndr(&quot;pd.eps&quot;,mtxAp,512,512,RSB_MARF_EPS_B)))
                        goto err;
</pre>
<p>Setting environment variable RSB_USE_HOSTNAME=0 prevents hostname being in the EPS plot internal comments.</p>

<p><b>See also</b></p>
<p><b>rsb_mtx_rndr</b>, <b>rsb_file_mtx_rndr</b></p> <h3><b>rsb_err_t</b> rsb_mtx_set_vals (struct rsb_mtx_t * mtxAp, const void * VA, const <b>rsb_coo_idx_t</b> * IA, const <b>rsb_coo_idx_t</b> * JA, <b>rsb_nnz_idx_t</b> nnz, <b>rsb_flags_t</b> flags)</h3>
<p>Updates the specified matrix elements, if found in the nonzero pattern.</p>

<p>In the special case of a matrix in assembly state (that is, one that has been created as empty with <b>rsb_mtx_alloc_from_coo_begin()</b> and not yet assembled with <b>rsb_mtx_alloc_from_coo_end()</b> ) all the supplied matrix elements will be accepted: whether already present or not.</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>VA,IA,JA</i> Input numerical values (VA) array; row (IA) and column (JA) input indices arrays.
<br/>
<i>nnz</i> The number of nonzeroes in the input arrays.
<br/>
<i>flags</i> Either <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b> or <b>RSB_FLAG_C_INDICES_INTERFACE</b> plus either <b>RSB_FLAG_DUPLICATES_SUM</b> (to sum into) or <b>RSB_FLAG_DUPLICATES_KEEP_LAST</b> (to overwrite entries) (see <b>flags_section</b> flags section).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>See also</b></p>
<p><b>rsb_mtx_upd_vals</b>, <b>rsb_mtx_set_vals</b></p> <h3><b>rsb_err_t</b> rsb_mtx_switch_to_coo (struct rsb_mtx_t * mtxAp, void ** VAp, <b>rsb_coo_idx_t</b> ** IAp, <b>rsb_coo_idx_t</b> ** JAp, <b>rsb_flags_t</b> flags)</h3>
<p>Switches a matrix to COO arrays in place.</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>VAp,IAp,JAp</i> Output numerical values (VAp) array pointer; output row (IAp) and column (JAp) indices arrays pointers.
<br/>
<i>flags</i> A combination of <b>RSB_FLAG_C_INDICES_INTERFACE</b>, <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b>, <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b>. (see <b>flags_section</b> flags section).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>Note</b></p>
<p>This function is only valid if mtxAp has been assembled in place (that is, in the arrays that are being reclaimed), so with e.g.: <b>rsb_mtx_alloc_from_coo_inplace()</b>. Please also note that the matrix will get freed internally and so mtxAp will not be usable in any way afterwards.</p>
<p><b>Warning</b></p>
<p>This function has not been thoroughly tested.</p>
<p>Example:</p>

<pre>        rsb_coo_idx_t  *RP = NULL;
        rsb_coo_idx_t  *JA = NULL;
        RSB_DEFAULT_TYPE *VA = NULL;
        errval = rsb_mtx_switch_to_coo(mtxAp, (void**)&amp;VA,
                &amp;RP, &amp;JA, RSB_FLAG_NOFLAGS);
        // NOTE: no rsb_mtx_free() necessary now..
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_switch_to_coo</b>,<b>rsb_mtx_switch_to_coo</b></p> <h3><b>rsb_err_t</b> rsb_mtx_switch_to_csr (struct rsb_mtx_t * mtxAp, void ** VAp, <b>rsb_coo_idx_t</b> ** IAp, <b>rsb_coo_idx_t</b> ** JAp, <b>rsb_flags_t</b> flags)</h3>
<p>Switches the matrix to the CSR format, in-place.</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>VAp,IAp,JAp</i> Output numerical values (VAp) array pointer; output row (IAp) and column (JAp) indices arrays pointers.
<br/>
<i>flags</i> A valid combination of index conversion flags (that is, <b>RSB_FLAG_C_INDICES_INTERFACE</b> and <b>RSB_FLAG_FORTRAN_INDICES_INTERFACE</b>) and other meaningful flags. Symmetry flags shall be the same as in the matrix in use, because symmetry expansion may happen otherwise. Flags <b>RSB_FLAG_EXTERNALLY_ALLOCATED_ARRAYS</b> are forbidden.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>Note</b></p>
<p>This function is only valid if mtxAp has been assembled in place (that is, in the arrays that are being reclaimed), so with e.g.: <b>rsb_mtx_alloc_from_coo_inplace()</b>. Please also note that the matrix will get freed internally and so mtxAp will not be usable in any way afterwards.</p>
<p><b>Warning</b></p>
<p>This function has not been thoroughly tested.</p>
<p>Example:</p>

<pre>        rsb_coo_idx_t  *IA = NULL;
        rsb_coo_idx_t  *JA = NULL;
        RSB_DEFAULT_TYPE *VA = NULL;
        errval = rsb_mtx_switch_to_csr(mtxAp, (void**)&amp;VA,
                &amp;IA, &amp;JA, RSB_FLAG_NOFLAGS);
        // NOTE: no rsb_mtx_free() necessary now..
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_switch_to_coo</b>,<b>rsb_mtx_switch_to_coo</b></p> <h3><b>rsb_err_t</b> rsb_mtx_upd_vals (struct rsb_mtx_t * mtxAp, enum <b>rsb_elopf_t</b> elop_flags, const void * omegap)</h3>
<p>$ A &lt;- op (A,Omega) $ Updates the matrix $A$ by applying either a row-wise or an elemental operation $op$, which is determined by elop_flags. If an unary operation is selected, omegap can be NULL.</p>

<p><b>Parameters</b></p>
<p><i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>elop_flags</i> Elemental operation specification flags (see <b>rsb_elopf_t</b> for valid choices).
<br/>
<i>omegap</i> Pointer to a numerical location(s) (of the same type as matrix).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Example snip:</p>

<pre>        enum rsb_elopf_t elop_flags = RSB_ELOPF_NEG;
        const RSB_DEFAULT_TYPE omegap[] = {10};
        errval = rsb_mtx_upd_vals(mtxAp, elop_flags, NULL);
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_mtx_upd_vals!\n&quot;);
                goto err;
        }
        elop_flags = RSB_ELOPF_MUL;
        errval = rsb_mtx_upd_vals(mtxAp, elop_flags, omegap);
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_mtx_upd_vals!\n&quot;);
                goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_upd_vals</b>, <b>rsb_mtx_set_vals</b></p> <h3><b>rsb_err_t</b> rsb_perror (void * stream, <b>rsb_err_t</b> errval)</h3>
<p>Prints out to the specified stream a string corresponding to the error code (using &lt;stdio.h&gt;'s fprintf). If stream==NULL, will print out to the default output stream; see <b>RSB_IO_WANT_OUTPUT_STREAM</b> .</p>

<p><b>Parameters</b></p>
<p><i>stream</i> A (FILE*) pointer, as declared in &lt;stdio.h&gt;; can be NULL.
<br/>
<i>errval</i> A valid error flag value (see <b>rsb_err_t</b>).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>See also</b></p>
<p><b>rsb_perror</b>, <b>rsb_strerror_r</b></p> <h3><b>rsb_trans_t</b> rsb_psblas_trans_to_rsb_trans (const char psbtrans)</h3>
<p>Translate a PSBLAS transposition value character to a librsb one. <br/> See the PSBLAS library website/documentation for valid input values.</p>

<p><b>Parameters</b></p>
<p><i>psbtrans</i> Transposition parameter value valid in the PSBLAS library.</p>
<p><b>Returns</b></p>
<p>A valid transposition code; that is <b>RSB_TRANSPOSITION_N</b> for 'N', <b>RSB_TRANSPOSITION_T</b> for 'T', RSB_TRANSPOSITION_C for 'C', (See <b>matrix_transposition_flags_section</b>).</p>
<p>Example snip:</p>

<p><b>See also</b></p>
<p><b>rsb_psblas_trans_to_rsb_trans</b></p> <h3><b>rsb_err_t</b> rsb_spmm (<b>rsb_trans_t</b> transA, const void * alphap, const struct rsb_mtx_t * mtxAp, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const void * Bp, <b>rsb_nnz_idx_t</b> ldB, const void * betap, void * Cp, <b>rsb_nnz_idx_t</b> ldC)</h3>
<p>Updates a dense matrix with the product of sparse matrix by dense matrix; that is, computes $ C &lt;- beta* C + alpha* opa(A) * B $.</p>

<p>$opa( A )=A$ if transA=<b>RSB_TRANSPOSITION_N</b><b>;</b> <br/> <b> $opa( A )= A ^T$ if </b>transA=<b>RSB_TRANSPOSITION_T</b><b>; $opa( A )= A ^H$ if </b>transA=<b>RSB_TRANSPOSITION_C</b><b>; If </b>--enable-rsb-num-threads<b> has been specified at configure time, the </b>RSB_NUM_THREADS<b> environment variable will override the number of executing threads specified by </b>OMP_NUM_THREADS<b>. (See also </b><b>RSB_IO_WANT_EXECUTING_THREADS</b><b>). Setting </b>order=<b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b><b> with </b>ldC=0<b> and </b>ldB=0<b> implies 'compact' defaults, that is no extra stride between the columns.</b></p>

<p><b>Parameters</b></p>
<p><i>transA</i> Transposition parameter for $A$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value (of the same type as matrix).
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>nrhs</i> The number of right hand side vectors (cannot be &lt;1).
<br/>
<i>order</i> A flag among <b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b> and <b>RSB_FLAG_WANT_ROW_MAJOR_ORDER</b>. For contiguous vector arrays, you probably want <b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b>.
<br/>
<i>Bp</i> The input vector array.
<br/>
<i>ldB</i> Leading dimension of Bp array.
<br/>
<i>betap</i> Optional pointer (if NULL, will default to 1) to a numerical value.
<br/>
<i>Cp</i> The output vector array.
<br/>
<i>ldC</i> Leading dimension of Cp array.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>Note</b></p>
<p>Starting from version 1.3, librsb uses C++ kernels for <b>rsb_spmv</b>/<b>rsb_spmm</b>. Assuming you configured --enable-debug-getenvs, you may set environment variable RSB_WANT_RSBPP=0 to turn use the old C kernels.</p>
<p><b>See also</b></p>
<p><b>rsb_spmv</b>, <b>rsb_spmm</b>, rsb_spata, <b>rsb_tune_spmm</b></p> <h3>struct rsb_mtx_t * rsb_spmsp (<b>rsb_type_t</b> typecode, <b>rsb_trans_t</b> transA, const void * alphap, const struct rsb_mtx_t * mtxAp, <b>rsb_trans_t</b> transB, const void * betap, const struct rsb_mtx_t * mtxBp, <b>rsb_err_t</b> * errvalp)</h3>
<p>Computes the weighted product of two sparse matrices in a new sparse matrix (also known as SpGEMM operation): $C &lt;- alpha * opa(A) * beta * opb(B) $ Symmetry/Hermitian flags are ignored by this operation.</p>

<p>$opa( A )=A$ if transA=<b>RSB_TRANSPOSITION_N</b><b>;</b> <br/> <b> $opa( A )= A ^T$ if </b>transA=<b>RSB_TRANSPOSITION_T</b><b>; $opa( A )= A ^H$ if </b>transA=<b>RSB_TRANSPOSITION_C</b><b>; $opb( B )=B$ if </b>transB=<b>RSB_TRANSPOSITION_N</b><b>;</b> <br/> <b> $opb( B )= B ^T$ if </b>transB=<b>RSB_TRANSPOSITION_T</b><b>; $opb( B )= B ^H$ if </b>transB=<b>RSB_TRANSPOSITION_C</b><b>;</b></p>

<p><b>Parameters</b></p>
<p><i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>transA</i> Transposition parameter for $A$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value (of the same type as matrix).
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>transB</i> Transposition parameter for $B$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>betap</i> Optional pointer (if NULL, will default to 1) to a numerical value.
<br/>
<i>mtxBp</i> Valid rsb_mtx_t pointer to matrix $B$ representation.
<br/>
<i>errvalp</i> An optional (can be NULL) pointer to <b>rsb_err_t</b> where the error status will be written to.</p>
<p><b>Returns</b></p>
<p>On success, a valid pointer (struct rsb_mtx_t*) to the newly allocated matrix structure; on error, NULL.</p>
<p>Example snip:</p>

<pre>        const rsb_trans_t transA = RSB_TRANSPOSITION_N;
        const rsb_trans_t transB = RSB_TRANSPOSITION_N;
        RSB_DEFAULT_TYPE *alphap = NULL;
        RSB_DEFAULT_TYPE *betap = NULL;
        struct rsb_mtx_t * mtxCp = NULL;
        mtxCp = rsb_spmsp(typecode, transA, alphap, mtxAp,
                 transB, betap, mtxAp, &amp;errval);
        if( !mtxCp )
        {
                printf(&quot;Error calling rsb_spmsp!\n&quot;);
                goto err;
        }       
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_spmsp!\n&quot;);
                goto err;
        }
</pre>
<p><b>Warning</b></p>
<p>Parameters alphap,betap,transA,transB are not yet taken in consideration. The following defaults are valid: $alpha=1.0$ and $beta=1.0$, and transA=transB=<b>RSB_TRANSPOSITION_N</b><b>.</b></p>
<p><b>See also</b></p>
<p><b>rsb_spmsp_to_dense</b>, <b>rsb_sppsp</b>, <b>rsb_spmsp</b>, <b>rsb_mtx_add_to_dense</b></p> <h3><b>rsb_err_t</b> rsb_spmsp_to_dense (<b>rsb_type_t</b> typecode, <b>rsb_trans_t</b> transA, const void * alphap, const struct rsb_mtx_t * mtxAp, <b>rsb_trans_t</b> transB, const void * betap, const struct rsb_mtx_t * mtxBp, <b>rsb_nnz_idx_t</b> ldC, <b>rsb_nnz_idx_t</b> nrC, <b>rsb_nnz_idx_t</b> ncC, <b>rsb_bool_t</b> rowmajorC, void * Cp)</h3>
<p>Computes the product of sparse matrices and adds it to a dense matrix: $C &lt;- alpha opa(A) * beta * opb(B) $.</p>

<p>$opa( A )=A$ if transA=<b>RSB_TRANSPOSITION_N</b><b>;</b> <br/> <b> $opa( A )= A ^T$ if </b>transA=<b>RSB_TRANSPOSITION_T</b><b>; $opa( A )= A ^H$ if </b>transA=<b>RSB_TRANSPOSITION_C</b><b>; $opb( B )=B$ if </b>transB=<b>RSB_TRANSPOSITION_N</b><b>;</b> <br/> <b> $opb( B )= B ^T$ if </b>transB=<b>RSB_TRANSPOSITION_T</b><b>; $opb( B )= B ^H$ if </b>transB=<b>RSB_TRANSPOSITION_C</b><b>;</b></p>

<p><b>Parameters</b></p>
<p><i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>transA</i> Transposition parameter for $A$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value (of the same type as matrix).
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>transB</i> Transposition parameter for $B$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>betap</i> Optional pointer (if NULL, will default to 1) to a numerical value.
<br/>
<i>mtxBp</i> Valid rsb_mtx_t pointer to matrix $B$ representation.
<br/>
<i>ldC</i> Leading dimension of Cp array.
<br/>
<i>nrC,ncC</i> The number of rows and columns for the dense matrix $C$.
<br/>
<i>rowmajorC</i> <b>RSB_BOOL_TRUE</b> if the dense matrix $C$ is considered stored as row major, or <b>RSB_BOOL_FALSE</b> if as column major.
<br/>
<i>Cp</i> Array representing the dense matrix $C$.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>Warning</b></p>
<p>Parameters alphap,betap,transA,transB are not yet taken in consideration. The following defaults are valid: $alpha=1.0$ and $beta=1.0$, and transA=transB=<b>RSB_TRANSPOSITION_N</b><b>.</b></p>
<p>Example snip:</p>

<pre>        const rsb_nnz_idx_t ldC = 4, nrC = 3, ncC = 3;
        const rsb_bool_t rowmajorC = RSB_BOOL_TRUE;
        RSB_DEFAULT_TYPE Cp[ /*ldC*nrC*/ ] = {
                0, 0, 0, -99,
                0, 0, 0, -99,
                0, 0, 0, -99
        };
        const rsb_trans_t transA = RSB_TRANSPOSITION_N;
        const rsb_trans_t transB = RSB_TRANSPOSITION_N;
        RSB_DEFAULT_TYPE *alphap = NULL;
        RSB_DEFAULT_TYPE *betap = NULL;
        errval = rsb_spmsp_to_dense(typecode, transA, alphap, mtxAp,
                 transB, betap, mtxAp , ldC, nrC, ncC, rowmajorC, Cp);
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_spmsp_to_dense!\n&quot;);
                goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_spmsp_to_dense</b>, <b>rsb_sppsp</b>, <b>rsb_spmsp</b>, <b>rsb_mtx_add_to_dense</b></p> <h3><b>rsb_err_t</b> rsb_spmv (<b>rsb_trans_t</b> transA, const void * alphap, const struct rsb_mtx_t * mtxAp, const void * Xp, <b>rsb_coo_idx_t</b> incX, const void * betap, void * Yp, <b>rsb_coo_idx_t</b> incY)</h3>
<p>Multiplies a sparse matrix $opa(A)$ by a vector $X$, updating vector $Y$. <br/> Computes $Y &lt;- beta Y + alpha * opa(A) * X $. <br/> It is not allowed to supply same Xp and Yp (that is, Xp==Yp). <br/> $opa( A )=A$ if transA=<b>RSB_TRANSPOSITION_N</b><b>;</b> <br/> <b> $opa( A )= A ^T$ if </b>transA=<b>RSB_TRANSPOSITION_T</b><b>; $opa( A )= A ^H$ if </b>transA=<b>RSB_TRANSPOSITION_C</b><b>; If </b>--enable-rsb-num-threads<b> has been specified at configure time, the </b>RSB_NUM_THREADS<b> environment variable will override the number of executing threads specified by </b>OMP_NUM_THREADS<b>. (See also </b><b>RSB_IO_WANT_EXECUTING_THREADS</b><b>).</b></p>

<p><b>Parameters</b></p>
<p><i>transA</i> Transposition parameter for $A$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value (of the same type as matrix).
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>Xp</i> The input vector array.
<br/>
<i>incX</i> Spacing of vector elements in each input vector array (&gt;=1).
<br/>
<i>betap</i> Optional pointer (if NULL, will default to 1) to a numerical value.
<br/>
<i>Yp</i> The output array vector.
<br/>
<i>incY</i> Spacing of vector elements in each output vector array (&gt;=1).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Example snip:</p>

<pre>        if((errval = 
                rsb_spmv(RSB_TRANSPOSITION_N,&amp;one,mtxAp,B,1,&amp;one,X,1))
                        != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error performing a multiplication!\n&quot;);
                goto err;
        }
</pre>
<p><b>Note</b></p>
<p>Starting from version 1.3, librsb uses C++ kernels for <b>rsb_spmv</b>/<b>rsb_spmm</b>. Assuming you configured --enable-debug-getenvs, you may set environment variable RSB_WANT_RSBPP=0 to turn use the old C kernels.</p>
<p><b>See also</b></p>
<p><b>rsb_spmv</b>, <b>rsb_spmm</b>, rsb_spata, <b>rsb_tune_spmm</b></p> <h3>struct rsb_mtx_t * rsb_sppsp (<b>rsb_type_t</b> typecode, <b>rsb_trans_t</b> transA, const void * alphap, const struct rsb_mtx_t * mtxAp, <b>rsb_trans_t</b> transB, const void * betap, const struct rsb_mtx_t * mtxBp, <b>rsb_err_t</b> * errvalp)</h3>
<p>Computes the weighted sum of two sparse matrices, returning a new matrix: $C &lt;- alpha* transA(A) + beta* transB{B} $ Symmetry flags are ignored in this operation.</p>

<p>$opa( A )=A$ if transA=<b>RSB_TRANSPOSITION_N</b><b>;</b> <br/> <b> $opa( A )= A ^T$ if </b>transA=<b>RSB_TRANSPOSITION_T</b><b>; $opa( A )= A ^H$ if </b>transA=<b>RSB_TRANSPOSITION_C</b><b>; $opb( B )=B$ if </b>transB=<b>RSB_TRANSPOSITION_N</b><b>;</b> <br/> <b> $opb( B )= B ^T$ if </b>transB=<b>RSB_TRANSPOSITION_T</b><b>; $opb( B )= B ^H$ if </b>transB=<b>RSB_TRANSPOSITION_C</b><b>;</b></p>

<p><b>Parameters</b></p>
<p><i>typecode</i> A valid type code for the given (numerical array) input pointer (see <b>matrix_type_symbols_section</b>).
<br/>
<i>transA</i> Transposition parameter for $A$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value (of the same type as matrix).
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>transB</i> Transposition parameter for $B$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>betap</i> Optional pointer (if NULL, will default to 1) to a numerical value.
<br/>
<i>mtxBp</i> Valid rsb_mtx_t pointer to matrix $B$ representation.
<br/>
<i>errvalp</i> An optional (can be NULL) pointer to <b>rsb_err_t</b> where the error status will be written to.</p>
<p><b>Returns</b></p>
<p>On success, a valid pointer (struct rsb_mtx_t*) to the newly allocated matrix structure; on error, NULL.</p>
<p>Example snip:</p>

<pre>        const rsb_trans_t transA = RSB_TRANSPOSITION_N;
        const rsb_trans_t transB = RSB_TRANSPOSITION_N;
        RSB_DEFAULT_TYPE *alphap = NULL;
        RSB_DEFAULT_TYPE *betap = NULL;
        struct rsb_mtx_t * mtxCp = NULL;
        mtxCp = rsb_sppsp(typecode, transA, alphap, mtxAp,
                 transB, betap, mtxAp, &amp;errval);
        if( !mtxCp )
        {
                printf(&quot;Error calling rsb_sppsp!\n&quot;);
                goto err;
        }       
        if(errval != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error calling rsb_sppsp!\n&quot;);
                goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_spmsp_to_dense</b>, <b>rsb_sppsp</b>, <b>rsb_spmsp</b>, <b>rsb_mtx_add_to_dense</b></p>
<p><b>Warning</b></p>
<p>This function has not been thoroughly tested.</p>
<p>This function is not optimized.</p> <h3><b>rsb_err_t</b> rsb_spsm (<b>rsb_trans_t</b> transT, const void * alphap, const struct rsb_mtx_t * mtxTp, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const void * betap, const void * Bp, <b>rsb_nnz_idx_t</b> ldB, void * Cp, <b>rsb_nnz_idx_t</b> ldC)</h3>
<p>Computes $Y &lt;- alpha * opt( T )^{-1} * B $, with upper or lower triangular $T$.</p>

<p>$opt( T )=T$ if transT=<b>RSB_TRANSPOSITION_N</b><b>;</b> <br/> <b> $opt( T )= T ^T$ if </b>transT=<b>RSB_TRANSPOSITION_T</b><b>; $opt( T )= T ^H$ if </b>transT=<b>RSB_TRANSPOSITION_C</b><b>;</b></p>

<p><b>Parameters</b></p>
<p><i>transT</i> Transposition parameter for $T$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value (of the same type as matrix).
<br/>
<i>mtxTp</i> Valid rsb_mtx_t pointer to matrix $T$ representation. The matrix must be triangular; that is, it must have been allocated with either <b>RSB_FLAG_LOWER_TRIANGULAR</b> or <b>RSB_FLAG_UPPER_TRIANGULAR</b> flags.
<br/>
<i>nrhs</i> The number of right hand side vectors (cannot be &lt;1).
<br/>
<i>order</i> A flag among <b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b> and <b>RSB_FLAG_WANT_ROW_MAJOR_ORDER</b>. For contiguous vector arrays, you probably want <b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b>.
<br/>
<i>betap</i> Optional pointer (if NULL, will default to 1) to a numerical value.
<br/>
<i>Bp</i> The input vector array.
<br/>
<i>ldB</i> Leading dimension of Bp array.
<br/>
<i>Cp</i> The output vector array.
<br/>
<i>ldC</i> Leading dimension of Cp array.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p><b>See also</b></p>
<p><b>rsb_spsm</b>, <b>rsb_spsv</b>, <b>rsb_tune_spsm</b></p> <h3><b>rsb_err_t</b> rsb_spsv (<b>rsb_trans_t</b> transT, const void * alphap, const struct rsb_mtx_t * mtxTp, const void * Xp, <b>rsb_coo_idx_t</b> incX, void * Yp, <b>rsb_coo_idx_t</b> incY)</h3>
<p>Computes $Y &lt;- alpha * opt( T )^{-1} * X $, with upper or lower triangular $T$. It is allowed to supply same Xp and Yp (that is, Xp==Yp).</p>

<p>$opt( T )=T$ if transT=<b>RSB_TRANSPOSITION_N</b><b>;</b> <br/> <b> $opt( T )= T ^T$ if </b>transT=<b>RSB_TRANSPOSITION_T</b><b>; $opt( T )= T ^H$ if </b>transT=<b>RSB_TRANSPOSITION_C</b><b>;</b></p>

<p><b>Parameters</b></p>
<p><i>transT</i> Transposition parameter for $T$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value (of the same type as matrix).
<br/>
<i>mtxTp</i> Valid rsb_mtx_t pointer to matrix $T$ representation. The matrix must be triangular; that is, it must have been allocated with either <b>RSB_FLAG_LOWER_TRIANGULAR</b> or <b>RSB_FLAG_UPPER_TRIANGULAR</b> flags.
<br/>
<i>Xp</i> The input vector array.
<br/>
<i>incX</i> Spacing of vector elements in each input vector array (&gt;=1).
<br/>
<i>Yp</i> The output array vector.
<br/>
<i>incY</i> Spacing of vector elements in each output vector array (&gt;=1).</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error. If --enable-zero-division-checks-on-solve was specified at configure time, attempts to solve a triangular matrix with zeroes on a diagonal will fail.</p>
<p>Example backsolving a triangular system:</p>

<pre>        if((errval = rsb_spsv(RSB_TRANSPOSITION_N,&amp;one,mtxAp,X,1,X,1))
                        != RSB_ERR_NO_ERROR )
        {
                printf(&quot;Error performing triangular solve!\n&quot;);
                goto err;
        }
</pre>
<p><b>See also</b></p>
<p><b>rsb_spsm</b>, <b>rsb_spsv</b>, <b>rsb_tune_spsm</b></p> <h3><b>rsb_err_t</b> rsb_strerror_r (<b>rsb_err_t</b> errval, <b>rsb_char_t</b> * buf, size_t buflen)</h3>
<p>Writes a textual description of an error code in the specified string buffer. No more than buflen characters will be written (comprehensive of the terminating NUL character). No action will be performed on <b>RSB_ERR_NO_ERROR</b><b>. Notice too that error flags cannot be added in the way flags are (e.g. </b><b>(</b><b>RSB_ERR_GENERIC_ERROR</b><b>|</b><b>RSB_ERR_BADARGS</b><b>) evaluates to </b><b>RSB_ERR_GENERIC_ERROR</b><b>).</b></p>

<p><b>Parameters</b></p>
<p><i>errval</i> A valid error flag value (see <b>rsb_err_t</b>).
<br/>
<i>buf</i> A valid string buffer pointer where to write to.
<br/>
<i>buflen</i> The string buffer length.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>Examples:</p>

<pre>                        char errbuf[256];
                        rsb_strerror_r(errval,&amp;errbuf[0],sizeof(errbuf));
                        printf(&quot;Failed setting the&quot;
                        &quot; RSB_IO_WANT_EXTRA_VERBOSE_INTERFACE&quot;
                        &quot; library option (reason string:\n%s).\n&quot;,errbuf);
</pre>
<p> <br/> or</p>

<pre>        rsb_err_t errval = RSB_ERR_INTERNAL_ERROR;
        // ...
        
        if(errval != RSB_ERR_NO_ERROR)
        {
                char errbuf[256];
                rsb_strerror_r(errval,&amp;errbuf[0],sizeof(errbuf));
                // error handling ...
</pre>
<p><b>See also</b></p>
<p><b>rsb_perror</b>, <b>rsb_strerror_r</b></p> <h3><b>rsb_time_t</b> rsb_time (void )</h3>
<p>Returns the current time in seconds. This function is meant to be used for computing wall clock time intervals (e.g.: for benchmarking purposes). The user should not rely on this function for absolute time computations.</p>

<p><b>Returns</b></p>
<p>A value for the current time, in seconds.</p>
<p><b>See also</b></p>
<p><b>rsb_time</b>, <b>rsb_coo_sort</b></p> <h3><b>rsb_err_t</b> rsb_tune_spmm (struct rsb_mtx_t ** mtxOpp, <b>rsb_real_t</b> * sfp, <b>rsb_int_t</b> * tnp, <b>rsb_int_t</b> maxr, <b>rsb_time_t</b> maxt, <b>rsb_trans_t</b> transA, const void * alphap, const struct rsb_mtx_t * mtxAp, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const void * Bp, <b>rsb_nnz_idx_t</b> ldB, const void * betap, void * Cp, <b>rsb_nnz_idx_t</b> ldC)</h3>
<p>An auto-tuner: optimizes either the matrix instance, the thread count or both for the <b>rsb_spmm</b> operation.</p>

<p>The tuner works by evaluating different instances and working threads variants. The instance leading to faster operation time will be retained and given back to the user in *mtxOpp. If nrhs==1 and order==<b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b><b>, unitary stride vectors are assumed. In case of error, the original input matrix shall be unaffected. It is possible to specify the leading dimensions of </b>Bp<b>,Cp implicitly, with </b>ldB=0<b> and </b>ldC=0<b>: in this case, their values will be computed internally and if </b>Bp!=NULL<b>,Cp!=NULL, they will be assumed of being sufficiently sized. Values of </b>nrhs&lt;1<b> will be treated as 1. </b>Bp<b>, </b>Cp<b> can be </b>NULL:<b> temporary vectors will be allocated, used, and deallocated within the tuner. If </b>mtxOpp=NULL<b> and </b>*tnp!=NULL<b> the best thread count will be probed for the matrix given in </b>mtxAp<b>. Please note that if threads-only tuning is requested and matrix has too few leaves (see </b><b>RSB_MIF_LEAVES_COUNT__TO__RSB_BLK_INDEX_T</b><b>), tuning will not work. If </b>mtxAp==NULL<b>, then the </b>*mtxOpp<b> instance will be used; however in this case, if a better instance is found, the original will be destroyed as with </b><b>rsb_mtx_free()</b><b>. The case </b>mtxAp!=NULL&amp;&amp;*mtxOpp!=NULL<b> is illegal and will cause error code </b><b>RSB_ERR_BADARGS</b><b> to be returned.</b></p>
<p><b>Parameters</b></p>
<p><i>mtxOpp</i> Optimal matrix structure pointer will be assigned to *mtxOpp (it may occur that *mtxOpp==mtxAp on output). If mtxOpp is NULL then no data structure optimization will be attempted; rather, only optimal threads search will occur (tnp must be not NULL then).
<br/>
<i>sfp</i> Achieved speedup factor will be written to *sfp (unless sfp==NULL).
<br/>
<i>tnp</i> If tnp==NULL on input, the current thread count will be utilized. Otherwise, if *tnp&gt;0, then *tnp will be used as first suggestion in optimal thread count searching. If tnp!=NULL ,on output *tnp will be set to contain the optimal number of threads. Then, the user is expected to set this number of threads using e.g.: <b>RSB_REINIT_SINGLE_VALUE_SET(RSB_IO_WANT_EXECUTING_THREADS,tnp,errval)</b><b>. Please note that this will affect the whole library operation, not only this matrix.</b>
<br/>
<i>maxr</i> Optimizer rounds max count. If &lt;1, will be treated as 1; if 0 will be decided automatically. Max is <b>RSB_CONST_MAX_TUNING_ROUNDS</b>.
<br/>
<i>maxt</i> Maximum time (in seconds) per optimization round (does not take in account conversion time). If maxt&lt;0.0 is provided, -ceil(maxt) will be interpreted as number of iterations to check for each operation time sample. If maxt==0.0 is provided, a default choice will be made instead.
<br/>
<i>transA</i> Transposition parameter for $A$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value (of the same type as matrix).
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>nrhs</i> The number of right hand side vectors (cannot be &lt;1).
<br/>
<i>order</i> A flag among <b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b> and <b>RSB_FLAG_WANT_ROW_MAJOR_ORDER</b>. For contiguous vector arrays, you probably want <b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b>.
<br/>
<i>Bp</i> The input vector array. If NULL, a temporary, internally allocated copy will be used.
<br/>
<i>ldB</i> Leading dimension of Bp array.
<br/>
<i>betap</i> Optional pointer (if NULL, will default to 1) to a numerical value.
<br/>
<i>Cp</i> The output vector array. If NULL, a temporary, internally allocated copy will be used.
<br/>
<i>ldC</i> Leading dimension of Cp array.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>

<pre>      Examples:</pre>

<pre>// obtain best thread count for mtxAp:
errval = rsb_tune_spmm(NULL  ,&amp;sf,&amp;tn ,maxr,maxt,transA,&amp;alpha,mtxAp,nrhs,order,Bp,ldB,&amp;beta,Cp,ldC);
// obtain best thread count for mtxAp; Bp and Cp will be allocated by the tuner:
errval = rsb_tune_spmm(NULL  ,&amp;sf,&amp;tn ,maxr,maxt,transA,&amp;alpha,mtxAp,nrhs,order,NULL,0,&amp;beta,NULL,0);
// obtain best clone of mtxAp (for current thread count):
assert(mtxOp == NULL &amp;&amp; mtxAp != NULL);
errval = rsb_tune_spmm(&amp;mtxOp,&amp;sf,NULL,maxr,maxt,transA,&amp;alpha,mtxAp,nrhs,order,Bp,ldB,&amp;beta,Cp,ldC);
// obtain best clone of mtxAp and best thread count:
assert(mtxOp == NULL &amp;&amp; mtxAp != NULL);
errval = rsb_tune_spmm(&amp;mtxOp,&amp;sf,&amp;tn ,maxr,maxt,transA,&amp;alpha,mtxAp,nrhs,order,Bp,ldB,&amp;beta,Cp,ldC);
// replace mtxAp with best clone (if any):
errval = rsb_tune_spmm(&amp;mtxAp,&amp;sf,NULL,maxr,maxt,transA,&amp;alpha,NULL ,nrhs,order,Bp,ldB,&amp;beta,Cp,ldC);
// replace mtxAp with best clone (if any) and obtain best thread count:
errval = rsb_tune_spmm(&amp;mtxAp,&amp;sf,&amp;tn ,maxr,maxt,transA,&amp;alpha,NULL ,nrhs,order,Bp,ldB,&amp;beta,Cp,ldC);
// illegal call:
assert(mtxOp != NULL &amp;&amp; mtxAp != NULL);
errval = rsb_tune_spmm(&amp;mtxOp,&amp;sf,&amp;tn ,maxr,maxt,transA,&amp;alpha,mtxAp,nrhs,order,Bp,ldB,&amp;beta,Cp,ldC);
</pre>
<p><b>Warning</b></p>
<p>This function is still experimental. In case of error, although the matrix shall be unaffected, the library status may be affected (e.g.: execution thread count, default matrix subdivision).</p>
<p><b>Todo</b></p>
<p>Autotuning functionality is still object of much research. Need support for lightweight, threads-only optimization.</p>
<p>Sample matrix sparse block structure before tuning <br/> Sample matrix sparse block structure after tuning <br/> <b>See also</b></p>
<p><b>rsb_spmv</b>, <b>rsb_spmm</b>, rsb_spata, <b>rsb_tune_spmm</b></p> <h3><b>rsb_err_t</b> rsb_tune_spsm (struct rsb_mtx_t ** mtxOpp, <b>rsb_real_t</b> * sfp, <b>rsb_int_t</b> * tnp, <b>rsb_int_t</b> maxr, <b>rsb_time_t</b> maxt, <b>rsb_trans_t</b> transA, const void * alphap, const struct rsb_mtx_t * mtxAp, <b>rsb_coo_idx_t</b> nrhs, <b>rsb_flags_t</b> order, const void * Bp, <b>rsb_nnz_idx_t</b> ldB, const void * betap, void * Cp, <b>rsb_nnz_idx_t</b> ldC)</h3>
<p>An auto-tuner: optimizes either the matrix instance, the thread count or both for the <b>rsb_spsm</b> operation.</p>

<p>The tuner works by evaluating different instances and working threads variants. The instance leading to faster operation time will be retained and given back to the user in *mtxOpp. If nrhs==1 and order==<b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b><b>, unitary stride vectors are assumed. In case of error, the original input matrix shall be unaffected. It is possible to specify the leading dimensions of </b>Bp<b>,Cp implicitly, with </b>ldB=0<b> and </b>ldC=0<b>: in this case, their values will be computed internally and if </b>Bp!=NULL<b>,Cp!=NULL, they will be assumed of being sufficiently sized. Values of </b>nrhs&lt;1<b> will be treated as 1. </b>Bp<b>, </b>Cp<b> can be </b>NULL:<b> temporary vectors will be allocated, used, and deallocated within the tuner. If </b>mtxOpp=NULL<b> and </b>*tnp!=NULL<b> the best thread count will be probed for the matrix given in </b>mtxAp<b>. Please note that if threads-only tuning is requested and matrix has too few leaves (see </b><b>RSB_MIF_LEAVES_COUNT__TO__RSB_BLK_INDEX_T</b><b>), tuning will not work. If </b>mtxAp==NULL<b>, then the </b>*mtxOpp<b> instance will be used; however in this case, if a better instance is found, the original will be destroyed as with </b><b>rsb_mtx_free()</b><b>. The case </b>mtxAp!=NULL&amp;&amp;*mtxOpp!=NULL<b> is illegal and will cause error code </b><b>RSB_ERR_BADARGS</b><b> to be returned.</b></p>
<p><b>Parameters</b></p>
<p><i>mtxOpp</i> Optimal matrix structure pointer will be assigned to *mtxOpp (it may occur that *mtxOpp==mtxAp on output). If mtxOpp is NULL then no data structure optimization will be attempted; rather, only optimal threads search will occur (tnp must be not NULL then).
<br/>
<i>sfp</i> Achieved speedup factor will be written to *sfp (unless sfp==NULL).
<br/>
<i>tnp</i> If tnp==NULL on input, the current thread count will be utilized. Otherwise, if *tnp&gt;0, then *tnp will be used as first suggestion in optimal thread count searching. If tnp!=NULL ,on output *tnp will be set to contain the optimal number of threads. Then, the user is expected to set this number of threads using e.g.: <b>RSB_REINIT_SINGLE_VALUE_SET(RSB_IO_WANT_EXECUTING_THREADS,tnp,errval)</b><b>. Please note that this will affect the whole library operation, not only this matrix.</b>
<br/>
<i>maxr</i> Optimizer rounds max count. If &lt;1, will be treated as 1; if 0 will be decided automatically. Max is <b>RSB_CONST_MAX_TUNING_ROUNDS</b>.
<br/>
<i>maxt</i> Maximum time (in seconds) per optimization round (does not take in account conversion time). If maxt&lt;0.0 is provided, -ceil(maxt) will be interpreted as number of iterations to check for each operation time sample. If maxt==0.0 is provided, a default choice will be made instead.
<br/>
<i>transA</i> Transposition parameter for $A$ (see <b>matrix_transposition_flags_section</b>).
<br/>
<i>alphap</i> Optional pointer (if NULL, will default to 1) to a numerical value (of the same type as matrix).
<br/>
<i>mtxAp</i> Valid rsb_mtx_t pointer to matrix $A$ representation.
<br/>
<i>nrhs</i> The number of right hand side vectors (cannot be &lt;1).
<br/>
<i>order</i> A flag among <b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b> and <b>RSB_FLAG_WANT_ROW_MAJOR_ORDER</b>. For contiguous vector arrays, you probably want <b>RSB_FLAG_WANT_COLUMN_MAJOR_ORDER</b>.
<br/>
<i>Bp</i> The input vector array. If NULL, a temporary, internally allocated copy will be used.
<br/>
<i>ldB</i> Leading dimension of Bp array.
<br/>
<i>betap</i> Optional pointer (if NULL, will default to 1) to a numerical value.
<br/>
<i>Cp</i> The output vector array. If NULL, a temporary, internally allocated copy will be used.
<br/>
<i>ldC</i> Leading dimension of Cp array.</p>
<p><b>Returns</b></p>
<p><b>RSB_ERR_NO_ERROR</b> on correct operation, an error code otherwise. You can use <b>rsb_strerror_r()</b> or <b>rsb_perror()</b> to get more information about the error.</p>
<p>If --enable-zero-division-checks-on-solve was specified at configure time, attempts to solve a triangular matrix with zeroes on a diagonal will fail.</p>
<p><b>Warning</b></p>
<p>This function is still experimental. In case of error, although the matrix shall be unaffected, the library status may be affected (e.g.: execution thread count, default matrix subdivision).</p>
<p><b>Todo</b></p>
<p>Autotuning functionality is still object of much research. Need support for lightweight, threads-only optimization.</p>
<p>Sample matrix sparse block structure before tuning <br/> Sample matrix sparse block structure after tuning <br/> <b>See also</b></p>
<p><b>rsb_spsm</b>, <b>rsb_spsv</b>, <b>rsb_tune_spsm</b></p>
<p><b>rsb_tune_spmm</b></p> <h2>Author</h2>
<p>librsb was written by Michele Martone; this documentation has been generated by Doxygen.</p> <h2>SEE ALSO</h2>
<p><b>rsb-examples</b> <b>rsb-spblas.h</b> <b>rsb.h</b> <b>rsb.hpp</b></p>
