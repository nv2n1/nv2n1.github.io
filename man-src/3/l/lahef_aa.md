---
title: "lahef_aa(3)"
name: "lahef_aa"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lahef_aa/"
description: "lahef_aa – la{he,sy}f_aa: triangular factor partial factor"
---

<p>lahef_aa – la{he,sy}f_aa: triangular factor partial factor</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clahef_aa (uplo, j1, m, nb, a, lda, ipiv, h, ldh, work) CLAHEF_AA subroutine clasyf_aa (uplo, j1, m, nb, a, lda, ipiv, h, ldh, work) CLASYF_AA subroutine dlasyf_aa (uplo, j1, m, nb, a, lda, ipiv, h, ldh, work) DLASYF_AA subroutine slasyf_aa (uplo, j1, m, nb, a, lda, ipiv, h, ldh, work) SLASYF_AA subroutine zlahef_aa (uplo, j1, m, nb, a, lda, ipiv, h, ldh, work) ZLAHEF_AA subroutine zlasyf_aa (uplo, j1, m, nb, a, lda, ipiv, h, ldh, work) ZLASYF_AA</p> <h2>Function Documentation</h2> <h3>subroutine clahef_aa (character uplo, integer j1, integer m, integer nb, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( ldh, * ) h, integer ldh, complex, dimension( * ) work)</h3>
<p><b>CLAHEF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLAHEF_AA factorizes a panel of a complex hermitian matrix A using
!&gt; the Aasen's algorithm. The panel consists of a set of NB rows of A
!&gt; when UPLO is U, or a set of NB columns when UPLO is L.
!&gt;
!&gt; In order to factorize the panel, the Aasen's algorithm requires the
!&gt; last row, or column, of the previous panel. The first row, or column,
!&gt; of A is set to be the first row, or column, of an identity matrix,
!&gt; which is used to factorize the first panel.
!&gt;
!&gt; The resulting J-th row of U, or J-th column of L, is stored in the
!&gt; (J-1)-th row, or column, of A (without the unit diagonals), while
!&gt; the diagonal and subdiagonal of A are overwritten by those of T.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The location of the first row, or column, of the panel
!&gt;          within the submatrix of A, passed to this routine, e.g.,
!&gt;          when called by CHETRF_AA, for the first panel, J1 is 1,
!&gt;          while for the remaining panels, J1 is 2.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the submatrix. M &gt;= 0.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The dimension of the panel to be facotorized.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,M) for
!&gt;          the first panel, while dimension (LDA,M+1) for the
!&gt;          remaining panels.
!&gt;
!&gt;          On entry, A contains the last row, or column, of
!&gt;          the previous panel, and the trailing submatrix of A
!&gt;          to be factorized, except for the first panel, only
!&gt;          the panel is passed.
!&gt;
!&gt;          On exit, the leading panel is factorized.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the row and column interchanges,
!&gt;          the row and column k were interchanged with the row and
!&gt;          column IPIV(k).
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX workspace, dimension (LDH,NB).
!&gt;
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the workspace H. LDH &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX workspace, dimension (M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine clasyf_aa (character uplo, integer j1, integer m, integer nb, complex, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex, dimension( ldh, * ) h, integer ldh, complex, dimension( * ) work)</h3>
<p><b>CLASYF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLATRF_AA factorizes a panel of a complex symmetric matrix A using
!&gt; the Aasen's algorithm. The panel consists of a set of NB rows of A
!&gt; when UPLO is U, or a set of NB columns when UPLO is L.
!&gt;
!&gt; In order to factorize the panel, the Aasen's algorithm requires the
!&gt; last row, or column, of the previous panel. The first row, or column,
!&gt; of A is set to be the first row, or column, of an identity matrix,
!&gt; which is used to factorize the first panel.
!&gt;
!&gt; The resulting J-th row of U, or J-th column of L, is stored in the
!&gt; (J-1)-th row, or column, of A (without the unit diagonals), while
!&gt; the diagonal and subdiagonal of A are overwritten by those of T.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The location of the first row, or column, of the panel
!&gt;          within the submatrix of A, passed to this routine, e.g.,
!&gt;          when called by CSYTRF_AA, for the first panel, J1 is 1,
!&gt;          while for the remaining panels, J1 is 2.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the submatrix. M &gt;= 0.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The dimension of the panel to be facotorized.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,M) for
!&gt;          the first panel, while dimension (LDA,M+1) for the
!&gt;          remaining panels.
!&gt;
!&gt;          On entry, A contains the last row, or column, of
!&gt;          the previous panel, and the trailing submatrix of A
!&gt;          to be factorized, except for the first panel, only
!&gt;          the panel is passed.
!&gt;
!&gt;          On exit, the leading panel is factorized.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (M)
!&gt;          Details of the row and column interchanges,
!&gt;          the row and column k were interchanged with the row and
!&gt;          column IPIV(k).
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX workspace, dimension (LDH,NB).
!&gt;
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the workspace H. LDH &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX workspace, dimension (M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dlasyf_aa (character uplo, integer j1, integer m, integer nb, double precision, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, double precision, dimension( ldh, * ) h, integer ldh, double precision, dimension( * ) work)</h3>
<p><b>DLASYF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLATRF_AA factorizes a panel of a real symmetric matrix A using
!&gt; the Aasen's algorithm. The panel consists of a set of NB rows of A
!&gt; when UPLO is U, or a set of NB columns when UPLO is L.
!&gt;
!&gt; In order to factorize the panel, the Aasen's algorithm requires the
!&gt; last row, or column, of the previous panel. The first row, or column,
!&gt; of A is set to be the first row, or column, of an identity matrix,
!&gt; which is used to factorize the first panel.
!&gt;
!&gt; The resulting J-th row of U, or J-th column of L, is stored in the
!&gt; (J-1)-th row, or column, of A (without the unit diagonals), while
!&gt; the diagonal and subdiagonal of A are overwritten by those of T.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The location of the first row, or column, of the panel
!&gt;          within the submatrix of A, passed to this routine, e.g.,
!&gt;          when called by DSYTRF_AA, for the first panel, J1 is 1,
!&gt;          while for the remaining panels, J1 is 2.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the submatrix. M &gt;= 0.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The dimension of the panel to be facotorized.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,M) for
!&gt;          the first panel, while dimension (LDA,M+1) for the
!&gt;          remaining panels.
!&gt;
!&gt;          On entry, A contains the last row, or column, of
!&gt;          the previous panel, and the trailing submatrix of A
!&gt;          to be factorized, except for the first panel, only
!&gt;          the panel is passed.
!&gt;
!&gt;          On exit, the leading panel is factorized.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (M)
!&gt;          Details of the row and column interchanges,
!&gt;          the row and column k were interchanged with the row and
!&gt;          column IPIV(k).
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is DOUBLE PRECISION workspace, dimension (LDH,NB).
!&gt;
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the workspace H. LDH &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION workspace, dimension (M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slasyf_aa (character uplo, integer j1, integer m, integer nb, real, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, real, dimension( ldh, * ) h, integer ldh, real, dimension( * ) work)</h3>
<p><b>SLASYF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLATRF_AA factorizes a panel of a real symmetric matrix A using
!&gt; the Aasen's algorithm. The panel consists of a set of NB rows of A
!&gt; when UPLO is U, or a set of NB columns when UPLO is L.
!&gt;
!&gt; In order to factorize the panel, the Aasen's algorithm requires the
!&gt; last row, or column, of the previous panel. The first row, or column,
!&gt; of A is set to be the first row, or column, of an identity matrix,
!&gt; which is used to factorize the first panel.
!&gt;
!&gt; The resulting J-th row of U, or J-th column of L, is stored in the
!&gt; (J-1)-th row, or column, of A (without the unit diagonals), while
!&gt; the diagonal and subdiagonal of A are overwritten by those of T.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The location of the first row, or column, of the panel
!&gt;          within the submatrix of A, passed to this routine, e.g.,
!&gt;          when called by SSYTRF_AA, for the first panel, J1 is 1,
!&gt;          while for the remaining panels, J1 is 2.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the submatrix. M &gt;= 0.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The dimension of the panel to be facotorized.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,M) for
!&gt;          the first panel, while dimension (LDA,M+1) for the
!&gt;          remaining panels.
!&gt;
!&gt;          On entry, A contains the last row, or column, of
!&gt;          the previous panel, and the trailing submatrix of A
!&gt;          to be factorized, except for the first panel, only
!&gt;          the panel is passed.
!&gt;
!&gt;          On exit, the leading panel is factorized.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (M)
!&gt;          Details of the row and column interchanges,
!&gt;          the row and column k were interchanged with the row and
!&gt;          column IPIV(k).
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is REAL workspace, dimension (LDH,NB).
!&gt;
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the workspace H. LDH &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL workspace, dimension (M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlahef_aa (character uplo, integer j1, integer m, integer nb, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( ldh, * ) h, integer ldh, complex*16, dimension( * ) work)</h3>
<p><b>ZLAHEF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLAHEF_AA factorizes a panel of a complex hermitian matrix A using
!&gt; the Aasen's algorithm. The panel consists of a set of NB rows of A
!&gt; when UPLO is U, or a set of NB columns when UPLO is L.
!&gt;
!&gt; In order to factorize the panel, the Aasen's algorithm requires the
!&gt; last row, or column, of the previous panel. The first row, or column,
!&gt; of A is set to be the first row, or column, of an identity matrix,
!&gt; which is used to factorize the first panel.
!&gt;
!&gt; The resulting J-th row of U, or J-th column of L, is stored in the
!&gt; (J-1)-th row, or column, of A (without the unit diagonals), while
!&gt; the diagonal and subdiagonal of A are overwritten by those of T.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The location of the first row, or column, of the panel
!&gt;          within the submatrix of A, passed to this routine, e.g.,
!&gt;          when called by ZHETRF_AA, for the first panel, J1 is 1,
!&gt;          while for the remaining panels, J1 is 2.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the submatrix. M &gt;= 0.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The dimension of the panel to be facotorized.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,M) for
!&gt;          the first panel, while dimension (LDA,M+1) for the
!&gt;          remaining panels.
!&gt;
!&gt;          On entry, A contains the last row, or column, of
!&gt;          the previous panel, and the trailing submatrix of A
!&gt;          to be factorized, except for the first panel, only
!&gt;          the panel is passed.
!&gt;
!&gt;          On exit, the leading panel is factorized.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N)
!&gt;          Details of the row and column interchanges,
!&gt;          the row and column k were interchanged with the row and
!&gt;          column IPIV(k).
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX*16 workspace, dimension (LDH,NB).
!&gt;
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the workspace H. LDH &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 workspace, dimension (M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zlasyf_aa (character uplo, integer j1, integer m, integer nb, complex*16, dimension( lda, * ) a, integer lda, integer, dimension( * ) ipiv, complex*16, dimension( ldh, * ) h, integer ldh, complex*16, dimension( * ) work)</h3>
<p><b>ZLASYF_AA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLATRF_AA factorizes a panel of a complex symmetric matrix A using
!&gt; the Aasen's algorithm. The panel consists of a set of NB rows of A
!&gt; when UPLO is U, or a set of NB columns when UPLO is L.
!&gt;
!&gt; In order to factorize the panel, the Aasen's algorithm requires the
!&gt; last row, or column, of the previous panel. The first row, or column,
!&gt; of A is set to be the first row, or column, of an identity matrix,
!&gt; which is used to factorize the first panel.
!&gt;
!&gt; The resulting J-th row of U, or J-th column of L, is stored in the
!&gt; (J-1)-th row, or column, of A (without the unit diagonals), while
!&gt; the diagonal and subdiagonal of A are overwritten by those of T.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt;          = 'U':  Upper triangle of A is stored;
!&gt;          = 'L':  Lower triangle of A is stored.
!&gt; </pre>
<p><i>J1</i></p>

<pre>!&gt;          J1 is INTEGER
!&gt;          The location of the first row, or column, of the panel
!&gt;          within the submatrix of A, passed to this routine, e.g.,
!&gt;          when called by ZSYTRF_AA, for the first panel, J1 is 1,
!&gt;          while for the remaining panels, J1 is 2.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the submatrix. M &gt;= 0.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER
!&gt;          The dimension of the panel to be facotorized.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,M) for
!&gt;          the first panel, while dimension (LDA,M+1) for the
!&gt;          remaining panels.
!&gt;
!&gt;          On entry, A contains the last row, or column, of
!&gt;          the previous panel, and the trailing submatrix of A
!&gt;          to be factorized, except for the first panel, only
!&gt;          the panel is passed.
!&gt;
!&gt;          On exit, the leading panel is factorized.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A.  LDA &gt;= max(1,M).
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (M)
!&gt;          Details of the row and column interchanges,
!&gt;          the row and column k were interchanged with the row and
!&gt;          column IPIV(k).
!&gt; </pre>
<p><i>H</i></p>

<pre>!&gt;          H is COMPLEX*16 workspace, dimension (LDH,NB).
!&gt;
!&gt; </pre>
<p><i>LDH</i></p>

<pre>!&gt;          LDH is INTEGER
!&gt;          The leading dimension of the workspace H. LDH &gt;= max(1,M).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 workspace, dimension (M).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
