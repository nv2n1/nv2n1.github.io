---
title: "ggbak(3)"
name: "ggbak"
section: "3"
letter: "g"
url: "/docs/linux/man/3-ggbak/"
description: "ggbak – ggbak: back-transform eigvec"
---

<p>ggbak – ggbak: back-transform eigvec</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cggbak (job, side, n, ilo, ihi, lscale, rscale, m, v, ldv, info) CGGBAK subroutine dggbak (job, side, n, ilo, ihi, lscale, rscale, m, v, ldv, info) DGGBAK subroutine sggbak (job, side, n, ilo, ihi, lscale, rscale, m, v, ldv, info) SGGBAK subroutine zggbak (job, side, n, ilo, ihi, lscale, rscale, m, v, ldv, info) ZGGBAK</p> <h2>Function Documentation</h2> <h3>subroutine cggbak (character job, character side, integer n, integer ilo, integer ihi, real, dimension( * ) lscale, real, dimension( * ) rscale, integer m, complex, dimension( ldv, * ) v, integer ldv, integer info)</h3>
<p><b>CGGBAK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGGBAK forms the right or left eigenvectors of a complex generalized
!&gt; eigenvalue problem A*x = lambda*B*x, by backward transformation on
!&gt; the computed eigenvectors of the balanced pair of matrices output by
!&gt; CGGBAL.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the type of backward transformation required:
!&gt;          = 'N':  do nothing, return immediately;
!&gt;          = 'P':  do backward transformation for permutation only;
!&gt;          = 'S':  do backward transformation for scaling only;
!&gt;          = 'B':  do backward transformations for both permutation and
!&gt;                  scaling.
!&gt;          JOB must be the same as the argument JOB supplied to CGGBAL.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R':  V contains right eigenvectors;
!&gt;          = 'L':  V contains left eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrix V.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          The integers ILO and IHI determined by CGGBAL.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and/or scaling factors applied
!&gt;          to the left side of A and B, as returned by CGGBAL.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and/or scaling factors applied
!&gt;          to the right side of A and B, as returned by CGGBAL.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix V.  M &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (LDV,M)
!&gt;          On entry, the matrix of right or left eigenvectors to be
!&gt;          transformed, as returned by CTGEVC.
!&gt;          On exit, V is overwritten by the transformed eigenvectors.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the matrix V. LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  See R.C. Ward, Balancing the generalized eigenvalue problem,
!&gt;                 SIAM J. Sci. Stat. Comp. 2 (1981), 141-152.
!&gt; </pre> <h3>subroutine dggbak (character job, character side, integer n, integer ilo, integer ihi, double precision, dimension( * ) lscale, double precision, dimension( * ) rscale, integer m, double precision, dimension( ldv, * ) v, integer ldv, integer info)</h3>
<p><b>DGGBAK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGGBAK forms the right or left eigenvectors of a real generalized
!&gt; eigenvalue problem A*x = lambda*B*x, by backward transformation on
!&gt; the computed eigenvectors of the balanced pair of matrices output by
!&gt; DGGBAL.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the type of backward transformation required:
!&gt;          = 'N':  do nothing, return immediately;
!&gt;          = 'P':  do backward transformation for permutation only;
!&gt;          = 'S':  do backward transformation for scaling only;
!&gt;          = 'B':  do backward transformations for both permutation and
!&gt;                  scaling.
!&gt;          JOB must be the same as the argument JOB supplied to DGGBAL.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R':  V contains right eigenvectors;
!&gt;          = 'L':  V contains left eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrix V.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          The integers ILO and IHI determined by DGGBAL.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and/or scaling factors applied
!&gt;          to the left side of A and B, as returned by DGGBAL.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and/or scaling factors applied
!&gt;          to the right side of A and B, as returned by DGGBAL.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix V.  M &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (LDV,M)
!&gt;          On entry, the matrix of right or left eigenvectors to be
!&gt;          transformed, as returned by DTGEVC.
!&gt;          On exit, V is overwritten by the transformed eigenvectors.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the matrix V. LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  See R.C. Ward, Balancing the generalized eigenvalue problem,
!&gt;                 SIAM J. Sci. Stat. Comp. 2 (1981), 141-152.
!&gt; </pre> <h3>subroutine sggbak (character job, character side, integer n, integer ilo, integer ihi, real, dimension( * ) lscale, real, dimension( * ) rscale, integer m, real, dimension( ldv, * ) v, integer ldv, integer info)</h3>
<p><b>SGGBAK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGGBAK forms the right or left eigenvectors of a real generalized
!&gt; eigenvalue problem A*x = lambda*B*x, by backward transformation on
!&gt; the computed eigenvectors of the balanced pair of matrices output by
!&gt; SGGBAL.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the type of backward transformation required:
!&gt;          = 'N':  do nothing, return immediately;
!&gt;          = 'P':  do backward transformation for permutation only;
!&gt;          = 'S':  do backward transformation for scaling only;
!&gt;          = 'B':  do backward transformations for both permutation and
!&gt;                  scaling.
!&gt;          JOB must be the same as the argument JOB supplied to SGGBAL.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R':  V contains right eigenvectors;
!&gt;          = 'L':  V contains left eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrix V.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          The integers ILO and IHI determined by SGGBAL.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and/or scaling factors applied
!&gt;          to the left side of A and B, as returned by SGGBAL.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is REAL array, dimension (N)
!&gt;          Details of the permutations and/or scaling factors applied
!&gt;          to the right side of A and B, as returned by SGGBAL.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix V.  M &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (LDV,M)
!&gt;          On entry, the matrix of right or left eigenvectors to be
!&gt;          transformed, as returned by STGEVC.
!&gt;          On exit, V is overwritten by the transformed eigenvectors.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the matrix V. LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  See R.C. Ward, Balancing the generalized eigenvalue problem,
!&gt;                 SIAM J. Sci. Stat. Comp. 2 (1981), 141-152.
!&gt; </pre> <h3>subroutine zggbak (character job, character side, integer n, integer ilo, integer ihi, double precision, dimension( * ) lscale, double precision, dimension( * ) rscale, integer m, complex*16, dimension( ldv, * ) v, integer ldv, integer info)</h3>
<p><b>ZGGBAK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGGBAK forms the right or left eigenvectors of a complex generalized
!&gt; eigenvalue problem A*x = lambda*B*x, by backward transformation on
!&gt; the computed eigenvectors of the balanced pair of matrices output by
!&gt; ZGGBAL.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the type of backward transformation required:
!&gt;          = 'N':  do nothing, return immediately;
!&gt;          = 'P':  do backward transformation for permutation only;
!&gt;          = 'S':  do backward transformation for scaling only;
!&gt;          = 'B':  do backward transformations for both permutation and
!&gt;                  scaling.
!&gt;          JOB must be the same as the argument JOB supplied to ZGGBAL.
!&gt; </pre>
<p><i>SIDE</i></p>

