---
title: "trsna(3)"
name: "trsna"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trsna/"
description: "trsna – trsna: eig condition numbers"
---

<p>trsna – trsna: eig condition numbers</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctrsna (job, howmny, select, n, t, ldt, vl, ldvl, vr, ldvr, s, sep, mm, m, work, ldwork, rwork, info) CTRSNA subroutine dtrsna (job, howmny, select, n, t, ldt, vl, ldvl, vr, ldvr, s, sep, mm, m, work, ldwork, iwork, info) DTRSNA subroutine strsna (job, howmny, select, n, t, ldt, vl, ldvl, vr, ldvr, s, sep, mm, m, work, ldwork, iwork, info) STRSNA subroutine ztrsna (job, howmny, select, n, t, ldt, vl, ldvl, vr, ldvr, s, sep, mm, m, work, ldwork, rwork, info) ZTRSNA</p> <h2>Function Documentation</h2> <h3>subroutine ctrsna (character job, character howmny, logical, dimension( * ) select, integer n, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( ldvl, * ) vl, integer ldvl, complex, dimension( ldvr, * ) vr, integer ldvr, real, dimension( * ) s, real, dimension( * ) sep, integer mm, integer m, complex, dimension( ldwork, * ) work, integer ldwork, real, dimension( * ) rwork, integer info)</h3>
<p><b>CTRSNA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTRSNA estimates reciprocal condition numbers for specified
!&gt; eigenvalues and/or right eigenvectors of a complex upper triangular
!&gt; matrix T (or of any matrix Q*T*Q**H with Q unitary).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for
!&gt;          eigenvalues (S) or eigenvectors (SEP):
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for eigenvectors only (SEP);
!&gt;          = 'B': for both eigenvalues and eigenvectors (S and SEP).
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A': compute condition numbers for all eigenpairs;
!&gt;          = 'S': compute condition numbers for selected eigenpairs
!&gt;                 specified by the array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY = 'S', SELECT specifies the eigenpairs for which
!&gt;          condition numbers are required. To select condition numbers
!&gt;          for the j-th eigenpair, SELECT(j) must be set to .TRUE..
!&gt;          If HOWMNY = 'A', SELECT is not referenced.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,N)
!&gt;          The upper triangular matrix T.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX array, dimension (LDVL,M)
!&gt;          If JOB = 'E' or 'B', VL must contain left eigenvectors of T
!&gt;          (or of any Q*T*Q**H with Q unitary), corresponding to the
!&gt;          eigenpairs specified by HOWMNY and SELECT. The eigenvectors
!&gt;          must be stored in consecutive columns of VL, as returned by
!&gt;          CHSEIN or CTREVC.
!&gt;          If JOB = 'V', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= 1; and if JOB = 'E' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX array, dimension (LDVR,M)
!&gt;          If JOB = 'E' or 'B', VR must contain right eigenvectors of T
!&gt;          (or of any Q*T*Q**H with Q unitary), corresponding to the
!&gt;          eigenpairs specified by HOWMNY and SELECT. The eigenvectors
!&gt;          must be stored in consecutive columns of VR, as returned by
!&gt;          CHSEIN or CTREVC.
!&gt;          If JOB = 'V', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= 1; and if JOB = 'E' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (MM)
!&gt;          If JOB = 'E' or 'B', the reciprocal condition numbers of the
!&gt;          selected eigenvalues, stored in consecutive elements of the
!&gt;          array. Thus S(j), SEP(j), and the j-th columns of VL and VR
!&gt;          all correspond to the same eigenpair (but not in general the
!&gt;          j-th eigenpair, unless all eigenpairs are selected).
!&gt;          If JOB = 'V', S is not referenced.
!&gt; </pre>
<p><i>SEP</i></p>

