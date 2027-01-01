---
title: "gebak(3)"
name: "gebak"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gebak/"
description: "gebak – gebak: back-transform eigvec"
---

<p>gebak – gebak: back-transform eigvec</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine cgebak (job, side, n, ilo, ihi, scale, m, v, ldv, info) CGEBAK subroutine dgebak (job, side, n, ilo, ihi, scale, m, v, ldv, info) DGEBAK subroutine sgebak (job, side, n, ilo, ihi, scale, m, v, ldv, info) SGEBAK subroutine zgebak (job, side, n, ilo, ihi, scale, m, v, ldv, info) ZGEBAK</p> <h2>Function Documentation</h2> <h3>subroutine cgebak (character job, character side, integer n, integer ilo, integer ihi, real, dimension( * ) scale, integer m, complex, dimension( ldv, * ) v, integer ldv, integer info)</h3>
<p><b>CGEBAK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CGEBAK forms the right or left eigenvectors of a complex general
!&gt; matrix by backward transformation on the computed eigenvectors of the
!&gt; balanced matrix output by CGEBAL.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the type of backward transformation required:
!&gt;          = 'N': do nothing, return immediately;
!&gt;          = 'P': do backward transformation for permutation only;
!&gt;          = 'S': do backward transformation for scaling only;
!&gt;          = 'B': do backward transformations for both permutation and
!&gt;                 scaling.
!&gt;          JOB must be the same as the argument JOB supplied to CGEBAL.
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
!&gt;          The integers ILO and IHI determined by CGEBAL.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL array, dimension (N)
!&gt;          Details of the permutation and scaling factors, as returned
!&gt;          by CGEBAL.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix V.  M &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX array, dimension (LDV,M)
!&gt;          On entry, the matrix of right or left eigenvectors to be
!&gt;          transformed, as returned by CHSEIN or CTREVC.
!&gt;          On exit, V is overwritten by the transformed eigenvectors.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine dgebak (character job, character side, integer n, integer ilo, integer ihi, double precision, dimension( * ) scale, integer m, double precision, dimension( ldv, * ) v, integer ldv, integer info)</h3>
<p><b>DGEBAK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DGEBAK forms the right or left eigenvectors of a real general matrix
!&gt; by backward transformation on the computed eigenvectors of the
!&gt; balanced matrix output by DGEBAL.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the type of backward transformation required:
!&gt;          = 'N': do nothing, return immediately;
!&gt;          = 'P': do backward transformation for permutation only;
!&gt;          = 'S': do backward transformation for scaling only;
!&gt;          = 'B': do backward transformations for both permutation and
!&gt;                 scaling.
!&gt;          JOB must be the same as the argument JOB supplied to DGEBAL.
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
!&gt;          The integers ILO and IHI determined by DGEBAL.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutation and scaling factors, as returned
!&gt;          by DGEBAL.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix V.  M &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is DOUBLE PRECISION array, dimension (LDV,M)
!&gt;          On entry, the matrix of right or left eigenvectors to be
!&gt;          transformed, as returned by DHSEIN or DTREVC.
!&gt;          On exit, V is overwritten by the transformed eigenvectors.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine sgebak (character job, character side, integer n, integer ilo, integer ihi, real, dimension( * ) scale, integer m, real, dimension( ldv, * ) v, integer ldv, integer info)</h3>
<p><b>SGEBAK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SGEBAK forms the right or left eigenvectors of a real general matrix
!&gt; by backward transformation on the computed eigenvectors of the
!&gt; balanced matrix output by SGEBAL.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the type of backward transformation required:
!&gt;          = 'N': do nothing, return immediately;
!&gt;          = 'P': do backward transformation for permutation only;
!&gt;          = 'S': do backward transformation for scaling only;
!&gt;          = 'B': do backward transformations for both permutation and
!&gt;                 scaling.
!&gt;          JOB must be the same as the argument JOB supplied to SGEBAL.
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
!&gt;          The integers ILO and IHI determined by SGEBAL.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL array, dimension (N)
!&gt;          Details of the permutation and scaling factors, as returned
!&gt;          by SGEBAL.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix V.  M &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is REAL array, dimension (LDV,M)
!&gt;          On entry, the matrix of right or left eigenvectors to be
!&gt;          transformed, as returned by SHSEIN or STREVC.
!&gt;          On exit, V is overwritten by the transformed eigenvectors.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine zgebak (character job, character side, integer n, integer ilo, integer ihi, double precision, dimension( * ) scale, integer m, complex*16, dimension( ldv, * ) v, integer ldv, integer info)</h3>
<p><b>ZGEBAK</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZGEBAK forms the right or left eigenvectors of a complex general
!&gt; matrix by backward transformation on the computed eigenvectors of the
!&gt; balanced matrix output by ZGEBAL.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies the type of backward transformation required:
!&gt;          = 'N': do nothing, return immediately;
!&gt;          = 'P': do backward transformation for permutation only;
!&gt;          = 'S': do backward transformation for scaling only;
!&gt;          = 'B': do backward transformations for both permutation and
!&gt;                 scaling.
!&gt;          JOB must be the same as the argument JOB supplied to ZGEBAL.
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
!&gt;          The integers ILO and IHI determined by ZGEBAL.
!&gt;          1 &lt;= ILO &lt;= IHI &lt;= N, if N &gt; 0; ILO=1 and IHI=0, if N=0.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION array, dimension (N)
!&gt;          Details of the permutation and scaling factors, as returned
!&gt;          by ZGEBAL.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of columns of the matrix V.  M &gt;= 0.
!&gt; </pre>
<p><i>V</i></p>

<pre>!&gt;          V is COMPLEX*16 array, dimension (LDV,M)
!&gt;          On entry, the matrix of right or left eigenvectors to be
!&gt;          transformed, as returned by ZHSEIN or ZTREVC.
!&gt;          On exit, V is overwritten by the transformed eigenvectors.
!&gt; </pre>
<p><i>LDV</i></p>

<pre>!&gt;          LDV is INTEGER
!&gt;          The leading dimension of the array V. LDV &gt;= max(1,N).
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0:  successful exit
!&gt;          &lt; 0:  if INFO = -i, the i-th argument had an illegal value.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
