---
title: "iparam2stage(3)"
name: "iparam2stage"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iparam2stage/"
description: "iparam2stage – iparam2stage: sets parameters for 2-stage eig"
---

<p>iparam2stage – iparam2stage: sets parameters for 2-stage eig</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>integer function iparam2stage (ispec, name, opts, ni, nbi, ibi, nxi) IPARAM2STAGE</p> <h2>Function Documentation</h2> <h3>integer function iparam2stage (integer ispec, character*( * ) name, character*( * ) opts, integer ni, integer nbi, integer ibi, integer nxi)</h3>
<p><b>IPARAM2STAGE</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt;      This program sets problem and machine dependent parameters
!&gt;      useful for xHETRD_2STAGE, xHETRD_HE2HB, xHETRD_HB2ST,
!&gt;      xGEBRD_2STAGE, xGEBRD_GE2GB, xGEBRD_GB2BD
!&gt;      and related subroutines for eigenvalue problems.
!&gt;      It is called whenever ILAENV is called with 17 &lt;= ISPEC &lt;= 21.
!&gt;      It is called whenever ILAENV2STAGE is called with 1 &lt;= ISPEC &lt;= 5
!&gt;      with a direct conversion ISPEC + 16.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>ISPEC</i></p>
<pre>!&gt;          ISPEC is integer scalar
!&gt;              ISPEC specifies which tunable parameter IPARAM2STAGE should
!&gt;              return.
!&gt;
!&gt;              ISPEC=17: the optimal blocksize nb for the reduction to
!&gt;                        BAND
!&gt;
!&gt;              ISPEC=18: the optimal blocksize ib for the eigenvectors
!&gt;                        singular vectors update routine
!&gt;
!&gt;              ISPEC=19: The length of the array that store the Housholder
!&gt;                        representation for the second stage
!&gt;                        Band to Tridiagonal or Bidiagonal
!&gt;
!&gt;              ISPEC=20: The workspace needed for the routine in input.
!&gt;
!&gt;              ISPEC=21: For future release.
!&gt; </pre>
<p><i>NAME</i></p>

<pre>!&gt;          NAME is character string
!&gt;               Name of the calling subroutine
!&gt; </pre>
<p><i>OPTS</i></p>

<pre>!&gt;          OPTS is CHARACTER*(*)
!&gt;          The character options to the subroutine NAME, concatenated
!&gt;          into a single character string.  For example, UPLO = 'U',
!&gt;          TRANS = 'T', and DIAG = 'N' for a triangular routine would
!&gt;          be specified as OPTS = 'UTN'.
!&gt; </pre>
<p><i>NI</i></p>

<pre>!&gt;          NI is INTEGER which is the size of the matrix
!&gt; </pre>
<p><i>NBI</i></p>

<pre>!&gt;          NBI is INTEGER which is the used in the reduction,
!&gt;          (e.g., the size of the band), needed to compute workspace
!&gt;          and LHOUS2.
!&gt; </pre>
<p><i>IBI</i></p>

<pre>!&gt;          IBI is INTEGER which represent the IB of the reduction,
!&gt;          needed to compute workspace and LHOUS2.
!&gt; </pre>
<p><i>NXI</i></p>

<pre>!&gt;          NXI is INTEGER needed in the future release.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  Implemented by Azzam Haidar.
!&gt;
!&gt;  All detail are available on technical report, SC11, SC13 papers.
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