<pre>!&gt;          SEP is REAL array, dimension (MM)
!&gt;          If JOB = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the selected eigenvectors, stored in consecutive
!&gt;          elements of the array.
!&gt;          If JOB = 'E', SEP is not referenced.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of elements in the arrays S (if JOB = 'E' or 'B')
!&gt;           and/or SEP (if JOB = 'V' or 'B'). MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of elements of the arrays S and/or SEP actually
!&gt;          used to store the estimated condition numbers.
!&gt;          If HOWMNY = 'A', M is set to N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (LDWORK,N+6)
!&gt;          If JOB = 'E', WORK is not referenced.
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          LDWORK &gt;= 1; and if JOB = 'V' or 'B', LDWORK &gt;= N.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is REAL array, dimension (N)
!&gt;          If JOB = 'E', RWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The reciprocal of the condition number of an eigenvalue lambda is
!&gt;  defined as
!&gt;
!&gt;          S(lambda) = |v**H*u| / (norm(u)*norm(v))
!&gt;
!&gt;  where u and v are the right and left eigenvectors of T corresponding
!&gt;  to lambda; v**H denotes the conjugate transpose of v, and norm(u)
!&gt;  denotes the Euclidean norm. These reciprocal condition numbers always
!&gt;  lie between zero (very badly conditioned) and one (very well
!&gt;  conditioned). If n = 1, S(lambda) is defined to be 1.
!&gt;
!&gt;  An approximate error bound for a computed eigenvalue W(i) is given by
!&gt;
!&gt;                      EPS * norm(T) / S(i)
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal of the condition number of the right eigenvector u
!&gt;  corresponding to lambda is defined as follows. Suppose
!&gt;
!&gt;              T = ( lambda  c  )
!&gt;                  (   0    T22 )
!&gt;
!&gt;  Then the reciprocal condition number is
!&gt;
!&gt;          SEP( lambda, T22 ) = sigma-min( T22 - lambda*I )
!&gt;
!&gt;  where sigma-min denotes the smallest singular value. We approximate
!&gt;  the smallest singular value by the reciprocal of an estimate of the
!&gt;  one-norm of the inverse of T22 - lambda*I. If n = 1, SEP(1) is
!&gt;  defined to be abs(T(1,1)).
!&gt;
!&gt;  An approximate error bound for a computed right eigenvector VR(i)
!&gt;  is given by
!&gt;
!&gt;                      EPS * norm(T) / SEP(i)
!&gt; </pre> <h3>subroutine dtrsna (character job, character howmny, logical, dimension( * ) select, integer n, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( ldvl, * ) vl, integer ldvl, double precision, dimension( ldvr, * ) vr, integer ldvr, double precision, dimension( * ) s, double precision, dimension( * ) sep, integer mm, integer m, double precision, dimension( ldwork, * ) work, integer ldwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DTRSNA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTRSNA estimates reciprocal condition numbers for specified
!&gt; eigenvalues and/or right eigenvectors of a real upper
!&gt; quasi-triangular matrix T (or of any matrix Q*T*Q**T with Q
!&gt; orthogonal).
!&gt;
!&gt; T must be in Schur canonical form (as returned by DHSEQR), that is,
!&gt; block upper triangular with 1-by-1 and 2-by-2 diagonal blocks; each
!&gt; 2-by-2 diagonal block has its diagonal elements equal and its
!&gt; off-diagonal elements of opposite sign.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for
!&gt;          eigenvalues (S) or eigenvectors (SEP):
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for eigenvectors only (SEP);
!&gt;          = 'B': for both eigenvalues and eigenvectors (S and SEP).
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A': compute condition numbers for all eigenpairs;
!&gt;          = 'S': compute condition numbers for selected eigenpairs
!&gt;                 specified by the array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY = 'S', SELECT specifies the eigenpairs for which
!&gt;          condition numbers are required. To select condition numbers
!&gt;          for the eigenpair corresponding to a real eigenvalue w(j),
!&gt;          SELECT(j) must be set to .TRUE.. To select condition numbers
!&gt;          corresponding to a complex conjugate pair of eigenvalues w(j)
!&gt;          and w(j+1), either SELECT(j) or SELECT(j+1) or both, must be
!&gt;          set to .TRUE..
!&gt;          If HOWMNY = 'A', SELECT is not referenced.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,N)
!&gt;          The upper quasi-triangular matrix T, in Schur canonical form.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION array, dimension (LDVL,M)
!&gt;          If JOB = 'E' or 'B', VL must contain left eigenvectors of T
!&gt;          (or of any Q*T*Q**T with Q orthogonal), corresponding to the
!&gt;          eigenpairs specified by HOWMNY and SELECT. The eigenvectors
!&gt;          must be stored in consecutive columns of VL, as returned by
!&gt;          DHSEIN or DTREVC.
!&gt;          If JOB = 'V', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= 1; and if JOB = 'E' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is DOUBLE PRECISION array, dimension (LDVR,M)
!&gt;          If JOB = 'E' or 'B', VR must contain right eigenvectors of T
!&gt;          (or of any Q*T*Q**T with Q orthogonal), corresponding to the
!&gt;          eigenpairs specified by HOWMNY and SELECT. The eigenvectors
!&gt;          must be stored in consecutive columns of VR, as returned by
!&gt;          DHSEIN or DTREVC.
!&gt;          If JOB = 'V', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= 1; and if JOB = 'E' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (MM)
!&gt;          If JOB = 'E' or 'B', the reciprocal condition numbers of the
!&gt;          selected eigenvalues, stored in consecutive elements of the
!&gt;          array. For a complex conjugate pair of eigenvalues two
!&gt;          consecutive elements of S are set to the same value. Thus
!&gt;          S(j), SEP(j), and the j-th columns of VL and VR all
!&gt;          correspond to the same eigenpair (but not in general the
!&gt;          j-th eigenpair, unless all eigenpairs are selected).
!&gt;          If JOB = 'V', S is not referenced.
!&gt; </pre>
<p><i>SEP</i></p>

