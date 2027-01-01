---
title: "hb2st_kernels(3)"
name: "hb2st_kernels"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hb2st_kernels/"
description: "hb2st_kernels – {hb,sb}2st_kernels: band to tridiagonal (2nd stage)"
---

<p>hb2st_kernels – {hb,sb}2st_kernels: band to tridiagonal (2nd stage)</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine chb2st_kernels (uplo, wantz, ttype, st, ed, sweep, n, nb, ib, a, lda, v, tau, ldvt, work) CHB2ST_KERNELS subroutine dsb2st_kernels (uplo, wantz, ttype, st, ed, sweep, n, nb, ib, a, lda, v, tau, ldvt, work) DSB2ST_KERNELS subroutine ssb2st_kernels (uplo, wantz, ttype, st, ed, sweep, n, nb, ib, a, lda, v, tau, ldvt, work) SSB2ST_KERNELS subroutine zhb2st_kernels (uplo, wantz, ttype, st, ed, sweep, n, nb, ib, a, lda, v, tau, ldvt, work) ZHB2ST_KERNELS</p> <h2>Function Documentation</h2> <h3>subroutine chb2st_kernels (character uplo, logical wantz, integer ttype, integer st, integer ed, integer sweep, integer n, integer nb, integer ib, complex, dimension( lda, * ) a, integer lda, complex, dimension( * ) v, complex, dimension( * ) tau, integer ldvt, complex, dimension( * ) work)</h3>
<p><b>CHB2ST_KERNELS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CHB2ST_KERNELS is an internal routine used by the CHETRD_HB2ST
!&gt; subroutine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL which indicate if Eigenvalue are requested or both
!&gt;          Eigenvalue/Eigenvectors.
!&gt; </pre>
<p><i>TTYPE</i></p>

<pre>!&gt;          TTYPE is INTEGER
!&gt; </pre>
<p><i>ST</i></p>

<pre>!&gt;          ST is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>ED</i></p>

<pre>!&gt;          ED is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>SWEEP</i></p>

<pre>!&gt;          SWEEP is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER. The order of the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER. The size of the band.
!&gt; </pre>
<p><i>IB</i></p>

<pre>!&gt;          IB is INTEGER.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array. A pointer to the matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER. The leading dimension of the matrix A.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension 2*n if eigenvalues only are
!&gt;          requested or to be queried for vectors.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX array, dimension (2*n).
!&gt;          The scalar factors of the Householder reflectors are stored
!&gt;          in this array.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array. Workspace of size nb.
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h3>subroutine dsb2st_kernels (character uplo, logical wantz, integer ttype, integer st, integer ed, integer sweep, integer n, integer nb, integer ib, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( * ) v, double precision, dimension( * ) tau, integer ldvt, double precision, dimension( * ) work)</h3>
<p><b>DSB2ST_KERNELS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DSB2ST_KERNELS is an internal routine used by the DSYTRD_SB2ST
!&gt; subroutine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL which indicate if Eigenvalue are requested or both
!&gt;          Eigenvalue/Eigenvectors.
!&gt; </pre>
<p><i>TTYPE</i></p>

<pre>!&gt;          TTYPE is INTEGER
!&gt; </pre>
<p><i>ST</i></p>

<pre>!&gt;          ST is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>ED</i></p>

<pre>!&gt;          ED is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>SWEEP</i></p>

<pre>!&gt;          SWEEP is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER. The order of the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER. The size of the band.
!&gt; </pre>
<p><i>IB</i></p>

<pre>!&gt;          IB is INTEGER.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array. A pointer to the matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER. The leading dimension of the matrix A.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension 2*n if eigenvalues only are
!&gt;          requested or to be queried for vectors.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is DOUBLE PRECISION array, dimension (2*n).
!&gt;          The scalar factors of the Householder reflectors are stored
!&gt;          in this array.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array. Workspace of size nb.
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h3>subroutine ssb2st_kernels (character uplo, logical wantz, integer ttype, integer st, integer ed, integer sweep, integer n, integer nb, integer ib, real, dimension( lda, * ) a, integer lda, real, dimension( * ) v, real, dimension( * ) tau, integer ldvt, real, dimension( * ) work)</h3>
<p><b>SSB2ST_KERNELS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SSB2ST_KERNELS is an internal routine used by the SSYTRD_SB2ST
!&gt; subroutine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL which indicate if Eigenvalue are requested or both
!&gt;          Eigenvalue/Eigenvectors.
!&gt; </pre>
<p><i>TTYPE</i></p>

