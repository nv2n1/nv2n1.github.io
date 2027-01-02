---
title: "rsb-spblas.h(3)"
name: "rsb-spblas-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsb-spblas-h/"
description: "librsb – rsb-spblas.h – The Sparse BLAS interface to librsb (blas_sparse.h, rsb_blas_sparse.F90)"
---

<p>librsb – rsb-spblas.h - The Sparse BLAS interface to librsb (blas_sparse.h, rsb_blas_sparse.F90)</p> <h2>DESCRIPTION</h2><p> - A Sparse BLAS interface (see http://www.netlib.org/blas/blast-forum/) to ons) is supported in a basic way. Level 2 (sparse matrix-dense vector operations) is supported fully. Level 3 (sparse matrix-dense matrix operations) is supported as a wrapper around Level 2.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int BLAS_susdot (const enum blas_conj_type conj, const int nnz, const float *x, const int *indx, const float *y, const int incy, float *r, const enum blas_base_type index_base)
void blas_susdot_ (const enum blas_conj_type *conj, const int *nnz, const float *x, const int *indx, const float *y, const int *incy, float *r, const enum blas_base_type *index_base, int *istat)
int BLAS_dusdot (const enum blas_conj_type conj, const int nnz, const double *x, const int *indx, const double *y, const int incy, double *r, const enum blas_base_type index_base)
void blas_dusdot_ (const enum blas_conj_type *conj, const int *nnz, const double *x, const int *indx, const double *y, const int *incy, double *r, const enum blas_base_type *index_base, int *istat)
int BLAS_cusdot (const enum blas_conj_type conj, const int nnz, const void *x, const int *indx, const void *y, const int incy, void *r, const enum blas_base_type index_base)
void blas_cusdot_ (const enum blas_conj_type *conj, const int *nnz, const void *x, const int *indx, const void *y, const int *incy, void *r, const enum blas_base_type *index_base, int *istat)
int BLAS_zusdot (const enum blas_conj_type conj, const int nnz, const void *x, const int *indx, const void *y, const int incy, void *r, const enum blas_base_type index_base)
void blas_zusdot_ (const enum blas_conj_type *conj, const int *nnz, const void *x, const int *indx, const void *y, const int *incy, void *r, const enum blas_base_type *index_base, int *istat)
int BLAS_susaxpy (const int nnz, float alpha, const float *x, const int *indx, float *y, const int incy, const enum blas_base_type index_base)
void blas_susaxpy_ (const int *nnz, float *alpha, const float *x, const int *indx, float *y, const int *incy, const enum blas_base_type *index_base, int *istat)
int BLAS_dusaxpy (const int nnz, double alpha, const double *x, const int *indx, double *y, const int incy, const enum blas_base_type index_base)
void blas_dusaxpy_ (const int *nnz, double *alpha, const double *x, const int *indx, double *y, const int *incy, const enum blas_base_type *index_base, int *istat)
int BLAS_cusaxpy (const int nnz, const void *alpha, const void *x, const int *indx, void *y, const int incy, const enum blas_base_type index_base)
void blas_cusaxpy_ (const int *nnz, const void *alpha, const void *x, const int *indx, void *y, const int *incy, const enum blas_base_type *index_base, int *istat)
int BLAS_zusaxpy (const int nnz, const void *alpha, const void *x, const int *indx, void *y, const int incy, const enum blas_base_type index_base)
void blas_zusaxpy_ (const int *nnz, const void *alpha, const void *x, const int *indx, void *y, const int *incy, const enum blas_base_type *index_base, int *istat)
int BLAS_susga (const int nnz, const float *y, const int incy, float *x, const int *indx, const enum blas_base_type index_base)
void blas_susga_ (const int *nnz, const float *y, const int *incy, float *x, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_dusga (const int nnz, const double *y, const int incy, double *x, const int *indx, const enum blas_base_type index_base)
void blas_dusga_ (const int *nnz, const double *y, const int *incy, double *x, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_cusga (const int nnz, const void *y, const int incy, void *x, const int *indx, const enum blas_base_type index_base)
void blas_cusga_ (const int *nnz, const void *y, const int *incy, void *x, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_zusga (const int nnz, const void *y, const int incy, void *x, const int *indx, const enum blas_base_type index_base)
void blas_zusga_ (const int *nnz, const void *y, const int *incy, void *x, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_susgz (const int nnz, float *y, const int incy, float *x, const int *indx, const enum blas_base_type index_base)
void blas_susgz_ (const int *nnz, float *y, const int *incy, float *x, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_dusgz (const int nnz, double *y, const int incy, double *x, const int *indx, const enum blas_base_type index_base)
void blas_dusgz_ (const int *nnz, double *y, const int *incy, double *x, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_cusgz (const int nnz, void *y, const int incy, void *x, const int *indx, const enum blas_base_type index_base)
void blas_cusgz_ (const int *nnz, void *y, const int *incy, void *x, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_zusgz (const int nnz, void *y, const int incy, void *x, const int *indx, const enum blas_base_type index_base)
void blas_zusgz_ (const int *nnz, void *y, const int *incy, void *x, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_sussc (const int nnz, const float *x, float *y, const int incy, const int *indx, const enum blas_base_type index_base)
void blas_sussc_ (const int *nnz, const float *x, float *y, const int *incy, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_dussc (const int nnz, const double *x, double *y, const int incy, const int *indx, const enum blas_base_type index_base)
void blas_dussc_ (const int *nnz, const double *x, double *y, const int *incy, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_cussc (const int nnz, const void *x, void *y, const int incy, const int *indx, const enum blas_base_type index_base)
void blas_cussc_ (const int *nnz, const void *x, void *y, const int *incy, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_zussc (const int nnz, const void *x, void *y, const int incy, const int *indx, const enum blas_base_type index_base)
void blas_zussc_ (const int *nnz, const void *x, void *y, const int *incy, const int *indx, const enum blas_base_type *index_base, int *istat)
int BLAS_susmv (const enum blas_trans_type transA, float alpha, const blas_sparse_matrix A, const float *x, const int incx, float *y, const int incy)
void blas_susmv_ (const enum blas_trans_type *transA, float *alpha, const blas_sparse_matrix *A, const float *x, const int *incx, float *y, const int *incy, int *istat)
int BLAS_dusmv (const enum blas_trans_type transA, double alpha, const blas_sparse_matrix A, const double *x, const int incx, double *y, const int incy)
void blas_dusmv_ (const enum blas_trans_type *transA, double *alpha, const blas_sparse_matrix *A, const double *x, const int *incx, double *y, const int *incy, int *istat)
int BLAS_cusmv (const enum blas_trans_type transA, const void *alpha, const blas_sparse_matrix A, const void *x, const int incx, void *y, const int incy)
void blas_cusmv_ (const enum blas_trans_type *transA, const void *alpha, const blas_sparse_matrix *A, const void *x, const int *incx, void *y, const int *incy, int *istat)
int BLAS_zusmv (const enum blas_trans_type transA, const void *alpha, const blas_sparse_matrix A, const void *x, const int incx, void *y, const int incy)
void blas_zusmv_ (const enum blas_trans_type *transA, const void *alpha, const blas_sparse_matrix *A, const void *x, const int *incx, void *y, const int *incy, int *istat)
int BLAS_sussv (enum blas_trans_type transT, float alpha, const blas_sparse_matrix T, float *x, const int incx)
void blas_sussv_ (enum blas_trans_type *transT, float *alpha, const blas_sparse_matrix *T, float *x, const int *incx, int *istat)
int BLAS_dussv (enum blas_trans_type transT, double alpha, const blas_sparse_matrix T, double *x, const int incx)
void blas_dussv_ (enum blas_trans_type *transT, double *alpha, const blas_sparse_matrix *T, double *x, const int *incx, int *istat)
int BLAS_cussv (enum blas_trans_type transT, const void *alpha, const blas_sparse_matrix T, void *x, const int incx)
void blas_cussv_ (enum blas_trans_type *transT, const void *alpha, const blas_sparse_matrix *T, void *x, const int *incx, int *istat)
int BLAS_zussv (enum blas_trans_type transT, const void *alpha, const blas_sparse_matrix T, void *x, const int incx)
void blas_zussv_ (enum blas_trans_type *transT, const void *alpha, const blas_sparse_matrix *T, void *x, const int *incx, int *istat)
int BLAS_susmm (const enum blas_order_type order, const enum blas_trans_type transA, const int nrhs, float alpha, const blas_sparse_matrix A, const float *b, const int ldb, float *c, const int ldc)
void blas_susmm_ (const enum blas_order_type *order, const enum blas_trans_type *transA, const int *nrhs, float *alpha, const blas_sparse_matrix *A, const float *b, const int *ldb, float *c, const int *ldc, int *istat)
int BLAS_dusmm (const enum blas_order_type order, const enum blas_trans_type transA, const int nrhs, double alpha, const blas_sparse_matrix A, const double *b, const int ldb, double *c, const int ldc)
void blas_dusmm_ (const enum blas_order_type *order, const enum blas_trans_type *transA, const int *nrhs, double *alpha, const blas_sparse_matrix *A, const double *b, const int *ldb, double *c, const int *ldc, int *istat)
int BLAS_cusmm (const enum blas_order_type order, const enum blas_trans_type transA, const int nrhs, const void *alpha, const blas_sparse_matrix A, const void *b, const int ldb, void *c, const int ldc)
void blas_cusmm_ (const enum blas_order_type *order, const enum blas_trans_type *transA, const int *nrhs, const void *alpha, const blas_sparse_matrix *A, const void *b, const int *ldb, void *c, const int *ldc, int *istat)
int BLAS_zusmm (const enum blas_order_type order, const enum blas_trans_type transA, const int nrhs, const void *alpha, const blas_sparse_matrix A, const void *b, const int ldb, void *c, const int ldc)
void blas_zusmm_ (const enum blas_order_type *order, const enum blas_trans_type *transA, const int *nrhs, const void *alpha, const blas_sparse_matrix *A, const void *b, const int *ldb, void *c, const int *ldc, int *istat)
int BLAS_sussm (const enum blas_order_type order, const enum blas_trans_type transT, const int nrhs, float alpha, const blas_sparse_matrix T, float *b, const int ldb)
void blas_sussm_ (const enum blas_order_type *order, const enum blas_trans_type *transT, const int *nrhs, float *alpha, const blas_sparse_matrix *T, float *b, const int *ldb, int *istat)
int BLAS_dussm (const enum blas_order_type order, const enum blas_trans_type transT, const int nrhs, double alpha, const blas_sparse_matrix T, double *b, const int ldb)
void blas_dussm_ (const enum blas_order_type *order, const enum blas_trans_type *transT, const int *nrhs, double *alpha, const blas_sparse_matrix *T, double *b, const int *ldb, int *istat)
int BLAS_cussm (const enum blas_order_type order, const enum blas_trans_type transT, const int nrhs, const void *alpha, const blas_sparse_matrix T, void *b, const int ldb)
void blas_cussm_ (const enum blas_order_type *order, const enum blas_trans_type *transT, const int *nrhs, const void *alpha, const blas_sparse_matrix *T, void *b, const int *ldb, int *istat)
int BLAS_zussm (const enum blas_order_type order, const enum blas_trans_type transT, const int nrhs, const void *alpha, const blas_sparse_matrix T, void *b, const int ldb)
void blas_zussm_ (const enum blas_order_type *order, const enum blas_trans_type *transT, const int *nrhs, const void *alpha, const blas_sparse_matrix *T, void *b, const int *ldb, int *istat)
blas_sparse_matrix BLAS_suscr_begin (int m, int n)
void blas_suscr_begin_ (int *m, int *n, blas_sparse_matrix *A, int *istat)
blas_sparse_matrix BLAS_duscr_begin (int m, int n)
void blas_duscr_begin_ (int *m, int *n, blas_sparse_matrix *A, int *istat)
blas_sparse_matrix BLAS_cuscr_begin (int m, int n)
void blas_cuscr_begin_ (int *m, int *n, blas_sparse_matrix *A, int *istat)
blas_sparse_matrix BLAS_zuscr_begin (int m, int n)
void blas_zuscr_begin_ (int *m, int *n, blas_sparse_matrix *A, int *istat)
blas_sparse_matrix BLAS_suscr_block_begin (int Mb, int Nb, int k, int l)
void blas_suscr_block_begin_ (int *Mb, int *Nb, int *k, int *l, blas_sparse_matrix *A, int *istat)
blas_sparse_matrix BLAS_duscr_block_begin (int Mb, int Nb, int k, int l)
void blas_duscr_block_begin_ (int *Mb, int *Nb, int *k, int *l, blas_sparse_matrix *A, int *istat)
blas_sparse_matrix BLAS_cuscr_block_begin (int Mb, int Nb, int k, int l)
void blas_cuscr_block_begin_ (int *Mb, int *Nb, int *k, int *l, blas_sparse_matrix *A, int *istat)
blas_sparse_matrix BLAS_zuscr_block_begin (int Mb, int Nb, int k, int l)
void blas_zuscr_block_begin_ (int *Mb, int *Nb, int *k, int *l, blas_sparse_matrix *A, int *istat)
blas_sparse_matrix BLAS_suscr_variable_block_begin (int Mb, int Nb, const int *K, const int *L)
void blas_suscr_variable_block_begin_ (int *Mb, int *Nb, const int *K, const int *L, blas_sparse_matrix *A, int *istat)
blas_sparse_matrix BLAS_duscr_variable_block_begin (int Mb, int Nb, const int *K, const int *L)
void blas_duscr_variable_block_begin_ (int *Mb, int *Nb, const int *K, const int *L, blas_sparse_matrix *A, int *istat)
blas_sparse_matrix BLAS_cuscr_variable_block_begin (int Mb, int Nb, const int *K, const int *L)
void blas_cuscr_variable_block_begin_ (int *Mb, int *Nb, const int *K, const int *L, blas_sparse_matrix *A, int *istat)
blas_sparse_matrix BLAS_zuscr_variable_block_begin (int Mb, int Nb, const int *K, const int *L)
void blas_zuscr_variable_block_begin_ (int *Mb, int *Nb, const int *K, const int *L, blas_sparse_matrix *A, int *istat)
int BLAS_suscr_end (blas_sparse_matrix A)
void blas_suscr_end_ (blas_sparse_matrix *A, int *istat)
int BLAS_duscr_end (blas_sparse_matrix A)
void blas_duscr_end_ (blas_sparse_matrix *A, int *istat)
int BLAS_cuscr_end (blas_sparse_matrix A)
void blas_cuscr_end_ (blas_sparse_matrix *A, int *istat)
int BLAS_zuscr_end (blas_sparse_matrix A)
void blas_zuscr_end_ (blas_sparse_matrix *A, int *istat)
int BLAS_suscr_insert_entry (blas_sparse_matrix A, float val, int i, int j)
void blas_suscr_insert_entry_ (blas_sparse_matrix *A, float *val, int *i, int *j, int *istat)
int BLAS_duscr_insert_entry (blas_sparse_matrix A, double val, int i, int j)
void blas_duscr_insert_entry_ (blas_sparse_matrix *A, double *val, int *i, int *j, int *istat)
int BLAS_cuscr_insert_entry (blas_sparse_matrix A, const void *val, int i, int j)
void blas_cuscr_insert_entry_ (blas_sparse_matrix *A, const void *val, int *i, int *j, int *istat)
int BLAS_zuscr_insert_entry (blas_sparse_matrix A, const void *val, int i, int j)
void blas_zuscr_insert_entry_ (blas_sparse_matrix *A, const void *val, int *i, int *j, int *istat)
int BLAS_suscr_insert_entries (blas_sparse_matrix A, int nnz, const float *val, const int *indx, const int *jndx)
void blas_suscr_insert_entries_ (blas_sparse_matrix *A, int *nnz, const float *val, const int *indx, const int *jndx, int *istat)
int BLAS_duscr_insert_entries (blas_sparse_matrix A, int nnz, const double *val, const int *indx, const int *jndx)
void blas_duscr_insert_entries_ (blas_sparse_matrix *A, int *nnz, const double *val, const int *indx, const int *jndx, int *istat)
int BLAS_cuscr_insert_entries (blas_sparse_matrix A, int nnz, const void *val, const int *indx, const int *jndx)
void blas_cuscr_insert_entries_ (blas_sparse_matrix *A, int *nnz, const void *val, const int *indx, const int *jndx, int *istat)
int BLAS_zuscr_insert_entries (blas_sparse_matrix A, int nnz, const void *val, const int *indx, const int *jndx)
void blas_zuscr_insert_entries_ (blas_sparse_matrix *A, int *nnz, const void *val, const int *indx, const int *jndx, int *istat)
int BLAS_suscr_insert_col (blas_sparse_matrix A, int j, int nnz, const float *val, const int *indx)
void blas_suscr_insert_col_ (blas_sparse_matrix *A, int *j, int *nnz, const float *val, const int *indx, int *istat)
int BLAS_duscr_insert_col (blas_sparse_matrix A, int j, int nnz, const double *val, const int *indx)
void blas_duscr_insert_col_ (blas_sparse_matrix *A, int *j, int *nnz, const double *val, const int *indx, int *istat)
int BLAS_cuscr_insert_col (blas_sparse_matrix A, int j, int nnz, const void *val, const int *indx)
void blas_cuscr_insert_col_ (blas_sparse_matrix *A, int *j, int *nnz, const void *val, const int *indx, int *istat)
int BLAS_zuscr_insert_col (blas_sparse_matrix A, int j, int nnz, const void *val, const int *indx)
void blas_zuscr_insert_col_ (blas_sparse_matrix *A, int *j, int *nnz, const void *val, const int *indx, int *istat)
int BLAS_suscr_insert_row (blas_sparse_matrix A, int i, int nnz, const float *val, const int *indx)
void blas_suscr_insert_row_ (blas_sparse_matrix *A, int *i, int *nnz, const float *val, const int *indx, int *istat)
int BLAS_duscr_insert_row (blas_sparse_matrix A, int i, int nnz, const double *val, const int *indx)
void blas_duscr_insert_row_ (blas_sparse_matrix *A, int *i, int *nnz, const double *val, const int *indx, int *istat)
int BLAS_cuscr_insert_row (blas_sparse_matrix A, int i, int nnz, const void *val, const int *indx)
void blas_cuscr_insert_row_ (blas_sparse_matrix *A, int *i, int *nnz, const void *val, const int *indx, int *istat)
int BLAS_zuscr_insert_row (blas_sparse_matrix A, int i, int nnz, const void *val, const int *indx)
void blas_zuscr_insert_row_ (blas_sparse_matrix *A, int *i, int *nnz, const void *val, const int *indx, int *istat)
int BLAS_suscr_insert_clique (blas_sparse_matrix A, const int k, const int l, const float *val, const int row_stride, const int col_stride, const int *indx, const int *jndx)
void blas_suscr_insert_clique_ (blas_sparse_matrix *A, const int *k, const int *l, const float *val, const int *row_stride, const int *col_stride, const int *indx, const int *jndx, int *istat)
int BLAS_duscr_insert_clique (blas_sparse_matrix A, const int k, const int l, const double *val, const int row_stride, const int col_stride, const int *indx, const int *jndx)
void blas_duscr_insert_clique_ (blas_sparse_matrix *A, const int *k, const int *l, const double *val, const int *row_stride, const int *col_stride, const int *indx, const int *jndx, int *istat)
int BLAS_cuscr_insert_clique (blas_sparse_matrix A, const int k, const int l, const void *val, const int row_stride, const int col_stride, const int *indx, const int *jndx)
void blas_cuscr_insert_clique_ (blas_sparse_matrix *A, const int *k, const int *l, const void *val, const int *row_stride, const int *col_stride, const int *indx, const int *jndx, int *istat)
int BLAS_zuscr_insert_clique (blas_sparse_matrix A, const int k, const int l, const void *val, const int row_stride, const int col_stride, const int *indx, const int *jndx)
void blas_zuscr_insert_clique_ (blas_sparse_matrix *A, const int *k, const int *l, const void *val, const int *row_stride, const int *col_stride, const int *indx, const int *jndx, int *istat)
int BLAS_suscr_insert_block (blas_sparse_matrix A, const float *val, int row_stride, int col_stride, int i, int j)
void blas_suscr_insert_block_ (blas_sparse_matrix *A, const float *val, int *row_stride, int *col_stride, int *i, int *j, int *istat)
int BLAS_duscr_insert_block (blas_sparse_matrix A, const double *val, int row_stride, int col_stride, int i, int j)
void blas_duscr_insert_block_ (blas_sparse_matrix *A, const double *val, int *row_stride, int *col_stride, int *i, int *j, int *istat)
int BLAS_cuscr_insert_block (blas_sparse_matrix A, const void *val, int row_stride, int col_stride, int i, int j)
void blas_cuscr_insert_block_ (blas_sparse_matrix *A, const void *val, int *row_stride, int *col_stride, int *i, int *j, int *istat)
int BLAS_zuscr_insert_block (blas_sparse_matrix A, const void *val, int row_stride, int col_stride, int i, int j)
void blas_zuscr_insert_block_ (blas_sparse_matrix *A, const void *val, int *row_stride, int *col_stride, int *i, int *j, int *istat)
int BLAS_uscr_end (blas_sparse_matrix A)
void blas_uscr_end_ (blas_sparse_matrix *A, int *istat)
int BLAS_usds (blas_sparse_matrix A)
void blas_usds_ (blas_sparse_matrix *A, int *istat)
int BLAS_susrows_scale (blas_sparse_matrix A, const float *d, const enum blas_trans_type trans)
void blas_susrows_scale_ (blas_sparse_matrix *A, const float *d, const enum blas_trans_type *trans, int *istat)
int BLAS_dusrows_scale (blas_sparse_matrix A, const double *d, const enum blas_trans_type trans)
void blas_dusrows_scale_ (blas_sparse_matrix *A, const double *d, const enum blas_trans_type *trans, int *istat)
int BLAS_cusrows_scale (blas_sparse_matrix A, const void *d, const enum blas_trans_type trans)
void blas_cusrows_scale_ (blas_sparse_matrix *A, const void *d, const enum blas_trans_type *trans, int *istat)
int BLAS_zusrows_scale (blas_sparse_matrix A, const void *d, const enum blas_trans_type trans)
void blas_zusrows_scale_ (blas_sparse_matrix *A, const void *d, const enum blas_trans_type *trans, int *istat)
int BLAS_susget_diag (blas_sparse_matrix A, float *d)
void blas_susget_diag_ (blas_sparse_matrix *A, float *d, int *istat)
int BLAS_dusget_diag (blas_sparse_matrix A, double *d)
void blas_dusget_diag_ (blas_sparse_matrix *A, double *d, int *istat)
int BLAS_cusget_diag (blas_sparse_matrix A, void *d)
void blas_cusget_diag_ (blas_sparse_matrix *A, void *d, int *istat)
int BLAS_zusget_diag (blas_sparse_matrix A, void *d)
void blas_zusget_diag_ (blas_sparse_matrix *A, void *d, int *istat)
int BLAS_susget_rows_nnz (blas_sparse_matrix A, const int fr, const int lr, int *nnzp)
void blas_susget_rows_nnz_ (blas_sparse_matrix *A, const int *fr, const int *lr, int *nnzp, int *istat)
int BLAS_dusget_rows_nnz (blas_sparse_matrix A, const int fr, const int lr, int *nnzp)
void blas_dusget_rows_nnz_ (blas_sparse_matrix *A, const int *fr, const int *lr, int *nnzp, int *istat)
int BLAS_cusget_rows_nnz (blas_sparse_matrix A, const int fr, const int lr, int *nnzp)
void blas_cusget_rows_nnz_ (blas_sparse_matrix *A, const int *fr, const int *lr, int *nnzp, int *istat)
int BLAS_zusget_rows_nnz (blas_sparse_matrix A, const int fr, const int lr, int *nnzp)
void blas_zusget_rows_nnz_ (blas_sparse_matrix *A, const int *fr, const int *lr, int *nnzp, int *istat)
int BLAS_susget_rows_sparse (blas_sparse_matrix A, float *VA, int *IA, int *JA, int *nnz, const int fr, const int lr)
void blas_susget_rows_sparse_ (blas_sparse_matrix *A, float *VA, int *IA, int *JA, int *nnz, const int *fr, const int *lr, int *istat)
int BLAS_dusget_rows_sparse (blas_sparse_matrix A, double *VA, int *IA, int *JA, int *nnz, const int fr, const int lr)
void blas_dusget_rows_sparse_ (blas_sparse_matrix *A, double *VA, int *IA, int *JA, int *nnz, const int *fr, const int *lr, int *istat)
int BLAS_cusget_rows_sparse (blas_sparse_matrix A, void *VA, int *IA, int *JA, int *nnz, const int fr, const int lr)
void blas_cusget_rows_sparse_ (blas_sparse_matrix *A, void *VA, int *IA, int *JA, int *nnz, const int *fr, const int *lr, int *istat)
int BLAS_zusget_rows_sparse (blas_sparse_matrix A, void *VA, int *IA, int *JA, int *nnz, const int fr, const int lr)
void blas_zusget_rows_sparse_ (blas_sparse_matrix *A, void *VA, int *IA, int *JA, int *nnz, const int *fr, const int *lr, int *istat)
int BLAS_susget_matrix_nnz (blas_sparse_matrix A, int *nnz)
void blas_susget_matrix_nnz_ (blas_sparse_matrix *A, int *nnz, int *istat)
int BLAS_dusget_matrix_nnz (blas_sparse_matrix A, int *nnz)
void blas_dusget_matrix_nnz_ (blas_sparse_matrix *A, int *nnz, int *istat)
int BLAS_cusget_matrix_nnz (blas_sparse_matrix A, int *nnz)
void blas_cusget_matrix_nnz_ (blas_sparse_matrix *A, int *nnz, int *istat)
int BLAS_zusget_matrix_nnz (blas_sparse_matrix A, int *nnz)
void blas_zusget_matrix_nnz_ (blas_sparse_matrix *A, int *nnz, int *istat)
int BLAS_susget_infinity_norm (blas_sparse_matrix A, float *in, const enum blas_trans_type trans)
void blas_susget_infinity_norm_ (blas_sparse_matrix *A, float *in, const enum blas_trans_type *trans, int *istat)
int BLAS_dusget_infinity_norm (blas_sparse_matrix A, double *in, const enum blas_trans_type trans)
void blas_dusget_infinity_norm_ (blas_sparse_matrix *A, double *in, const enum blas_trans_type *trans, int *istat)
int BLAS_cusget_infinity_norm (blas_sparse_matrix A, void *in, const enum blas_trans_type trans)
void blas_cusget_infinity_norm_ (blas_sparse_matrix *A, void *in, const enum blas_trans_type *trans, int *istat)
int BLAS_zusget_infinity_norm (blas_sparse_matrix A, void *in, const enum blas_trans_type trans)
void blas_zusget_infinity_norm_ (blas_sparse_matrix *A, void *in, const enum blas_trans_type *trans, int *istat)
int BLAS_susset_elements (blas_sparse_matrix A, const int *ia, const int *ja, const float *va, const int nnz)
void blas_susset_elements_ (blas_sparse_matrix *A, const int *ia, const int *ja, const float *va, const int *nnz, int *istat)
int BLAS_dusset_elements (blas_sparse_matrix A, const int *ia, const int *ja, const double *va, const int nnz)
void blas_dusset_elements_ (blas_sparse_matrix *A, const int *ia, const int *ja, const double *va, const int *nnz, int *istat)
int BLAS_cusset_elements (blas_sparse_matrix A, const int *ia, const int *ja, const void *va, const int nnz)
void blas_cusset_elements_ (blas_sparse_matrix *A, const int *ia, const int *ja, const void *va, const int *nnz, int *istat)
int BLAS_zusset_elements (blas_sparse_matrix A, const int *ia, const int *ja, const void *va, const int nnz)
void blas_zusset_elements_ (blas_sparse_matrix *A, const int *ia, const int *ja, const void *va, const int *nnz, int *istat)
int BLAS_susset_element (blas_sparse_matrix A, const int i, const int j, float *v)
void blas_susset_element_ (blas_sparse_matrix *A, const int *i, const int *j, float *v, int *istat)
int BLAS_dusset_element (blas_sparse_matrix A, const int i, const int j, double *v)
void blas_dusset_element_ (blas_sparse_matrix *A, const int *i, const int *j, double *v, int *istat)
int BLAS_cusset_element (blas_sparse_matrix A, const int i, const int j, void *v)
void blas_cusset_element_ (blas_sparse_matrix *A, const int *i, const int *j, void *v, int *istat)
int BLAS_zusset_element (blas_sparse_matrix A, const int i, const int j, void *v)
void blas_zusset_element_ (blas_sparse_matrix *A, const int *i, const int *j, void *v, int *istat)
int BLAS_susget_element (blas_sparse_matrix A, const int i, const int j, float *v)
void blas_susget_element_ (blas_sparse_matrix *A, const int *i, const int *j, float *v, int *istat)
int BLAS_dusget_element (blas_sparse_matrix A, const int i, const int j, double *v)
void blas_dusget_element_ (blas_sparse_matrix *A, const int *i, const int *j, double *v, int *istat)
int BLAS_cusget_element (blas_sparse_matrix A, const int i, const int j, void *v)
void blas_cusget_element_ (blas_sparse_matrix *A, const int *i, const int *j, void *v, int *istat)
int BLAS_zusget_element (blas_sparse_matrix A, const int i, const int j, void *v)
void blas_zusget_element_ (blas_sparse_matrix *A, const int *i, const int *j, void *v, int *istat)
int BLAS_usgp (blas_sparse_matrix A, rsb_blas_pname_t pname)
void blas_usgp_ (blas_sparse_matrix *A, rsb_blas_pname_t *pname, int *istat)
void blas_ussp_ (blas_sparse_matrix *A, rsb_blas_pname_t *pname, int *istat)
int BLAS_ussp (blas_sparse_matrix A, rsb_blas_pname_t pname)
blas_sparse_matrix rsb_blas_file_mtx_load (const rsb_char_t *filename, rsb_type_t typecode)
struct rsb_mtx_t * rsb_blas_get_mtx (blas_sparse_matrix A)</code></pre><h2>Detailed Description</h2>
<p>A Sparse BLAS interface (see http://www.netlib.org/blas/blast-forum/) to ons) is supported in a basic way. Level 2 (sparse matrix-dense vector operations) is supported fully. Level 3 (sparse matrix-dense matrix operations) is supported as a wrapper around Level 2.</p>
<p>We also implement a number of useful extra functions as custom extensions, giving access to other onality.</p>

<p>The usage pattern of this interface matches that of the Sparse BLAS standard, exception made for the necessity of initialization/finalization of nterface is also available for Fortran: see <b>rsb_blas_sparse.F90</b>.</p>

<p>The user should be aware of the following:</p>
<ul> <li>Because this Sparse BLAS implementation is built around nitialization with <b>rsb_lib_init()</b> and finalization with <b>rsb_lib_exit()</b> is necessary. Inclusion of the <b>rsb.h</b><b> header is necessary.</b></li> <li>ves users freedom of in/out arbitrarily BLAS types support at configure/build time. Hence, while all the interface functions are always included the Sparse BLAS header file, they may return an error code. Be sure of having configured correctly the library at configure time (and see the <b>blas_sparse.h</b> header file for types configured in the current build).</li> <li>According to the standard, the complex type functions for C accept scalar values by reference rather than by copy; equivalent functions for other types do not do so, so this may cause confusion. Be careful.</li> <li>Error checking is weak; so for instance, passing a function the handle of a matrix of mismatching type will not be detected as an error, although it's incorrect.</li> <li>According to the standard, VBR and BCSR styled constructors are supported, although these are interfaces for x representation.</li> <li>Here functions for both Fortran and C are listed. The Fortran functions are declared and documented with the C notation. We may provide a better documentation in a future release.</li> <li>Each identifier documented here suffixed by _ (e.g.: <b>blas_susdot_()</b>) can be used from Fortran with the name stripped by that suffix (so in this case, blas_susdot). We may provide a proper fix to this inconvenience in a subsequent release.</li> <li>Each Fortran program using on shall use modules <b>blas_sparse</b><b> and </b>rsb<b>.</b></li> <li>Also Fortran programs have to call <b>rsb_lib_init()</b> and <b>rsb_lib_exit()</b> e.g.:</li>
</ul>

<pre>        USE blas_sparse             ! module implementing the Sparse BLAS on the top of librsb
        USE rsb                     ! rsb module
        ...
        INTEGER :: istat            ! integer variable
        ...
        istat = rsb_lib_init(RSB_NULL_INIT_OPTIONS) ! please note that this is not part of Sparse BLAS but it is needed by librsb
        if(istat.NE.0)STOP          ! a value different than zero signals an error
        ...
        ! code calling Sparse BLAS routines
        ...
        istat = rsb_lib_exit(RSB_NULL_EXIT_OPTIONS) ! please note that this is not part of Sparse BLAS but it is needed by librsb
        if(istat.NE.0)STOP          ! a value different than zero signals an error
        ...
</pre>
<dl> 
<dt>•</dt> 
<dd>For Fortran, more procedures exist, although they are not documented here. According to the Sparse BLAS (http://www.netlib.org/blas/blast-forum/), for almost each subroutine whose identifier prefixed with blas_X (with X being one of S,D,C,Z), a corresponding generic modern Fortran version exists. Please note how not all of the certain procedures identifier prefixes include the type character.</dd>
</dl>
<p>E.g.:</p>

<pre>! the following code ('d' stays for 'double precision'):
CALL blas_duscr_begin(nr,nc,A,istat)
CALL blas_ussp(A,blas_lower_symmetric,istat)
CALL blas_duscr_insert_entries(A,nnz,VA,IA,JA,istat)
CALL blas_duscr_end(A,istat)
CALL blas_dusmv(transT,alpha,A,X,incX,B,incB,istat) 
CALL blas_dusds(A,istat)
! is equivalent to:
CALL duscr_begin(nr,nc,A,istat) ! here, 'd' must be retained for avoiding ambiguity
CALL ussp(A,blas_lower_symmetric,istat)
CALL uscr_insert_entries(A,nnz,VA,IA,JA,istat)
CALL uscr_end(A,istat)
CALL usmv(transT,alpha,A,X,incX,B,incB,istat) 
CALL usds(A,istat)
</pre> <h2>Function Documentation</h2> <h3>int BLAS_cusaxpy (const int nnz, const void * alpha, const void * x, const int * indx, void * y, const int incy, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse vector update: $Y &lt;- alpha X + Y$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>alpha</i> Will scale values of $X$ before accumulating to $Y$.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_cusaxpy_ (const int * nnz, const void * alpha, const void * x, const int * indx, void * y, const int * incy, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse vector update: $Y &lt;- alpha X + Y$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>alpha</i> Will scale values of $X$ before accumulating to $Y$.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3><b>blas_sparse_matrix</b> BLAS_cuscr_begin (int m, int n)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>m</i> Is the count of rows.
<br/>
<i>n</i> Is the count of columns.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_cuscr_begin_ (int * m, int * n, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>m</i> Is the count of rows.
<br/>
<i>n</i> Is the count of columns.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3><b>blas_sparse_matrix</b> BLAS_cuscr_block_begin (int Mb, int Nb, int k, int l)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>k,l</i> Are row and column dimensions when specifying a matrix as BCSR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_cuscr_block_begin_ (int * Mb, int * Nb, int * k, int * l, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>k,l</i> Are row and column dimensions when specifying a matrix as BCSR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3>int BLAS_cuscr_end (<b>blas_sparse_matrix</b> A)</h3>
<p>Makes an assembled matrix out of a matrix in build state. After this, it is not possible anymore to insert nonzeroes, but computational routines.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cuscr_end_ (<b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Makes an assembled matrix out of a matrix in build state. After this, it is not possible anymore to insert nonzeroes, but computational routines.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cuscr_insert_block (<b>blas_sparse_matrix</b> A, const void * val, int row_stride, int col_stride, int i, int j)</h3>
<p>Inserts a whole block in a matrix, assuming it is in build state. The block size is assumed to be the one specified when calling the (type) corresponding matrix blocked begin function. If not called a blocked begin function, will assume 1x1 (that is, no) blocking. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row and column strides in accessing val.
<br/>
<i>i,j</i> Block row/column indices.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>See also</b></p>
<p><b>BLAS_cuscr_block_begin</b>, <b>BLAS_cuscr_block_begin</b>, <b>BLAS_duscr_block_begin</b>, <b>BLAS_zuscr_block_begin</b>, <b>BLAS_cuscr_begin</b>, <b>BLAS_suscr_begin</b>, <b>BLAS_duscr_begin</b>, <b>BLAS_zuscr_begin</b>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cuscr_insert_block_ (<b>blas_sparse_matrix</b> * A, const void * val, int * row_stride, int * col_stride, int * i, int * j, int * istat)</h3>
<p>Inserts a whole block in a matrix, assuming it is in build state. The block size is assumed to be the one specified when calling the (type) corresponding matrix blocked begin function. If not called a blocked begin function, will assume 1x1 (that is, no) blocking. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row and column strides in accessing val.
<br/>
<i>i,j</i> Block row/column indices.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>See also</b></p>
<p><b>BLAS_cuscr_block_begin</b>, <b>BLAS_cuscr_block_begin</b>, <b>BLAS_duscr_block_begin</b>, <b>BLAS_zuscr_block_begin</b>, <b>BLAS_cuscr_begin</b>, <b>BLAS_suscr_begin</b>, <b>BLAS_duscr_begin</b>, <b>BLAS_zuscr_begin</b>.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cuscr_insert_clique (<b>blas_sparse_matrix</b> A, const int k, const int l, const void * val, const int row_stride, const int col_stride, const int * indx, const int * jndx)</h3>
<p>Inserts a whole clique in a matrix, assuming this is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>k,l</i> Clique rows and columns count.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row/columns stride in accessing the clique.
<br/>
<i>indx,jndx</i> Row/column indices arrays.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cuscr_insert_clique_ (<b>blas_sparse_matrix</b> * A, const int * k, const int * l, const void * val, const int * row_stride, const int * col_stride, const int * indx, const int * jndx, int * istat)</h3>
<p>Inserts a whole clique in a matrix, assuming this is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>k,l</i> Clique rows and columns count.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row/columns stride in accessing the clique.
<br/>
<i>indx,jndx</i> Row/column indices arrays.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cuscr_insert_col (<b>blas_sparse_matrix</b> A, int j, int nnz, const void * val, const int * indx)</h3>
<p>Inserts a whole column in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>j</i> Column index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cuscr_insert_col_ (<b>blas_sparse_matrix</b> * A, int * j, int * nnz, const void * val, const int * indx, int * istat)</h3>
<p>Inserts a whole column in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>j</i> Column index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cuscr_insert_entries (<b>blas_sparse_matrix</b> A, int nnz, const void * val, const int * indx, const int * jndx)</h3>
<p>Inserts entries in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>jndx</i> Column indices array.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cuscr_insert_entries_ (<b>blas_sparse_matrix</b> * A, int * nnz, const void * val, const int * indx, const int * jndx, int * istat)</h3>
<p>Inserts entries in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>jndx</i> Column indices array.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cuscr_insert_entry (<b>blas_sparse_matrix</b> A, const void * val, int i, int j)</h3>
<p>Inserts an entry in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>val</i> Array of values.
<br/>
<i>i,j</i> Row and column indices.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cuscr_insert_entry_ (<b>blas_sparse_matrix</b> * A, const void * val, int * i, int * j, int * istat)</h3>
<p>Inserts an entry in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>val</i> Array of values.
<br/>
<i>i,j</i> Row and column indices.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cuscr_insert_row (<b>blas_sparse_matrix</b> A, int i, int nnz, const void * val, const int * indx)</h3>
<p>Inserts a whole row in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row index.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cuscr_insert_row_ (<b>blas_sparse_matrix</b> * A, int * i, int * nnz, const void * val, const int * indx, int * istat)</h3>
<p>Inserts a whole row in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row index.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3><b>blas_sparse_matrix</b> BLAS_cuscr_variable_block_begin (int Mb, int Nb, const int * K, const int * L)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>K,L</i> Are arrays specifying row/column block sizes when specifying a matrix as VBR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_cuscr_variable_block_begin_ (int * Mb, int * Nb, const int * K, const int * L, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>K,L</i> Are arrays specifying row/column block sizes when specifying a matrix as VBR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3>int BLAS_cusdot (const enum <b>blas_conj_type</b> conj, const int nnz, const void * x, const int * indx, const void * y, const int incy, void * r, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse dot product. $r &lt;- X^T Y,$ $r &lt;- X^H Y$</p>
<p><b>Parameters</b></p>
<p><i>r</i> Sparse dot result array.
<br/>
<i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>conj</i> If <b>blas_conj</b>, values of X will be considered conjugated.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_cusdot_ (const enum <b>blas_conj_type</b> * conj, const int * nnz, const void * x, const int * indx, const void * y, const int * incy, void * r, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse dot product. $r &lt;- X^T Y,$ $r &lt;- X^H Y$</p>
<p><b>Parameters</b></p>
<p><i>r</i> Sparse dot result array.
<br/>
<i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>conj</i> If <b>blas_conj</b>, values of X will be considered conjugated.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_cusga (const int nnz, const void * y, const int incy, void * x, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse gather. $X &lt;- Y |_x$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_cusga_ (const int * nnz, const void * y, const int * incy, void * x, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse gather. $X &lt;- Y |_x$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_cusget_diag (<b>blas_sparse_matrix</b> A, void * d)</h3>
<p>Get matrix diagonal. $d &lt;- diag(A)$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Array for the diagonal entries.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cusget_diag_ (<b>blas_sparse_matrix</b> * A, void * d, int * istat)</h3>
<p>Get matrix diagonal. $d &lt;- diag(A)$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Array for the diagonal entries.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cusget_element (<b>blas_sparse_matrix</b> A, const int i, const int j, void * v)</h3>
<p>Get a single matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cusget_element_ (<b>blas_sparse_matrix</b> * A, const int * i, const int * j, void * v, int * istat)</h3>
<p>Get a single matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cusget_infinity_norm (<b>blas_sparse_matrix</b> A, void * in, const enum <b>blas_trans_type</b> trans)</h3>
<p>Get infinity norm of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>in</i> Infinity norm pointer.
<br/>
<i>trans</i> Transposition parameter.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cusget_infinity_norm_ (<b>blas_sparse_matrix</b> * A, void * in, const enum <b>blas_trans_type</b> * trans, int * istat)</h3>
<p>Get infinity norm of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>in</i> Infinity norm pointer.
<br/>
<i>trans</i> Transposition parameter.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cusget_matrix_nnz (<b>blas_sparse_matrix</b> A, int * nnz)</h3>
<p>Get nnz count of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Output value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cusget_matrix_nnz_ (<b>blas_sparse_matrix</b> * A, int * nnz, int * istat)</h3>
<p>Get nnz count of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Output value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cusget_rows_nnz (<b>blas_sparse_matrix</b> A, const int fr, const int lr, int * nnzp)</h3>
<p>Get nnz count of matrix row interval.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>fr</i> First row.
<br/>
<i>lr</i> Last row.
<br/>
<i>nnzp</i> Pointer to the nonzeroes variable.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cusget_rows_nnz_ (<b>blas_sparse_matrix</b> * A, const int * fr, const int * lr, int * nnzp, int * istat)</h3>
<p>Get nnz count of matrix row interval.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>fr</i> First row.
<br/>
<i>lr</i> Last row.
<br/>
<i>nnzp</i> Pointer to the nonzeroes variable.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cusget_rows_sparse (<b>blas_sparse_matrix</b> A, void * VA, int * IA, int * JA, int * nnz, const int fr, const int lr)</h3>
<p>Get sparse rows of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>VA</i> pointer to values.
<br/>
<i>IA</i> Row indices array.
<br/>
<i>JA</i> Column indices array.
<br/>
<i>nnz</i> Obtained nonzeroes.
<br/>
<i>fr</i> first row.
<br/>
<i>lr</i> Last row.</p> <p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cusget_rows_sparse_ (<b>blas_sparse_matrix</b> * A, void * VA, int * IA, int * JA, int * nnz, const int * fr, const int * lr, int * istat)</h3>
<p>Get sparse rows of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>VA</i> pointer to values.
<br/>
<i>IA</i> Row indices array.
<br/>
<i>JA</i> Column indices array.
<br/>
<i>nnz</i> Obtained nonzeroes.
<br/>
<i>fr</i> first row.
<br/>
<i>lr</i> Last row.</p> <p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cusgz (const int nnz, void * y, const int incy, void * x, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse gather and zero. $X &lt;- Y |_x;Y|_x &lt;- 0$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_cusgz_ (const int * nnz, void * y, const int * incy, void * x, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse gather and zero. $X &lt;- Y |_x;Y|_x &lt;- 0$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_cusmm (const enum <b>blas_order_type</b> order, const enum <b>blas_trans_type</b> transA, const int nrhs, const void * alpha, const <b>blas_sparse_matrix</b> A, const void * b, const int ldb, void * c, const int ldc)</h3>
<p>Multiply by a dense matrix (aka multi-vector). Either of $C &lt;- alpha AB+C,$ $C &lt;- alpha A^T B+C,$ $C &lt;- alpha A^H B+C$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>c</i> Dense vector <i>c</i>.
<br/>
<i>ldc</i> Leading dimension of <i>c</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.\nIf --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cusmm_ (const enum <b>blas_order_type</b> * order, const enum <b>blas_trans_type</b> * transA, const int * nrhs, const void * alpha, const <b>blas_sparse_matrix</b> * A, const void * b, const int * ldb, void * c, const int * ldc, int * istat)</h3>
<p>Multiply by a dense matrix (aka multi-vector). Either of $C &lt;- alpha AB+C,$ $C &lt;- alpha A^T B+C,$ $C &lt;- alpha A^H B+C$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>c</i> Dense vector <i>c</i>.
<br/>
<i>ldc</i> Leading dimension of <i>c</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.\nIf --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cusmv (const enum <b>blas_trans_type</b> transA, const void * alpha, const <b>blas_sparse_matrix</b> A, const void * x, const int incx, void * y, const int incy)</h3>
<p>Multiply by a dense vector. Either of $Y &lt;- alpha A X + Y ,$ <br/> $Y &lt;- alpha A^T X + Y,$ <br/> $Y &lt;- alpha A^H X + Y$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>y</i> Dense vector <i>y</i>.
<br/>
<i>incy</i> Stride of <i>y</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.
<br/> If --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cusmv_ (const enum <b>blas_trans_type</b> * transA, const void * alpha, const <b>blas_sparse_matrix</b> * A, const void * x, const int * incx, void * y, const int * incy, int * istat)</h3>
<p>Multiply by a dense vector. Either of $Y &lt;- alpha A X + Y ,$ <br/> $Y &lt;- alpha A^T X + Y,$ <br/> $Y &lt;- alpha A^H X + Y$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>y</i> Dense vector <i>y</i>.
<br/>
<i>incy</i> Stride of <i>y</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.
<br/> If --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cusrows_scale (<b>blas_sparse_matrix</b> A, const void * d, const enum <b>blas_trans_type</b> trans)</h3>
<p>Scale rows interval of matrix by specified factor.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Rows scaling vector.
<br/>
<i>trans</i> Transposition parameter (if transposed will scale columns).</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cusrows_scale_ (<b>blas_sparse_matrix</b> * A, const void * d, const enum <b>blas_trans_type</b> * trans, int * istat)</h3>
<p>Scale rows interval of matrix by specified factor.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Rows scaling vector.
<br/>
<i>trans</i> Transposition parameter (if transposed will scale columns).</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cussc (const int nnz, const void * x, void * y, const int incy, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse scatter: $Y |_x &lt;- X$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_cussc_ (const int * nnz, const void * x, void * y, const int * incy, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse scatter: $Y |_x &lt;- X$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_cusset_element (<b>blas_sparse_matrix</b> A, const int i, const int j, void * v)</h3>
<p>Set a single (existing) matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cusset_element_ (<b>blas_sparse_matrix</b> * A, const int * i, const int * j, void * v, int * istat)</h3>
<p>Set a single (existing) matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cusset_elements (<b>blas_sparse_matrix</b> A, const int * ia, const int * ja, const void * va, const int nnz)</h3>
<p>Set individual matrix nonzero coefficients values. The operation is pattern preserving, that is, nonzeroes must already exist.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>ia</i> Row indices array.
<br/>
<i>ja</i> Column indices array.
<br/>
<i>va</i> Values array.
<br/>
<i>nnz</i> Length of the ia,ja,va arrays.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cusset_elements_ (<b>blas_sparse_matrix</b> * A, const int * ia, const int * ja, const void * va, const int * nnz, int * istat)</h3>
<p>Set individual matrix nonzero coefficients values. The operation is pattern preserving, that is, nonzeroes must already exist.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>ia</i> Row indices array.
<br/>
<i>ja</i> Column indices array.
<br/>
<i>va</i> Values array.
<br/>
<i>nnz</i> Length of the ia,ja,va arrays.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality..</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cussm (const enum <b>blas_order_type</b> order, const enum <b>blas_trans_type</b> transT, const int nrhs, const void * alpha, const <b>blas_sparse_matrix</b> T, void * b, const int ldb)</h3>
<p>Triangular solve, by a dense matrix (aka multi-vector). Either of $B &lt;- alpha T^{-1} B,$ $B &lt;- alpha T^{-T} B,$ $B &lt;- alpha T^{-H} B$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cussm_ (const enum <b>blas_order_type</b> * order, const enum <b>blas_trans_type</b> * transT, const int * nrhs, const void * alpha, const <b>blas_sparse_matrix</b> * T, void * b, const int * ldb, int * istat)</h3>
<p>Triangular solve, by a dense matrix (aka multi-vector). Either of $B &lt;- alpha T^{-1} B,$ $B &lt;- alpha T^{-T} B,$ $B &lt;- alpha T^{-H} B$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_cussv (enum <b>blas_trans_type</b> transT, const void * alpha, const <b>blas_sparse_matrix</b> T, void * x, const int incx)</h3>
<p>Triangular solve, by a dense vector. Either of $X &lt;- alpha T^{-1}X,$ $X &lt;- alpha T^{-T}X,$ $X &lt;- alpha T^{-H}X$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_cussv_ (enum <b>blas_trans_type</b> * transT, const void * alpha, const <b>blas_sparse_matrix</b> * T, void * x, const int * incx, int * istat)</h3>
<p>Triangular solve, by a dense vector. Either of $X &lt;- alpha T^{-1}X,$ $X &lt;- alpha T^{-T}X,$ $X &lt;- alpha T^{-H}X$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dusaxpy (const int nnz, double alpha, const double * x, const int * indx, double * y, const int incy, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse vector update: $Y &lt;- alpha X + Y$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>alpha</i> Will scale values of $X$ before accumulating to $Y$.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_dusaxpy_ (const int * nnz, double * alpha, const double * x, const int * indx, double * y, const int * incy, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse vector update: $Y &lt;- alpha X + Y$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>alpha</i> Will scale values of $X$ before accumulating to $Y$.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3><b>blas_sparse_matrix</b> BLAS_duscr_begin (int m, int n)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>m</i> Is the count of rows.
<br/>
<i>n</i> Is the count of columns.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_duscr_begin_ (int * m, int * n, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>m</i> Is the count of rows.
<br/>
<i>n</i> Is the count of columns.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3><b>blas_sparse_matrix</b> BLAS_duscr_block_begin (int Mb, int Nb, int k, int l)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>k,l</i> Are row and column dimensions when specifying a matrix as BCSR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_duscr_block_begin_ (int * Mb, int * Nb, int * k, int * l, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>k,l</i> Are row and column dimensions when specifying a matrix as BCSR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3>int BLAS_duscr_end (<b>blas_sparse_matrix</b> A)</h3>
<p>Makes an assembled matrix out of a matrix in build state. After this, it is not possible anymore to insert nonzeroes, but computational routines.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_duscr_end_ (<b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Makes an assembled matrix out of a matrix in build state. After this, it is not possible anymore to insert nonzeroes, but computational routines.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_duscr_insert_block (<b>blas_sparse_matrix</b> A, const double * val, int row_stride, int col_stride, int i, int j)</h3>
<p>Inserts a whole block in a matrix, assuming it is in build state. The block size is assumed to be the one specified when calling the (type) corresponding matrix blocked begin function. If not called a blocked begin function, will assume 1x1 (that is, no) blocking. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row and column strides in accessing val.
<br/>
<i>i,j</i> Block row/column indices.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>See also</b></p>
<p><b>BLAS_cuscr_block_begin</b>, <b>BLAS_cuscr_block_begin</b>, <b>BLAS_duscr_block_begin</b>, <b>BLAS_zuscr_block_begin</b>, <b>BLAS_cuscr_begin</b>, <b>BLAS_suscr_begin</b>, <b>BLAS_duscr_begin</b>, <b>BLAS_zuscr_begin</b>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_duscr_insert_block_ (<b>blas_sparse_matrix</b> * A, const double * val, int * row_stride, int * col_stride, int * i, int * j, int * istat)</h3>
<p>Inserts a whole block in a matrix, assuming it is in build state. The block size is assumed to be the one specified when calling the (type) corresponding matrix blocked begin function. If not called a blocked begin function, will assume 1x1 (that is, no) blocking. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row and column strides in accessing val.
<br/>
<i>i,j</i> Block row/column indices.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>See also</b></p>
<p><b>BLAS_cuscr_block_begin</b>, <b>BLAS_cuscr_block_begin</b>, <b>BLAS_duscr_block_begin</b>, <b>BLAS_zuscr_block_begin</b>, <b>BLAS_cuscr_begin</b>, <b>BLAS_suscr_begin</b>, <b>BLAS_duscr_begin</b>, <b>BLAS_zuscr_begin</b>.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_duscr_insert_clique (<b>blas_sparse_matrix</b> A, const int k, const int l, const double * val, const int row_stride, const int col_stride, const int * indx, const int * jndx)</h3>
<p>Inserts a whole clique in a matrix, assuming this is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>k,l</i> Clique rows and columns count.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row/columns stride in accessing the clique.
<br/>
<i>indx,jndx</i> Row/column indices arrays.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_duscr_insert_clique_ (<b>blas_sparse_matrix</b> * A, const int * k, const int * l, const double * val, const int * row_stride, const int * col_stride, const int * indx, const int * jndx, int * istat)</h3>
<p>Inserts a whole clique in a matrix, assuming this is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>k,l</i> Clique rows and columns count.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row/columns stride in accessing the clique.
<br/>
<i>indx,jndx</i> Row/column indices arrays.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_duscr_insert_col (<b>blas_sparse_matrix</b> A, int j, int nnz, const double * val, const int * indx)</h3>
<p>Inserts a whole column in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>j</i> Column index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_duscr_insert_col_ (<b>blas_sparse_matrix</b> * A, int * j, int * nnz, const double * val, const int * indx, int * istat)</h3>
<p>Inserts a whole column in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>j</i> Column index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_duscr_insert_entries (<b>blas_sparse_matrix</b> A, int nnz, const double * val, const int * indx, const int * jndx)</h3>
<p>Inserts entries in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>jndx</i> Column indices array.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_duscr_insert_entries_ (<b>blas_sparse_matrix</b> * A, int * nnz, const double * val, const int * indx, const int * jndx, int * istat)</h3>
<p>Inserts entries in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>jndx</i> Column indices array.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_duscr_insert_entry (<b>blas_sparse_matrix</b> A, double val, int i, int j)</h3>
<p>Inserts an entry in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>val</i> Array of values.
<br/>
<i>i,j</i> Row and column indices.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_duscr_insert_entry_ (<b>blas_sparse_matrix</b> * A, double * val, int * i, int * j, int * istat)</h3>
<p>Inserts an entry in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>val</i> Array of values.
<br/>
<i>i,j</i> Row and column indices.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_duscr_insert_row (<b>blas_sparse_matrix</b> A, int i, int nnz, const double * val, const int * indx)</h3>
<p>Inserts a whole row in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row index.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_duscr_insert_row_ (<b>blas_sparse_matrix</b> * A, int * i, int * nnz, const double * val, const int * indx, int * istat)</h3>
<p>Inserts a whole row in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row index.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3><b>blas_sparse_matrix</b> BLAS_duscr_variable_block_begin (int Mb, int Nb, const int * K, const int * L)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>K,L</i> Are arrays specifying row/column block sizes when specifying a matrix as VBR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_duscr_variable_block_begin_ (int * Mb, int * Nb, const int * K, const int * L, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>K,L</i> Are arrays specifying row/column block sizes when specifying a matrix as VBR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3>int BLAS_dusdot (const enum <b>blas_conj_type</b> conj, const int nnz, const double * x, const int * indx, const double * y, const int incy, double * r, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse dot product. $r &lt;- X^T Y,$ $r &lt;- X^H Y$</p>
<p><b>Parameters</b></p>
<p><i>r</i> Sparse dot result array.
<br/>
<i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>conj</i> If <b>blas_conj</b>, values of X will be considered conjugated.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_dusdot_ (const enum <b>blas_conj_type</b> * conj, const int * nnz, const double * x, const int * indx, const double * y, const int * incy, double * r, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse dot product. $r &lt;- X^T Y,$ $r &lt;- X^H Y$</p>
<p><b>Parameters</b></p>
<p><i>r</i> Sparse dot result array.
<br/>
<i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>conj</i> If <b>blas_conj</b>, values of X will be considered conjugated.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_dusga (const int nnz, const double * y, const int incy, double * x, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse gather. $X &lt;- Y |_x$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_dusga_ (const int * nnz, const double * y, const int * incy, double * x, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse gather. $X &lt;- Y |_x$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_dusget_diag (<b>blas_sparse_matrix</b> A, double * d)</h3>
<p>Get matrix diagonal. $d &lt;- diag(A)$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Array for the diagonal entries.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dusget_diag_ (<b>blas_sparse_matrix</b> * A, double * d, int * istat)</h3>
<p>Get matrix diagonal. $d &lt;- diag(A)$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Array for the diagonal entries.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dusget_element (<b>blas_sparse_matrix</b> A, const int i, const int j, double * v)</h3>
<p>Get a single matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dusget_element_ (<b>blas_sparse_matrix</b> * A, const int * i, const int * j, double * v, int * istat)</h3>
<p>Get a single matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dusget_infinity_norm (<b>blas_sparse_matrix</b> A, double * in, const enum <b>blas_trans_type</b> trans)</h3>
<p>Get infinity norm of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>in</i> Infinity norm pointer.
<br/>
<i>trans</i> Transposition parameter.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dusget_infinity_norm_ (<b>blas_sparse_matrix</b> * A, double * in, const enum <b>blas_trans_type</b> * trans, int * istat)</h3>
<p>Get infinity norm of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>in</i> Infinity norm pointer.
<br/>
<i>trans</i> Transposition parameter.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dusget_matrix_nnz (<b>blas_sparse_matrix</b> A, int * nnz)</h3>
<p>Get nnz count of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Output value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dusget_matrix_nnz_ (<b>blas_sparse_matrix</b> * A, int * nnz, int * istat)</h3>
<p>Get nnz count of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Output value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dusget_rows_nnz (<b>blas_sparse_matrix</b> A, const int fr, const int lr, int * nnzp)</h3>
<p>Get nnz count of matrix row interval.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>fr</i> First row.
<br/>
<i>lr</i> Last row.
<br/>
<i>nnzp</i> Pointer to the nonzeroes variable.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dusget_rows_nnz_ (<b>blas_sparse_matrix</b> * A, const int * fr, const int * lr, int * nnzp, int * istat)</h3>
<p>Get nnz count of matrix row interval.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>fr</i> First row.
<br/>
<i>lr</i> Last row.
<br/>
<i>nnzp</i> Pointer to the nonzeroes variable.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dusget_rows_sparse (<b>blas_sparse_matrix</b> A, double * VA, int * IA, int * JA, int * nnz, const int fr, const int lr)</h3>
<p>Get sparse rows of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>VA</i> pointer to values.
<br/>
<i>IA</i> Row indices array.
<br/>
<i>JA</i> Column indices array.
<br/>
<i>nnz</i> Obtained nonzeroes.
<br/>
<i>fr</i> first row.
<br/>
<i>lr</i> Last row.</p> <p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dusget_rows_sparse_ (<b>blas_sparse_matrix</b> * A, double * VA, int * IA, int * JA, int * nnz, const int * fr, const int * lr, int * istat)</h3>
<p>Get sparse rows of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>VA</i> pointer to values.
<br/>
<i>IA</i> Row indices array.
<br/>
<i>JA</i> Column indices array.
<br/>
<i>nnz</i> Obtained nonzeroes.
<br/>
<i>fr</i> first row.
<br/>
<i>lr</i> Last row.</p> <p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dusgz (const int nnz, double * y, const int incy, double * x, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse gather and zero. $X &lt;- Y |_x;Y|_x &lt;- 0$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_dusgz_ (const int * nnz, double * y, const int * incy, double * x, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse gather and zero. $X &lt;- Y |_x;Y|_x &lt;- 0$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_dusmm (const enum <b>blas_order_type</b> order, const enum <b>blas_trans_type</b> transA, const int nrhs, double alpha, const <b>blas_sparse_matrix</b> A, const double * b, const int ldb, double * c, const int ldc)</h3>
<p>Multiply by a dense matrix (aka multi-vector). Either of $C &lt;- alpha AB+C,$ $C &lt;- alpha A^T B+C,$ $C &lt;- alpha A^H B+C$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>c</i> Dense vector <i>c</i>.
<br/>
<i>ldc</i> Leading dimension of <i>c</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.\nIf --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dusmm_ (const enum <b>blas_order_type</b> * order, const enum <b>blas_trans_type</b> * transA, const int * nrhs, double * alpha, const <b>blas_sparse_matrix</b> * A, const double * b, const int * ldb, double * c, const int * ldc, int * istat)</h3>
<p>Multiply by a dense matrix (aka multi-vector). Either of $C &lt;- alpha AB+C,$ $C &lt;- alpha A^T B+C,$ $C &lt;- alpha A^H B+C$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>c</i> Dense vector <i>c</i>.
<br/>
<i>ldc</i> Leading dimension of <i>c</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.\nIf --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dusmv (const enum <b>blas_trans_type</b> transA, double alpha, const <b>blas_sparse_matrix</b> A, const double * x, const int incx, double * y, const int incy)</h3>
<p>Multiply by a dense vector. Either of $Y &lt;- alpha A X + Y ,$ <br/> $Y &lt;- alpha A^T X + Y,$ <br/> $Y &lt;- alpha A^H X + Y$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>y</i> Dense vector <i>y</i>.
<br/>
<i>incy</i> Stride of <i>y</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.
<br/> If --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dusmv_ (const enum <b>blas_trans_type</b> * transA, double * alpha, const <b>blas_sparse_matrix</b> * A, const double * x, const int * incx, double * y, const int * incy, int * istat)</h3>
<p>Multiply by a dense vector. Either of $Y &lt;- alpha A X + Y ,$ <br/> $Y &lt;- alpha A^T X + Y,$ <br/> $Y &lt;- alpha A^H X + Y$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>y</i> Dense vector <i>y</i>.
<br/>
<i>incy</i> Stride of <i>y</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.
<br/> If --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dusrows_scale (<b>blas_sparse_matrix</b> A, const double * d, const enum <b>blas_trans_type</b> trans)</h3>
<p>Scale rows interval of matrix by specified factor.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Rows scaling vector.
<br/>
<i>trans</i> Transposition parameter (if transposed will scale columns).</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dusrows_scale_ (<b>blas_sparse_matrix</b> * A, const double * d, const enum <b>blas_trans_type</b> * trans, int * istat)</h3>
<p>Scale rows interval of matrix by specified factor.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Rows scaling vector.
<br/>
<i>trans</i> Transposition parameter (if transposed will scale columns).</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dussc (const int nnz, const double * x, double * y, const int incy, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse scatter: $Y |_x &lt;- X$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_dussc_ (const int * nnz, const double * x, double * y, const int * incy, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse scatter: $Y |_x &lt;- X$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_dusset_element (<b>blas_sparse_matrix</b> A, const int i, const int j, double * v)</h3>
<p>Set a single (existing) matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dusset_element_ (<b>blas_sparse_matrix</b> * A, const int * i, const int * j, double * v, int * istat)</h3>
<p>Set a single (existing) matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dusset_elements (<b>blas_sparse_matrix</b> A, const int * ia, const int * ja, const double * va, const int nnz)</h3>
<p>Set individual matrix nonzero coefficients values. The operation is pattern preserving, that is, nonzeroes must already exist.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>ia</i> Row indices array.
<br/>
<i>ja</i> Column indices array.
<br/>
<i>va</i> Values array.
<br/>
<i>nnz</i> Length of the ia,ja,va arrays.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dusset_elements_ (<b>blas_sparse_matrix</b> * A, const int * ia, const int * ja, const double * va, const int * nnz, int * istat)</h3>
<p>Set individual matrix nonzero coefficients values. The operation is pattern preserving, that is, nonzeroes must already exist.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>ia</i> Row indices array.
<br/>
<i>ja</i> Column indices array.
<br/>
<i>va</i> Values array.
<br/>
<i>nnz</i> Length of the ia,ja,va arrays.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality..</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dussm (const enum <b>blas_order_type</b> order, const enum <b>blas_trans_type</b> transT, const int nrhs, double alpha, const <b>blas_sparse_matrix</b> T, double * b, const int ldb)</h3>
<p>Triangular solve, by a dense matrix (aka multi-vector). Either of $B &lt;- alpha T^{-1} B,$ $B &lt;- alpha T^{-T} B,$ $B &lt;- alpha T^{-H} B$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dussm_ (const enum <b>blas_order_type</b> * order, const enum <b>blas_trans_type</b> * transT, const int * nrhs, double * alpha, const <b>blas_sparse_matrix</b> * T, double * b, const int * ldb, int * istat)</h3>
<p>Triangular solve, by a dense matrix (aka multi-vector). Either of $B &lt;- alpha T^{-1} B,$ $B &lt;- alpha T^{-T} B,$ $B &lt;- alpha T^{-H} B$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_dussv (enum <b>blas_trans_type</b> transT, double alpha, const <b>blas_sparse_matrix</b> T, double * x, const int incx)</h3>
<p>Triangular solve, by a dense vector. Either of $X &lt;- alpha T^{-1}X,$ $X &lt;- alpha T^{-T}X,$ $X &lt;- alpha T^{-H}X$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_dussv_ (enum <b>blas_trans_type</b> * transT, double * alpha, const <b>blas_sparse_matrix</b> * T, double * x, const int * incx, int * istat)</h3>
<p>Triangular solve, by a dense vector. Either of $X &lt;- alpha T^{-1}X,$ $X &lt;- alpha T^{-T}X,$ $X &lt;- alpha T^{-H}X$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_susaxpy (const int nnz, float alpha, const float * x, const int * indx, float * y, const int incy, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse vector update: $Y &lt;- alpha X + Y$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>alpha</i> Will scale values of $X$ before accumulating to $Y$.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_susaxpy_ (const int * nnz, float * alpha, const float * x, const int * indx, float * y, const int * incy, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse vector update: $Y &lt;- alpha X + Y$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>alpha</i> Will scale values of $X$ before accumulating to $Y$.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3><b>blas_sparse_matrix</b> BLAS_suscr_begin (int m, int n)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>m</i> Is the count of rows.
<br/>
<i>n</i> Is the count of columns.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_suscr_begin_ (int * m, int * n, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>m</i> Is the count of rows.
<br/>
<i>n</i> Is the count of columns.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3><b>blas_sparse_matrix</b> BLAS_suscr_block_begin (int Mb, int Nb, int k, int l)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>k,l</i> Are row and column dimensions when specifying a matrix as BCSR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_suscr_block_begin_ (int * Mb, int * Nb, int * k, int * l, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>k,l</i> Are row and column dimensions when specifying a matrix as BCSR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3>int BLAS_suscr_end (<b>blas_sparse_matrix</b> A)</h3>
<p>Makes an assembled matrix out of a matrix in build state. After this, it is not possible anymore to insert nonzeroes, but computational routines.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_suscr_end_ (<b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Makes an assembled matrix out of a matrix in build state. After this, it is not possible anymore to insert nonzeroes, but computational routines.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_suscr_insert_block (<b>blas_sparse_matrix</b> A, const float * val, int row_stride, int col_stride, int i, int j)</h3>
<p>Inserts a whole block in a matrix, assuming it is in build state. The block size is assumed to be the one specified when calling the (type) corresponding matrix blocked begin function. If not called a blocked begin function, will assume 1x1 (that is, no) blocking. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row and column strides in accessing val.
<br/>
<i>i,j</i> Block row/column indices.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>See also</b></p>
<p><b>BLAS_cuscr_block_begin</b>, <b>BLAS_cuscr_block_begin</b>, <b>BLAS_duscr_block_begin</b>, <b>BLAS_zuscr_block_begin</b>, <b>BLAS_cuscr_begin</b>, <b>BLAS_suscr_begin</b>, <b>BLAS_duscr_begin</b>, <b>BLAS_zuscr_begin</b>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_suscr_insert_block_ (<b>blas_sparse_matrix</b> * A, const float * val, int * row_stride, int * col_stride, int * i, int * j, int * istat)</h3>
<p>Inserts a whole block in a matrix, assuming it is in build state. The block size is assumed to be the one specified when calling the (type) corresponding matrix blocked begin function. If not called a blocked begin function, will assume 1x1 (that is, no) blocking. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row and column strides in accessing val.
<br/>
<i>i,j</i> Block row/column indices.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>See also</b></p>
<p><b>BLAS_cuscr_block_begin</b>, <b>BLAS_cuscr_block_begin</b>, <b>BLAS_duscr_block_begin</b>, <b>BLAS_zuscr_block_begin</b>, <b>BLAS_cuscr_begin</b>, <b>BLAS_suscr_begin</b>, <b>BLAS_duscr_begin</b>, <b>BLAS_zuscr_begin</b>.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_suscr_insert_clique (<b>blas_sparse_matrix</b> A, const int k, const int l, const float * val, const int row_stride, const int col_stride, const int * indx, const int * jndx)</h3>
<p>Inserts a whole clique in a matrix, assuming this is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>k,l</i> Clique rows and columns count.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row/columns stride in accessing the clique.
<br/>
<i>indx,jndx</i> Row/column indices arrays.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_suscr_insert_clique_ (<b>blas_sparse_matrix</b> * A, const int * k, const int * l, const float * val, const int * row_stride, const int * col_stride, const int * indx, const int * jndx, int * istat)</h3>
<p>Inserts a whole clique in a matrix, assuming this is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>k,l</i> Clique rows and columns count.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row/columns stride in accessing the clique.
<br/>
<i>indx,jndx</i> Row/column indices arrays.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_suscr_insert_col (<b>blas_sparse_matrix</b> A, int j, int nnz, const float * val, const int * indx)</h3>
<p>Inserts a whole column in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>j</i> Column index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_suscr_insert_col_ (<b>blas_sparse_matrix</b> * A, int * j, int * nnz, const float * val, const int * indx, int * istat)</h3>
<p>Inserts a whole column in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>j</i> Column index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_suscr_insert_entries (<b>blas_sparse_matrix</b> A, int nnz, const float * val, const int * indx, const int * jndx)</h3>
<p>Inserts entries in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>jndx</i> Column indices array.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_suscr_insert_entries_ (<b>blas_sparse_matrix</b> * A, int * nnz, const float * val, const int * indx, const int * jndx, int * istat)</h3>
<p>Inserts entries in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>jndx</i> Column indices array.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_suscr_insert_entry (<b>blas_sparse_matrix</b> A, float val, int i, int j)</h3>
<p>Inserts an entry in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>val</i> Array of values.
<br/>
<i>i,j</i> Row and column indices.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_suscr_insert_entry_ (<b>blas_sparse_matrix</b> * A, float * val, int * i, int * j, int * istat)</h3>
<p>Inserts an entry in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>val</i> Array of values.
<br/>
<i>i,j</i> Row and column indices.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_suscr_insert_row (<b>blas_sparse_matrix</b> A, int i, int nnz, const float * val, const int * indx)</h3>
<p>Inserts a whole row in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row index.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_suscr_insert_row_ (<b>blas_sparse_matrix</b> * A, int * i, int * nnz, const float * val, const int * indx, int * istat)</h3>
<p>Inserts a whole row in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row index.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3><b>blas_sparse_matrix</b> BLAS_suscr_variable_block_begin (int Mb, int Nb, const int * K, const int * L)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>K,L</i> Are arrays specifying row/column block sizes when specifying a matrix as VBR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_suscr_variable_block_begin_ (int * Mb, int * Nb, const int * K, const int * L, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>K,L</i> Are arrays specifying row/column block sizes when specifying a matrix as VBR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3>int BLAS_susdot (const enum <b>blas_conj_type</b> conj, const int nnz, const float * x, const int * indx, const float * y, const int incy, float * r, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse dot product. $r &lt;- X^T Y,$ $r &lt;- X^H Y$</p>
<p><b>Parameters</b></p>
<p><i>r</i> Sparse dot result array.
<br/>
<i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>conj</i> If <b>blas_conj</b>, values of X will be considered conjugated.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_susdot_ (const enum <b>blas_conj_type</b> * conj, const int * nnz, const float * x, const int * indx, const float * y, const int * incy, float * r, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse dot product. $r &lt;- X^T Y,$ $r &lt;- X^H Y$</p>
<p><b>Parameters</b></p>
<p><i>r</i> Sparse dot result array.
<br/>
<i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>conj</i> If <b>blas_conj</b>, values of X will be considered conjugated.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_susga (const int nnz, const float * y, const int incy, float * x, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse gather. $X &lt;- Y |_x$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_susga_ (const int * nnz, const float * y, const int * incy, float * x, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse gather. $X &lt;- Y |_x$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_susget_diag (<b>blas_sparse_matrix</b> A, float * d)</h3>
<p>Get matrix diagonal. $d &lt;- diag(A)$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Array for the diagonal entries.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_susget_diag_ (<b>blas_sparse_matrix</b> * A, float * d, int * istat)</h3>
<p>Get matrix diagonal. $d &lt;- diag(A)$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Array for the diagonal entries.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_susget_element (<b>blas_sparse_matrix</b> A, const int i, const int j, float * v)</h3>
<p>Get a single matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_susget_element_ (<b>blas_sparse_matrix</b> * A, const int * i, const int * j, float * v, int * istat)</h3>
<p>Get a single matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_susget_infinity_norm (<b>blas_sparse_matrix</b> A, float * in, const enum <b>blas_trans_type</b> trans)</h3>
<p>Get infinity norm of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>in</i> Infinity norm pointer.
<br/>
<i>trans</i> Transposition parameter.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_susget_infinity_norm_ (<b>blas_sparse_matrix</b> * A, float * in, const enum <b>blas_trans_type</b> * trans, int * istat)</h3>
<p>Get infinity norm of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>in</i> Infinity norm pointer.
<br/>
<i>trans</i> Transposition parameter.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_susget_matrix_nnz (<b>blas_sparse_matrix</b> A, int * nnz)</h3>
<p>Get nnz count of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Output value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_susget_matrix_nnz_ (<b>blas_sparse_matrix</b> * A, int * nnz, int * istat)</h3>
<p>Get nnz count of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Output value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_susget_rows_nnz (<b>blas_sparse_matrix</b> A, const int fr, const int lr, int * nnzp)</h3>
<p>Get nnz count of matrix row interval.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>fr</i> First row.
<br/>
<i>lr</i> Last row.
<br/>
<i>nnzp</i> Pointer to the nonzeroes variable.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_susget_rows_nnz_ (<b>blas_sparse_matrix</b> * A, const int * fr, const int * lr, int * nnzp, int * istat)</h3>
<p>Get nnz count of matrix row interval.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>fr</i> First row.
<br/>
<i>lr</i> Last row.
<br/>
<i>nnzp</i> Pointer to the nonzeroes variable.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_susget_rows_sparse (<b>blas_sparse_matrix</b> A, float * VA, int * IA, int * JA, int * nnz, const int fr, const int lr)</h3>
<p>Get sparse rows of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>VA</i> pointer to values.
<br/>
<i>IA</i> Row indices array.
<br/>
<i>JA</i> Column indices array.
<br/>
<i>nnz</i> Obtained nonzeroes.
<br/>
<i>fr</i> first row.
<br/>
<i>lr</i> Last row.</p> <p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_susget_rows_sparse_ (<b>blas_sparse_matrix</b> * A, float * VA, int * IA, int * JA, int * nnz, const int * fr, const int * lr, int * istat)</h3>
<p>Get sparse rows of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>VA</i> pointer to values.
<br/>
<i>IA</i> Row indices array.
<br/>
<i>JA</i> Column indices array.
<br/>
<i>nnz</i> Obtained nonzeroes.
<br/>
<i>fr</i> first row.
<br/>
<i>lr</i> Last row.</p> <p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_susgz (const int nnz, float * y, const int incy, float * x, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse gather and zero. $X &lt;- Y |_x;Y|_x &lt;- 0$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_susgz_ (const int * nnz, float * y, const int * incy, float * x, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse gather and zero. $X &lt;- Y |_x;Y|_x &lt;- 0$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_susmm (const enum <b>blas_order_type</b> order, const enum <b>blas_trans_type</b> transA, const int nrhs, float alpha, const <b>blas_sparse_matrix</b> A, const float * b, const int ldb, float * c, const int ldc)</h3>
<p>Multiply by a dense matrix (aka multi-vector). Either of $C &lt;- alpha AB+C,$ $C &lt;- alpha A^T B+C,$ $C &lt;- alpha A^H B+C$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>c</i> Dense vector <i>c</i>.
<br/>
<i>ldc</i> Leading dimension of <i>c</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.\nIf --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_susmm_ (const enum <b>blas_order_type</b> * order, const enum <b>blas_trans_type</b> * transA, const int * nrhs, float * alpha, const <b>blas_sparse_matrix</b> * A, const float * b, const int * ldb, float * c, const int * ldc, int * istat)</h3>
<p>Multiply by a dense matrix (aka multi-vector). Either of $C &lt;- alpha AB+C,$ $C &lt;- alpha A^T B+C,$ $C &lt;- alpha A^H B+C$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>c</i> Dense vector <i>c</i>.
<br/>
<i>ldc</i> Leading dimension of <i>c</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.\nIf --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_susmv (const enum <b>blas_trans_type</b> transA, float alpha, const <b>blas_sparse_matrix</b> A, const float * x, const int incx, float * y, const int incy)</h3>
<p>Multiply by a dense vector. Either of $Y &lt;- alpha A X + Y ,$ <br/> $Y &lt;- alpha A^T X + Y,$ <br/> $Y &lt;- alpha A^H X + Y$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>y</i> Dense vector <i>y</i>.
<br/>
<i>incy</i> Stride of <i>y</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.
<br/> If --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_susmv_ (const enum <b>blas_trans_type</b> * transA, float * alpha, const <b>blas_sparse_matrix</b> * A, const float * x, const int * incx, float * y, const int * incy, int * istat)</h3>
<p>Multiply by a dense vector. Either of $Y &lt;- alpha A X + Y ,$ <br/> $Y &lt;- alpha A^T X + Y,$ <br/> $Y &lt;- alpha A^H X + Y$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>y</i> Dense vector <i>y</i>.
<br/>
<i>incy</i> Stride of <i>y</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.
<br/> If --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_susrows_scale (<b>blas_sparse_matrix</b> A, const float * d, const enum <b>blas_trans_type</b> trans)</h3>
<p>Scale rows interval of matrix by specified factor.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Rows scaling vector.
<br/>
<i>trans</i> Transposition parameter (if transposed will scale columns).</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_susrows_scale_ (<b>blas_sparse_matrix</b> * A, const float * d, const enum <b>blas_trans_type</b> * trans, int * istat)</h3>
<p>Scale rows interval of matrix by specified factor.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Rows scaling vector.
<br/>
<i>trans</i> Transposition parameter (if transposed will scale columns).</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_sussc (const int nnz, const float * x, float * y, const int incy, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse scatter: $Y |_x &lt;- X$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_sussc_ (const int * nnz, const float * x, float * y, const int * incy, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse scatter: $Y |_x &lt;- X$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_susset_element (<b>blas_sparse_matrix</b> A, const int i, const int j, float * v)</h3>
<p>Set a single (existing) matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_susset_element_ (<b>blas_sparse_matrix</b> * A, const int * i, const int * j, float * v, int * istat)</h3>
<p>Set a single (existing) matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_susset_elements (<b>blas_sparse_matrix</b> A, const int * ia, const int * ja, const float * va, const int nnz)</h3>
<p>Set individual matrix nonzero coefficients values. The operation is pattern preserving, that is, nonzeroes must already exist.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>ia</i> Row indices array.
<br/>
<i>ja</i> Column indices array.
<br/>
<i>va</i> Values array.
<br/>
<i>nnz</i> Length of the ia,ja,va arrays.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_susset_elements_ (<b>blas_sparse_matrix</b> * A, const int * ia, const int * ja, const float * va, const int * nnz, int * istat)</h3>
<p>Set individual matrix nonzero coefficients values. The operation is pattern preserving, that is, nonzeroes must already exist.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>ia</i> Row indices array.
<br/>
<i>ja</i> Column indices array.
<br/>
<i>va</i> Values array.
<br/>
<i>nnz</i> Length of the ia,ja,va arrays.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality..</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_sussm (const enum <b>blas_order_type</b> order, const enum <b>blas_trans_type</b> transT, const int nrhs, float alpha, const <b>blas_sparse_matrix</b> T, float * b, const int ldb)</h3>
<p>Triangular solve, by a dense matrix (aka multi-vector). Either of $B &lt;- alpha T^{-1} B,$ $B &lt;- alpha T^{-T} B,$ $B &lt;- alpha T^{-H} B$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_sussm_ (const enum <b>blas_order_type</b> * order, const enum <b>blas_trans_type</b> * transT, const int * nrhs, float * alpha, const <b>blas_sparse_matrix</b> * T, float * b, const int * ldb, int * istat)</h3>
<p>Triangular solve, by a dense matrix (aka multi-vector). Either of $B &lt;- alpha T^{-1} B,$ $B &lt;- alpha T^{-T} B,$ $B &lt;- alpha T^{-H} B$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_sussv (enum <b>blas_trans_type</b> transT, float alpha, const <b>blas_sparse_matrix</b> T, float * x, const int incx)</h3>
<p>Triangular solve, by a dense vector. Either of $X &lt;- alpha T^{-1}X,$ $X &lt;- alpha T^{-T}X,$ $X &lt;- alpha T^{-H}X$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_sussv_ (enum <b>blas_trans_type</b> * transT, float * alpha, const <b>blas_sparse_matrix</b> * T, float * x, const int * incx, int * istat)</h3>
<p>Triangular solve, by a dense vector. Either of $X &lt;- alpha T^{-1}X,$ $X &lt;- alpha T^{-T}X,$ $X &lt;- alpha T^{-H}X$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_uscr_end (<b>blas_sparse_matrix</b> A)</h3>
<p>Makes an assembled matrix out of a matrix in build state. After this, it is not possible anymore to insert nonzeroes, but computational routines.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_uscr_end_ (<b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Makes an assembled matrix out of a matrix in build state. After this, it is not possible anymore to insert nonzeroes, but computational routines.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_usds (<b>blas_sparse_matrix</b> A)</h3>
<p>Destroys a matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_usds_ (<b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Destroys a matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_usgp (<b>blas_sparse_matrix</b> A, rsb_blas_pname_t pname)</h3>
<p>Get a matrix property.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A is the matrix to apply the property.
<br/>
<i>pname</i> The desired matrix property. For valid matrix properties, see <b>blas_rsb_ext_type</b>, <b>blas_uplo_type</b>, <b>blas_diag_type</b>, <b>blas_conj_type</b>, <b>blas_base_type</b>, <b>blas_symmetry_type</b>, <b>blas_field_type</b>, <b>blas_size_type</b>, <b>blas_sparsity_optimization_type</b>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_usgp_ (<b>blas_sparse_matrix</b> * A, rsb_blas_pname_t * pname, int * istat)</h3>
<p>Get a matrix property.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A is the matrix to apply the property.
<br/>
<i>pname</i> The desired matrix property. For valid matrix properties, see <b>blas_rsb_ext_type</b>, <b>blas_uplo_type</b>, <b>blas_diag_type</b>, <b>blas_conj_type</b>, <b>blas_base_type</b>, <b>blas_symmetry_type</b>, <b>blas_field_type</b>, <b>blas_size_type</b>, <b>blas_sparsity_optimization_type</b>.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_ussp (<b>blas_sparse_matrix</b> A, rsb_blas_pname_t pname)</h3>
<p>Set a matrix property. Should be called just after creation, before nonzeroes insertion.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A is the matrix to apply the property.
<br/>
<i>pname</i> The desired matrix property. For valid matrix properties, see <b>blas_rsb_ext_type</b>, <b>blas_uplo_type</b>, <b>blas_diag_type</b>, <b>blas_conj_type</b>, <b>blas_base_type</b>, <b>blas_symmetry_type</b>, <b>blas_field_type</b>, <b>blas_size_type</b>, <b>blas_sparsity_optimization_type</b>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_ussp_ (<b>blas_sparse_matrix</b> * A, rsb_blas_pname_t * pname, int * istat)</h3>
<p>Set a matrix property. Should be called just after creation, before nonzeroes insertion.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A is the matrix to apply the property.
<br/>
<i>pname</i> The desired matrix property. For valid matrix properties, see <b>blas_rsb_ext_type</b>, <b>blas_uplo_type</b>, <b>blas_diag_type</b>, <b>blas_conj_type</b>, <b>blas_base_type</b>, <b>blas_symmetry_type</b>, <b>blas_field_type</b>, <b>blas_size_type</b>, <b>blas_sparsity_optimization_type</b>.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zusaxpy (const int nnz, const void * alpha, const void * x, const int * indx, void * y, const int incy, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse vector update: $Y &lt;- alpha X + Y$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>alpha</i> Will scale values of $X$ before accumulating to $Y$.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_zusaxpy_ (const int * nnz, const void * alpha, const void * x, const int * indx, void * y, const int * incy, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse vector update: $Y &lt;- alpha X + Y$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>alpha</i> Will scale values of $X$ before accumulating to $Y$.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3><b>blas_sparse_matrix</b> BLAS_zuscr_begin (int m, int n)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>m</i> Is the count of rows.
<br/>
<i>n</i> Is the count of columns.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_zuscr_begin_ (int * m, int * n, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>m</i> Is the count of rows.
<br/>
<i>n</i> Is the count of columns.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3><b>blas_sparse_matrix</b> BLAS_zuscr_block_begin (int Mb, int Nb, int k, int l)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>k,l</i> Are row and column dimensions when specifying a matrix as BCSR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_zuscr_block_begin_ (int * Mb, int * Nb, int * k, int * l, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>k,l</i> Are row and column dimensions when specifying a matrix as BCSR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3>int BLAS_zuscr_end (<b>blas_sparse_matrix</b> A)</h3>
<p>Makes an assembled matrix out of a matrix in build state. After this, it is not possible anymore to insert nonzeroes, but computational routines.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zuscr_end_ (<b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Makes an assembled matrix out of a matrix in build state. After this, it is not possible anymore to insert nonzeroes, but computational routines.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zuscr_insert_block (<b>blas_sparse_matrix</b> A, const void * val, int row_stride, int col_stride, int i, int j)</h3>
<p>Inserts a whole block in a matrix, assuming it is in build state. The block size is assumed to be the one specified when calling the (type) corresponding matrix blocked begin function. If not called a blocked begin function, will assume 1x1 (that is, no) blocking. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row and column strides in accessing val.
<br/>
<i>i,j</i> Block row/column indices.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>See also</b></p>
<p><b>BLAS_cuscr_block_begin</b>, <b>BLAS_cuscr_block_begin</b>, <b>BLAS_duscr_block_begin</b>, <b>BLAS_zuscr_block_begin</b>, <b>BLAS_cuscr_begin</b>, <b>BLAS_suscr_begin</b>, <b>BLAS_duscr_begin</b>, <b>BLAS_zuscr_begin</b>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zuscr_insert_block_ (<b>blas_sparse_matrix</b> * A, const void * val, int * row_stride, int * col_stride, int * i, int * j, int * istat)</h3>
<p>Inserts a whole block in a matrix, assuming it is in build state. The block size is assumed to be the one specified when calling the (type) corresponding matrix blocked begin function. If not called a blocked begin function, will assume 1x1 (that is, no) blocking. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row and column strides in accessing val.
<br/>
<i>i,j</i> Block row/column indices.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>See also</b></p>
<p><b>BLAS_cuscr_block_begin</b>, <b>BLAS_cuscr_block_begin</b>, <b>BLAS_duscr_block_begin</b>, <b>BLAS_zuscr_block_begin</b>, <b>BLAS_cuscr_begin</b>, <b>BLAS_suscr_begin</b>, <b>BLAS_duscr_begin</b>, <b>BLAS_zuscr_begin</b>.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zuscr_insert_clique (<b>blas_sparse_matrix</b> A, const int k, const int l, const void * val, const int row_stride, const int col_stride, const int * indx, const int * jndx)</h3>
<p>Inserts a whole clique in a matrix, assuming this is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>k,l</i> Clique rows and columns count.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row/columns stride in accessing the clique.
<br/>
<i>indx,jndx</i> Row/column indices arrays.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zuscr_insert_clique_ (<b>blas_sparse_matrix</b> * A, const int * k, const int * l, const void * val, const int * row_stride, const int * col_stride, const int * indx, const int * jndx, int * istat)</h3>
<p>Inserts a whole clique in a matrix, assuming this is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>k,l</i> Clique rows and columns count.
<br/>
<i>val</i> Array of values.
<br/>
<i>row_stride,col_stride</i> Row/columns stride in accessing the clique.
<br/>
<i>indx,jndx</i> Row/column indices arrays.</p>
<p><b>Warning</b></p>
<p>Signature of this routine for Fortran does not agree to the standard. This shall be corrected in a future release.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zuscr_insert_col (<b>blas_sparse_matrix</b> A, int j, int nnz, const void * val, const int * indx)</h3>
<p>Inserts a whole column in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>j</i> Column index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zuscr_insert_col_ (<b>blas_sparse_matrix</b> * A, int * j, int * nnz, const void * val, const int * indx, int * istat)</h3>
<p>Inserts a whole column in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>j</i> Column index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zuscr_insert_entries (<b>blas_sparse_matrix</b> A, int nnz, const void * val, const int * indx, const int * jndx)</h3>
<p>Inserts entries in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>jndx</i> Column indices array.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zuscr_insert_entries_ (<b>blas_sparse_matrix</b> * A, int * nnz, const void * val, const int * indx, const int * jndx, int * istat)</h3>
<p>Inserts entries in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row indices array.
<br/>
<i>jndx</i> Column indices array.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zuscr_insert_entry (<b>blas_sparse_matrix</b> A, const void * val, int i, int j)</h3>
<p>Inserts an entry in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>val</i> Array of values.
<br/>
<i>i,j</i> Row and column indices.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zuscr_insert_entry_ (<b>blas_sparse_matrix</b> * A, const void * val, int * i, int * j, int * istat)</h3>
<p>Inserts an entry in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>val</i> Array of values.
<br/>
<i>val</i> Array of values.
<br/>
<i>i,j</i> Row and column indices.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zuscr_insert_row (<b>blas_sparse_matrix</b> A, int i, int nnz, const void * val, const int * indx)</h3>
<p>Inserts a whole row in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row index.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zuscr_insert_row_ (<b>blas_sparse_matrix</b> * A, int * i, int * nnz, const void * val, const int * indx, int * istat)</h3>
<p>Inserts a whole row in a matrix, assuming it is in build state. By default, duplicate entries will be summed together.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>nnz</i> Number of nonzeroes to insert.
<br/>
<i>val</i> Array of values.
<br/>
<i>indx</i> Row index.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3><b>blas_sparse_matrix</b> BLAS_zuscr_variable_block_begin (int Mb, int Nb, const int * K, const int * L)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>K,L</i> Are arrays specifying row/column block sizes when specifying a matrix as VBR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.</p>
<p><b>Returns</b></p>
<p>A matrix handle in case of success, or -1 on error.</p> <h3>void blas_zuscr_variable_block_begin_ (int * Mb, int * Nb, const int * K, const int * L, <b>blas_sparse_matrix</b> * A, int * istat)</h3>
<p>Allocates an empty matrix (A) and leaves it in build state.</p>
<p><b>Parameters</b></p>
<p><i>K,L</i> Are arrays specifying row/column block sizes when specifying a matrix as VBR.
<br/>
<i>Mb</i> Block rows count.
<br/>
<i>Nb</i> Block columns count.
<br/>
<i>A</i> A valid pointer to an empty matrix handle.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
<br/> Will assign a valid matrix handle to $A$ in case of success, or set it to -1 on error.</p> <h3>int BLAS_zusdot (const enum <b>blas_conj_type</b> conj, const int nnz, const void * x, const int * indx, const void * y, const int incy, void * r, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse dot product. $r &lt;- X^T Y,$ $r &lt;- X^H Y$</p>
<p><b>Parameters</b></p>
<p><i>r</i> Sparse dot result array.
<br/>
<i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>conj</i> If <b>blas_conj</b>, values of X will be considered conjugated.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_zusdot_ (const enum <b>blas_conj_type</b> * conj, const int * nnz, const void * x, const int * indx, const void * y, const int * incy, void * r, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse dot product. $r &lt;- X^T Y,$ $r &lt;- X^H Y$</p>
<p><b>Parameters</b></p>
<p><i>r</i> Sparse dot result array.
<br/>
<i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements.
<br/>
<i>conj</i> If <b>blas_conj</b>, values of X will be considered conjugated.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_zusga (const int nnz, const void * y, const int incy, void * x, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse gather. $X &lt;- Y |_x$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_zusga_ (const int * nnz, const void * y, const int * incy, void * x, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse gather. $X &lt;- Y |_x$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_zusget_diag (<b>blas_sparse_matrix</b> A, void * d)</h3>
<p>Get matrix diagonal. $d &lt;- diag(A)$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Array for the diagonal entries.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zusget_diag_ (<b>blas_sparse_matrix</b> * A, void * d, int * istat)</h3>
<p>Get matrix diagonal. $d &lt;- diag(A)$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Array for the diagonal entries.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zusget_element (<b>blas_sparse_matrix</b> A, const int i, const int j, void * v)</h3>
<p>Get a single matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zusget_element_ (<b>blas_sparse_matrix</b> * A, const int * i, const int * j, void * v, int * istat)</h3>
<p>Get a single matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zusget_infinity_norm (<b>blas_sparse_matrix</b> A, void * in, const enum <b>blas_trans_type</b> trans)</h3>
<p>Get infinity norm of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>in</i> Infinity norm pointer.
<br/>
<i>trans</i> Transposition parameter.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zusget_infinity_norm_ (<b>blas_sparse_matrix</b> * A, void * in, const enum <b>blas_trans_type</b> * trans, int * istat)</h3>
<p>Get infinity norm of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>in</i> Infinity norm pointer.
<br/>
<i>trans</i> Transposition parameter.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zusget_matrix_nnz (<b>blas_sparse_matrix</b> A, int * nnz)</h3>
<p>Get nnz count of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Output value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zusget_matrix_nnz_ (<b>blas_sparse_matrix</b> * A, int * nnz, int * istat)</h3>
<p>Get nnz count of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>nnz</i> Output value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zusget_rows_nnz (<b>blas_sparse_matrix</b> A, const int fr, const int lr, int * nnzp)</h3>
<p>Get nnz count of matrix row interval.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>fr</i> First row.
<br/>
<i>lr</i> Last row.
<br/>
<i>nnzp</i> Pointer to the nonzeroes variable.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zusget_rows_nnz_ (<b>blas_sparse_matrix</b> * A, const int * fr, const int * lr, int * nnzp, int * istat)</h3>
<p>Get nnz count of matrix row interval.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>fr</i> First row.
<br/>
<i>lr</i> Last row.
<br/>
<i>nnzp</i> Pointer to the nonzeroes variable.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zusget_rows_sparse (<b>blas_sparse_matrix</b> A, void * VA, int * IA, int * JA, int * nnz, const int fr, const int lr)</h3>
<p>Get sparse rows of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>VA</i> pointer to values.
<br/>
<i>IA</i> Row indices array.
<br/>
<i>JA</i> Column indices array.
<br/>
<i>nnz</i> Obtained nonzeroes.
<br/>
<i>fr</i> first row.
<br/>
<i>lr</i> Last row.</p> <p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zusget_rows_sparse_ (<b>blas_sparse_matrix</b> * A, void * VA, int * IA, int * JA, int * nnz, const int * fr, const int * lr, int * istat)</h3>
<p>Get sparse rows of matrix.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>VA</i> pointer to values.
<br/>
<i>IA</i> Row indices array.
<br/>
<i>JA</i> Column indices array.
<br/>
<i>nnz</i> Obtained nonzeroes.
<br/>
<i>fr</i> first row.
<br/>
<i>lr</i> Last row.</p> <p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zusgz (const int nnz, void * y, const int incy, void * x, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse gather and zero. $X &lt;- Y |_x;Y|_x &lt;- 0$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_zusgz_ (const int * nnz, void * y, const int * incy, void * x, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse gather and zero. $X &lt;- Y |_x;Y|_x &lt;- 0$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_zusmm (const enum <b>blas_order_type</b> order, const enum <b>blas_trans_type</b> transA, const int nrhs, const void * alpha, const <b>blas_sparse_matrix</b> A, const void * b, const int ldb, void * c, const int ldc)</h3>
<p>Multiply by a dense matrix (aka multi-vector). Either of $C &lt;- alpha AB+C,$ $C &lt;- alpha A^T B+C,$ $C &lt;- alpha A^H B+C$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>c</i> Dense vector <i>c</i>.
<br/>
<i>ldc</i> Leading dimension of <i>c</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.\nIf --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zusmm_ (const enum <b>blas_order_type</b> * order, const enum <b>blas_trans_type</b> * transA, const int * nrhs, const void * alpha, const <b>blas_sparse_matrix</b> * A, const void * b, const int * ldb, void * c, const int * ldc, int * istat)</h3>
<p>Multiply by a dense matrix (aka multi-vector). Either of $C &lt;- alpha AB+C,$ $C &lt;- alpha A^T B+C,$ $C &lt;- alpha A^H B+C$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>c</i> Dense vector <i>c</i>.
<br/>
<i>ldc</i> Leading dimension of <i>c</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.\nIf --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zusmv (const enum <b>blas_trans_type</b> transA, const void * alpha, const <b>blas_sparse_matrix</b> A, const void * x, const int incx, void * y, const int incy)</h3>
<p>Multiply by a dense vector. Either of $Y &lt;- alpha A X + Y ,$ <br/> $Y &lt;- alpha A^T X + Y,$ <br/> $Y &lt;- alpha A^H X + Y$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>y</i> Dense vector <i>y</i>.
<br/>
<i>incy</i> Stride of <i>y</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.
<br/> If --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zusmv_ (const enum <b>blas_trans_type</b> * transA, const void * alpha, const <b>blas_sparse_matrix</b> * A, const void * x, const int * incx, void * y, const int * incy, int * istat)</h3>
<p>Multiply by a dense vector. Either of $Y &lt;- alpha A X + Y ,$ <br/> $Y &lt;- alpha A^T X + Y,$ <br/> $Y &lt;- alpha A^H X + Y$, depending on the value of transA.</p>
<p><b>Parameters</b></p>
<p><i>transA</i> Transposition operator for matrix <i>A</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>A</i> A valid matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>y</i> Dense vector <i>y</i>.
<br/>
<i>incy</i> Stride of <i>y</i>.</p>
<p><b>Note</b></p> 
<p>By setting the <b>blas_rsb_autotune_next_operation</b><b> property via </b><b>BLAS_ussp</b><b> (at any time) the next multiplication routine call (either of </b><b>BLAS_dusmv</b><b>, </b><b>BLAS_susmv</b><b>, </b><b>BLAS_zusmv</b><b>, </b><b>BLAS_cusmv</b><b>, </b><b>BLAS_dusmm</b><b>, </b><b>BLAS_susmm</b><b>, </b><b>BLAS_zusmm</b><b>, </b><b>BLAS_cusmm</b><b>) will invoke autotuning before carrying out the effective operation. The tuning will take in account parameters like transposition, number of right hand sides, and scaling constants. By setting the </b><b>blas_rsb_spmv_autotuning_on</b><b> property via </b><b>BLAS_ussp</b><b>, the default number of executing threads for this matrix will be determined once, at matrix assembly time, and employed irrespective of the default threads count (different values for transposed and untransposed multiply). This can be overridden only by setting the </b>RSB_NUM_THREADS<b> environment variable.</b></p> <p><b>See also</b></p>
<p>On the topic of autotuning, see also <b>rsb_tune_spmm</b>.
<br/> If --enable-rsb-num-threads has been specified at configure time, the RSB_NUM_THREADS environment variable will override the number of executing threads specified by OMP_NUM_THREADS. (See also <b>RSB_IO_WANT_EXECUTING_THREADS</b>).</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zusrows_scale (<b>blas_sparse_matrix</b> A, const void * d, const enum <b>blas_trans_type</b> trans)</h3>
<p>Scale rows interval of matrix by specified factor.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Rows scaling vector.
<br/>
<i>trans</i> Transposition parameter (if transposed will scale columns).</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zusrows_scale_ (<b>blas_sparse_matrix</b> * A, const void * d, const enum <b>blas_trans_type</b> * trans, int * istat)</h3>
<p>Scale rows interval of matrix by specified factor.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>d</i> Rows scaling vector.
<br/>
<i>trans</i> Transposition parameter (if transposed will scale columns).</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zussc (const int nnz, const void * x, void * y, const int incy, const int * indx, const enum <b>blas_base_type</b> index_base)</h3>
<p>Sparse scatter: $Y |_x &lt;- X$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>void blas_zussc_ (const int * nnz, const void * x, void * y, const int * incy, const int * indx, const enum <b>blas_base_type</b> * index_base, int * istat)</h3>
<p>Sparse scatter: $Y |_x &lt;- X$.</p>
<p><b>Parameters</b></p>
<p><i>y</i> Array for $Y$ vector.
<br/>
<i>x</i> Array for $X$ vector.
<br/>
<i>nnz</i> Size of $X$ <i>and</i> <i>$Y$</i> vectors.
<br/>
<i>indx</i> Is the array of indices at which sparse vector $X$ will be accessed.
<br/>
<i>index_base</i> Specifies the contents of indx, either <b>blas_one_base</b> or <b>blas_one_base</b>.
<br/>
<i>incy</i> The distance between consecutive y array elements..
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.
</p>
<p><b>Warning</b></p>
<p>Sparse BLAS Level 1 has been implemented, although not with performance in mind.</p> <h3>int BLAS_zusset_element (<b>blas_sparse_matrix</b> A, const int i, const int j, void * v)</h3>
<p>Set a single (existing) matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zusset_element_ (<b>blas_sparse_matrix</b> * A, const int * i, const int * j, void * v, int * istat)</h3>
<p>Set a single (existing) matrix nonzero coefficient $A_{i,j}$.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>i</i> Row index.
<br/>
<i>j</i> Column index.
<br/>
<i>v</i> Value pointer.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zusset_elements (<b>blas_sparse_matrix</b> A, const int * ia, const int * ja, const void * va, const int nnz)</h3>
<p>Set individual matrix nonzero coefficients values. The operation is pattern preserving, that is, nonzeroes must already exist.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>ia</i> Row indices array.
<br/>
<i>ja</i> Column indices array.
<br/>
<i>va</i> Values array.
<br/>
<i>nnz</i> Length of the ia,ja,va arrays.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality..</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zusset_elements_ (<b>blas_sparse_matrix</b> * A, const int * ia, const int * ja, const void * va, const int * nnz, int * istat)</h3>
<p>Set individual matrix nonzero coefficients values. The operation is pattern preserving, that is, nonzeroes must already exist.</p>
<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.
<br/>
<i>ia</i> Row indices array.
<br/>
<i>ja</i> Column indices array.
<br/>
<i>va</i> Values array.
<br/>
<i>nnz</i> Length of the ia,ja,va arrays.</p>
<p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality..</p>
<p><b>Parameters</b></p>
<p><i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zussm (const enum <b>blas_order_type</b> order, const enum <b>blas_trans_type</b> transT, const int nrhs, const void * alpha, const <b>blas_sparse_matrix</b> T, void * b, const int ldb)</h3>
<p>Triangular solve, by a dense matrix (aka multi-vector). Either of $B &lt;- alpha T^{-1} B,$ $B &lt;- alpha T^{-T} B,$ $B &lt;- alpha T^{-H} B$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zussm_ (const enum <b>blas_order_type</b> * order, const enum <b>blas_trans_type</b> * transT, const int * nrhs, const void * alpha, const <b>blas_sparse_matrix</b> * T, void * b, const int * ldb, int * istat)</h3>
<p>Triangular solve, by a dense matrix (aka multi-vector). Either of $B &lt;- alpha T^{-1} B,$ $B &lt;- alpha T^{-T} B,$ $B &lt;- alpha T^{-H} B$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>order</i> layour of the dense array.
<br/>
<i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>nrhs</i> Number of right hand side columns.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>b</i> Dense vector <i>b</i>.
<br/>
<i>ldb</i> Leading dimension of <i>b</i>.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3>int BLAS_zussv (enum <b>blas_trans_type</b> transT, const void * alpha, const <b>blas_sparse_matrix</b> T, void * x, const int incx)</h3>
<p>Triangular solve, by a dense vector. Either of $X &lt;- alpha T^{-1}X,$ $X &lt;- alpha T^{-T}X,$ $X &lt;- alpha T^{-H}X$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.</p>
<p><b>Returns</b></p>
<p>On success, 0 is returned; on error, -1.</p> <h3>void blas_zussv_ (enum <b>blas_trans_type</b> * transT, const void * alpha, const <b>blas_sparse_matrix</b> * T, void * x, const int * incx, int * istat)</h3>
<p>Triangular solve, by a dense vector. Either of $X &lt;- alpha T^{-1}X,$ $X &lt;- alpha T^{-T}X,$ $X &lt;- alpha T^{-H}X$, depending on the value of transT.</p>
<p><b>Parameters</b></p>
<p><i>transT</i> Transposition operator for matrix <i>T</i>.
<br/>
<i>alpha</i> Value for $ alpha $.
<br/>
<i>T</i> A valid triangular matrix handle.
<br/>
<i>x</i> Dense vector <i>x</i>.
<br/>
<i>incx</i> Stride of <i>x</i>.
<br/>
<i>istat</i> If non NULL, *istat will be set to the return code, either 0 (success) or -1 (failure).</p>
<p><b>Returns</b></p>
<p>This is a subroutine for Fortran, so it does not return any value.</p> <h3><b>blas_sparse_matrix</b> rsb_blas_file_mtx_load (const <b>rsb_char_t</b> * filename, <b>rsb_type_t</b> typecode)</h3>
<p>Load Matrix Market matrix file of specified type to a matrix, and return Sparse BLAS handler.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> The specified matrix file name (cannot be NULL).
<br/>
<i>typecode</i> A valid type code for the desired output matrix (see <b>matrix_type_symbols_section</b>).</p>
<p><b>Returns</b></p>
<p>On success, a valid matrix handle will be returned. On error, <b>blas_invalid_handle</b> will be returned.</p>

 <h3>struct rsb_mtx_t * rsb_blas_get_mtx (<b>blas_sparse_matrix</b> A)</h3>
<p>Given a valid Sparse BLAS handle, returns a pointer to the inner rsb_mtx_t structure. Then, this can be used for many of the <b>rsb.h</b> functions. This is an experimental function, so we recommend to use it with functions not modifying the matrix (ones that take const struct rsb_mtx_t*mtxAp). You can use this function from either Fortran or C.</p>

<p><b>Parameters</b></p>
<p><i>A</i> A valid matrix handle.</p>
<p><b>Returns</b></p>
<p>On success, a valid pointer to the inner matrix structure (struct rsb_mtx_t*); on error, NULL.</p>
<p> <br/> An example using Fortran:</p>

<pre>...  
USE blas_sparse 
USE rsb 
IMPLICIT NONE 
TYPE(C_PTR),TARGET :: mtxAp = C_NULL_PTR ! matrix pointer 
INTEGER :: A ! blas_sparse_matrix handle 
INTEGER, TARGET :: istat = 0 
... ! begin, populate and finalize A, e.g. using BLAS_duscr_begin, BLAS_duscr_insert_entries, BLAS_uscr_end
! get pointer to rsb structure: 
mtxAp = rsb_blas_get_mtx(A) 
! Now one can use it with any rsb.h/rsb.F90 function, e.g.: 
istat = rsb_file_mtx_save(mtxAp, C_NULL_PTR) ! write to stdout 
</pre>
<p><b>See also</b></p>
<p><b>rsb_mtx_get_coo</b>, <b>rsb_mtx_get_csr</b>, <b>rsb_mtx_get_rows_sparse</b>, <b>rsb_mtx_get_coo_block</b>, <b>rsb_mtx_get_prec</b>, <b>rsb_mtx_get_nrm</b>, <b>rsb_mtx_get_vec</b>, <b>rsb_file_mtx_get_dims</b>, <b>rsb_mtx_get_vals</b>,</p>
<p><b>rsb_mtx_upd_vals</b>, <b>rsb_mtx_set_vals</b>,</p>

<p><b>rsb_spmsp_to_dense</b>, <b>rsb_sppsp</b>, <b>rsb_spmsp</b>, <b>rsb_mtx_add_to_dense</b>,</p>

<p><b>rsb_mtx_rndr</b>, <b>rsb_file_mtx_rndr</b>,</p>

<p><b>rsb_mtx_get_info</b>, <b>rsb_mtx_get_info_str</b>, <b>rsb_file_mtx_save</b>, <b>rsb_file_vec_load</b>, <b>rsb_file_mtx_load</b>.</p> <p><b>Note</b></p>
<p>This function is an extension implemented by librsb and thus it is not part of the standard. Do not rely on it, as it may change! Please contact the library maintainers if you need its functionality.</p> <h2>Author</h2>
<p>librsb was written by Michele Martone; this documentation has been generated by Doxygen.</p> <h2>SEE ALSO</h2>
<p><b>rsb-examples</b> <b>rsb-spblas.h</b> <b>rsb.h</b> <b>rsb.hpp</b></p>