<pre>!&gt;          SEP is DOUBLE PRECISION array, dimension (MM)
!&gt;          If JOB = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the selected eigenvectors, stored in consecutive
!&gt;          elements of the array. For a complex eigenvector two
!&gt;          consecutive elements of SEP are set to the same value. If
!&gt;          the eigenvalues cannot be reordered to compute SEP(j), SEP(j)
!&gt;          is set to 0; this can only occur when the true value would be
!&gt;          very small anyway.
!&gt;          If JOB = 'E', SEP is not referenced.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of elements in the arrays S (if JOB = 'E' or 'B')
!&gt;           and/or SEP (if JOB = 'V' or 'B'). MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of elements of the arrays S and/or SEP actually
!&gt;          used to store the estimated condition numbers.
!&gt;          If HOWMNY = 'A', M is set to N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (LDWORK,N+6)
!&gt;          If JOB = 'E', WORK is not referenced.
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          LDWORK &gt;= 1; and if JOB = 'V' or 'B', LDWORK &gt;= N.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (2*(N-1))
!&gt;          If JOB = 'E', IWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The reciprocal of the condition number of an eigenvalue lambda is
!&gt;  defined as
!&gt;
!&gt;          S(lambda) = |v**T*u| / (norm(u)*norm(v))
!&gt;
!&gt;  where u and v are the right and left eigenvectors of T corresponding
!&gt;  to lambda; v**T denotes the transpose of v, and norm(u)
!&gt;  denotes the Euclidean norm. These reciprocal condition numbers always
!&gt;  lie between zero (very badly conditioned) and one (very well
!&gt;  conditioned). If n = 1, S(lambda) is defined to be 1.
!&gt;
!&gt;  An approximate error bound for a computed eigenvalue W(i) is given by
!&gt;
!&gt;                      EPS * norm(T) / S(i)
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal of the condition number of the right eigenvector u
!&gt;  corresponding to lambda is defined as follows. Suppose
!&gt;
!&gt;              T = ( lambda  c  )
!&gt;                  (   0    T22 )
!&gt;
!&gt;  Then the reciprocal condition number is
!&gt;
!&gt;          SEP( lambda, T22 ) = sigma-min( T22 - lambda*I )
!&gt;
!&gt;  where sigma-min denotes the smallest singular value. We approximate
!&gt;  the smallest singular value by the reciprocal of an estimate of the
!&gt;  one-norm of the inverse of T22 - lambda*I. If n = 1, SEP(1) is
!&gt;  defined to be abs(T(1,1)).
!&gt;
!&gt;  An approximate error bound for a computed right eigenvector VR(i)
!&gt;  is given by
!&gt;
!&gt;                      EPS * norm(T) / SEP(i)
!&gt; </pre> <h3>subroutine strsna (character job, character howmny, logical, dimension( * ) select, integer n, real, dimension( ldt, * ) t, integer ldt, real, dimension( ldvl, * ) vl, integer ldvl, real, dimension( ldvr, * ) vr, integer ldvr, real, dimension( * ) s, real, dimension( * ) sep, integer mm, integer m, real, dimension( ldwork, * ) work, integer ldwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>STRSNA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STRSNA estimates reciprocal condition numbers for specified
!&gt; eigenvalues and/or right eigenvectors of a real upper
!&gt; quasi-triangular matrix T (or of any matrix Q*T*Q**T with Q
!&gt; orthogonal).
!&gt;
!&gt; T must be in Schur canonical form (as returned by SHSEQR), that is,
!&gt; block upper triangular with 1-by-1 and 2-by-2 diagonal blocks; each
!&gt; 2-by-2 diagonal block has its diagonal elements equal and its
!&gt; off-diagonal elements of opposite sign.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for
!&gt;          eigenvalues (S) or eigenvectors (SEP):
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for eigenvectors only (SEP);
!&gt;          = 'B': for both eigenvalues and eigenvectors (S and SEP).
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A': compute condition numbers for all eigenpairs;
!&gt;          = 'S': compute condition numbers for selected eigenpairs
!&gt;                 specified by the array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY = 'S', SELECT specifies the eigenpairs for which
!&gt;          condition numbers are required. To select condition numbers
!&gt;          for the eigenpair corresponding to a real eigenvalue w(j),
!&gt;          SELECT(j) must be set to .TRUE.. To select condition numbers
!&gt;          corresponding to a complex conjugate pair of eigenvalues w(j)
!&gt;          and w(j+1), either SELECT(j) or SELECT(j+1) or both, must be
!&gt;          set to .TRUE..
!&gt;          If HOWMNY = 'A', SELECT is not referenced.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,N)
!&gt;          The upper quasi-triangular matrix T, in Schur canonical form.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL array, dimension (LDVL,M)
!&gt;          If JOB = 'E' or 'B', VL must contain left eigenvectors of T
!&gt;          (or of any Q*T*Q**T with Q orthogonal), corresponding to the
!&gt;          eigenpairs specified by HOWMNY and SELECT. The eigenvectors
!&gt;          must be stored in consecutive columns of VL, as returned by
!&gt;          SHSEIN or STREVC.
!&gt;          If JOB = 'V', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= 1; and if JOB = 'E' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is REAL array, dimension (LDVR,M)
!&gt;          If JOB = 'E' or 'B', VR must contain right eigenvectors of T
!&gt;          (or of any Q*T*Q**T with Q orthogonal), corresponding to the
!&gt;          eigenpairs specified by HOWMNY and SELECT. The eigenvectors
!&gt;          must be stored in consecutive columns of VR, as returned by
!&gt;          SHSEIN or STREVC.
!&gt;          If JOB = 'V', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= 1; and if JOB = 'E' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (MM)
!&gt;          If JOB = 'E' or 'B', the reciprocal condition numbers of the
!&gt;          selected eigenvalues, stored in consecutive elements of the
!&gt;          array. For a complex conjugate pair of eigenvalues two
!&gt;          consecutive elements of S are set to the same value. Thus
!&gt;          S(j), SEP(j), and the j-th columns of VL and VR all
!&gt;          correspond to the same eigenpair (but not in general the
!&gt;          j-th eigenpair, unless all eigenpairs are selected).
!&gt;          If JOB = 'V', S is not referenced.
!&gt; </pre>
<p><i>SEP</i></p>

