---
title: "ungtsqr(3)"
name: "ungtsqr"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ungtsqr/"
description: "ungtsqr – {un,or}gtsqr: generate Q from latsqr"
---

<p>ungtsqr – {un,or}gtsqr: generate Q from latsqr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cungtsqr (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) CUNGTSQR subroutine dorgtsqr (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) DORGTSQR subroutine sorgtsqr (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) SORGTSQR subroutine zungtsqr (m, n, mb, nb, a, lda, t, ldt, work, lwork, info) ZUNGTSQR</p> <h2>Function Documentation</h2> <h3>subroutine cungtsqr (integer m, integer n, integer mb, integer nb, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CUNGTSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CUNGTSQR generates an M-by-N complex matrix Q_out with orthonormal
!&gt; columns, which are the first N columns of a product of comlpex unitary
!&gt; matrices of order M which are returned by CLATSQR
!&gt;
!&gt;      Q_out = first_N_columns_of( Q(1)_in * Q(2)_in * ... * Q(k)_in ).
!&gt;
!&gt; See the documentation for CLATSQR.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size used by CLATSQR to return
!&gt;          arrays A and T. MB &gt; N.
!&gt;          (Note that if MB &gt; M, then M is used instead of MB
!&gt;          as the row block size).
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size used by CLATSQR to return
!&gt;          arrays A and T. NB &gt;= 1.
!&gt;          (Note that if NB &gt; N, then N is used instead of NB
!&gt;          as the column block size).
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;
!&gt;             The elements on and above the diagonal are not accessed.
!&gt;             The elements below the diagonal represent the unit
!&gt;             lower-trapezoidal blocked matrix V computed by CLATSQR
!&gt;             that defines the input matrices Q_in(k) (ones on the
!&gt;             diagonal are not stored) (same format as the output A
!&gt;             below the diagonal in CLATSQR).
!&gt;
!&gt;          On exit:
!&gt;
!&gt;             The array A contains an M-by-N orthonormal matrix Q_out,
!&gt;             i.e the columns of A are orthogonal unit vectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array,
!&gt;          dimension (LDT, N * NIRB)
!&gt;          where NIRB = Number_of_input_row_blocks
!&gt;                     = MAX( 1, CEIL((M-N)/(MB-N)) )
!&gt;          Let NICB = Number_of_input_col_blocks
!&gt;                   = CEIL(N/NB)
!&gt;
!&gt;          The upper-triangular block reflectors used to define the
!&gt;          input matrices Q_in(k), k=(1:NIRB*NICB). The block
!&gt;          reflectors are stored in compact form in NIRB block
!&gt;          reflector sequences. Each of NIRB block reflector sequences
!&gt;          is stored in a larger NB-by-N column block of T and consists
!&gt;          of NICB smaller NB-by-NB upper-triangular column blocks.
!&gt;          (same format as the output T in CLATSQR).
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= max(1,min(NB1,N)).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX array, dimension (MAX(2,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= (M+NB)*N.
!&gt;          If LWORK = -1, then a workspace query is assumed.
!&gt;          The routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2019, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine dorgtsqr (integer m, integer n, integer mb, integer nb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>DORGTSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DORGTSQR generates an M-by-N real matrix Q_out with orthonormal columns,
!&gt; which are the first N columns of a product of real orthogonal
!&gt; matrices of order M which are returned by DLATSQR
!&gt;
!&gt;      Q_out = first_N_columns_of( Q(1)_in * Q(2)_in * ... * Q(k)_in ).
!&gt;
!&gt; See the documentation for DLATSQR.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size used by DLATSQR to return
!&gt;          arrays A and T. MB &gt; N.
!&gt;          (Note that if MB &gt; M, then M is used instead of MB
!&gt;          as the row block size).
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size used by DLATSQR to return
!&gt;          arrays A and T. NB &gt;= 1.
!&gt;          (Note that if NB &gt; N, then N is used instead of NB
!&gt;          as the column block size).
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;
!&gt;             The elements on and above the diagonal are not accessed.
!&gt;             The elements below the diagonal represent the unit
!&gt;             lower-trapezoidal blocked matrix V computed by DLATSQR
!&gt;             that defines the input matrices Q_in(k) (ones on the
!&gt;             diagonal are not stored) (same format as the output A
!&gt;             below the diagonal in DLATSQR).
!&gt;
!&gt;          On exit:
!&gt;
!&gt;             The array A contains an M-by-N orthonormal matrix Q_out,
!&gt;             i.e the columns of A are orthogonal unit vectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array,
!&gt;          dimension (LDT, N * NIRB)
!&gt;          where NIRB = Number_of_input_row_blocks
!&gt;                     = MAX( 1, CEIL((M-N)/(MB-N)) )
!&gt;          Let NICB = Number_of_input_col_blocks
!&gt;                   = CEIL(N/NB)
!&gt;
!&gt;          The upper-triangular block reflectors used to define the
!&gt;          input matrices Q_in(k), k=(1:NIRB*NICB). The block
!&gt;          reflectors are stored in compact form in NIRB block
!&gt;          reflector sequences. Each of NIRB block reflector sequences
!&gt;          is stored in a larger NB-by-N column block of T and consists
!&gt;          of NICB smaller NB-by-NB upper-triangular column blocks.
!&gt;          (same format as the output T in DLATSQR).
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= max(1,min(NB1,N)).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) DOUBLE PRECISION array, dimension (MAX(2,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= (M+NB)*N.
!&gt;          If LWORK = -1, then a workspace query is assumed.
!&gt;          The routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2019, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine sorgtsqr (integer m, integer n, integer mb, integer nb, real, dimension( lda, * ) a, integer lda, real, dimension( ldt, * ) t, integer ldt, real, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>SORGTSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SORGTSQR generates an M-by-N real matrix Q_out with orthonormal columns,
!&gt; which are the first N columns of a product of real orthogonal
!&gt; matrices of order M which are returned by SLATSQR
!&gt;
!&gt;      Q_out = first_N_columns_of( Q(1)_in * Q(2)_in * ... * Q(k)_in ).
!&gt;
!&gt; See the documentation for SLATSQR.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size used by SLATSQR to return
!&gt;          arrays A and T. MB &gt; N.
!&gt;          (Note that if MB &gt; M, then M is used instead of MB
!&gt;          as the row block size).
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size used by SLATSQR to return
!&gt;          arrays A and T. NB &gt;= 1.
!&gt;          (Note that if NB &gt; N, then N is used instead of NB
!&gt;          as the column block size).
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;
!&gt;             The elements on and above the diagonal are not accessed.
!&gt;             The elements below the diagonal represent the unit
!&gt;             lower-trapezoidal blocked matrix V computed by SLATSQR
!&gt;             that defines the input matrices Q_in(k) (ones on the
!&gt;             diagonal are not stored) (same format as the output A
!&gt;             below the diagonal in SLATSQR).
!&gt;
!&gt;          On exit:
!&gt;
!&gt;             The array A contains an M-by-N orthonormal matrix Q_out,
!&gt;             i.e the columns of A are orthogonal unit vectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array,
!&gt;          dimension (LDT, N * NIRB)
!&gt;          where NIRB = Number_of_input_row_blocks
!&gt;                     = MAX( 1, CEIL((M-N)/(MB-N)) )
!&gt;          Let NICB = Number_of_input_col_blocks
!&gt;                   = CEIL(N/NB)
!&gt;
!&gt;          The upper-triangular block reflectors used to define the
!&gt;          input matrices Q_in(k), k=(1:NIRB*NICB). The block
!&gt;          reflectors are stored in compact form in NIRB block
!&gt;          reflector sequences. Each of NIRB block reflector sequences
!&gt;          is stored in a larger NB-by-N column block of T and consists
!&gt;          of NICB smaller NB-by-NB upper-triangular column blocks.
!&gt;          (same format as the output T in SLATSQR).
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= max(1,min(NB1,N)).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) REAL array, dimension (MAX(2,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= (M+NB)*N.
!&gt;          If LWORK = -1, then a workspace query is assumed.
!&gt;          The routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2019, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine zungtsqr (integer m, integer n, integer mb, integer nb, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZUNGTSQR</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZUNGTSQR generates an M-by-N complex matrix Q_out with orthonormal
!&gt; columns, which are the first N columns of a product of comlpex unitary
!&gt; matrices of order M which are returned by ZLATSQR
!&gt;
!&gt;      Q_out = first_N_columns_of( Q(1)_in * Q(2)_in * ... * Q(k)_in ).
!&gt;
!&gt; See the documentation for ZLATSQR.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A.  M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>MB</i></p>

<pre>!&gt;          MB is INTEGER
!&gt;          The row block size used by ZLATSQR to return
!&gt;          arrays A and T. MB &gt; N.
!&gt;          (Note that if MB &gt; M, then M is used instead of MB
!&gt;          as the row block size).
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size used by ZLATSQR to return
!&gt;          arrays A and T. NB &gt;= 1.
!&gt;          (Note that if NB &gt; N, then N is used instead of NB
!&gt;          as the column block size).
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;
!&gt;             The elements on and above the diagonal are not accessed.
!&gt;             The elements below the diagonal represent the unit
!&gt;             lower-trapezoidal blocked matrix V computed by ZLATSQR
!&gt;             that defines the input matrices Q_in(k) (ones on the
!&gt;             diagonal are not stored) (same format as the output A
!&gt;             below the diagonal in ZLATSQR).
!&gt;
!&gt;          On exit:
!&gt;
!&gt;             The array A contains an M-by-N orthonormal matrix Q_out,
!&gt;             i.e the columns of A are orthogonal unit vectors.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array,
!&gt;          dimension (LDT, N * NIRB)
!&gt;          where NIRB = Number_of_input_row_blocks
!&gt;                     = MAX( 1, CEIL((M-N)/(MB-N)) )
!&gt;          Let NICB = Number_of_input_col_blocks
!&gt;                   = CEIL(N/NB)
!&gt;
!&gt;          The upper-triangular block reflectors used to define the
!&gt;          input matrices Q_in(k), k=(1:NIRB*NICB). The block
!&gt;          reflectors are stored in compact form in NIRB block
!&gt;          reflector sequences. Each of NIRB block reflector sequences
!&gt;          is stored in a larger NB-by-N column block of T and consists
!&gt;          of NICB smaller NB-by-NB upper-triangular column blocks.
!&gt;          (same format as the output T in ZLATSQR).
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= max(1,min(NB1,N)).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          (workspace) COMPLEX*16 array, dimension (MAX(2,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.  LWORK &gt;= (M+NB)*N.
!&gt;          If LWORK = -1, then a workspace query is assumed.
!&gt;          The routine only calculates the optimal size of the WORK
!&gt;          array, returns this value as the first entry of the WORK
!&gt;          array, and no error message related to LWORK is issued
!&gt;          by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November 2019, Igor Kozachenko,
!&gt;                Computer Science Division,
!&gt;                University of California, Berkeley
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
