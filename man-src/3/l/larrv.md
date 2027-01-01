---
title: "larrv(3)"
name: "larrv"
section: "3"
letter: "l"
url: "/docs/linux/man/3-larrv/"
description: "larrv – larrv: eig tridiagonal, step in stemr & stegr"
---

<p>larrv – larrv: eig tridiagonal, step in stemr &amp; stegr</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clarrv (n, vl, vu, d, l, pivmin, isplit, m, dol, dou, minrgp, rtol1, rtol2, w, werr, wgap, iblock, indexw, gers, z, ldz, isuppz, work, iwork, info) CLARRV computes the eigenvectors of the tridiagonal matrix T = L D LT given L, D and the eigenvalues of L D LT. subroutine dlarrv (n, vl, vu, d, l, pivmin, isplit, m, dol, dou, minrgp, rtol1, rtol2, w, werr, wgap, iblock, indexw, gers, z, ldz, isuppz, work, iwork, info) DLARRV computes the eigenvectors of the tridiagonal matrix T = L D LT given L, D and the eigenvalues of L D LT. subroutine slarrv (n, vl, vu, d, l, pivmin, isplit, m, dol, dou, minrgp, rtol1, rtol2, w, werr, wgap, iblock, indexw, gers, z, ldz, isuppz, work, iwork, info) SLARRV computes the eigenvectors of the tridiagonal matrix T = L D LT given L, D and the eigenvalues of L D LT. subroutine zlarrv (n, vl, vu, d, l, pivmin, isplit, m, dol, dou, minrgp, rtol1, rtol2, w, werr, wgap, iblock, indexw, gers, z, ldz, isuppz, work, iwork, info) ZLARRV computes the eigenvectors of the tridiagonal matrix T = L D LT given L, D and the eigenvalues of L D LT.</p> <h2>Function Documentation</h2> <h3>subroutine clarrv (integer n, real vl, real vu, real, dimension( * ) d, real, dimension( * ) l, real pivmin, integer, dimension( * ) isplit, integer m, integer dol, integer dou, real minrgp, real rtol1, real rtol2, real, dimension( * ) w, real, dimension( * ) werr, real, dimension( * ) wgap, integer, dimension( * ) iblock, integer, dimension( * ) indexw, real, dimension( * ) gers, complex, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>CLARRV</b> computes the eigenvectors of the tridiagonal matrix T = L D LT given L, D and the eigenvalues of L D LT.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLARRV computes the eigenvectors of the tridiagonal matrix
!&gt; T = L D L**T given L, D and APPROXIMATIONS to the eigenvalues of L D L**T.
!&gt; The input eigenvalues should have been computed by SLARRE.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL
!&gt;          Lower bound of the interval that contains the desired
!&gt;          eigenvalues. VL &lt; VU. Needed to compute gaps on the left or right
!&gt;          end of the extremal eigenvalues in the desired RANGE.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
!&gt;          Upper bound of the interval that contains the desired
!&gt;          eigenvalues. VL &lt; VU. Needed to compute gaps on the left or right
!&gt;          end of the extremal eigenvalues in the desired RANGE.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the N diagonal elements of the diagonal matrix D.
!&gt;          On exit, D may be overwritten.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is REAL array, dimension (N)
!&gt;          On entry, the (N-1) subdiagonal elements of the unit
!&gt;          bidiagonal matrix L are in elements 1 to N-1 of L
!&gt;          (if the matrix is not split.) At the end of each block
!&gt;          is stored the corresponding shift as given by SLARRE.
!&gt;          On exit, L is overwritten.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;          The minimum pivot allowed in the Sturm sequence.
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into blocks.
!&gt;          The first block consists of rows/columns 1 to
!&gt;          ISPLIT( 1 ), the second of rows/columns ISPLIT( 1 )+1
!&gt;          through ISPLIT( 2 ), etc.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The total number of input eigenvalues.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>DOL</i></p>

<pre>!&gt;          DOL is INTEGER
!&gt; </pre>
<p><i>DOU</i></p>

<pre>!&gt;          DOU is INTEGER
!&gt;          If the user wants to compute only selected eigenvectors from all
!&gt;          the eigenvalues supplied, he can specify an index range DOL:DOU.
!&gt;          Or else the setting DOL=1, DOU=M should be applied.
!&gt;          Note that DOL and DOU refer to the order in which the eigenvalues
!&gt;          are stored in W.
!&gt;          If the user wants to compute only selected eigenpairs, then
!&gt;          the columns DOL-1 to DOU+1 of the eigenvector space Z contain the
!&gt;          computed eigenvectors. All other columns of Z are set to zero.
!&gt; </pre>
<p><i>MINRGP</i></p>

<pre>!&gt;          MINRGP is REAL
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
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          The first M elements of W contain the APPROXIMATE eigenvalues for
!&gt;          which eigenvectors are to be computed.  The eigenvalues
!&gt;          should be grouped by split-off block and ordered from
!&gt;          smallest to largest within the block ( The output array
!&gt;          W from SLARRE is expected here ). Furthermore, they are with
!&gt;          respect to the shift of the corresponding root representation
!&gt;          for their block. On exit, W holds the eigenvalues of the
!&gt;          UNshifted matrix.
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is REAL array, dimension (N)
!&gt;          The first M elements contain the semiwidth of the uncertainty
!&gt;          interval of the corresponding eigenvalue in W
!&gt; </pre>
<p><i>WGAP</i></p>

<pre>!&gt;          WGAP is REAL array, dimension (N)
!&gt;          The separation from the right neighbor eigenvalue in W.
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
!&gt;          i-th eigenvalue W(i) is the 10-th eigenvalue in the second block.
!&gt; </pre>
<p><i>GERS</i></p>

<pre>!&gt;          GERS is REAL array, dimension (2*N)
!&gt;          The N Gerschgorin intervals (the i-th Gerschgorin interval
!&gt;          is (GERS(2*i-1), GERS(2*i)). The Gerschgorin intervals should
!&gt;          be computed from the original UNshifted matrix.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, max(1,M) )
!&gt;          If INFO = 0, the first M columns of Z contain the
!&gt;          orthonormal eigenvectors of the matrix T
!&gt;          corresponding to the input eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The I-th eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*I-1 ) through
!&gt;          ISUPPZ( 2*I ).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (12*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (7*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;
!&gt;          &gt; 0:  A problem occurred in CLARRV.
!&gt;          &lt; 0:  One of the called subroutines signaled an internal problem.
!&gt;                Needs inspection of the corresponding parameter IINFO
!&gt;                for further information.
!&gt;
!&gt;          =-1:  Problem in SLARRB when refining a child's eigenvalues.
!&gt;          =-2:  Problem in SLARRF when computing the RRR of a child.
!&gt;                When a child is inside a tight cluster, it can be difficult
!&gt;                to find an RRR. A partial remedy from the user's point of
!&gt;                view is to make the parameter MINRGP smaller and recompile.
!&gt;                However, as the orthogonality of the computed vectors is
!&gt;                proportional to 1/MINRGP, the user should be aware that
!&gt;                he might be trading in precision when he decreases MINRGP.
!&gt;          =-3:  Problem in SLARRB when refining a single eigenvalue
!&gt;                after the Rayleigh correction was rejected.
!&gt;          = 5:  The Rayleigh Quotient Iteration failed to converge to
!&gt;                full accuracy in MAXITR steps.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine dlarrv (integer n, double precision vl, double precision vu, double precision, dimension( * ) d, double precision, dimension( * ) l, double precision pivmin, integer, dimension( * ) isplit, integer m, integer dol, integer dou, double precision minrgp, double precision rtol1, double precision rtol2, double precision, dimension( * ) w, double precision, dimension( * ) werr, double precision, dimension( * ) wgap, integer, dimension( * ) iblock, integer, dimension( * ) indexw, double precision, dimension( * ) gers, double precision, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DLARRV</b> computes the eigenvectors of the tridiagonal matrix T = L D LT given L, D and the eigenvalues of L D LT.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLARRV computes the eigenvectors of the tridiagonal matrix
!&gt; T = L D L**T given L, D and APPROXIMATIONS to the eigenvalues of L D L**T.
!&gt; The input eigenvalues should have been computed by DLARRE.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION
!&gt;          Lower bound of the interval that contains the desired
!&gt;          eigenvalues. VL &lt; VU. Needed to compute gaps on the left or right
!&gt;          end of the extremal eigenvalues in the desired RANGE.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
!&gt;          Upper bound of the interval that contains the desired
!&gt;          eigenvalues. VL &lt; VU. 
!&gt;          Note: VU is currently not used by this implementation of DLARRV, VU is
!&gt;          passed to DLARRV because it could be used compute gaps on the right end
!&gt;          of the extremal eigenvalues. However, with not much initial accuracy in
!&gt;          LAMBDA and VU, the formula can lead to an overestimation of the right gap
!&gt;          and thus to inadequately early RQI 'convergence'. This is currently
!&gt;          prevented this by forcing a small right gap. And so it turns out that VU
!&gt;          is currently not used by this implementation of DLARRV.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the N diagonal elements of the diagonal matrix D.
!&gt;          On exit, D may be overwritten.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the (N-1) subdiagonal elements of the unit
!&gt;          bidiagonal matrix L are in elements 1 to N-1 of L
!&gt;          (if the matrix is not split.) At the end of each block
!&gt;          is stored the corresponding shift as given by DLARRE.
!&gt;          On exit, L is overwritten.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;          The minimum pivot allowed in the Sturm sequence.
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into blocks.
!&gt;          The first block consists of rows/columns 1 to
!&gt;          ISPLIT( 1 ), the second of rows/columns ISPLIT( 1 )+1
!&gt;          through ISPLIT( 2 ), etc.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The total number of input eigenvalues.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>DOL</i></p>

<pre>!&gt;          DOL is INTEGER
!&gt; </pre>
<p><i>DOU</i></p>

<pre>!&gt;          DOU is INTEGER
!&gt;          If the user wants to compute only selected eigenvectors from all
!&gt;          the eigenvalues supplied, he can specify an index range DOL:DOU.
!&gt;          Or else the setting DOL=1, DOU=M should be applied.
!&gt;          Note that DOL and DOU refer to the order in which the eigenvalues
!&gt;          are stored in W.
!&gt;          If the user wants to compute only selected eigenpairs, then
!&gt;          the columns DOL-1 to DOU+1 of the eigenvector space Z contain the
!&gt;          computed eigenvectors. All other columns of Z are set to zero.
!&gt; </pre>
<p><i>MINRGP</i></p>

<pre>!&gt;          MINRGP is DOUBLE PRECISION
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
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          The first M elements of W contain the APPROXIMATE eigenvalues for
!&gt;          which eigenvectors are to be computed.  The eigenvalues
!&gt;          should be grouped by split-off block and ordered from
!&gt;          smallest to largest within the block ( The output array
!&gt;          W from DLARRE is expected here ). Furthermore, they are with
!&gt;          respect to the shift of the corresponding root representation
!&gt;          for their block. On exit, W holds the eigenvalues of the
!&gt;          UNshifted matrix.
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is DOUBLE PRECISION array, dimension (N)
!&gt;          The first M elements contain the semiwidth of the uncertainty
!&gt;          interval of the corresponding eigenvalue in W
!&gt; </pre>
<p><i>WGAP</i></p>

<pre>!&gt;          WGAP is DOUBLE PRECISION array, dimension (N)
!&gt;          The separation from the right neighbor eigenvalue in W.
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
!&gt;          i-th eigenvalue W(i) is the 10-th eigenvalue in the second block.
!&gt; </pre>
<p><i>GERS</i></p>

<pre>!&gt;          GERS is DOUBLE PRECISION array, dimension (2*N)
!&gt;          The N Gerschgorin intervals (the i-th Gerschgorin interval
!&gt;          is (GERS(2*i-1), GERS(2*i)). The Gerschgorin intervals should
!&gt;          be computed from the original UNshifted matrix.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, max(1,M) )
!&gt;          If INFO = 0, the first M columns of Z contain the
!&gt;          orthonormal eigenvectors of the matrix T
!&gt;          corresponding to the input eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The I-th eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*I-1 ) through
!&gt;          ISUPPZ( 2*I ).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (12*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (7*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;
!&gt;          &gt; 0:  A problem occurred in DLARRV.
!&gt;          &lt; 0:  One of the called subroutines signaled an internal problem.
!&gt;                Needs inspection of the corresponding parameter IINFO
!&gt;                for further information.
!&gt;
!&gt;          =-1:  Problem in DLARRB when refining a child's eigenvalues.
!&gt;          =-2:  Problem in DLARRF when computing the RRR of a child.
!&gt;                When a child is inside a tight cluster, it can be difficult
!&gt;                to find an RRR. A partial remedy from the user's point of
!&gt;                view is to make the parameter MINRGP smaller and recompile.
!&gt;                However, as the orthogonality of the computed vectors is
!&gt;                proportional to 1/MINRGP, the user should be aware that
!&gt;                he might be trading in precision when he decreases MINRGP.
!&gt;          =-3:  Problem in DLARRB when refining a single eigenvalue
!&gt;                after the Rayleigh correction was rejected.
!&gt;          = 5:  The Rayleigh Quotient Iteration failed to converge to
!&gt;                full accuracy in MAXITR steps.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine slarrv (integer n, real vl, real vu, real, dimension( * ) d, real, dimension( * ) l, real pivmin, integer, dimension( * ) isplit, integer m, integer dol, integer dou, real minrgp, real rtol1, real rtol2, real, dimension( * ) w, real, dimension( * ) werr, real, dimension( * ) wgap, integer, dimension( * ) iblock, integer, dimension( * ) indexw, real, dimension( * ) gers, real, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, real, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>SLARRV</b> computes the eigenvectors of the tridiagonal matrix T = L D LT given L, D and the eigenvalues of L D LT.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLARRV computes the eigenvectors of the tridiagonal matrix
!&gt; T = L D L**T given L, D and APPROXIMATIONS to the eigenvalues of L D L**T.
!&gt; The input eigenvalues should have been computed by SLARRE.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL
!&gt;          Lower bound of the interval that contains the desired
!&gt;          eigenvalues. VL &lt; VU. Needed to compute gaps on the left or right
!&gt;          end of the extremal eigenvalues in the desired RANGE.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is REAL
!&gt;          Upper bound of the interval that contains the desired
!&gt;          eigenvalues. VL &lt; VU. 
!&gt;          Note: VU is currently not used by this implementation of SLARRV, VU is
!&gt;          passed to SLARRV because it could be used compute gaps on the right end
!&gt;          of the extremal eigenvalues. However, with not much initial accuracy in
!&gt;          LAMBDA and VU, the formula can lead to an overestimation of the right gap
!&gt;          and thus to inadequately early RQI 'convergence'. This is currently
!&gt;          prevented this by forcing a small right gap. And so it turns out that VU
!&gt;          is currently not used by this implementation of SLARRV.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is REAL array, dimension (N)
!&gt;          On entry, the N diagonal elements of the diagonal matrix D.
!&gt;          On exit, D may be overwritten.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is REAL array, dimension (N)
!&gt;          On entry, the (N-1) subdiagonal elements of the unit
!&gt;          bidiagonal matrix L are in elements 1 to N-1 of L
!&gt;          (if the matrix is not split.) At the end of each block
!&gt;          is stored the corresponding shift as given by SLARRE.
!&gt;          On exit, L is overwritten.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is REAL
!&gt;          The minimum pivot allowed in the Sturm sequence.
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into blocks.
!&gt;          The first block consists of rows/columns 1 to
!&gt;          ISPLIT( 1 ), the second of rows/columns ISPLIT( 1 )+1
!&gt;          through ISPLIT( 2 ), etc.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The total number of input eigenvalues.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>DOL</i></p>

<pre>!&gt;          DOL is INTEGER
!&gt; </pre>
<p><i>DOU</i></p>

<pre>!&gt;          DOU is INTEGER
!&gt;          If the user wants to compute only selected eigenvectors from all
!&gt;          the eigenvalues supplied, he can specify an index range DOL:DOU.
!&gt;          Or else the setting DOL=1, DOU=M should be applied.
!&gt;          Note that DOL and DOU refer to the order in which the eigenvalues
!&gt;          are stored in W.
!&gt;          If the user wants to compute only selected eigenpairs, then
!&gt;          the columns DOL-1 to DOU+1 of the eigenvector space Z contain the
!&gt;          computed eigenvectors. All other columns of Z are set to zero.
!&gt; </pre>
<p><i>MINRGP</i></p>

<pre>!&gt;          MINRGP is REAL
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
<p><i>W</i></p>

<pre>!&gt;          W is REAL array, dimension (N)
!&gt;          The first M elements of W contain the APPROXIMATE eigenvalues for
!&gt;          which eigenvectors are to be computed.  The eigenvalues
!&gt;          should be grouped by split-off block and ordered from
!&gt;          smallest to largest within the block ( The output array
!&gt;          W from SLARRE is expected here ). Furthermore, they are with
!&gt;          respect to the shift of the corresponding root representation
!&gt;          for their block. On exit, W holds the eigenvalues of the
!&gt;          UNshifted matrix.
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is REAL array, dimension (N)
!&gt;          The first M elements contain the semiwidth of the uncertainty
!&gt;          interval of the corresponding eigenvalue in W
!&gt; </pre>
<p><i>WGAP</i></p>

<pre>!&gt;          WGAP is REAL array, dimension (N)
!&gt;          The separation from the right neighbor eigenvalue in W.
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
!&gt;          i-th eigenvalue W(i) is the 10-th eigenvalue in the second block.
!&gt; </pre>
<p><i>GERS</i></p>

<pre>!&gt;          GERS is REAL array, dimension (2*N)
!&gt;          The N Gerschgorin intervals (the i-th Gerschgorin interval
!&gt;          is (GERS(2*i-1), GERS(2*i)). The Gerschgorin intervals should
!&gt;          be computed from the original UNshifted matrix.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, max(1,M) )
!&gt;          If INFO = 0, the first M columns of Z contain the
!&gt;          orthonormal eigenvectors of the matrix T
!&gt;          corresponding to the input eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The I-th eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*I-1 ) through
!&gt;          ISUPPZ( 2*I ).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (12*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (7*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;
!&gt;          &gt; 0:  A problem occurred in SLARRV.
!&gt;          &lt; 0:  One of the called subroutines signaled an internal problem.
!&gt;                Needs inspection of the corresponding parameter IINFO
!&gt;                for further information.
!&gt;
!&gt;          =-1:  Problem in SLARRB when refining a child's eigenvalues.
!&gt;          =-2:  Problem in SLARRF when computing the RRR of a child.
!&gt;                When a child is inside a tight cluster, it can be difficult
!&gt;                to find an RRR. A partial remedy from the user's point of
!&gt;                view is to make the parameter MINRGP smaller and recompile.
!&gt;                However, as the orthogonality of the computed vectors is
!&gt;                proportional to 1/MINRGP, the user should be aware that
!&gt;                he might be trading in precision when he decreases MINRGP.
!&gt;          =-3:  Problem in SLARRB when refining a single eigenvalue
!&gt;                after the Rayleigh correction was rejected.
!&gt;          = 5:  The Rayleigh Quotient Iteration failed to converge to
!&gt;                full accuracy in MAXITR steps.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h3>subroutine zlarrv (integer n, double precision vl, double precision vu, double precision, dimension( * ) d, double precision, dimension( * ) l, double precision pivmin, integer, dimension( * ) isplit, integer m, integer dol, integer dou, double precision minrgp, double precision rtol1, double precision rtol2, double precision, dimension( * ) w, double precision, dimension( * ) werr, double precision, dimension( * ) wgap, integer, dimension( * ) iblock, integer, dimension( * ) indexw, double precision, dimension( * ) gers, complex*16, dimension( ldz, * ) z, integer ldz, integer, dimension( * ) isuppz, double precision, dimension( * ) work, integer, dimension( * ) iwork, integer info)</h3>
<p><b>ZLARRV</b> computes the eigenvectors of the tridiagonal matrix T = L D LT given L, D and the eigenvalues of L D LT.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLARRV computes the eigenvectors of the tridiagonal matrix
!&gt; T = L D L**T given L, D and APPROXIMATIONS to the eigenvalues of L D L**T.
!&gt; The input eigenvalues should have been computed by DLARRE.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>N</i></p>
<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix.  N &gt;= 0.
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION
!&gt;          Lower bound of the interval that contains the desired
!&gt;          eigenvalues. VL &lt; VU. Needed to compute gaps on the left or right
!&gt;          end of the extremal eigenvalues in the desired RANGE.
!&gt; </pre>
<p><i>VU</i></p>

<pre>!&gt;          VU is DOUBLE PRECISION
!&gt;          Upper bound of the interval that contains the desired
!&gt;          eigenvalues. VL &lt; VU. Needed to compute gaps on the left or right
!&gt;          end of the extremal eigenvalues in the desired RANGE.
!&gt; </pre>
<p><i>D</i></p>

<pre>!&gt;          D is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the N diagonal elements of the diagonal matrix D.
!&gt;          On exit, D may be overwritten.
!&gt; </pre>
<p><i>L</i></p>

<pre>!&gt;          L is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, the (N-1) subdiagonal elements of the unit
!&gt;          bidiagonal matrix L are in elements 1 to N-1 of L
!&gt;          (if the matrix is not split.) At the end of each block
!&gt;          is stored the corresponding shift as given by DLARRE.
!&gt;          On exit, L is overwritten.
!&gt; </pre>
<p><i>PIVMIN</i></p>

<pre>!&gt;          PIVMIN is DOUBLE PRECISION
!&gt;          The minimum pivot allowed in the Sturm sequence.
!&gt; </pre>
<p><i>ISPLIT</i></p>

<pre>!&gt;          ISPLIT is INTEGER array, dimension (N)
!&gt;          The splitting points, at which T breaks up into blocks.
!&gt;          The first block consists of rows/columns 1 to
!&gt;          ISPLIT( 1 ), the second of rows/columns ISPLIT( 1 )+1
!&gt;          through ISPLIT( 2 ), etc.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The total number of input eigenvalues.  0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>DOL</i></p>

<pre>!&gt;          DOL is INTEGER
!&gt; </pre>
<p><i>DOU</i></p>

<pre>!&gt;          DOU is INTEGER
!&gt;          If the user wants to compute only selected eigenvectors from all
!&gt;          the eigenvalues supplied, he can specify an index range DOL:DOU.
!&gt;          Or else the setting DOL=1, DOU=M should be applied.
!&gt;          Note that DOL and DOU refer to the order in which the eigenvalues
!&gt;          are stored in W.
!&gt;          If the user wants to compute only selected eigenpairs, then
!&gt;          the columns DOL-1 to DOU+1 of the eigenvector space Z contain the
!&gt;          computed eigenvectors. All other columns of Z are set to zero.
!&gt; </pre>
<p><i>MINRGP</i></p>

<pre>!&gt;          MINRGP is DOUBLE PRECISION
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
<p><i>W</i></p>

<pre>!&gt;          W is DOUBLE PRECISION array, dimension (N)
!&gt;          The first M elements of W contain the APPROXIMATE eigenvalues for
!&gt;          which eigenvectors are to be computed.  The eigenvalues
!&gt;          should be grouped by split-off block and ordered from
!&gt;          smallest to largest within the block ( The output array
!&gt;          W from DLARRE is expected here ). Furthermore, they are with
!&gt;          respect to the shift of the corresponding root representation
!&gt;          for their block. On exit, W holds the eigenvalues of the
!&gt;          UNshifted matrix.
!&gt; </pre>
<p><i>WERR</i></p>

<pre>!&gt;          WERR is DOUBLE PRECISION array, dimension (N)
!&gt;          The first M elements contain the semiwidth of the uncertainty
!&gt;          interval of the corresponding eigenvalue in W
!&gt; </pre>
<p><i>WGAP</i></p>

<pre>!&gt;          WGAP is DOUBLE PRECISION array, dimension (N)
!&gt;          The separation from the right neighbor eigenvalue in W.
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
!&gt;          i-th eigenvalue W(i) is the 10-th eigenvalue in the second block.
!&gt; </pre>
<p><i>GERS</i></p>

<pre>!&gt;          GERS is DOUBLE PRECISION array, dimension (2*N)
!&gt;          The N Gerschgorin intervals (the i-th Gerschgorin interval
!&gt;          is (GERS(2*i-1), GERS(2*i)). The Gerschgorin intervals should
!&gt;          be computed from the original UNshifted matrix.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, max(1,M) )
!&gt;          If INFO = 0, the first M columns of Z contain the
!&gt;          orthonormal eigenvectors of the matrix T
!&gt;          corresponding to the input eigenvalues, with the i-th
!&gt;          column of Z holding the eigenvector associated with W(i).
!&gt;          Note: the user must ensure that at least max(1,M) columns are
!&gt;          supplied in the array Z.
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDZ &gt;= 1, and if
!&gt;          JOBZ = 'V', LDZ &gt;= max(1,N).
!&gt; </pre>
<p><i>ISUPPZ</i></p>

<pre>!&gt;          ISUPPZ is INTEGER array, dimension ( 2*max(1,M) )
!&gt;          The support of the eigenvectors in Z, i.e., the indices
!&gt;          indicating the nonzero elements in Z. The I-th eigenvector
!&gt;          is nonzero only in elements ISUPPZ( 2*I-1 ) through
!&gt;          ISUPPZ( 2*I ).
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (12*N)
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (7*N)
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;
!&gt;          &gt; 0:  A problem occurred in ZLARRV.
!&gt;          &lt; 0:  One of the called subroutines signaled an internal problem.
!&gt;                Needs inspection of the corresponding parameter IINFO
!&gt;                for further information.
!&gt;
!&gt;          =-1:  Problem in DLARRB when refining a child's eigenvalues.
!&gt;          =-2:  Problem in DLARRF when computing the RRR of a child.
!&gt;                When a child is inside a tight cluster, it can be difficult
!&gt;                to find an RRR. A partial remedy from the user's point of
!&gt;                view is to make the parameter MINRGP smaller and recompile.
!&gt;                However, as the orthogonality of the computed vectors is
!&gt;                proportional to 1/MINRGP, the user should be aware that
!&gt;                he might be trading in precision when he decreases MINRGP.
!&gt;          =-3:  Problem in DLARRB when refining a single eigenvalue
!&gt;                after the Rayleigh correction was rejected.
!&gt;          = 5:  The Rayleigh Quotient Iteration failed to converge to
!&gt;                full accuracy in MAXITR steps.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Contributors:</b></p>
<p>Beresford Parlett, University of California, Berkeley, USA
<br/>
Jim Demmel, University of California, Berkeley, USA
<br/>
Inderjit Dhillon, University of Texas, Austin, USA
<br/>
Osni Marques, LBNL/NERSC, USA
<br/>
Christof Voemel, University of California, Berkeley, USA</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