<pre>!&gt;          SEP is REAL array, dimension (MM)
!&gt;          If JOB = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the selected eigenvectors, stored in consecutive
!&gt;          elements of the array. For a complex eigenvector two
!&gt;          consecutive elements of SEP are set to the same value. If
!&gt;          the eigenvalues cannot be reordered to compute SEP(j), SEP(j)
!&gt;          is set to 0; this can only occur when the true value would be
!&gt;          very small anyway.
!&gt;          If JOB = 'E', SEP is not referenced.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of elements in the arrays S (if JOB = 'E' or 'B')
!&gt;           and/or SEP (if JOB = 'V' or 'B'). MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of elements of the arrays S and/or SEP actually
!&gt;          used to store the estimated condition numbers.
!&gt;          If HOWMNY = 'A', M is set to N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (LDWORK,N+6)
!&gt;          If JOB = 'E', WORK is not referenced.
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          LDWORK &gt;= 1; and if JOB = 'V' or 'B', LDWORK &gt;= N.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (2*(N-1))
!&gt;          If JOB = 'E', IWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The reciprocal of the condition number of an eigenvalue lambda is
!&gt;  defined as
!&gt;
!&gt;          S(lambda) = |v**T*u| / (norm(u)*norm(v))
!&gt;
!&gt;  where u and v are the right and left eigenvectors of T corresponding
!&gt;  to lambda; v**T denotes the transpose of v, and norm(u)
!&gt;  denotes the Euclidean norm. These reciprocal condition numbers always
!&gt;  lie between zero (very badly conditioned) and one (very well
!&gt;  conditioned). If n = 1, S(lambda) is defined to be 1.
!&gt;
!&gt;  An approximate error bound for a computed eigenvalue W(i) is given by
!&gt;
!&gt;                      EPS * norm(T) / S(i)
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal of the condition number of the right eigenvector u
!&gt;  corresponding to lambda is defined as follows. Suppose
!&gt;
!&gt;              T = ( lambda  c  )
!&gt;                  (   0    T22 )
!&gt;
!&gt;  Then the reciprocal condition number is
!&gt;
!&gt;          SEP( lambda, T22 ) = sigma-min( T22 - lambda*I )
!&gt;
!&gt;  where sigma-min denotes the smallest singular value. We approximate
!&gt;  the smallest singular value by the reciprocal of an estimate of the
!&gt;  one-norm of the inverse of T22 - lambda*I. If n = 1, SEP(1) is
!&gt;  defined to be abs(T(1,1)).
!&gt;
!&gt;  An approximate error bound for a computed right eigenvector VR(i)
!&gt;  is given by
!&gt;
!&gt;                      EPS * norm(T) / SEP(i)
!&gt; </pre> <h3>subroutine ztrsna (character job, character howmny, logical, dimension( * ) select, integer n, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( ldvl, * ) vl, integer ldvl, complex*16, dimension( ldvr, * ) vr, integer ldvr, double precision, dimension( * ) s, double precision, dimension( * ) sep, integer mm, integer m, complex*16, dimension( ldwork, * ) work, integer ldwork, double precision, dimension( * ) rwork, integer info)</h3>
<p><b>ZTRSNA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTRSNA estimates reciprocal condition numbers for specified
!&gt; eigenvalues and/or right eigenvectors of a complex upper triangular
!&gt; matrix T (or of any matrix Q*T*Q**H with Q unitary).
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for
!&gt;          eigenvalues (S) or eigenvectors (SEP):
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for eigenvectors only (SEP);
!&gt;          = 'B': for both eigenvalues and eigenvectors (S and SEP).
!&gt; </pre>
<p><i>HOWMNY</i></p>