<pre>!&gt;          TTYPE is INTEGER
!&gt; </pre>
<p><i>ST</i></p>

<pre>!&gt;          ST is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>ED</i></p>

<pre>!&gt;          ED is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>SWEEP</i></p>

<pre>!&gt;          SWEEP is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER. The order of the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER. The size of the band.
!&gt; </pre>
<p><i>IB</i></p>

<pre>!&gt;          IB is INTEGER.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array. A pointer to the matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER. The leading dimension of the matrix A.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension 2*n if eigenvalues only are
!&gt;          requested or to be queried for vectors.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is REAL array, dimension (2*n).
!&gt;          The scalar factors of the Householder reflectors are stored
!&gt;          in this array.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array. Workspace of size nb.
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h3>subroutine zhb2st_kernels (character uplo, logical wantz, integer ttype, integer st, integer ed, integer sweep, integer n, integer nb, integer ib, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( * ) v, complex*16, dimension( * ) tau, integer ldvt, complex*16, dimension( * ) work)</h3>
<p><b>ZHB2ST_KERNELS</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZHB2ST_KERNELS is an internal routine used by the ZHETRD_HB2ST
!&gt; subroutine.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>UPLO</i></p>
<pre>!&gt;          UPLO is CHARACTER*1
!&gt; </pre>
<p><i>WANTZ</i></p>

<pre>!&gt;          WANTZ is LOGICAL which indicate if Eigenvalue are requested or both
!&gt;          Eigenvalue/Eigenvectors.
!&gt; </pre>
<p><i>TTYPE</i></p>

<pre>!&gt;          TTYPE is INTEGER
!&gt; </pre>
<p><i>ST</i></p>

<pre>!&gt;          ST is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>ED</i></p>

<pre>!&gt;          ED is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>SWEEP</i></p>

<pre>!&gt;          SWEEP is INTEGER
!&gt;          internal parameter for indices.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER. The order of the matrix A.
!&gt; </pre>
<p><i>NB</i></p>

<pre>!&gt;          NB is INTEGER. The size of the band.
!&gt; </pre>
<p><i>IB</i></p>

<pre>!&gt;          IB is INTEGER.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array. A pointer to the matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER. The leading dimension of the matrix A.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension 2*n if eigenvalues only are
!&gt;          requested or to be queried for vectors.
!&gt; </pre>
<p><i>TAU</i></p>

<pre>!&gt;          TAU is COMPLEX*16 array, dimension (2*n).
!&gt;          The scalar factors of the Householder reflectors are stored
!&gt;          in this array.
!&gt; </pre>
<p><i>LDVT</i></p>

<pre>!&gt;          LDVT is INTEGER.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array. Workspace of size nb.
!&gt; </pre> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All details are available on technical report, SC11, SC13 papers.
!&gt;
!&gt;  Azzam Haidar, Hatem Ltaief, and Jack Dongarra.
!&gt;  Parallel reduction to condensed forms for symmetric eigenvalue problems
!&gt;  using aggregated fine-grained and memory-aware kernels. In Proceedings
!&gt;  of 2011 International Conference for High Performance Computing,
!&gt;  Networking, Storage and Analysis (SC '11), New York, NY, USA,
!&gt;  Article 8 , 11 pages.
!&gt;  http://doi.acm.org/10.1145/2063384.2063394
!&gt;
!&gt;  A. Haidar, J. Kurzak, P. Luszczek, 2013.
!&gt;  An improved parallel singular value algorithm and its implementation
!&gt;  for multicore hardware, In Proceedings of 2013 International Conference
!&gt;  for High Performance Computing, Networking, Storage and Analysis (SC '13).
!&gt;  Denver, Colorado, USA, 2013.
!&gt;  Article 90, 12 pages.
!&gt;  http://doi.acm.org/10.1145/2503210.2503292
!&gt;
!&gt;  A. Haidar, R. Solca, S. Tomov, T. Schulthess and J. Dongarra.
!&gt;  A novel hybrid CPU-GPU generalized eigensolver for electronic structure
!&gt;  calculations based on fine-grained memory aware tasks.
!&gt;  International Journal of High Performance Computing Applications.
!&gt;  Volume 28 Issue 2, Pages 196-209, May 2014.
!&gt;  http://hpc.sagepub.com/content/28/2/196
!&gt;
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
