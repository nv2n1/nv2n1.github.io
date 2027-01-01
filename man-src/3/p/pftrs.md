---
title: "pftrs(3)"
name: "pftrs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pftrs/"
description: "pftrs – pftrs: triangular solve using factor"
---

<p>pftrs – pftrs: triangular solve using factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cpftrs (transr, uplo, n, nrhs, a, b, ldb, info) CPFTRS subroutine dpftrs (transr, uplo, n, nrhs, a, b, ldb, info) DPFTRS subroutine spftrs (transr, uplo, n, nrhs, a, b, ldb, info) SPFTRS subroutine zpftrs (transr, uplo, n, nrhs, a, b, ldb, info) ZPFTRS</p> <h2>Function Documentation</h2> <h3>subroutine cpftrs (character transr, character uplo, integer n, integer nrhs, complex, dimension( 0: * ) a, complex, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>CPFTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CPFTRS solves a system of linear equations A*X = B with a Hermitian
!&gt; positive definite matrix A using the Cholesky factorization
!&gt; A = U**H*U or A = L*L**H computed by CPFTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal TRANSR of RFP A is stored;
!&gt;          = 'C':  The Conjugate-transpose TRANSR of RFP A is stored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of RFP A is stored;
!&gt;          = 'L':  Lower triangle of RFP A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( N*(N+1)/2 );
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          of RFP A = U**H*U or RFP A = L*L**H, as computed by CPFTRF.
!&gt;          See note below for more details about RFP A.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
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
!&gt; </pre> <h3>subroutine dpftrs (character transr, character uplo, integer n, integer nrhs, double precision, dimension( 0: * ) a, double precision, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>DPFTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DPFTRS solves a system of linear equations A*X = B with a symmetric
!&gt; positive definite matrix A using the Cholesky factorization
!&gt; A = U**T*U or A = L*L**T computed by DPFTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal TRANSR of RFP A is stored;
!&gt;          = 'T':  The Transpose TRANSR of RFP A is stored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of RFP A is stored;
!&gt;          = 'L':  Lower triangle of RFP A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension ( N*(N+1)/2 ).
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          of RFP A = U**T*U or RFP A = L*L**T, as computed by DPFTRF.
!&gt;          See note below for more details about RFP A.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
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
!&gt; </pre> <h3>subroutine spftrs (character transr, character uplo, integer n, integer nrhs, real, dimension( 0: * ) a, real, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>SPFTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SPFTRS solves a system of linear equations A*X = B with a symmetric
!&gt; positive definite matrix A using the Cholesky factorization
!&gt; A = U**T*U or A = L*L**T computed by SPFTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal TRANSR of RFP A is stored;
!&gt;          = 'T':  The Transpose TRANSR of RFP A is stored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of RFP A is stored;
!&gt;          = 'L':  Lower triangle of RFP A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension ( N*(N+1)/2 )
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          of RFP A = U**H*U or RFP A = L*L**T, as computed by SPFTRF.
!&gt;          See note below for more details about RFP A.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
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
!&gt; </pre> <h3>subroutine zpftrs (character transr, character uplo, integer n, integer nrhs, complex*16, dimension( 0: * ) a, complex*16, dimension( ldb, * ) b, integer ldb, integer info)</h3>
<p><b>ZPFTRS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZPFTRS solves a system of linear equations A*X = B with a Hermitian
!&gt; positive definite matrix A using the Cholesky factorization
!&gt; A = U**H*U or A = L*L**H computed by ZPFTRF.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  The Normal TRANSR of RFP A is stored;
!&gt;          = 'C':  The Conjugate-transpose TRANSR of RFP A is stored.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of RFP A is stored;
!&gt;          = 'L':  Lower triangle of RFP A is stored.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>NRHS</i></p>

<pre>!&gt;          NRHS is INTEGER
!&gt;          The number of right hand sides, i.e., the number of columns
!&gt;          of the matrix B.  NRHS &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( N*(N+1)/2 );
!&gt;          The triangular factor U or L from the Cholesky factorization
!&gt;          of RFP A = U**H*U or RFP A = L*L**H, as computed by ZPFTRF.
!&gt;          See note below for more details about RFP A.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,NRHS)
!&gt;          On entry, the right hand side matrix B.
!&gt;          On exit, the solution matrix X.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B.  LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value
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