<pre>!&gt;          HOWMNY is CHARACTER*1
!&gt;          = 'A': compute condition numbers for all eigenpairs;
!&gt;          = 'S': compute condition numbers for selected eigenpairs
!&gt;                 specified by the array SELECT.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          If HOWMNY = 'S', SELECT specifies the eigenpairs for which
!&gt;          condition numbers are required. To select condition numbers
!&gt;          for the j-th eigenpair, SELECT(j) must be set to .TRUE..
!&gt;          If HOWMNY = 'A', SELECT is not referenced.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,N)
!&gt;          The upper triangular matrix T.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX*16 array, dimension (LDVL,M)
!&gt;          If JOB = 'E' or 'B', VL must contain left eigenvectors of T
!&gt;          (or of any Q*T*Q**H with Q unitary), corresponding to the
!&gt;          eigenpairs specified by HOWMNY and SELECT. The eigenvectors
!&gt;          must be stored in consecutive columns of VL, as returned by
!&gt;          ZHSEIN or ZTREVC.
!&gt;          If JOB = 'V', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL.
!&gt;          LDVL &gt;= 1; and if JOB = 'E' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX*16 array, dimension (LDVR,M)
!&gt;          If JOB = 'E' or 'B', VR must contain right eigenvectors of T
!&gt;          (or of any Q*T*Q**H with Q unitary), corresponding to the
!&gt;          eigenpairs specified by HOWMNY and SELECT. The eigenvectors
!&gt;          must be stored in consecutive columns of VR, as returned by
!&gt;          ZHSEIN or ZTREVC.
!&gt;          If JOB = 'V', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR.
!&gt;          LDVR &gt;= 1; and if JOB = 'E' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (MM)
!&gt;          If JOB = 'E' or 'B', the reciprocal condition numbers of the
!&gt;          selected eigenvalues, stored in consecutive elements of the
!&gt;          array. Thus S(j), SEP(j), and the j-th columns of VL and VR
!&gt;          all correspond to the same eigenpair (but not in general the
!&gt;          j-th eigenpair, unless all eigenpairs are selected).
!&gt;          If JOB = 'V', S is not referenced.
!&gt; </pre>
<p><i>SEP</i></p>

