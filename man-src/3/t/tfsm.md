---
title: "tfsm(3)"
name: "tfsm"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfsm/"
description: "tfsm – tfsm: triangular-matrix solve, RFP format"
---

<p>tfsm – tfsm: triangular-matrix solve, RFP format</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctfsm (transr, side, uplo, trans, diag, m, n, alpha, a, b, ldb) CTFSM solves a matrix equation (one operand is a triangular matrix in RFP format). subroutine dtfsm (transr, side, uplo, trans, diag, m, n, alpha, a, b, ldb) DTFSM solves a matrix equation (one operand is a triangular matrix in RFP format). subroutine stfsm (transr, side, uplo, trans, diag, m, n, alpha, a, b, ldb) STFSM solves a matrix equation (one operand is a triangular matrix in RFP format). subroutine ztfsm (transr, side, uplo, trans, diag, m, n, alpha, a, b, ldb) ZTFSM solves a matrix equation (one operand is a triangular matrix in RFP format).</p> <h2>Function Documentation</h2> <h3>subroutine ctfsm (character transr, character side, character uplo, character trans, character diag, integer m, integer n, complex alpha, complex, dimension( 0: * ) a, complex, dimension( 0: ldb-1, 0: * ) b, integer ldb)</h3>
<p><b>CTFSM</b> solves a matrix equation (one operand is a triangular matrix in RFP format).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Level 3 BLAS like routine for A in RFP Format.
!&gt;
!&gt; CTFSM solves the matrix equation
!&gt;
!&gt;    op( A )*X = alpha*B  or  X*op( A ) = alpha*B
!&gt;
!&gt; where alpha is a scalar, X and B are m by n matrices, A is a unit, or
!&gt; non-unit,  upper or lower triangular matrix  and  op( A )  is one  of
!&gt;
!&gt;    op( A ) = A   or   op( A ) = A**H.
!&gt;
!&gt; A is in Rectangular Full Packed (RFP) Format.
!&gt;
!&gt; The matrix X is overwritten on B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal Form of RFP A is stored;
!&gt;          = 'C':  The Conjugate-transpose Form of RFP A is stored.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;           On entry, SIDE specifies whether op( A ) appears on the left
!&gt;           or right of X as follows:
!&gt;
!&gt;              SIDE = 'L' or 'l'   op( A )*X = alpha*B.
!&gt;
!&gt;              SIDE = 'R' or 'r'   X*op( A ) = alpha*B.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the RFP matrix A came from
!&gt;           an upper or lower triangular matrix as follows:
!&gt;           UPLO = 'U' or 'u' RFP A came from an upper triangular matrix
!&gt;           UPLO = 'L' or 'l' RFP A came from a  lower triangular matrix
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS  specifies the form of op( A ) to be used
!&gt;           in the matrix multiplication as follows:
!&gt;
!&gt;              TRANS  = 'N' or 'n'   op( A ) = A.
!&gt;
!&gt;              TRANS  = 'C' or 'c'   op( A ) = conjg( A' ).
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;           On entry, DIAG specifies whether or not RFP A is unit
!&gt;           triangular as follows:
!&gt;
!&gt;              DIAG = 'U' or 'u'   A is assumed to be unit triangular.
!&gt;
!&gt;              DIAG = 'N' or 'n'   A is not assumed to be unit
!&gt;                                  triangular.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of B. M must be at
!&gt;           least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of B.  N must be
!&gt;           at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX
!&gt;           On entry,  ALPHA specifies the scalar  alpha. When  alpha is
!&gt;           zero then  A is not referenced and  B need not be set before
!&gt;           entry.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (NT)
!&gt;           NT = N*(N+1)/2 if SIDE='R' and NT = M*(M+1)/2 otherwise.
!&gt;           On entry, the matrix A in RFP Format. 
!&gt;           RFP Format is described by TRANSR, UPLO and N as follows:
!&gt;           If TRANSR='N' then RFP A is (0:N,0:K-1) when N is even;
!&gt;           K=N/2. RFP A is (0:N-1,0:K) when N is odd; K=N/2. If
!&gt;           TRANSR = 'C' then RFP is the Conjugate-transpose of RFP A as
!&gt;           defined when TRANSR = 'N'. The contents of RFP A are defined
!&gt;           by UPLO as follows: If UPLO = 'U' the RFP A contains the NT
!&gt;           elements of upper packed A either in normal or
!&gt;           conjugate-transpose Format. If UPLO = 'L' the RFP A contains
!&gt;           the NT elements of lower packed A either in normal or
!&gt;           conjugate-transpose Format. The LDA of RFP A is (N+1)/2 when
!&gt;           TRANSR = 'C'. When TRANSR is 'N' the LDA is N+1 when N is
!&gt;           even and is N when is odd.
!&gt;           See the Note below for more details. Unchanged on exit.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;           Before entry,  the leading  m by n part of the array  B must
!&gt;           contain  the  right-hand  side  matrix  B,  and  on exit  is
!&gt;           overwritten by the solution matrix  X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;           On entry, LDB specifies the first dimension of B as declared
!&gt;           in  the  calling  (sub)  program.   LDB  must  be  at  least
!&gt;           max( 1, m ).
!&gt;           Unchanged on exit.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  We first consider Standard Packed Format when N is even.
!&gt;  We give an example where N = 6.
!&gt;
!&gt;      AP is Upper             AP is Lower
!&gt;
!&gt;   00 01 02 03 04 05       00
!&gt;      11 12 13 14 15       10 11
!&gt;         22 23 24 25       20 21 22
!&gt;            33 34 35       30 31 32 33
!&gt;               44 45       40 41 42 43 44
!&gt;                  55       50 51 52 53 54 55
!&gt;
!&gt;
!&gt;  Let TRANSR = 'N'. RFP holds AP as follows:
!&gt;  For UPLO = 'U' the upper trapezoid A(0:5,0:2) consists of the last
!&gt;  three columns of AP upper. The lower triangle A(4:6,0:2) consists of
!&gt;  conjugate-transpose of the first three columns of AP upper.
!&gt;  For UPLO = 'L' the lower trapezoid A(1:6,0:2) consists of the first
!&gt;  three columns of AP lower. The upper triangle A(0:2,0:2) consists of
!&gt;  conjugate-transpose of the last three columns of AP lower.
!&gt;  To denote conjugate we place -- above the element. This covers the
!&gt;  case N even and TRANSR = 'N'.
!&gt;
!&gt;         RFP A                   RFP A
!&gt;
!&gt;                                -- -- --
!&gt;        03 04 05                33 43 53
!&gt;                                   -- --
!&gt;        13 14 15                00 44 54
!&gt;                                      --
!&gt;        23 24 25                10 11 55
!&gt;
!&gt;        33 34 35                20 21 22
!&gt;        --
!&gt;        00 44 45                30 31 32
!&gt;        -- --
!&gt;        01 11 55                40 41 42
!&gt;        -- -- --
!&gt;        02 12 22                50 51 52
!&gt;
!&gt;  Now let TRANSR = 'C'. RFP A in both UPLO cases is just the conjugate-
!&gt;  transpose of RFP A above. One therefore gets:
!&gt;
!&gt;
!&gt;           RFP A                   RFP A
!&gt;
!&gt;     -- -- -- --                -- -- -- -- -- --
!&gt;     03 13 23 33 00 01 02    33 00 10 20 30 40 50
!&gt;     -- -- -- -- --                -- -- -- -- --
!&gt;     04 14 24 34 44 11 12    43 44 11 21 31 41 51
!&gt;     -- -- -- -- -- --                -- -- -- --
!&gt;     05 15 25 35 45 55 22    53 54 55 22 32 42 52
!&gt;
!&gt;
!&gt;  We next  consider Standard Packed Format when N is odd.
!&gt;  We give an example where N = 5.
!&gt;
!&gt;     AP is Upper                 AP is Lower
!&gt;
!&gt;   00 01 02 03 04              00
!&gt;      11 12 13 14              10 11
!&gt;         22 23 24              20 21 22
!&gt;            33 34              30 31 32 33
!&gt;               44              40 41 42 43 44
!&gt;
!&gt;
!&gt;  Let TRANSR = 'N'. RFP holds AP as follows:
!&gt;  For UPLO = 'U' the upper trapezoid A(0:4,0:2) consists of the last
!&gt;  three columns of AP upper. The lower triangle A(3:4,0:1) consists of
!&gt;  conjugate-transpose of the first two   columns of AP upper.
!&gt;  For UPLO = 'L' the lower trapezoid A(0:4,0:2) consists of the first
!&gt;  three columns of AP lower. The upper triangle A(0:1,1:2) consists of
!&gt;  conjugate-transpose of the last two   columns of AP lower.
!&gt;  To denote conjugate we place -- above the element. This covers the
!&gt;  case N odd  and TRANSR = 'N'.
!&gt;
!&gt;         RFP A                   RFP A
!&gt;
!&gt;                                   -- --
!&gt;        02 03 04                00 33 43
!&gt;                                      --
!&gt;        12 13 14                10 11 44
!&gt;
!&gt;        22 23 24                20 21 22
!&gt;        --
!&gt;        00 33 34                30 31 32
!&gt;        -- --
!&gt;        01 11 44                40 41 42
!&gt;
!&gt;  Now let TRANSR = 'C'. RFP A in both UPLO cases is just the conjugate-
!&gt;  transpose of RFP A above. One therefore gets:
!&gt;
!&gt;
!&gt;           RFP A                   RFP A
!&gt;
!&gt;     -- -- --                   -- -- -- -- -- --
!&gt;     02 12 22 00 01             00 10 20 30 40 50
!&gt;     -- -- -- --                   -- -- -- -- --
!&gt;     03 13 23 33 11             33 11 21 31 41 51
!&gt;     -- -- -- -- --                   -- -- -- --
!&gt;     04 14 24 34 44             43 44 22 32 42 52
!&gt; </pre> <h3>subroutine dtfsm (character transr, character side, character uplo, character trans, character diag, integer m, integer n, double precision alpha, double precision, dimension( 0: * ) a, double precision, dimension( 0: ldb-1, 0: * ) b, integer ldb)</h3>
<p><b>DTFSM</b> solves a matrix equation (one operand is a triangular matrix in RFP format).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Level 3 BLAS like routine for A in RFP Format.
!&gt;
!&gt; DTFSM  solves the matrix equation
!&gt;
!&gt;    op( A )*X = alpha*B  or  X*op( A ) = alpha*B
!&gt;
!&gt; where alpha is a scalar, X and B are m by n matrices, A is a unit, or
!&gt; non-unit,  upper or lower triangular matrix  and  op( A )  is one  of
!&gt;
!&gt;    op( A ) = A   or   op( A ) = A**T.
!&gt;
!&gt; A is in Rectangular Full Packed (RFP) Format.
!&gt;
!&gt; The matrix X is overwritten on B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal Form of RFP A is stored;
!&gt;          = 'T':  The Transpose Form of RFP A is stored.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;           On entry, SIDE specifies whether op( A ) appears on the left
!&gt;           or right of X as follows:
!&gt;
!&gt;              SIDE = 'L' or 'l'   op( A )*X = alpha*B.
!&gt;
!&gt;              SIDE = 'R' or 'r'   X*op( A ) = alpha*B.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the RFP matrix A came from
!&gt;           an upper or lower triangular matrix as follows:
!&gt;           UPLO = 'U' or 'u' RFP A came from an upper triangular matrix
!&gt;           UPLO = 'L' or 'l' RFP A came from a  lower triangular matrix
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS  specifies the form of op( A ) to be used
!&gt;           in the matrix multiplication as follows:
!&gt;
!&gt;              TRANS  = 'N' or 'n'   op( A ) = A.
!&gt;
!&gt;              TRANS  = 'T' or 't'   op( A ) = A'.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;           On entry, DIAG specifies whether or not RFP A is unit
!&gt;           triangular as follows:
!&gt;
!&gt;              DIAG = 'U' or 'u'   A is assumed to be unit triangular.
!&gt;
!&gt;              DIAG = 'N' or 'n'   A is not assumed to be unit
!&gt;                                  triangular.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of B. M must be at
!&gt;           least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of B.  N must be
!&gt;           at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is DOUBLE PRECISION
!&gt;           On entry,  ALPHA specifies the scalar  alpha. When  alpha is
!&gt;           zero then  A is not referenced and  B need not be set before
!&gt;           entry.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (NT)
!&gt;           NT = N*(N+1)/2 if SIDE='R' and NT = M*(M+1)/2 otherwise.
!&gt;           On entry, the matrix A in RFP Format.
!&gt;           RFP Format is described by TRANSR, UPLO and N as follows:
!&gt;           If TRANSR='N' then RFP A is (0:N,0:K-1) when N is even;
!&gt;           K=N/2. RFP A is (0:N-1,0:K) when N is odd; K=N/2. If
!&gt;           TRANSR = 'T' then RFP is the transpose of RFP A as
!&gt;           defined when TRANSR = 'N'. The contents of RFP A are defined
!&gt;           by UPLO as follows: If UPLO = 'U' the RFP A contains the NT
!&gt;           elements of upper packed A either in normal or
!&gt;           transpose Format. If UPLO = 'L' the RFP A contains
!&gt;           the NT elements of lower packed A either in normal or
!&gt;           transpose Format. The LDA of RFP A is (N+1)/2 when
!&gt;           TRANSR = 'T'. When TRANSR is 'N' the LDA is N+1 when N is
!&gt;           even and is N when is odd.
!&gt;           See the Note below for more details. Unchanged on exit.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;           Before entry,  the leading  m by n part of the array  B must
!&gt;           contain  the  right-hand  side  matrix  B,  and  on exit  is
!&gt;           overwritten by the solution matrix  X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;           On entry, LDB specifies the first dimension of B as declared
!&gt;           in  the  calling  (sub)  program.   LDB  must  be  at  least
!&gt;           max( 1, m ).
!&gt;           Unchanged on exit.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  We first consider Rectangular Full Packed (RFP) Format when N is
!&gt;  even. We give an example where N = 6.
!&gt;
!&gt;      AP is Upper             AP is Lower
!&gt;
!&gt;   00 01 02 03 04 05       00
!&gt;      11 12 13 14 15       10 11
!&gt;         22 23 24 25       20 21 22
!&gt;            33 34 35       30 31 32 33
!&gt;               44 45       40 41 42 43 44
!&gt;                  55       50 51 52 53 54 55
!&gt;
!&gt;
!&gt;  Let TRANSR = 'N'. RFP holds AP as follows:
!&gt;  For UPLO = 'U' the upper trapezoid A(0:5,0:2) consists of the last
!&gt;  three columns of AP upper. The lower triangle A(4:6,0:2) consists of
!&gt;  the transpose of the first three columns of AP upper.
!&gt;  For UPLO = 'L' the lower trapezoid A(1:6,0:2) consists of the first
!&gt;  three columns of AP lower. The upper triangle A(0:2,0:2) consists of
!&gt;  the transpose of the last three columns of AP lower.
!&gt;  This covers the case N even and TRANSR = 'N'.
!&gt;
!&gt;         RFP A                   RFP A
!&gt;
!&gt;        03 04 05                33 43 53
!&gt;        13 14 15                00 44 54
!&gt;        23 24 25                10 11 55
!&gt;        33 34 35                20 21 22
!&gt;        00 44 45                30 31 32
!&gt;        01 11 55                40 41 42
!&gt;        02 12 22                50 51 52
!&gt;
!&gt;  Now let TRANSR = 'T'. RFP A in both UPLO cases is just the
!&gt;  transpose of RFP A above. One therefore gets:
!&gt;
!&gt;
!&gt;           RFP A                   RFP A
!&gt;
!&gt;     03 13 23 33 00 01 02    33 00 10 20 30 40 50
!&gt;     04 14 24 34 44 11 12    43 44 11 21 31 41 51
!&gt;     05 15 25 35 45 55 22    53 54 55 22 32 42 52
!&gt;
!&gt;
!&gt;  We then consider Rectangular Full Packed (RFP) Format when N is
!&gt;  odd. We give an example where N = 5.
!&gt;
!&gt;     AP is Upper                 AP is Lower
!&gt;
!&gt;   00 01 02 03 04              00
!&gt;      11 12 13 14              10 11
!&gt;         22 23 24              20 21 22
!&gt;            33 34              30 31 32 33
!&gt;               44              40 41 42 43 44
!&gt;
!&gt;
!&gt;  Let TRANSR = 'N'. RFP holds AP as follows:
!&gt;  For UPLO = 'U' the upper trapezoid A(0:4,0:2) consists of the last
!&gt;  three columns of AP upper. The lower triangle A(3:4,0:1) consists of
!&gt;  the transpose of the first two columns of AP upper.
!&gt;  For UPLO = 'L' the lower trapezoid A(0:4,0:2) consists of the first
!&gt;  three columns of AP lower. The upper triangle A(0:1,1:2) consists of
!&gt;  the transpose of the last two columns of AP lower.
!&gt;  This covers the case N odd and TRANSR = 'N'.
!&gt;
!&gt;         RFP A                   RFP A
!&gt;
!&gt;        02 03 04                00 33 43
!&gt;        12 13 14                10 11 44
!&gt;        22 23 24                20 21 22
!&gt;        00 33 34                30 31 32
!&gt;        01 11 44                40 41 42
!&gt;
!&gt;  Now let TRANSR = 'T'. RFP A in both UPLO cases is just the
!&gt;  transpose of RFP A above. One therefore gets:
!&gt;
!&gt;           RFP A                   RFP A
!&gt;
!&gt;     02 12 22 00 01             00 10 20 30 40 50
!&gt;     03 13 23 33 11             33 11 21 31 41 51
!&gt;     04 14 24 34 44             43 44 22 32 42 52
!&gt; </pre> <h3>subroutine stfsm (character transr, character side, character uplo, character trans, character diag, integer m, integer n, real alpha, real, dimension( 0: * ) a, real, dimension( 0: ldb-1, 0: * ) b, integer ldb)</h3>
<p><b>STFSM</b> solves a matrix equation (one operand is a triangular matrix in RFP format).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Level 3 BLAS like routine for A in RFP Format.
!&gt;
!&gt; STFSM  solves the matrix equation
!&gt;
!&gt;    op( A )*X = alpha*B  or  X*op( A ) = alpha*B
!&gt;
!&gt; where alpha is a scalar, X and B are m by n matrices, A is a unit, or
!&gt; non-unit,  upper or lower triangular matrix  and  op( A )  is one  of
!&gt;
!&gt;    op( A ) = A   or   op( A ) = A**T.
!&gt;
!&gt; A is in Rectangular Full Packed (RFP) Format.
!&gt;
!&gt; The matrix X is overwritten on B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal Form of RFP A is stored;
!&gt;          = 'T':  The Transpose Form of RFP A is stored.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;           On entry, SIDE specifies whether op( A ) appears on the left
!&gt;           or right of X as follows:
!&gt;
!&gt;              SIDE = 'L' or 'l'   op( A )*X = alpha*B.
!&gt;
!&gt;              SIDE = 'R' or 'r'   X*op( A ) = alpha*B.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the RFP matrix A came from
!&gt;           an upper or lower triangular matrix as follows:
!&gt;           UPLO = 'U' or 'u' RFP A came from an upper triangular matrix
!&gt;           UPLO = 'L' or 'l' RFP A came from a  lower triangular matrix
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS  specifies the form of op( A ) to be used
!&gt;           in the matrix multiplication as follows:
!&gt;
!&gt;              TRANS  = 'N' or 'n'   op( A ) = A.
!&gt;
!&gt;              TRANS  = 'T' or 't'   op( A ) = A'.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;           On entry, DIAG specifies whether or not RFP A is unit
!&gt;           triangular as follows:
!&gt;
!&gt;              DIAG = 'U' or 'u'   A is assumed to be unit triangular.
!&gt;
!&gt;              DIAG = 'N' or 'n'   A is not assumed to be unit
!&gt;                                  triangular.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of B. M must be at
!&gt;           least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of B.  N must be
!&gt;           at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is REAL
!&gt;           On entry,  ALPHA specifies the scalar  alpha. When  alpha is
!&gt;           zero then  A is not referenced and  B need not be set before
!&gt;           entry.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (NT)
!&gt;           NT = N*(N+1)/2 if SIDE='R' and NT = M*(M+1)/2 otherwise.
!&gt;           On entry, the matrix A in RFP Format.
!&gt;           RFP Format is described by TRANSR, UPLO and N as follows:
!&gt;           If TRANSR='N' then RFP A is (0:N,0:K-1) when N is even;
!&gt;           K=N/2. RFP A is (0:N-1,0:K) when N is odd; K=N/2. If
!&gt;           TRANSR = 'T' then RFP is the transpose of RFP A as
!&gt;           defined when TRANSR = 'N'. The contents of RFP A are defined
!&gt;           by UPLO as follows: If UPLO = 'U' the RFP A contains the NT
!&gt;           elements of upper packed A either in normal or
!&gt;           transpose Format. If UPLO = 'L' the RFP A contains
!&gt;           the NT elements of lower packed A either in normal or
!&gt;           transpose Format. The LDA of RFP A is (N+1)/2 when
!&gt;           TRANSR = 'T'. When TRANSR is 'N' the LDA is N+1 when N is
!&gt;           even and is N when is odd.
!&gt;           See the Note below for more details. Unchanged on exit.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;           Before entry,  the leading  m by n part of the array  B must
!&gt;           contain  the  right-hand  side  matrix  B,  and  on exit  is
!&gt;           overwritten by the solution matrix  X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;           On entry, LDB specifies the first dimension of B as declared
!&gt;           in  the  calling  (sub)  program.   LDB  must  be  at  least
!&gt;           max( 1, m ).
!&gt;           Unchanged on exit.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  We first consider Rectangular Full Packed (RFP) Format when N is
!&gt;  even. We give an example where N = 6.
!&gt;
!&gt;      AP is Upper             AP is Lower
!&gt;
!&gt;   00 01 02 03 04 05       00
!&gt;      11 12 13 14 15       10 11
!&gt;         22 23 24 25       20 21 22
!&gt;            33 34 35       30 31 32 33
!&gt;               44 45       40 41 42 43 44
!&gt;                  55       50 51 52 53 54 55
!&gt;
!&gt;
!&gt;  Let TRANSR = 'N'. RFP holds AP as follows:
!&gt;  For UPLO = 'U' the upper trapezoid A(0:5,0:2) consists of the last
!&gt;  three columns of AP upper. The lower triangle A(4:6,0:2) consists of
!&gt;  the transpose of the first three columns of AP upper.
!&gt;  For UPLO = 'L' the lower trapezoid A(1:6,0:2) consists of the first
!&gt;  three columns of AP lower. The upper triangle A(0:2,0:2) consists of
!&gt;  the transpose of the last three columns of AP lower.
!&gt;  This covers the case N even and TRANSR = 'N'.
!&gt;
!&gt;         RFP A                   RFP A
!&gt;
!&gt;        03 04 05                33 43 53
!&gt;        13 14 15                00 44 54
!&gt;        23 24 25                10 11 55
!&gt;        33 34 35                20 21 22
!&gt;        00 44 45                30 31 32
!&gt;        01 11 55                40 41 42
!&gt;        02 12 22                50 51 52
!&gt;
!&gt;  Now let TRANSR = 'T'. RFP A in both UPLO cases is just the
!&gt;  transpose of RFP A above. One therefore gets:
!&gt;
!&gt;
!&gt;           RFP A                   RFP A
!&gt;
!&gt;     03 13 23 33 00 01 02    33 00 10 20 30 40 50
!&gt;     04 14 24 34 44 11 12    43 44 11 21 31 41 51
!&gt;     05 15 25 35 45 55 22    53 54 55 22 32 42 52
!&gt;
!&gt;
!&gt;  We then consider Rectangular Full Packed (RFP) Format when N is
!&gt;  odd. We give an example where N = 5.
!&gt;
!&gt;     AP is Upper                 AP is Lower
!&gt;
!&gt;   00 01 02 03 04              00
!&gt;      11 12 13 14              10 11
!&gt;         22 23 24              20 21 22
!&gt;            33 34              30 31 32 33
!&gt;               44              40 41 42 43 44
!&gt;
!&gt;
!&gt;  Let TRANSR = 'N'. RFP holds AP as follows:
!&gt;  For UPLO = 'U' the upper trapezoid A(0:4,0:2) consists of the last
!&gt;  three columns of AP upper. The lower triangle A(3:4,0:1) consists of
!&gt;  the transpose of the first two columns of AP upper.
!&gt;  For UPLO = 'L' the lower trapezoid A(0:4,0:2) consists of the first
!&gt;  three columns of AP lower. The upper triangle A(0:1,1:2) consists of
!&gt;  the transpose of the last two columns of AP lower.
!&gt;  This covers the case N odd and TRANSR = 'N'.
!&gt;
!&gt;         RFP A                   RFP A
!&gt;
!&gt;        02 03 04                00 33 43
!&gt;        12 13 14                10 11 44
!&gt;        22 23 24                20 21 22
!&gt;        00 33 34                30 31 32
!&gt;        01 11 44                40 41 42
!&gt;
!&gt;  Now let TRANSR = 'T'. RFP A in both UPLO cases is just the
!&gt;  transpose of RFP A above. One therefore gets:
!&gt;
!&gt;           RFP A                   RFP A
!&gt;
!&gt;     02 12 22 00 01             00 10 20 30 40 50
!&gt;     03 13 23 33 11             33 11 21 31 41 51
!&gt;     04 14 24 34 44             43 44 22 32 42 52
!&gt; </pre> <h3>subroutine ztfsm (character transr, character side, character uplo, character trans, character diag, integer m, integer n, complex*16 alpha, complex*16, dimension( 0: * ) a, complex*16, dimension( 0: ldb-1, 0: * ) b, integer ldb)</h3>
<p><b>ZTFSM</b> solves a matrix equation (one operand is a triangular matrix in RFP format).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; Level 3 BLAS like routine for A in RFP Format.
!&gt;
!&gt; ZTFSM  solves the matrix equation
!&gt;
!&gt;    op( A )*X = alpha*B  or  X*op( A ) = alpha*B
!&gt;
!&gt; where alpha is a scalar, X and B are m by n matrices, A is a unit, or
!&gt; non-unit,  upper or lower triangular matrix  and  op( A )  is one  of
!&gt;
!&gt;    op( A ) = A   or   op( A ) = A**H.
!&gt;
!&gt; A is in Rectangular Full Packed (RFP) Format.
!&gt;
!&gt; The matrix X is overwritten on B.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal Form of RFP A is stored;
!&gt;          = 'C':  The Conjugate-transpose Form of RFP A is stored.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;           On entry, SIDE specifies whether op( A ) appears on the left
!&gt;           or right of X as follows:
!&gt;
!&gt;              SIDE = 'L' or 'l'   op( A )*X = alpha*B.
!&gt;
!&gt;              SIDE = 'R' or 'r'   X*op( A ) = alpha*B.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;           On entry, UPLO specifies whether the RFP matrix A came from
!&gt;           an upper or lower triangular matrix as follows:
!&gt;           UPLO = 'U' or 'u' RFP A came from an upper triangular matrix
!&gt;           UPLO = 'L' or 'l' RFP A came from a  lower triangular matrix
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>TRANS</i></p>

<pre>!&gt;          TRANS is CHARACTER*1
!&gt;           On entry, TRANS  specifies the form of op( A ) to be used
!&gt;           in the matrix multiplication as follows:
!&gt;
!&gt;              TRANS  = 'N' or 'n'   op( A ) = A.
!&gt;
!&gt;              TRANS  = 'C' or 'c'   op( A ) = conjg( A' ).
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>DIAG</i></p>

<pre>!&gt;          DIAG is CHARACTER*1
!&gt;           On entry, DIAG specifies whether or not RFP A is unit
!&gt;           triangular as follows:
!&gt;
!&gt;              DIAG = 'U' or 'u'   A is assumed to be unit triangular.
!&gt;
!&gt;              DIAG = 'N' or 'n'   A is not assumed to be unit
!&gt;                                  triangular.
!&gt;
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;           On entry, M specifies the number of rows of B. M must be at
!&gt;           least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;           On entry, N specifies the number of columns of B.  N must be
!&gt;           at least zero.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>ALPHA</i></p>

<pre>!&gt;          ALPHA is COMPLEX*16
!&gt;           On entry,  ALPHA specifies the scalar  alpha. When  alpha is
!&gt;           zero then  A is not referenced and  B need not be set before
!&gt;           entry.
!&gt;           Unchanged on exit.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (N*(N+1)/2)
!&gt;           NT = N*(N+1)/2 if SIDE='R' and NT = M*(M+1)/2 otherwise.
!&gt;           On entry, the matrix A in RFP Format.
!&gt;           RFP Format is described by TRANSR, UPLO and N as follows:
!&gt;           If TRANSR='N' then RFP A is (0:N,0:K-1) when N is even;
!&gt;           K=N/2. RFP A is (0:N-1,0:K) when N is odd; K=N/2. If
!&gt;           TRANSR = 'C' then RFP is the Conjugate-transpose of RFP A as
!&gt;           defined when TRANSR = 'N'. The contents of RFP A are defined
!&gt;           by UPLO as follows: If UPLO = 'U' the RFP A contains the NT
!&gt;           elements of upper packed A either in normal or
!&gt;           conjugate-transpose Format. If UPLO = 'L' the RFP A contains
!&gt;           the NT elements of lower packed A either in normal or
!&gt;           conjugate-transpose Format. The LDA of RFP A is (N+1)/2 when
!&gt;           TRANSR = 'C'. When TRANSR is 'N' the LDA is N+1 when N is
!&gt;           even and is N when is odd.
!&gt;           See the Note below for more details. Unchanged on exit.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;           Before entry,  the leading  m by n part of the array  B must
!&gt;           contain  the  right-hand  side  matrix  B,  and  on exit  is
!&gt;           overwritten by the solution matrix  X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;           On entry, LDB specifies the first dimension of B as declared
!&gt;           in  the  calling  (sub)  program.   LDB  must  be  at  least
!&gt;           max( 1, m ).
!&gt;           Unchanged on exit.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  We first consider Standard Packed Format when N is even.
!&gt;  We give an example where N = 6.
!&gt;
!&gt;      AP is Upper             AP is Lower
!&gt;
!&gt;   00 01 02 03 04 05       00
!&gt;      11 12 13 14 15       10 11
!&gt;         22 23 24 25       20 21 22
!&gt;            33 34 35       30 31 32 33
!&gt;               44 45       40 41 42 43 44
!&gt;                  55       50 51 52 53 54 55
!&gt;
!&gt;
!&gt;  Let TRANSR = 'N'. RFP holds AP as follows:
!&gt;  For UPLO = 'U' the upper trapezoid A(0:5,0:2) consists of the last
!&gt;  three columns of AP upper. The lower triangle A(4:6,0:2) consists of
!&gt;  conjugate-transpose of the first three columns of AP upper.
!&gt;  For UPLO = 'L' the lower trapezoid A(1:6,0:2) consists of the first
!&gt;  three columns of AP lower. The upper triangle A(0:2,0:2) consists of
!&gt;  conjugate-transpose of the last three columns of AP lower.
!&gt;  To denote conjugate we place -- above the element. This covers the
!&gt;  case N even and TRANSR = 'N'.
!&gt;
!&gt;         RFP A                   RFP A
!&gt;
!&gt;                                -- -- --
!&gt;        03 04 05                33 43 53
!&gt;                                   -- --
!&gt;        13 14 15                00 44 54
!&gt;                                      --
!&gt;        23 24 25                10 11 55
!&gt;
!&gt;        33 34 35                20 21 22
!&gt;        --
!&gt;        00 44 45                30 31 32
!&gt;        -- --
!&gt;        01 11 55                40 41 42
!&gt;        -- -- --
!&gt;        02 12 22                50 51 52
!&gt;
!&gt;  Now let TRANSR = 'C'. RFP A in both UPLO cases is just the conjugate-
!&gt;  transpose of RFP A above. One therefore gets:
!&gt;
!&gt;
!&gt;           RFP A                   RFP A
!&gt;
!&gt;     -- -- -- --                -- -- -- -- -- --
!&gt;     03 13 23 33 00 01 02    33 00 10 20 30 40 50
!&gt;     -- -- -- -- --                -- -- -- -- --
!&gt;     04 14 24 34 44 11 12    43 44 11 21 31 41 51
!&gt;     -- -- -- -- -- --                -- -- -- --
!&gt;     05 15 25 35 45 55 22    53 54 55 22 32 42 52
!&gt;
!&gt;
!&gt;  We next  consider Standard Packed Format when N is odd.
!&gt;  We give an example where N = 5.
!&gt;
!&gt;     AP is Upper                 AP is Lower
!&gt;
!&gt;   00 01 02 03 04              00
!&gt;      11 12 13 14              10 11
!&gt;         22 23 24              20 21 22
!&gt;            33 34              30 31 32 33
!&gt;               44              40 41 42 43 44
!&gt;
!&gt;
!&gt;  Let TRANSR = 'N'. RFP holds AP as follows:
!&gt;  For UPLO = 'U' the upper trapezoid A(0:4,0:2) consists of the last
!&gt;  three columns of AP upper. The lower triangle A(3:4,0:1) consists of
!&gt;  conjugate-transpose of the first two   columns of AP upper.
!&gt;  For UPLO = 'L' the lower trapezoid A(0:4,0:2) consists of the first
!&gt;  three columns of AP lower. The upper triangle A(0:1,1:2) consists of
!&gt;  conjugate-transpose of the last two   columns of AP lower.
!&gt;  To denote conjugate we place -- above the element. This covers the
!&gt;  case N odd  and TRANSR = 'N'.
!&gt;
!&gt;         RFP A                   RFP A
!&gt;
!&gt;                                   -- --
!&gt;        02 03 04                00 33 43
!&gt;                                      --
!&gt;        12 13 14                10 11 44
!&gt;
!&gt;        22 23 24                20 21 22
!&gt;        --
!&gt;        00 33 34                30 31 32
!&gt;        -- --
!&gt;        01 11 44                40 41 42
!&gt;
!&gt;  Now let TRANSR = 'C'. RFP A in both UPLO cases is just the conjugate-
!&gt;  transpose of RFP A above. One therefore gets:
!&gt;
!&gt;
!&gt;           RFP A                   RFP A
!&gt;
!&gt;     -- -- --                   -- -- -- -- -- --
!&gt;     02 12 22 00 01             00 10 20 30 40 50
!&gt;     -- -- -- --                   -- -- -- -- --
!&gt;     03 13 23 33 11             33 11 21 31 41 51
!&gt;     -- -- -- -- --                   -- -- -- --
!&gt;     04 14 24 34 44             43 44 22 32 42 52
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
