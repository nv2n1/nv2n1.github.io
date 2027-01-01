---
title: "unhr_col(3)"
name: "unhr_col"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unhr_col/"
description: "unhr_col – {un,or}hr_col: Householder reconstruction"
---

<p>unhr_col – {un,or}hr_col: Householder reconstruction</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cunhr_col (m, n, nb, a, lda, t, ldt, d, info) CUNHR_COL subroutine dorhr_col (m, n, nb, a, lda, t, ldt, d, info) DORHR_COL subroutine sorhr_col (m, n, nb, a, lda, t, ldt, d, info) SORHR_COL subroutine zunhr_col (m, n, nb, a, lda, t, ldt, d, info) ZUNHR_COL</p> <h2>Function Documentation</h2> <h3>subroutine cunhr_col (integer m, integer n, integer nb, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( * ) d, integer info)</h3>
<p><b>CUNHR_COL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  CUNHR_COL takes an M-by-N complex matrix Q_in with orthonormal columns
!&gt;  as input, stored in A, and performs Householder Reconstruction (HR),
!&gt;  i.e. reconstructs Householder vectors V(i) implicitly representing
!&gt;  another M-by-N matrix Q_out, with the property that Q_in = Q_out*S,
!&gt;  where S is an N-by-N diagonal matrix with diagonal entries
!&gt;  equal to +1 or -1. The Householder vectors (columns V(i) of V) are
!&gt;  stored in A on output, and the diagonal entries of S are stored in D.
!&gt;  Block reflectors are also returned in T
!&gt;  (same output format as CGEQRT).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the reconstruction
!&gt;          of Householder column vector blocks in the array A and
!&gt;          corresponding block reflectors in the array T. NB &gt;= 1.
!&gt;          (Note that if NB &gt; N, then N is used instead of NB
!&gt;          as the column block size.)
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;
!&gt;             The array A contains an M-by-N orthonormal matrix Q_in,
!&gt;             i.e the columns of A are orthogonal unit vectors.
!&gt;
!&gt;          On exit:
!&gt;
!&gt;             The elements below the diagonal of A represent the unit
!&gt;             lower-trapezoidal matrix V of Householder column vectors
!&gt;             V(i). The unit diagonal entries of V are not stored
!&gt;             (same format as the output below the diagonal in A from
!&gt;             CGEQRT). The matrix T and the matrix V stored on output
!&gt;             in A implicitly define Q_out.
!&gt;
!&gt;             The elements above the diagonal contain the factor U
!&gt;             of the  LU-decomposition:
!&gt;                Q_in - ( S ) = V * U
!&gt;                       ( 0 )
!&gt;             where 0 is a (M-N)-by-(M-N) zero matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array,
!&gt;          dimension (LDT, N)
!&gt;
!&gt;          Let NOCB = Number_of_output_col_blocks
!&gt;                   = CEIL(N/NB)
!&gt;
!&gt;          On exit, T(1:NB, 1:N) contains NOCB upper-triangular
!&gt;          block reflectors used to define Q_out stored in compact
!&gt;          form as a sequence of upper-triangular NB-by-NB column
!&gt;          blocks (same format as the output T in CGEQRT).
!&gt;          The matrix T and the matrix V stored on output in A
!&gt;          implicitly define Q_out. NOTE: The lower triangles
!&gt;          below the upper-triangular blocks will be filled with
!&gt;          zeros. See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= max(1,min(NB,N)).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX array, dimension min(M,N).
!&gt;          The elements can be only plus or minus one.
!&gt;
!&gt;          D(i) is constructed as D(i) = -SIGN(Q_in_i(i,i)), where
!&gt;          1 &lt;= i &lt;= min(M,N), and Q_in_i is Q_in after performing
!&gt;          i-1 steps of “modified” Gaussian elimination.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt; The computed M-by-M unitary factor Q_out is defined implicitly as
!&gt; a product of unitary matrices Q_out(i). Each Q_out(i) is stored in
!&gt; the compact WY-representation format in the corresponding blocks of
!&gt; matrices V (stored in A) and T.
!&gt;
!&gt; The M-by-N unit lower-trapezoidal matrix V stored in the M-by-N
!&gt; matrix A contains the column vectors V(i) in NB-size column
!&gt; blocks VB(j). For example, VB(1) contains the columns
!&gt; V(1), V(2), ... V(NB). NOTE: The unit entries on
!&gt; the diagonal of Y are not stored in A.
!&gt;
!&gt; The number of column blocks is
!&gt;
!&gt;     NOCB = Number_of_output_col_blocks = CEIL(N/NB)
!&gt;
!&gt; where each block is of order NB except for the last block, which
!&gt; is of order LAST_NB = N - (NOCB-1)*NB.
!&gt;
!&gt; For example, if M=6,  N=5 and NB=2, the matrix V is
!&gt;
!&gt;
!&gt;     V = (    VB(1),   VB(2), VB(3) ) =
!&gt;
!&gt;       = (   1                      )
!&gt;         ( v21    1                 )
!&gt;         ( v31  v32    1            )
!&gt;         ( v41  v42  v43   1        )
!&gt;         ( v51  v52  v53  v54    1  )
!&gt;         ( v61  v62  v63  v54   v65 )
!&gt;
!&gt;
!&gt; For each of the column blocks VB(i), an upper-triangular block
!&gt; reflector TB(i) is computed. These blocks are stored as
!&gt; a sequence of upper-triangular column blocks in the NB-by-N
!&gt; matrix T. The size of each TB(i) block is NB-by-NB, except
!&gt; for the last block, whose size is LAST_NB-by-LAST_NB.
!&gt;
!&gt; For example, if M=6,  N=5 and NB=2, the matrix T is
!&gt;
!&gt;     T  = (    TB(1),    TB(2), TB(3) ) =
!&gt;
!&gt;        = ( t11  t12  t13  t14   t15  )
!&gt;          (      t22       t24        )
!&gt;
!&gt;
!&gt; The M-by-M factor Q_out is given as a product of NOCB
!&gt; unitary M-by-M matrices Q_out(i).
!&gt;
!&gt;     Q_out = Q_out(1) * Q_out(2) * ... * Q_out(NOCB),
!&gt;
!&gt; where each matrix Q_out(i) is given by the WY-representation
!&gt; using corresponding blocks from the matrices V and T:
!&gt;
!&gt;     Q_out(i) = I - VB(i) * TB(i) * (VB(i))**T,
!&gt;
!&gt; where I is the identity matrix. Here is the formula with matrix
!&gt; dimensions:
!&gt;
!&gt;  Q(i){M-by-M} = I{M-by-M} -
!&gt;    VB(i){M-by-INB} * TB(i){INB-by-INB} * (VB(i))**T {INB-by-M},
!&gt;
!&gt; where INB = NB, except for the last block NOCB
!&gt; for which INB=LAST_NB.
!&gt;
!&gt; =====
!&gt; NOTE:
!&gt; =====
!&gt;
!&gt; If Q_in is the result of doing a QR factorization
!&gt; B = Q_in * R_in, then:
!&gt;
!&gt; B = (Q_out*S) * R_in = Q_out * (S * R_in) = Q_out * R_out.
!&gt;
!&gt; So if one wants to interpret Q_out as the result
!&gt; of the QR factorization of B, then the corresponding R_out
!&gt; should be equal to R_out = S * R_in, i.e. some rows of R_in
!&gt; should be multiplied by -1.
!&gt;
!&gt; For the details of the algorithm, see [1].
!&gt;
!&gt; [1] ,
!&gt;     G. Ballard, J. Demmel, L. Grigori, M. Jacquelin, H.D. Nguyen,
!&gt;     E. Solomonik, J. Parallel Distrib. Comput.,
!&gt;     vol. 85, pp. 3-31, 2015.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November   2019, Igor Kozachenko,
!&gt;            Computer Science Division,
!&gt;            University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine dorhr_col (integer m, integer n, integer nb, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( * ) d, integer info)</h3>
<p><b>DORHR_COL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  DORHR_COL takes an M-by-N real matrix Q_in with orthonormal columns
!&gt;  as input, stored in A, and performs Householder Reconstruction (HR),
!&gt;  i.e. reconstructs Householder vectors V(i) implicitly representing
!&gt;  another M-by-N matrix Q_out, with the property that Q_in = Q_out*S,
!&gt;  where S is an N-by-N diagonal matrix with diagonal entries
!&gt;  equal to +1 or -1. The Householder vectors (columns V(i) of V) are
!&gt;  stored in A on output, and the diagonal entries of S are stored in D.
!&gt;  Block reflectors are also returned in T
!&gt;  (same output format as DGEQRT).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the reconstruction
!&gt;          of Householder column vector blocks in the array A and
!&gt;          corresponding block reflectors in the array T. NB &gt;= 1.
!&gt;          (Note that if NB &gt; N, then N is used instead of NB
!&gt;          as the column block size.)
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;
!&gt;             The array A contains an M-by-N orthonormal matrix Q_in,
!&gt;             i.e the columns of A are orthogonal unit vectors.
!&gt;
!&gt;          On exit:
!&gt;
!&gt;             The elements below the diagonal of A represent the unit
!&gt;             lower-trapezoidal matrix V of Householder column vectors
!&gt;             V(i). The unit diagonal entries of V are not stored
!&gt;             (same format as the output below the diagonal in A from
!&gt;             DGEQRT). The matrix T and the matrix V stored on output
!&gt;             in A implicitly define Q_out.
!&gt;
!&gt;             The elements above the diagonal contain the factor U
!&gt;             of the  LU-decomposition:
!&gt;                Q_in - ( S ) = V * U
!&gt;                       ( 0 )
!&gt;             where 0 is a (M-N)-by-(M-N) zero matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array,
!&gt;          dimension (LDT, N)
!&gt;
!&gt;          Let NOCB = Number_of_output_col_blocks
!&gt;                   = CEIL(N/NB)
!&gt;
!&gt;          On exit, T(1:NB, 1:N) contains NOCB upper-triangular
!&gt;          block reflectors used to define Q_out stored in compact
!&gt;          form as a sequence of upper-triangular NB-by-NB column
!&gt;          blocks (same format as the output T in DGEQRT).
!&gt;          The matrix T and the matrix V stored on output in A
!&gt;          implicitly define Q_out. NOTE: The lower triangles
!&gt;          below the upper-triangular blocks will be filled with
!&gt;          zeros. See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= max(1,min(NB,N)).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension min(M,N).
!&gt;          The elements can be only plus or minus one.
!&gt;
!&gt;          D(i) is constructed as D(i) = -SIGN(Q_in_i(i,i)), where
!&gt;          1 &lt;= i &lt;= min(M,N), and Q_in_i is Q_in after performing
!&gt;          i-1 steps of “modified” Gaussian elimination.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt; The computed M-by-M orthogonal factor Q_out is defined implicitly as
!&gt; a product of orthogonal matrices Q_out(i). Each Q_out(i) is stored in
!&gt; the compact WY-representation format in the corresponding blocks of
!&gt; matrices V (stored in A) and T.
!&gt;
!&gt; The M-by-N unit lower-trapezoidal matrix V stored in the M-by-N
!&gt; matrix A contains the column vectors V(i) in NB-size column
!&gt; blocks VB(j). For example, VB(1) contains the columns
!&gt; V(1), V(2), ... V(NB). NOTE: The unit entries on
!&gt; the diagonal of Y are not stored in A.
!&gt;
!&gt; The number of column blocks is
!&gt;
!&gt;     NOCB = Number_of_output_col_blocks = CEIL(N/NB)
!&gt;
!&gt; where each block is of order NB except for the last block, which
!&gt; is of order LAST_NB = N - (NOCB-1)*NB.
!&gt;
!&gt; For example, if M=6,  N=5 and NB=2, the matrix V is
!&gt;
!&gt;
!&gt;     V = (    VB(1),   VB(2), VB(3) ) =
!&gt;
!&gt;       = (   1                      )
!&gt;         ( v21    1                 )
!&gt;         ( v31  v32    1            )
!&gt;         ( v41  v42  v43   1        )
!&gt;         ( v51  v52  v53  v54    1  )
!&gt;         ( v61  v62  v63  v54   v65 )
!&gt;
!&gt;
!&gt; For each of the column blocks VB(i), an upper-triangular block
!&gt; reflector TB(i) is computed. These blocks are stored as
!&gt; a sequence of upper-triangular column blocks in the NB-by-N
!&gt; matrix T. The size of each TB(i) block is NB-by-NB, except
!&gt; for the last block, whose size is LAST_NB-by-LAST_NB.
!&gt;
!&gt; For example, if M=6,  N=5 and NB=2, the matrix T is
!&gt;
!&gt;     T  = (    TB(1),    TB(2), TB(3) ) =
!&gt;
!&gt;        = ( t11  t12  t13  t14   t15  )
!&gt;          (      t22       t24        )
!&gt;
!&gt;
!&gt; The M-by-M factor Q_out is given as a product of NOCB
!&gt; orthogonal M-by-M matrices Q_out(i).
!&gt;
!&gt;     Q_out = Q_out(1) * Q_out(2) * ... * Q_out(NOCB),
!&gt;
!&gt; where each matrix Q_out(i) is given by the WY-representation
!&gt; using corresponding blocks from the matrices V and T:
!&gt;
!&gt;     Q_out(i) = I - VB(i) * TB(i) * (VB(i))**T,
!&gt;
!&gt; where I is the identity matrix. Here is the formula with matrix
!&gt; dimensions:
!&gt;
!&gt;  Q(i){M-by-M} = I{M-by-M} -
!&gt;    VB(i){M-by-INB} * TB(i){INB-by-INB} * (VB(i))**T {INB-by-M},
!&gt;
!&gt; where INB = NB, except for the last block NOCB
!&gt; for which INB=LAST_NB.
!&gt;
!&gt; =====
!&gt; NOTE:
!&gt; =====
!&gt;
!&gt; If Q_in is the result of doing a QR factorization
!&gt; B = Q_in * R_in, then:
!&gt;
!&gt; B = (Q_out*S) * R_in = Q_out * (S * R_in) = Q_out * R_out.
!&gt;
!&gt; So if one wants to interpret Q_out as the result
!&gt; of the QR factorization of B, then the corresponding R_out
!&gt; should be equal to R_out = S * R_in, i.e. some rows of R_in
!&gt; should be multiplied by -1.
!&gt;
!&gt; For the details of the algorithm, see [1].
!&gt;
!&gt; [1] ,
!&gt;     G. Ballard, J. Demmel, L. Grigori, M. Jacquelin, H.D. Nguyen,
!&gt;     E. Solomonik, J. Parallel Distrib. Comput.,
!&gt;     vol. 85, pp. 3-31, 2015.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November   2019, Igor Kozachenko,
!&gt;            Computer Science Division,
!&gt;            University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine sorhr_col (integer m, integer n, integer nb, real, dimension( lda, * ) a, integer lda, real, dimension( ldt, * ) t, integer ldt, real, dimension( * ) d, integer info)</h3>
<p><b>SORHR_COL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  SORHR_COL takes an M-by-N real matrix Q_in with orthonormal columns
!&gt;  as input, stored in A, and performs Householder Reconstruction (HR),
!&gt;  i.e. reconstructs Householder vectors V(i) implicitly representing
!&gt;  another M-by-N matrix Q_out, with the property that Q_in = Q_out*S,
!&gt;  where S is an N-by-N diagonal matrix with diagonal entries
!&gt;  equal to +1 or -1. The Householder vectors (columns V(i) of V) are
!&gt;  stored in A on output, and the diagonal entries of S are stored in D.
!&gt;  Block reflectors are also returned in T
!&gt;  (same output format as SGEQRT).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the reconstruction
!&gt;          of Householder column vector blocks in the array A and
!&gt;          corresponding block reflectors in the array T. NB &gt;= 1.
!&gt;          (Note that if NB &gt; N, then N is used instead of NB
!&gt;          as the column block size.)
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;
!&gt;             The array A contains an M-by-N orthonormal matrix Q_in,
!&gt;             i.e the columns of A are orthogonal unit vectors.
!&gt;
!&gt;          On exit:
!&gt;
!&gt;             The elements below the diagonal of A represent the unit
!&gt;             lower-trapezoidal matrix V of Householder column vectors
!&gt;             V(i). The unit diagonal entries of V are not stored
!&gt;             (same format as the output below the diagonal in A from
!&gt;             SGEQRT). The matrix T and the matrix V stored on output
!&gt;             in A implicitly define Q_out.
!&gt;
!&gt;             The elements above the diagonal contain the factor U
!&gt;             of the  LU-decomposition:
!&gt;                Q_in - ( S ) = V * U
!&gt;                       ( 0 )
!&gt;             where 0 is a (M-N)-by-(M-N) zero matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array,
!&gt;          dimension (LDT, N)
!&gt;
!&gt;          Let NOCB = Number_of_output_col_blocks
!&gt;                   = CEIL(N/NB)
!&gt;
!&gt;          On exit, T(1:NB, 1:N) contains NOCB upper-triangular
!&gt;          block reflectors used to define Q_out stored in compact
!&gt;          form as a sequence of upper-triangular NB-by-NB column
!&gt;          blocks (same format as the output T in SGEQRT).
!&gt;          The matrix T and the matrix V stored on output in A
!&gt;          implicitly define Q_out. NOTE: The lower triangles
!&gt;          below the upper-triangular blocks will be filled with
!&gt;          zeros. See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= max(1,min(NB,N)).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension min(M,N).
!&gt;          The elements can be only plus or minus one.
!&gt;
!&gt;          D(i) is constructed as D(i) = -SIGN(Q_in_i(i,i)), where
!&gt;          1 &lt;= i &lt;= min(M,N), and Q_in_i is Q_in after performing
!&gt;          i-1 steps of “modified” Gaussian elimination.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt; The computed M-by-M orthogonal factor Q_out is defined implicitly as
!&gt; a product of orthogonal matrices Q_out(i). Each Q_out(i) is stored in
!&gt; the compact WY-representation format in the corresponding blocks of
!&gt; matrices V (stored in A) and T.
!&gt;
!&gt; The M-by-N unit lower-trapezoidal matrix V stored in the M-by-N
!&gt; matrix A contains the column vectors V(i) in NB-size column
!&gt; blocks VB(j). For example, VB(1) contains the columns
!&gt; V(1), V(2), ... V(NB). NOTE: The unit entries on
!&gt; the diagonal of Y are not stored in A.
!&gt;
!&gt; The number of column blocks is
!&gt;
!&gt;     NOCB = Number_of_output_col_blocks = CEIL(N/NB)
!&gt;
!&gt; where each block is of order NB except for the last block, which
!&gt; is of order LAST_NB = N - (NOCB-1)*NB.
!&gt;
!&gt; For example, if M=6,  N=5 and NB=2, the matrix V is
!&gt;
!&gt;
!&gt;     V = (    VB(1),   VB(2), VB(3) ) =
!&gt;
!&gt;       = (   1                      )
!&gt;         ( v21    1                 )
!&gt;         ( v31  v32    1            )
!&gt;         ( v41  v42  v43   1        )
!&gt;         ( v51  v52  v53  v54    1  )
!&gt;         ( v61  v62  v63  v54   v65 )
!&gt;
!&gt;
!&gt; For each of the column blocks VB(i), an upper-triangular block
!&gt; reflector TB(i) is computed. These blocks are stored as
!&gt; a sequence of upper-triangular column blocks in the NB-by-N
!&gt; matrix T. The size of each TB(i) block is NB-by-NB, except
!&gt; for the last block, whose size is LAST_NB-by-LAST_NB.
!&gt;
!&gt; For example, if M=6,  N=5 and NB=2, the matrix T is
!&gt;
!&gt;     T  = (    TB(1),    TB(2), TB(3) ) =
!&gt;
!&gt;        = ( t11  t12  t13  t14   t15  )
!&gt;          (      t22       t24        )
!&gt;
!&gt;
!&gt; The M-by-M factor Q_out is given as a product of NOCB
!&gt; orthogonal M-by-M matrices Q_out(i).
!&gt;
!&gt;     Q_out = Q_out(1) * Q_out(2) * ... * Q_out(NOCB),
!&gt;
!&gt; where each matrix Q_out(i) is given by the WY-representation
!&gt; using corresponding blocks from the matrices V and T:
!&gt;
!&gt;     Q_out(i) = I - VB(i) * TB(i) * (VB(i))**T,
!&gt;
!&gt; where I is the identity matrix. Here is the formula with matrix
!&gt; dimensions:
!&gt;
!&gt;  Q(i){M-by-M} = I{M-by-M} -
!&gt;    VB(i){M-by-INB} * TB(i){INB-by-INB} * (VB(i))**T {INB-by-M},
!&gt;
!&gt; where INB = NB, except for the last block NOCB
!&gt; for which INB=LAST_NB.
!&gt;
!&gt; =====
!&gt; NOTE:
!&gt; =====
!&gt;
!&gt; If Q_in is the result of doing a QR factorization
!&gt; B = Q_in * R_in, then:
!&gt;
!&gt; B = (Q_out*S) * R_in = Q_out * (S * R_in) = Q_out * R_out.
!&gt;
!&gt; So if one wants to interpret Q_out as the result
!&gt; of the QR factorization of B, then the corresponding R_out
!&gt; should be equal to R_out = S * R_in, i.e. some rows of R_in
!&gt; should be multiplied by -1.
!&gt;
!&gt; For the details of the algorithm, see [1].
!&gt;
!&gt; [1] ,
!&gt;     G. Ballard, J. Demmel, L. Grigori, M. Jacquelin, H.D. Nguyen,
!&gt;     E. Solomonik, J. Parallel Distrib. Comput.,
!&gt;     vol. 85, pp. 3-31, 2015.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November   2019, Igor Kozachenko,
!&gt;            Computer Science Division,
!&gt;            University of California, Berkeley
!&gt;
!&gt; </pre> <h3>subroutine zunhr_col (integer m, integer n, integer nb, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( * ) d, integer info)</h3>
<p><b>ZUNHR_COL</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;  ZUNHR_COL takes an M-by-N complex matrix Q_in with orthonormal columns
!&gt;  as input, stored in A, and performs Householder Reconstruction (HR),
!&gt;  i.e. reconstructs Householder vectors V(i) implicitly representing
!&gt;  another M-by-N matrix Q_out, with the property that Q_in = Q_out*S,
!&gt;  where S is an N-by-N diagonal matrix with diagonal entries
!&gt;  equal to +1 or -1. The Householder vectors (columns V(i) of V) are
!&gt;  stored in A on output, and the diagonal entries of S are stored in D.
!&gt;  Block reflectors are also returned in T
!&gt;  (same output format as ZGEQRT).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>M</i></p>
<pre>!&gt;          M is INTEGER
!&gt;          The number of rows of the matrix A. M &gt;= 0.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix A. M &gt;= N &gt;= 0.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The column block size to be used in the reconstruction
!&gt;          of Householder column vector blocks in the array A and
!&gt;          corresponding block reflectors in the array T. NB &gt;= 1.
!&gt;          (Note that if NB &gt; N, then N is used instead of NB
!&gt;          as the column block size.)
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;
!&gt;          On entry:
!&gt;
!&gt;             The array A contains an M-by-N orthonormal matrix Q_in,
!&gt;             i.e the columns of A are orthogonal unit vectors.
!&gt;
!&gt;          On exit:
!&gt;
!&gt;             The elements below the diagonal of A represent the unit
!&gt;             lower-trapezoidal matrix V of Householder column vectors
!&gt;             V(i). The unit diagonal entries of V are not stored
!&gt;             (same format as the output below the diagonal in A from
!&gt;             ZGEQRT). The matrix T and the matrix V stored on output
!&gt;             in A implicitly define Q_out.
!&gt;
!&gt;             The elements above the diagonal contain the factor U
!&gt;             of the  LU-decomposition:
!&gt;                Q_in - ( S ) = V * U
!&gt;                       ( 0 )
!&gt;             where 0 is a (M-N)-by-(M-N) zero matrix.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array,
!&gt;          dimension (LDT, N)
!&gt;
!&gt;          Let NOCB = Number_of_output_col_blocks
!&gt;                   = CEIL(N/NB)
!&gt;
!&gt;          On exit, T(1:NB, 1:N) contains NOCB upper-triangular
!&gt;          block reflectors used to define Q_out stored in compact
!&gt;          form as a sequence of upper-triangular NB-by-NB column
!&gt;          blocks (same format as the output T in ZGEQRT).
!&gt;          The matrix T and the matrix V stored on output in A
!&gt;          implicitly define Q_out. NOTE: The lower triangles
!&gt;          below the upper-triangular blocks will be filled with
!&gt;          zeros. See Further Details.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T.
!&gt;          LDT &gt;= max(1,min(NB,N)).
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is COMPLEX*16 array, dimension min(M,N).
!&gt;          The elements can be only plus or minus one.
!&gt;
!&gt;          D(i) is constructed as D(i) = -SIGN(Q_in_i(i,i)), where
!&gt;          1 &lt;= i &lt;= min(M,N), and Q_in_i is Q_in after performing
!&gt;          i-1 steps of “modified” Gaussian elimination.
!&gt;          See Further Details.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt; The computed M-by-M unitary factor Q_out is defined implicitly as
!&gt; a product of unitary matrices Q_out(i). Each Q_out(i) is stored in
!&gt; the compact WY-representation format in the corresponding blocks of
!&gt; matrices V (stored in A) and T.
!&gt;
!&gt; The M-by-N unit lower-trapezoidal matrix V stored in the M-by-N
!&gt; matrix A contains the column vectors V(i) in NB-size column
!&gt; blocks VB(j). For example, VB(1) contains the columns
!&gt; V(1), V(2), ... V(NB). NOTE: The unit entries on
!&gt; the diagonal of Y are not stored in A.
!&gt;
!&gt; The number of column blocks is
!&gt;
!&gt;     NOCB = Number_of_output_col_blocks = CEIL(N/NB)
!&gt;
!&gt; where each block is of order NB except for the last block, which
!&gt; is of order LAST_NB = N - (NOCB-1)*NB.
!&gt;
!&gt; For example, if M=6,  N=5 and NB=2, the matrix V is
!&gt;
!&gt;
!&gt;     V = (    VB(1),   VB(2), VB(3) ) =
!&gt;
!&gt;       = (   1                      )
!&gt;         ( v21    1                 )
!&gt;         ( v31  v32    1            )
!&gt;         ( v41  v42  v43   1        )
!&gt;         ( v51  v52  v53  v54    1  )
!&gt;         ( v61  v62  v63  v54   v65 )
!&gt;
!&gt;
!&gt; For each of the column blocks VB(i), an upper-triangular block
!&gt; reflector TB(i) is computed. These blocks are stored as
!&gt; a sequence of upper-triangular column blocks in the NB-by-N
!&gt; matrix T. The size of each TB(i) block is NB-by-NB, except
!&gt; for the last block, whose size is LAST_NB-by-LAST_NB.
!&gt;
!&gt; For example, if M=6,  N=5 and NB=2, the matrix T is
!&gt;
!&gt;     T  = (    TB(1),    TB(2), TB(3) ) =
!&gt;
!&gt;        = ( t11  t12  t13  t14   t15  )
!&gt;          (      t22       t24        )
!&gt;
!&gt;
!&gt; The M-by-M factor Q_out is given as a product of NOCB
!&gt; unitary M-by-M matrices Q_out(i).
!&gt;
!&gt;     Q_out = Q_out(1) * Q_out(2) * ... * Q_out(NOCB),
!&gt;
!&gt; where each matrix Q_out(i) is given by the WY-representation
!&gt; using corresponding blocks from the matrices V and T:
!&gt;
!&gt;     Q_out(i) = I - VB(i) * TB(i) * (VB(i))**T,
!&gt;
!&gt; where I is the identity matrix. Here is the formula with matrix
!&gt; dimensions:
!&gt;
!&gt;  Q(i){M-by-M} = I{M-by-M} -
!&gt;    VB(i){M-by-INB} * TB(i){INB-by-INB} * (VB(i))**T {INB-by-M},
!&gt;
!&gt; where INB = NB, except for the last block NOCB
!&gt; for which INB=LAST_NB.
!&gt;
!&gt; =====
!&gt; NOTE:
!&gt; =====
!&gt;
!&gt; If Q_in is the result of doing a QR factorization
!&gt; B = Q_in * R_in, then:
!&gt;
!&gt; B = (Q_out*S) * R_in = Q_out * (S * R_in) = Q_out * R_out.
!&gt;
!&gt; So if one wants to interpret Q_out as the result
!&gt; of the QR factorization of B, then the corresponding R_out
!&gt; should be equal to R_out = S * R_in, i.e. some rows of R_in
!&gt; should be multiplied by -1.
!&gt;
!&gt; For the details of the algorithm, see [1].
!&gt;
!&gt; [1] ,
!&gt;     G. Ballard, J. Demmel, L. Grigori, M. Jacquelin, H.D. Nguyen,
!&gt;     E. Solomonik, J. Parallel Distrib. Comput.,
!&gt;     vol. 85, pp. 3-31, 2015.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p> 

<pre>!&gt;
!&gt; November   2019, Igor Kozachenko,
!&gt;            Computer Science Division,
!&gt;            University of California, Berkeley
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