<pre>!&gt;          SEP is DOUBLE PRECISION array, dimension (MM)
!&gt;          If JOB = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the selected eigenvectors, stored in consecutive
!&gt;          elements of the array.
!&gt;          If JOB = 'E', SEP is not referenced.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of elements in the arrays S (if JOB = 'E' or 'B')
!&gt;           and/or SEP (if JOB = 'V' or 'B'). MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of elements of the arrays S and/or SEP actually
!&gt;          used to store the estimated condition numbers.
!&gt;          If HOWMNY = 'A', M is set to N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (LDWORK,N+6)
!&gt;          If JOB = 'E', WORK is not referenced.
!&gt; </pre>
<p><i>LDWORK</i></p>

<pre>!&gt;          LDWORK is INTEGER
!&gt;          The leading dimension of the array WORK.
!&gt;          LDWORK &gt;= 1; and if JOB = 'V' or 'B', LDWORK &gt;= N.
!&gt; </pre>
<p><i>RWORK</i></p>

<pre>!&gt;          RWORK is DOUBLE PRECISION array, dimension (N)
!&gt;          If JOB = 'E', RWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The reciprocal of the condition number of an eigenvalue lambda is
!&gt;  defined as
!&gt;
!&gt;          S(lambda) = |v**H*u| / (norm(u)*norm(v))
!&gt;
!&gt;  where u and v are the right and left eigenvectors of T corresponding
!&gt;  to lambda; v**H denotes the conjugate transpose of v, and norm(u)
!&gt;  denotes the Euclidean norm. These reciprocal condition numbers always
!&gt;  lie between zero (very badly conditioned) and one (very well
!&gt;  conditioned). If n = 1, S(lambda) is defined to be 1.
!&gt;
!&gt;  An approximate error bound for a computed eigenvalue W(i) is given by
!&gt;
!&gt;                      EPS * norm(T) / S(i)
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal of the condition number of the right eigenvector u
!&gt;  corresponding to lambda is defined as follows. Suppose
!&gt;
!&gt;              T = ( lambda  c  )
!&gt;                  (   0    T22 )
!&gt;
!&gt;  Then the reciprocal condition number is
!&gt;
!&gt;          SEP( lambda, T22 ) = sigma-min( T22 - lambda*I )
!&gt;
!&gt;  where sigma-min denotes the smallest singular value. We approximate
!&gt;  the smallest singular value by the reciprocal of an estimate of the
!&gt;  one-norm of the inverse of T22 - lambda*I. If n = 1, SEP(1) is
!&gt;  defined to be abs(T(1,1)).
!&gt;
!&gt;  An approximate error bound for a computed right eigenvector VR(i)
!&gt;  is given by
!&gt;
!&gt;                      EPS * norm(T) / SEP(i)
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