<pre>!&gt;          SIDE is CHARACTER*1
!&gt;          = 'R':  V contains right eigenvectors;
!&gt;          = 'L':  V contains left eigenvectors.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of rows of the matrix V.  N &gt;= 0.
!&gt; </pre>
<p><i>ILO</i></p>

<pre>!&gt;          ILO is INTEGER
!&gt; </pre>
<p><i>IHI</i></p>

<pre>!&gt;          IHI is INTEGER
!&gt;          The integers ILO and IHI determined by ZGGBAL.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>LSCALE</i></p>

<pre>!&gt;          LSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and/or scaling factors applied
!&gt;          to the left side of A and B, as returned by ZGGBAL.
!&gt; </pre>
<p><i>RSCALE</i></p>

<pre>!&gt;          RSCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutations and/or scaling factors applied
!&gt;          to the right side of A and B, as returned by ZGGBAL.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix V.  M &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (LDV,M)
!&gt;          On entry, the matrix of right or left eigenvectors to be
!&gt;          transformed, as returned by ZTGEVC.
!&gt;          On exit, V is overwritten by the transformed eigenvectors.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the matrix V. LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit.
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  See R.C. Ward, Balancing the generalized eigenvalue problem,
!&gt;                 SIAM J. Sci. Stat. Comp. 2 (1981), 141-152.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
