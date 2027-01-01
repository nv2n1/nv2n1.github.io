---
title: "larre(3)"
name: "larre"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larre/"
description: "larre – larre: step in stemr"
---

<p>larre – larre: step in stemr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlarre (range, n, vl, vu, il, iu, d, e, e2, rtol1, rtol2, spltol, nsplit, isplit, m, w, werr, wgap, iblock, indexw, gers, pivmin, work, iwork, info) DLARRE given the tridiagonal matrix T, sets small off-diagonal elements to zero and for each unreduced block Ti, finds base representations and eigenvalues. subroutine slarre (range, n, vl, vu, il, iu, d, e, e2, rtol1, rtol2, spltol, nsplit, isplit, m, w, werr, wgap, iblock, indexw, gers, pivmin, work, iwork, info) SLARRE given the tridiagonal matrix T, sets small off-diagonal elements to zero and for each unreduced block Ti, finds base representations and eigenvalues.</p> <h2>Function Documentation</h2> <h3>subroutine dlarre (character range, integer n, double precision vl, double precision vu, integer il, integer iu, double precision, dimension( * ) d, double precision, dimension( * ) e, double precision, dimension( * ) e2, double precision rtol1, double precision rtol2, double precision spltol, integer nsplit, integer, dimension( * ) isplit, integer m, double precision, dimension( * ) w, double precision, dimension( * ) werr, double precision, dimension( * ) wgap, integer, dimension( * ) iblock, integer, dimension( * ) indexw, double precision, dimension( * ) gers, double precision pivmin, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DLARRE</b> given the tridiagonal matrix T, sets small off-diagonal elements to zero and for each unreduced block Ti, finds base representations and eigenvalues.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; To find the desired eigenvalues of a given real symmetric
!&gt; tridiagonal matrix T, DLARRE sets any  off-diagonal
!&gt; elements to zero, and for each unreduced block T_i, it finds
!&gt; (a) a suitable shift at one end of the block's spectrum,
!&gt; (b) the base representation, T_i - sigma_i I = L_i D_i L_i^T, and
!&gt; (c) eigenvalues of each L_i D_i L_i^T.
!&gt; The representations and eigenvalues found are then used by
!&gt; DSTEMR to compute the eigenvectors of T.
!&gt; The accuracy varies depending on whether bisection is used to
!&gt; find a few eigenvalues or the dqds algorithm (subroutine DLASQ2) to
!&gt; compute all and then discard any unwanted one.
!&gt; As an added benefit, DLARRE also outputs the n
!&gt; Gerschgorin intervals for the matrices L_i D_i L_i^T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>RANGE</i></p>
<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': ()   all eigenvalues will be found.
!&gt;          = 'V': () all eigenvalues in the half-open interval
!&gt;                           (VL, VU] will be found.
!&gt;          = 'I': () the IL-th through IU-th eigenvalues (of the
!&gt;                           entire matrix) will be found.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix. N &gt; 0.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION
!&gt;          If RANGE='V', the lower bound for the eigenvalues.
!&gt;          Eigenvalues less than or equal to VL, or greater than VU,
!&gt;          will not be returned.  VL &lt; VU.
!&gt;          If RANGE='I' or ='A', DLARRE computes bounds on the desired
!&gt;          part of the spectrum.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
!&gt;          If RANGE='V', the upper bound for the eigenvalues.
!&gt;          Eigenvalues less than or equal to VL, or greater than VU,
!&gt;          will not be returned.  VL &lt; VU.
!&gt;          If RANGE='I' or ='A', DLARRE computes bounds on the desired
!&gt;          part of the spectrum.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the N diagonal elements of the tridiagonal
!&gt;          matrix T.
!&gt;          On exit, the N diagonal elements of the diagonal
!&gt;          matrices D_i.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the first (N-1) entries contain the subdiagonal
!&gt;          elements of the tridiagonal matrix T; E(N) need not be set.
!&gt;          On exit, E contains the subdiagonal elements of the unit
!&gt;          bidiagonal matrices L_i. The entries E( ISPLIT( I ) ),
!&gt;          1 &lt;= I &lt;= NSPLIT, contain the base points sigma_i on output.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the first (N-1) entries contain the SQUARES of the
!&gt;          subdiagonal elements of the tridiagonal matrix T;
!&gt;          E2(N) need not be set.
!&gt;          On exit, the entries E2( ISPLIT( I ) ),
!&gt;          1 &lt;= I &lt;= NSPLIT, have been set to zero
!&gt; </pre>
<p><i>RTOL1</i></p>

<pre>!&gt;          RTOL1 is DOUBLE PRECISION
!&gt; </pre>
<p><i>RTOL2</i></p>

<pre>!&gt;          RTOL2 is DOUBLE PRECISION
!&gt;           Parameters for bisection.
!&gt;           An interval [LEFT,RIGHT] has converged if
!&gt;           RIGHT-LEFT &lt; MAX( RTOL1*GAP, RTOL2*MAX(|LEFT|,|RIGHT|) )
!&gt; </pre>
<p><i>SPLTOL</i></p>

<pre>!&gt;          SPLTOL is DOUBLE PRECISION
!&gt;          The threshold for splitting.
!&gt; </pre>
<p><i>NSPLIT</i></p>

<pre>!&gt;          NSPLIT is INTEGER
!&gt;          The number of blocks T splits into. 1 &lt;= NSPLIT &lt;= N.
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into blocks.
!&gt;          The first block consists of rows/columns 1 to ISPLIT(1),
!&gt;          the second of rows/columns ISPLIT(1)+1 through ISPLIT(2),
!&gt;          etc., and the NSPLIT-th consists of rows/columns
!&gt;          ISPLIT(NSPLIT-1)+1 through ISPLIT(NSPLIT)=N.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The total number of eigenvalues (of all L_i D_i L_i^T)
!&gt;          found.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          The first M elements contain the eigenvalues. The
!&gt;          eigenvalues of each of the blocks, L_i D_i L_i^T, are
!&gt;          sorted in ascending order ( DLARRE may use the
!&gt;          remaining N-M elements as workspace).
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is DOUBLE PRECISION array, dimension (N)
!&gt;          The error bound on the corresponding eigenvalue in W.
!&gt; </pre>
<p><i>WGAP</i></p>

<pre>!&gt;          WGAP is DOUBLE PRECISION array, dimension (N)
!&gt;          The separation from the right neighbor eigenvalue in W.
!&gt;          The gap is only with respect to the eigenvalues of the same block
!&gt;          as each block has its own representation tree.
!&gt;          Exception: at the right end of a block we store the left gap
!&gt; </pre>
<p><i>IBLOCK</i></p>

<pre>!&gt;          IBLOCK is INTEGER array, dimension (N)
!&gt;          The indices of the blocks (submatrices) associated with the
!&gt;          corresponding eigenvalues in W; IBLOCK(i)=1 if eigenvalue
!&gt;          W(i) belongs to the first block from the top, =2 if W(i)
!&gt;          belongs to the second block, etc.
!&gt; </pre>
<p><i>INDEXW</i></p>

<pre>!&gt;          INDEXW is INTEGER array, dimension (N)
!&gt;          The indices of the eigenvalues within each block (submatrix);
!&gt;          for example, INDEXW(i)= 10 and IBLOCK(i)=2 imply that the
!&gt;          i-th eigenvalue W(i) is the 10-th eigenvalue in block 2
!&gt; </pre>
<p><i>GERS</i></p>

<pre>!&gt;          GERS is DOUBLE PRECISION array, dimension (2*N)
!&gt;          The N Gerschgorin intervals (the i-th Gerschgorin interval
!&gt;          is (GERS(2*i-1), GERS(2*i)).
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;          The minimum pivot in the Sturm sequence for T.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (6*N)
!&gt;          Workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (5*N)
!&gt;          Workspace.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &gt; 0:  A problem occurred in DLARRE.
!&gt;          &lt; 0:  One of the called subroutines signaled an internal problem.
!&gt;                Needs inspection of the corresponding parameter IINFO
!&gt;                for further information.
!&gt;
!&gt;          =-1:  Problem in DLARRD.
!&gt;          = 2:  No base representation could be found in MAXTRY iterations.
!&gt;                Increasing MAXTRY and recompilation might be a remedy.
!&gt;          =-3:  Problem in DLARRB when computing the refined root
!&gt;                representation for DLASQ2.
!&gt;          =-4:  Problem in DLARRB when preforming bisection on the
!&gt;                desired part of the spectrum.
!&gt;          =-5:  Problem in DLASQ2.
!&gt;          =-6:  Problem in DLASQ2.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The base representations are required to suffer very little
!&gt;  element growth and consequently define all their eigenvalues to
!&gt;  high relative accuracy.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA
</p> <h3>subroutine slarre (character range, integer n, real vl, real vu, integer il, integer iu, real, dimension( * ) d, real, dimension( * ) e, real, dimension( * ) e2, real rtol1, real rtol2, real spltol, integer nsplit, integer, dimension( * ) isplit, integer m, real, dimension( * ) w, real, dimension( * ) werr, real, dimension( * ) wgap, integer, dimension( * ) iblock, integer, dimension( * ) indexw, real, dimension( * ) gers, real pivmin, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SLARRE</b> given the tridiagonal matrix T, sets small off-diagonal elements to zero and for each unreduced block Ti, finds base representations and eigenvalues.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; To find the desired eigenvalues of a given real symmetric
!&gt; tridiagonal matrix T, SLARRE sets any  off-diagonal
!&gt; elements to zero, and for each unreduced block T_i, it finds
!&gt; (a) a suitable shift at one end of the block's spectrum,
!&gt; (b) the base representation, T_i - sigma_i I = L_i D_i L_i^T, and
!&gt; (c) eigenvalues of each L_i D_i L_i^T.
!&gt; The representations and eigenvalues found are then used by
!&gt; SSTEMR to compute the eigenvectors of T.
!&gt; The accuracy varies depending on whether bisection is used to
!&gt; find a few eigenvalues or the dqds algorithm (subroutine SLASQ2) to
!&gt; compute all and then discard any unwanted one.
!&gt; As an added benefit, SLARRE also outputs the n
!&gt; Gerschgorin intervals for the matrices L_i D_i L_i^T.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>RANGE</i></p>
<pre>!&gt;          RANGE is CHARACTER*1
!&gt;          = 'A': ()   all eigenvalues will be found.
!&gt;          = 'V': () all eigenvalues in the half-open interval
!&gt;                           (VL, VU] will be found.
!&gt;          = 'I': () the IL-th through IU-th eigenvalues (of the
!&gt;                           entire matrix) will be found.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix. N &gt; 0.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL
!&gt;          If RANGE='V', the lower bound for the eigenvalues.
!&gt;          Eigenvalues less than or equal to VL, or greater than VU,
!&gt;          will not be returned.  VL &lt; VU.
!&gt;          If RANGE='I' or ='A', SLARRE computes bounds on the desired
!&gt;          part of the spectrum.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
!&gt;          If RANGE='V', the upper bound for the eigenvalues.
!&gt;          Eigenvalues less than or equal to VL, or greater than VU,
!&gt;          will not be returned.  VL &lt; VU.
!&gt;          If RANGE='I' or ='A', SLARRE computes bounds on the desired
!&gt;          part of the spectrum.
!&gt; </pre>
<p><i>IL</i></p>

<pre>!&gt;          IL is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          smallest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N.
!&gt; </pre>
<p><i>IU</i></p>

<pre>!&gt;          IU is INTEGER
!&gt;          If RANGE='I', the index of the
!&gt;          largest eigenvalue to be returned.
!&gt;          1 &lt;= IL &lt;= IU &lt;= N.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the N diagonal elements of the tridiagonal
!&gt;          matrix T.
!&gt;          On exit, the N diagonal elements of the diagonal
!&gt;          matrices D_i.
!&gt; </pre>
<p><i>E</i></p>

<pre>!&gt;          E is REAL array, dimension (N)
!&gt;          On entry, the first (N-1) entries contain the subdiagonal
!&gt;          elements of the tridiagonal matrix T; E(N) need not be set.
!&gt;          On exit, E contains the subdiagonal elements of the unit
!&gt;          bidiagonal matrices L_i. The entries E( ISPLIT( I ) ),
!&gt;          1 &lt;= I &lt;= NSPLIT, contain the base points sigma_i on output.
!&gt; </pre>
<p><i>E2</i></p>

<pre>!&gt;          E2 is REAL array, dimension (N)
!&gt;          On entry, the first (N-1) entries contain the SQUARES of the
!&gt;          subdiagonal elements of the tridiagonal matrix T;
!&gt;          E2(N) need not be set.
!&gt;          On exit, the entries E2( ISPLIT( I ) ),
!&gt;          1 &lt;= I &lt;= NSPLIT, have been set to zero
!&gt; </pre>
<p><i>RTOL1</i></p>

<pre>!&gt;          RTOL1 is REAL
!&gt; </pre>
<p><i>RTOL2</i></p>

<pre>!&gt;          RTOL2 is REAL
!&gt;           Parameters for bisection.
!&gt;           An interval [LEFT,RIGHT] has converged if
!&gt;           RIGHT-LEFT &lt; MAX( RTOL1*GAP, RTOL2*MAX(|LEFT|,|RIGHT|) )
!&gt; </pre>
<p><i>SPLTOL</i></p>

<pre>!&gt;          SPLTOL is REAL
!&gt;          The threshold for splitting.
!&gt; </pre>
<p><i>NSPLIT</i></p>

<pre>!&gt;          NSPLIT is INTEGER
!&gt;          The number of blocks T splits into. 1 &lt;= NSPLIT &lt;= N.
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into blocks.
!&gt;          The first block consists of rows/columns 1 to ISPLIT(1),
!&gt;          the second of rows/columns ISPLIT(1)+1 through ISPLIT(2),
!&gt;          etc., and the NSPLIT-th consists of rows/columns
!&gt;          ISPLIT(NSPLIT-1)+1 through ISPLIT(NSPLIT)=N.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The total number of eigenvalues (of all L_i D_i L_i^T)
!&gt;          found.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          The first M elements contain the eigenvalues. The
!&gt;          eigenvalues of each of the blocks, L_i D_i L_i^T, are
!&gt;          sorted in ascending order ( SLARRE may use the
!&gt;          remaining N-M elements as workspace).
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is REAL array, dimension (N)
!&gt;          The error bound on the corresponding eigenvalue in W.
!&gt; </pre>
<p><i>WGAP</i></p>

<pre>!&gt;          WGAP is REAL array, dimension (N)
!&gt;          The separation from the right neighbor eigenvalue in W.
!&gt;          The gap is only with respect to the eigenvalues of the same block
!&gt;          as each block has its own representation tree.
!&gt;          Exception: at the right end of a block we store the left gap
!&gt; </pre>
<p><i>IBLOCK</i></p>

<pre>!&gt;          IBLOCK is INTEGER array, dimension (N)
!&gt;          The indices of the blocks (submatrices) associated with the
!&gt;          corresponding eigenvalues in W; IBLOCK(i)=1 if eigenvalue
!&gt;          W(i) belongs to the first block from the top, =2 if W(i)
!&gt;          belongs to the second block, etc.
!&gt; </pre>
<p><i>INDEXW</i></p>

<pre>!&gt;          INDEXW is INTEGER array, dimension (N)
!&gt;          The indices of the eigenvalues within each block (submatrix);
!&gt;          for example, INDEXW(i)= 10 and IBLOCK(i)=2 imply that the
!&gt;          i-th eigenvalue W(i) is the 10-th eigenvalue in block 2
!&gt; </pre>
<p><i>GERS</i></p>

<pre>!&gt;          GERS is REAL array, dimension (2*N)
!&gt;          The N Gerschgorin intervals (the i-th Gerschgorin interval
!&gt;          is (GERS(2*i-1), GERS(2*i)).
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;          The minimum pivot in the Sturm sequence for T.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (6*N)
!&gt;          Workspace.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (5*N)
!&gt;          Workspace.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &gt; 0:  A problem occurred in SLARRE.
!&gt;          &lt; 0:  One of the called subroutines signaled an internal problem.
!&gt;                Needs inspection of the corresponding parameter IINFO
!&gt;                for further information.
!&gt;
!&gt;          =-1:  Problem in SLARRD.
!&gt;          = 2:  No base representation could be found in MAXTRY iterations.
!&gt;                Increasing MAXTRY and recompilation might be a remedy.
!&gt;          =-3:  Problem in SLARRB when computing the refined root
!&gt;                representation for SLASQ2.
!&gt;          =-4:  Problem in SLARRB when preforming bisection on the
!&gt;                desired part of the spectrum.
!&gt;          =-5:  Problem in SLASQ2.
!&gt;          =-6:  Problem in SLASQ2.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The base representations are required to suffer very little
!&gt;  element growth and consequently define all their eigenvalues to
!&gt;  high relative accuracy.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA
</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
