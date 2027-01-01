---
title: "tfttr(3)"
name: "tfttr"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfttr/"
description: "tfttr – tfttr: triangular matrix, RFP (tf) to full (tr)"
---

<p>tfttr – tfttr: triangular matrix, RFP (tf) to full (tr)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctfttr (transr, uplo, n, arf, a, lda, info) CTFTTR copies a triangular matrix from the rectangular full packed format (TF) to the standard full format (TR). subroutine dtfttr (transr, uplo, n, arf, a, lda, info) DTFTTR copies a triangular matrix from the rectangular full packed format (TF) to the standard full format (TR). subroutine stfttr (transr, uplo, n, arf, a, lda, info) STFTTR copies a triangular matrix from the rectangular full packed format (TF) to the standard full format (TR). subroutine ztfttr (transr, uplo, n, arf, a, lda, info) ZTFTTR copies a triangular matrix from the rectangular full packed format (TF) to the standard full format (TR).</p> <h2>Function Documentation</h2> <h3>subroutine ctfttr (character transr, character uplo, integer n, complex, dimension( 0: * ) arf, complex, dimension( 0: lda-1, 0: * ) a, integer lda, integer info)</h3>
<p><b>CTFTTR</b> copies a triangular matrix from the rectangular full packed format (TF) to the standard full format (TR).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTFTTR copies a triangular matrix A from rectangular full packed
!&gt; format (TF) to standard full format (TR).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  ARF is in Normal format;
!&gt;          = 'C':  ARF is in Conjugate-transpose format;
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>ARF</i></p>

<pre>!&gt;          ARF is COMPLEX array, dimension ( N*(N+1)/2 ),
!&gt;          On entry, the upper or lower triangular matrix A stored in
!&gt;          RFP format. For a further discussion see Notes below.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension ( LDA, N )
!&gt;          On exit, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
!&gt; </pre> <h3>subroutine dtfttr (character transr, character uplo, integer n, double precision, dimension( 0: * ) arf, double precision, dimension( 0: lda-1, 0: * ) a, integer lda, integer info)</h3>
<p><b>DTFTTR</b> copies a triangular matrix from the rectangular full packed format (TF) to the standard full format (TR).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTFTTR copies a triangular matrix A from rectangular full packed
!&gt; format (TF) to standard full format (TR).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  ARF is in Normal format;
!&gt;          = 'T':  ARF is in Transpose format.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices ARF and A. N &gt;= 0.
!&gt; </pre>
<p><i>ARF</i></p>

<pre>!&gt;          ARF is DOUBLE PRECISION array, dimension (N*(N+1)/2).
!&gt;          On entry, the upper (if UPLO = 'U') or lower (if UPLO = 'L')
!&gt;          matrix A in RFP format. See the  below for more
!&gt;          details.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          On exit, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
!&gt; </pre> <h3>subroutine stfttr (character transr, character uplo, integer n, real, dimension( 0: * ) arf, real, dimension( 0: lda-1, 0: * ) a, integer lda, integer info)</h3>
<p><b>STFTTR</b> copies a triangular matrix from the rectangular full packed format (TF) to the standard full format (TR).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STFTTR copies a triangular matrix A from rectangular full packed
!&gt; format (TF) to standard full format (TR).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  ARF is in Normal format;
!&gt;          = 'T':  ARF is in Transpose format.
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrices ARF and A. N &gt;= 0.
!&gt; </pre>
<p><i>ARF</i></p>

<pre>!&gt;          ARF is REAL array, dimension (N*(N+1)/2).
!&gt;          On entry, the upper (if UPLO = 'U') or lower (if UPLO = 'L')
!&gt;          matrix A in RFP format. See the  below for more
!&gt;          details.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          On exit, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
!&gt; </pre> <h3>subroutine ztfttr (character transr, character uplo, integer n, complex*16, dimension( 0: * ) arf, complex*16, dimension( 0: lda-1, 0: * ) a, integer lda, integer info)</h3>
<p><b>ZTFTTR</b> copies a triangular matrix from the rectangular full packed format (TF) to the standard full format (TR).</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTFTTR copies a triangular matrix A from rectangular full packed
!&gt; format (TF) to standard full format (TR).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>TRANSR</i></p>
<pre>!&gt;          TRANSR is CHARACTER*1
!&gt;          = 'N':  ARF is in Normal format;
!&gt;          = 'C':  ARF is in Conjugate-transpose format;
!&gt; </pre>
<p><i>UPLO</i></p>

<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  A is upper triangular;
!&gt;          = 'L':  A is lower triangular.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix A.  N &gt;= 0.
!&gt; </pre>
<p><i>ARF</i></p>

<pre>!&gt;          ARF is COMPLEX*16 array, dimension ( N*(N+1)/2 ),
!&gt;          On entry, the upper or lower triangular matrix A stored in
!&gt;          RFP format. For a further discussion see Notes below.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension ( LDA, N )
!&gt;          On exit, the triangular matrix A.  If UPLO = 'U', the
!&gt;          leading N-by-N upper triangular part of the array A contains
!&gt;          the upper triangular matrix, and the strictly lower
!&gt;          triangular part of A is not referenced.  If UPLO = 'L', the
!&gt;          leading N-by-N lower triangular part of the array A contains
!&gt;          the lower triangular matrix, and the strictly upper
!&gt;          triangular part of A is not referenced.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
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
