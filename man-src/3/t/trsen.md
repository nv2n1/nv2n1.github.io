---
title: "trsen(3)"
name: "trsen"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trsen/"
description: "trsen – trsen: reorder Schur form"
---

<p>trsen – trsen: reorder Schur form</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctrsen (job, compq, select, n, t, ldt, q, ldq, w, m, s, sep, work, lwork, info) CTRSEN subroutine dtrsen (job, compq, select, n, t, ldt, q, ldq, wr, wi, m, s, sep, work, lwork, iwork, liwork, info) DTRSEN subroutine strsen (job, compq, select, n, t, ldt, q, ldq, wr, wi, m, s, sep, work, lwork, iwork, liwork, info) STRSEN subroutine ztrsen (job, compq, select, n, t, ldt, q, ldq, w, m, s, sep, work, lwork, info) ZTRSEN</p> <h2>Function Documentation</h2> <h3>subroutine ctrsen (character job, character compq, logical, dimension( * ) select, integer n, complex, dimension( ldt, * ) t, integer ldt, complex, dimension( ldq, * ) q, integer ldq, complex, dimension( * ) w, integer m, real s, real sep, complex, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>CTRSEN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTRSEN reorders the Schur factorization of a complex matrix
!&gt; A = Q*T*Q**H, so that a selected cluster of eigenvalues appears in
!&gt; the leading positions on the diagonal of the upper triangular matrix
!&gt; T, and the leading columns of Q form an orthonormal basis of the
!&gt; corresponding right invariant subspace.
!&gt;
!&gt; Optionally the routine computes the reciprocal condition numbers of
!&gt; the cluster of eigenvalues and/or the invariant subspace.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for the
!&gt;          cluster of eigenvalues (S) or the invariant subspace (SEP):
!&gt;          = 'N': none;
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for invariant subspace only (SEP);
!&gt;          = 'B': for both eigenvalues and invariant subspace (S and
!&gt;                 SEP).
!&gt; </pre>
<p><i>COMPQ</i></p>

<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'V': update the matrix Q of Schur vectors;
!&gt;          = 'N': do not update Q.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          SELECT specifies the eigenvalues in the selected cluster. To
!&gt;          select the j-th eigenvalue, SELECT(j) must be set to .TRUE..
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX array, dimension (LDT,N)
!&gt;          On entry, the upper triangular matrix T.
!&gt;          On exit, T is overwritten by the reordered matrix T, with the
!&gt;          selected eigenvalues as the leading diagonal elements.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX array, dimension (LDQ,N)
!&gt;          On entry, if COMPQ = 'V', the matrix Q of Schur vectors.
!&gt;          On exit, if COMPQ = 'V', Q has been postmultiplied by the
!&gt;          unitary transformation matrix which reorders T; the leading M
!&gt;          columns of Q form an orthonormal basis for the specified
!&gt;          invariant subspace.
!&gt;          If COMPQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= 1; and if COMPQ = 'V', LDQ &gt;= N.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX array, dimension (N)
!&gt;          The reordered eigenvalues of T, in the same order as they
!&gt;          appear on the diagonal of T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the specified invariant subspace.
!&gt;          0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL
!&gt;          If JOB = 'E' or 'B', S is a lower bound on the reciprocal
!&gt;          condition number for the selected cluster of eigenvalues.
!&gt;          S cannot underestimate the true reciprocal condition number
!&gt;          by more than a factor of sqrt(N). If M = 0 or N, S = 1.
!&gt;          If JOB = 'N' or 'V', S is not referenced.
!&gt; </pre>
<p><i>SEP</i></p>

<pre>!&gt;          SEP is REAL
!&gt;          If JOB = 'V' or 'B', SEP is the estimated reciprocal
!&gt;          condition number of the specified invariant subspace. If
!&gt;          M = 0 or N, SEP = norm(T).
!&gt;          If JOB = 'N' or 'E', SEP is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If JOB = 'N', LWORK &gt;= 1;
!&gt;          if JOB = 'E', LWORK = max(1,M*(N-M));
!&gt;          if JOB = 'V' or 'B', LWORK &gt;= max(1,2*M*(N-M)).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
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
!&gt;  CTRSEN first collects the selected eigenvalues by computing a unitary
!&gt;  transformation Z to move them to the top left corner of T. In other
!&gt;  words, the selected eigenvalues are the eigenvalues of T11 in:
!&gt;
!&gt;          Z**H * T * Z = ( T11 T12 ) n1
!&gt;                         (  0  T22 ) n2
!&gt;                            n1  n2
!&gt;
!&gt;  where N = n1+n2. The first
!&gt;  n1 columns of Z span the specified invariant subspace of T.
!&gt;
!&gt;  If T has been obtained from the Schur factorization of a matrix
!&gt;  A = Q*T*Q**H, then the reordered Schur factorization of A is given by
!&gt;  A = (Q*Z)*(Z**H*T*Z)*(Q*Z)**H, and the first n1 columns of Q*Z span the
!&gt;  corresponding invariant subspace of A.
!&gt;
!&gt;  The reciprocal condition number of the average of the eigenvalues of
!&gt;  T11 may be returned in S. S lies between 0 (very badly conditioned)
!&gt;  and 1 (very well conditioned). It is computed as follows. First we
!&gt;  compute R so that
!&gt;
!&gt;                         P = ( I  R ) n1
!&gt;                             ( 0  0 ) n2
!&gt;                               n1 n2
!&gt;
!&gt;  is the projector on the invariant subspace associated with T11.
!&gt;  R is the solution of the Sylvester equation:
!&gt;
!&gt;                        T11*R - R*T22 = T12.
!&gt;
!&gt;  Let F-norm(M) denote the Frobenius-norm of M and 2-norm(M) denote
!&gt;  the two-norm of M. Then S is computed as the lower bound
!&gt;
!&gt;                      (1 + F-norm(R)**2)**(-1/2)
!&gt;
!&gt;  on the reciprocal of 2-norm(P), the true reciprocal condition number.
!&gt;  S cannot underestimate 1 / 2-norm(P) by more than a factor of
!&gt;  sqrt(N).
!&gt;
!&gt;  An approximate error bound for the computed average of the
!&gt;  eigenvalues of T11 is
!&gt;
!&gt;                         EPS * norm(T) / S
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal condition number of the right invariant subspace
!&gt;  spanned by the first n1 columns of Z (or of Q*Z) is returned in SEP.
!&gt;  SEP is defined as the separation of T11 and T22:
!&gt;
!&gt;                     sep( T11, T22 ) = sigma-min( C )
!&gt;
!&gt;  where sigma-min(C) is the smallest singular value of the
!&gt;  n1*n2-by-n1*n2 matrix
!&gt;
!&gt;     C  = kprod( I(n2), T11 ) - kprod( transpose(T22), I(n1) )
!&gt;
!&gt;  I(m) is an m by m identity matrix, and kprod denotes the Kronecker
!&gt;  product. We estimate sigma-min(C) by the reciprocal of an estimate of
!&gt;  the 1-norm of inverse(C). The true reciprocal 1-norm of inverse(C)
!&gt;  cannot differ from sigma-min(C) by more than a factor of sqrt(n1*n2).
!&gt;
!&gt;  When SEP is small, small changes in T can cause large changes in
!&gt;  the invariant subspace. An approximate bound on the maximum angular
!&gt;  error in the computed right invariant subspace is
!&gt;
!&gt;                      EPS * norm(T) / SEP
!&gt; </pre> <h3>subroutine dtrsen (character job, character compq, logical, dimension( * ) select, integer n, double precision, dimension( ldt, * ) t, integer ldt, double precision, dimension( ldq, * ) q, integer ldq, double precision, dimension( * ) wr, double precision, dimension( * ) wi, integer m, double precision s, double precision sep, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>DTRSEN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTRSEN reorders the real Schur factorization of a real matrix
!&gt; A = Q*T*Q**T, so that a selected cluster of eigenvalues appears in
!&gt; the leading diagonal blocks of the upper quasi-triangular matrix T,
!&gt; and the leading columns of Q form an orthonormal basis of the
!&gt; corresponding right invariant subspace.
!&gt;
!&gt; Optionally the routine computes the reciprocal condition numbers of
!&gt; the cluster of eigenvalues and/or the invariant subspace.
!&gt;
!&gt; T must be in Schur canonical form (as returned by DHSEQR), that is,
!&gt; block upper triangular with 1-by-1 and 2-by-2 diagonal blocks; each
!&gt; 2-by-2 diagonal block has its diagonal elements equal and its
!&gt; off-diagonal elements of opposite sign.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for the
!&gt;          cluster of eigenvalues (S) or the invariant subspace (SEP):
!&gt;          = 'N': none;
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for invariant subspace only (SEP);
!&gt;          = 'B': for both eigenvalues and invariant subspace (S and
!&gt;                 SEP).
!&gt; </pre>
<p><i>COMPQ</i></p>

<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'V': update the matrix Q of Schur vectors;
!&gt;          = 'N': do not update Q.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          SELECT specifies the eigenvalues in the selected cluster. To
!&gt;          select a real eigenvalue w(j), SELECT(j) must be set to
!&gt;          .TRUE.. To select a complex conjugate pair of eigenvalues
!&gt;          w(j) and w(j+1), corresponding to a 2-by-2 diagonal block,
!&gt;          either SELECT(j) or SELECT(j+1) or both must be set to
!&gt;          .TRUE.; a complex conjugate pair of eigenvalues must be
!&gt;          either both included in the cluster or both excluded.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is DOUBLE PRECISION array, dimension (LDT,N)
!&gt;          On entry, the upper quasi-triangular matrix T, in Schur
!&gt;          canonical form.
!&gt;          On exit, T is overwritten by the reordered matrix T, again in
!&gt;          Schur canonical form, with the selected eigenvalues in the
!&gt;          leading diagonal blocks.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is DOUBLE PRECISION array, dimension (LDQ,N)
!&gt;          On entry, if COMPQ = 'V', the matrix Q of Schur vectors.
!&gt;          On exit, if COMPQ = 'V', Q has been postmultiplied by the
!&gt;          orthogonal transformation matrix which reorders T; the
!&gt;          leading M columns of Q form an orthonormal basis for the
!&gt;          specified invariant subspace.
!&gt;          If COMPQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= 1; and if COMPQ = 'V', LDQ &gt;= N.
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is DOUBLE PRECISION array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is DOUBLE PRECISION array, dimension (N)
!&gt;
!&gt;          The real and imaginary parts, respectively, of the reordered
!&gt;          eigenvalues of T. The eigenvalues are stored in the same
!&gt;          order as on the diagonal of T, with WR(i) = T(i,i) and, if
!&gt;          T(i:i+1,i:i+1) is a 2-by-2 diagonal block, WI(i) &gt; 0 and
!&gt;          WI(i+1) = -WI(i). Note that if a complex eigenvalue is
!&gt;          sufficiently ill-conditioned, then its value may differ
!&gt;          significantly from its value before reordering.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the specified invariant subspace.
!&gt;          0 &lt; = M &lt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION
!&gt;          If JOB = 'E' or 'B', S is a lower bound on the reciprocal
!&gt;          condition number for the selected cluster of eigenvalues.
!&gt;          S cannot underestimate the true reciprocal condition number
!&gt;          by more than a factor of sqrt(N). If M = 0 or N, S = 1.
!&gt;          If JOB = 'N' or 'V', S is not referenced.
!&gt; </pre>
<p><i>SEP</i></p>

<pre>!&gt;          SEP is DOUBLE PRECISION
!&gt;          If JOB = 'V' or 'B', SEP is the estimated reciprocal
!&gt;          condition number of the specified invariant subspace. If
!&gt;          M = 0 or N, SEP = norm(T).
!&gt;          If JOB = 'N' or 'E', SEP is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If JOB = 'N', LWORK &gt;= max(1,N);
!&gt;          if JOB = 'E', LWORK &gt;= max(1,M*(N-M));
!&gt;          if JOB = 'V' or 'B', LWORK &gt;= max(1,2*M*(N-M)).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If JOB = 'N' or 'E', LIWORK &gt;= 1;
!&gt;          if JOB = 'V' or 'B', LIWORK &gt;= max(1,M*(N-M)).
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1: reordering of T failed because some eigenvalues are too
!&gt;               close to separate (the problem is very ill-conditioned);
!&gt;               T may have been partially reordered, and WR and WI
!&gt;               contain the eigenvalues in the same order as in T; S and
!&gt;               SEP (if requested) are set to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  DTRSEN first collects the selected eigenvalues by computing an
!&gt;  orthogonal transformation Z to move them to the top left corner of T.
!&gt;  In other words, the selected eigenvalues are the eigenvalues of T11
!&gt;  in:
!&gt;
!&gt;          Z**T * T * Z = ( T11 T12 ) n1
!&gt;                         (  0  T22 ) n2
!&gt;                            n1  n2
!&gt;
!&gt;  where N = n1+n2 and Z**T means the transpose of Z. The first n1 columns
!&gt;  of Z span the specified invariant subspace of T.
!&gt;
!&gt;  If T has been obtained from the real Schur factorization of a matrix
!&gt;  A = Q*T*Q**T, then the reordered real Schur factorization of A is given
!&gt;  by A = (Q*Z)*(Z**T*T*Z)*(Q*Z)**T, and the first n1 columns of Q*Z span
!&gt;  the corresponding invariant subspace of A.
!&gt;
!&gt;  The reciprocal condition number of the average of the eigenvalues of
!&gt;  T11 may be returned in S. S lies between 0 (very badly conditioned)
!&gt;  and 1 (very well conditioned). It is computed as follows. First we
!&gt;  compute R so that
!&gt;
!&gt;                         P = ( I  R ) n1
!&gt;                             ( 0  0 ) n2
!&gt;                               n1 n2
!&gt;
!&gt;  is the projector on the invariant subspace associated with T11.
!&gt;  R is the solution of the Sylvester equation:
!&gt;
!&gt;                        T11*R - R*T22 = T12.
!&gt;
!&gt;  Let F-norm(M) denote the Frobenius-norm of M and 2-norm(M) denote
!&gt;  the two-norm of M. Then S is computed as the lower bound
!&gt;
!&gt;                      (1 + F-norm(R)**2)**(-1/2)
!&gt;
!&gt;  on the reciprocal of 2-norm(P), the true reciprocal condition number.
!&gt;  S cannot underestimate 1 / 2-norm(P) by more than a factor of
!&gt;  sqrt(N).
!&gt;
!&gt;  An approximate error bound for the computed average of the
!&gt;  eigenvalues of T11 is
!&gt;
!&gt;                         EPS * norm(T) / S
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal condition number of the right invariant subspace
!&gt;  spanned by the first n1 columns of Z (or of Q*Z) is returned in SEP.
!&gt;  SEP is defined as the separation of T11 and T22:
!&gt;
!&gt;                     sep( T11, T22 ) = sigma-min( C )
!&gt;
!&gt;  where sigma-min(C) is the smallest singular value of the
!&gt;  n1*n2-by-n1*n2 matrix
!&gt;
!&gt;     C  = kprod( I(n2), T11 ) - kprod( transpose(T22), I(n1) )
!&gt;
!&gt;  I(m) is an m by m identity matrix, and kprod denotes the Kronecker
!&gt;  product. We estimate sigma-min(C) by the reciprocal of an estimate of
!&gt;  the 1-norm of inverse(C). The true reciprocal 1-norm of inverse(C)
!&gt;  cannot differ from sigma-min(C) by more than a factor of sqrt(n1*n2).
!&gt;
!&gt;  When SEP is small, small changes in T can cause large changes in
!&gt;  the invariant subspace. An approximate bound on the maximum angular
!&gt;  error in the computed right invariant subspace is
!&gt;
!&gt;                      EPS * norm(T) / SEP
!&gt; </pre> <h3>subroutine strsen (character job, character compq, logical, dimension( * ) select, integer n, real, dimension( ldt, * ) t, integer ldt, real, dimension( ldq, * ) q, integer ldq, real, dimension( * ) wr, real, dimension( * ) wi, integer m, real s, real sep, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer liwork, integer info)</h3>
<p><b>STRSEN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STRSEN reorders the real Schur factorization of a real matrix
!&gt; A = Q*T*Q**T, so that a selected cluster of eigenvalues appears in
!&gt; the leading diagonal blocks of the upper quasi-triangular matrix T,
!&gt; and the leading columns of Q form an orthonormal basis of the
!&gt; corresponding right invariant subspace.
!&gt;
!&gt; Optionally the routine computes the reciprocal condition numbers of
!&gt; the cluster of eigenvalues and/or the invariant subspace.
!&gt;
!&gt; T must be in Schur canonical form (as returned by SHSEQR), that is,
!&gt; block upper triangular with 1-by-1 and 2-by-2 diagonal blocks; each
!&gt; 2-by-2 diagonal block has its diagonal elements equal and its
!&gt; off-diagonal elements of opposite sign.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for the
!&gt;          cluster of eigenvalues (S) or the invariant subspace (SEP):
!&gt;          = 'N': none;
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for invariant subspace only (SEP);
!&gt;          = 'B': for both eigenvalues and invariant subspace (S and
!&gt;                 SEP).
!&gt; </pre>
<p><i>COMPQ</i></p>

<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'V': update the matrix Q of Schur vectors;
!&gt;          = 'N': do not update Q.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          SELECT specifies the eigenvalues in the selected cluster. To
!&gt;          select a real eigenvalue w(j), SELECT(j) must be set to
!&gt;          .TRUE.. To select a complex conjugate pair of eigenvalues
!&gt;          w(j) and w(j+1), corresponding to a 2-by-2 diagonal block,
!&gt;          either SELECT(j) or SELECT(j+1) or both must be set to
!&gt;          .TRUE.; a complex conjugate pair of eigenvalues must be
!&gt;          either both included in the cluster or both excluded.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is REAL array, dimension (LDT,N)
!&gt;          On entry, the upper quasi-triangular matrix T, in Schur
!&gt;          canonical form.
!&gt;          On exit, T is overwritten by the reordered matrix T, again in
!&gt;          Schur canonical form, with the selected eigenvalues in the
!&gt;          leading diagonal blocks.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is REAL array, dimension (LDQ,N)
!&gt;          On entry, if COMPQ = 'V', the matrix Q of Schur vectors.
!&gt;          On exit, if COMPQ = 'V', Q has been postmultiplied by the
!&gt;          orthogonal transformation matrix which reorders T; the
!&gt;          leading M columns of Q form an orthonormal basis for the
!&gt;          specified invariant subspace.
!&gt;          If COMPQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= 1; and if COMPQ = 'V', LDQ &gt;= N.
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is REAL array, dimension (N)
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is REAL array, dimension (N)
!&gt;
!&gt;          The real and imaginary parts, respectively, of the reordered
!&gt;          eigenvalues of T. The eigenvalues are stored in the same
!&gt;          order as on the diagonal of T, with WR(i) = T(i,i) and, if
!&gt;          T(i:i+1,i:i+1) is a 2-by-2 diagonal block, WI(i) &gt; 0 and
!&gt;          WI(i+1) = -WI(i). Note that if a complex eigenvalue is
!&gt;          sufficiently ill-conditioned, then its value may differ
!&gt;          significantly from its value before reordering.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the specified invariant subspace.
!&gt;          0 &lt; = M &lt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL
!&gt;          If JOB = 'E' or 'B', S is a lower bound on the reciprocal
!&gt;          condition number for the selected cluster of eigenvalues.
!&gt;          S cannot underestimate the true reciprocal condition number
!&gt;          by more than a factor of sqrt(N). If M = 0 or N, S = 1.
!&gt;          If JOB = 'N' or 'V', S is not referenced.
!&gt; </pre>
<p><i>SEP</i></p>

<pre>!&gt;          SEP is REAL
!&gt;          If JOB = 'V' or 'B', SEP is the estimated reciprocal
!&gt;          condition number of the specified invariant subspace. If
!&gt;          M = 0 or N, SEP = norm(T).
!&gt;          If JOB = 'N' or 'E', SEP is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If JOB = 'N', LWORK &gt;= max(1,N);
!&gt;          if JOB = 'E', LWORK &gt;= max(1,M*(N-M));
!&gt;          if JOB = 'V' or 'B', LWORK &gt;= max(1,2*M*(N-M)).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (MAX(1,LIWORK))
!&gt;          On exit, if INFO = 0, IWORK(1) returns the optimal LIWORK.
!&gt; </pre>
<p><i>LIWORK</i></p>

<pre>!&gt;          LIWORK is INTEGER
!&gt;          The dimension of the array IWORK.
!&gt;          If JOB = 'N' or 'E', LIWORK &gt;= 1;
!&gt;          if JOB = 'V' or 'B', LIWORK &gt;= max(1,M*(N-M)).
!&gt;
!&gt;          If LIWORK = -1, then a workspace query is assumed; the
!&gt;          routine only calculates the optimal size of the IWORK array,
!&gt;          returns this value as the first entry of the IWORK array, and
!&gt;          no error message related to LIWORK is issued by XERBLA.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: successful exit
!&gt;          &lt; 0: if INFO = -i, the i-th argument had an illegal value
!&gt;          = 1: reordering of T failed because some eigenvalues are too
!&gt;               close to separate (the problem is very ill-conditioned);
!&gt;               T may have been partially reordered, and WR and WI
!&gt;               contain the eigenvalues in the same order as in T; S and
!&gt;               SEP (if requested) are set to zero.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  STRSEN first collects the selected eigenvalues by computing an
!&gt;  orthogonal transformation Z to move them to the top left corner of T.
!&gt;  In other words, the selected eigenvalues are the eigenvalues of T11
!&gt;  in:
!&gt;
!&gt;          Z**T * T * Z = ( T11 T12 ) n1
!&gt;                         (  0  T22 ) n2
!&gt;                            n1  n2
!&gt;
!&gt;  where N = n1+n2 and Z**T means the transpose of Z. The first n1 columns
!&gt;  of Z span the specified invariant subspace of T.
!&gt;
!&gt;  If T has been obtained from the real Schur factorization of a matrix
!&gt;  A = Q*T*Q**T, then the reordered real Schur factorization of A is given
!&gt;  by A = (Q*Z)*(Z**T*T*Z)*(Q*Z)**T, and the first n1 columns of Q*Z span
!&gt;  the corresponding invariant subspace of A.
!&gt;
!&gt;  The reciprocal condition number of the average of the eigenvalues of
!&gt;  T11 may be returned in S. S lies between 0 (very badly conditioned)
!&gt;  and 1 (very well conditioned). It is computed as follows. First we
!&gt;  compute R so that
!&gt;
!&gt;                         P = ( I  R ) n1
!&gt;                             ( 0  0 ) n2
!&gt;                               n1 n2
!&gt;
!&gt;  is the projector on the invariant subspace associated with T11.
!&gt;  R is the solution of the Sylvester equation:
!&gt;
!&gt;                        T11*R - R*T22 = T12.
!&gt;
!&gt;  Let F-norm(M) denote the Frobenius-norm of M and 2-norm(M) denote
!&gt;  the two-norm of M. Then S is computed as the lower bound
!&gt;
!&gt;                      (1 + F-norm(R)**2)**(-1/2)
!&gt;
!&gt;  on the reciprocal of 2-norm(P), the true reciprocal condition number.
!&gt;  S cannot underestimate 1 / 2-norm(P) by more than a factor of
!&gt;  sqrt(N).
!&gt;
!&gt;  An approximate error bound for the computed average of the
!&gt;  eigenvalues of T11 is
!&gt;
!&gt;                         EPS * norm(T) / S
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal condition number of the right invariant subspace
!&gt;  spanned by the first n1 columns of Z (or of Q*Z) is returned in SEP.
!&gt;  SEP is defined as the separation of T11 and T22:
!&gt;
!&gt;                     sep( T11, T22 ) = sigma-min( C )
!&gt;
!&gt;  where sigma-min(C) is the smallest singular value of the
!&gt;  n1*n2-by-n1*n2 matrix
!&gt;
!&gt;     C  = kprod( I(n2), T11 ) - kprod( transpose(T22), I(n1) )
!&gt;
!&gt;  I(m) is an m by m identity matrix, and kprod denotes the Kronecker
!&gt;  product. We estimate sigma-min(C) by the reciprocal of an estimate of
!&gt;  the 1-norm of inverse(C). The true reciprocal 1-norm of inverse(C)
!&gt;  cannot differ from sigma-min(C) by more than a factor of sqrt(n1*n2).
!&gt;
!&gt;  When SEP is small, small changes in T can cause large changes in
!&gt;  the invariant subspace. An approximate bound on the maximum angular
!&gt;  error in the computed right invariant subspace is
!&gt;
!&gt;                      EPS * norm(T) / SEP
!&gt; </pre> <h3>subroutine ztrsen (character job, character compq, logical, dimension( * ) select, integer n, complex*16, dimension( ldt, * ) t, integer ldt, complex*16, dimension( ldq, * ) q, integer ldq, complex*16, dimension( * ) w, integer m, double precision s, double precision sep, complex*16, dimension( * ) work, integer lwork, integer info)</h3>
<p><b>ZTRSEN</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTRSEN reorders the Schur factorization of a complex matrix
!&gt; A = Q*T*Q**H, so that a selected cluster of eigenvalues appears in
!&gt; the leading positions on the diagonal of the upper triangular matrix
!&gt; T, and the leading columns of Q form an orthonormal basis of the
!&gt; corresponding right invariant subspace.
!&gt;
!&gt; Optionally the routine computes the reciprocal condition numbers of
!&gt; the cluster of eigenvalues and/or the invariant subspace.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for the
!&gt;          cluster of eigenvalues (S) or the invariant subspace (SEP):
!&gt;          = 'N': none;
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for invariant subspace only (SEP);
!&gt;          = 'B': for both eigenvalues and invariant subspace (S and
!&gt;                 SEP).
!&gt; </pre>
<p><i>COMPQ</i></p>

<pre>!&gt;          COMPQ is CHARACTER*1
!&gt;          = 'V': update the matrix Q of Schur vectors;
!&gt;          = 'N': do not update Q.
!&gt; </pre>
<p><i>SELECT</i></p>

<pre>!&gt;          SELECT is LOGICAL array, dimension (N)
!&gt;          SELECT specifies the eigenvalues in the selected cluster. To
!&gt;          select the j-th eigenvalue, SELECT(j) must be set to .TRUE..
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the matrix T. N &gt;= 0.
!&gt; </pre>
<p><i>T</i></p>

<pre>!&gt;          T is COMPLEX*16 array, dimension (LDT,N)
!&gt;          On entry, the upper triangular matrix T.
!&gt;          On exit, T is overwritten by the reordered matrix T, with the
!&gt;          selected eigenvalues as the leading diagonal elements.
!&gt; </pre>
<p><i>LDT</i></p>

<pre>!&gt;          LDT is INTEGER
!&gt;          The leading dimension of the array T. LDT &gt;= max(1,N).
!&gt; </pre>
<p><i>Q</i></p>

<pre>!&gt;          Q is COMPLEX*16 array, dimension (LDQ,N)
!&gt;          On entry, if COMPQ = 'V', the matrix Q of Schur vectors.
!&gt;          On exit, if COMPQ = 'V', Q has been postmultiplied by the
!&gt;          unitary transformation matrix which reorders T; the leading M
!&gt;          columns of Q form an orthonormal basis for the specified
!&gt;          invariant subspace.
!&gt;          If COMPQ = 'N', Q is not referenced.
!&gt; </pre>
<p><i>LDQ</i></p>

<pre>!&gt;          LDQ is INTEGER
!&gt;          The leading dimension of the array Q.
!&gt;          LDQ &gt;= 1; and if COMPQ = 'V', LDQ &gt;= N.
!&gt; </pre>
<p><i>W</i></p>

<pre>!&gt;          W is COMPLEX*16 array, dimension (N)
!&gt;          The reordered eigenvalues of T, in the same order as they
!&gt;          appear on the diagonal of T.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The dimension of the specified invariant subspace.
!&gt;          0 &lt;= M &lt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION
!&gt;          If JOB = 'E' or 'B', S is a lower bound on the reciprocal
!&gt;          condition number for the selected cluster of eigenvalues.
!&gt;          S cannot underestimate the true reciprocal condition number
!&gt;          by more than a factor of sqrt(N). If M = 0 or N, S = 1.
!&gt;          If JOB = 'N' or 'V', S is not referenced.
!&gt; </pre>
<p><i>SEP</i></p>

<pre>!&gt;          SEP is DOUBLE PRECISION
!&gt;          If JOB = 'V' or 'B', SEP is the estimated reciprocal
!&gt;          condition number of the specified invariant subspace. If
!&gt;          M = 0 or N, SEP = norm(T).
!&gt;          If JOB = 'N' or 'E', SEP is not referenced.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK.
!&gt;          If JOB = 'N', LWORK &gt;= 1;
!&gt;          if JOB = 'E', LWORK = max(1,M*(N-M));
!&gt;          if JOB = 'V' or 'B', LWORK &gt;= max(1,2*M*(N-M)).
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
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
!&gt;  ZTRSEN first collects the selected eigenvalues by computing a unitary
!&gt;  transformation Z to move them to the top left corner of T. In other
!&gt;  words, the selected eigenvalues are the eigenvalues of T11 in:
!&gt;
!&gt;          Z**H * T * Z = ( T11 T12 ) n1
!&gt;                         (  0  T22 ) n2
!&gt;                            n1  n2
!&gt;
!&gt;  where N = n1+n2. The first
!&gt;  n1 columns of Z span the specified invariant subspace of T.
!&gt;
!&gt;  If T has been obtained from the Schur factorization of a matrix
!&gt;  A = Q*T*Q**H, then the reordered Schur factorization of A is given by
!&gt;  A = (Q*Z)*(Z**H*T*Z)*(Q*Z)**H, and the first n1 columns of Q*Z span the
!&gt;  corresponding invariant subspace of A.
!&gt;
!&gt;  The reciprocal condition number of the average of the eigenvalues of
!&gt;  T11 may be returned in S. S lies between 0 (very badly conditioned)
!&gt;  and 1 (very well conditioned). It is computed as follows. First we
!&gt;  compute R so that
!&gt;
!&gt;                         P = ( I  R ) n1
!&gt;                             ( 0  0 ) n2
!&gt;                               n1 n2
!&gt;
!&gt;  is the projector on the invariant subspace associated with T11.
!&gt;  R is the solution of the Sylvester equation:
!&gt;
!&gt;                        T11*R - R*T22 = T12.
!&gt;
!&gt;  Let F-norm(M) denote the Frobenius-norm of M and 2-norm(M) denote
!&gt;  the two-norm of M. Then S is computed as the lower bound
!&gt;
!&gt;                      (1 + F-norm(R)**2)**(-1/2)
!&gt;
!&gt;  on the reciprocal of 2-norm(P), the true reciprocal condition number.
!&gt;  S cannot underestimate 1 / 2-norm(P) by more than a factor of
!&gt;  sqrt(N).
!&gt;
!&gt;  An approximate error bound for the computed average of the
!&gt;  eigenvalues of T11 is
!&gt;
!&gt;                         EPS * norm(T) / S
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal condition number of the right invariant subspace
!&gt;  spanned by the first n1 columns of Z (or of Q*Z) is returned in SEP.
!&gt;  SEP is defined as the separation of T11 and T22:
!&gt;
!&gt;                     sep( T11, T22 ) = sigma-min( C )
!&gt;
!&gt;  where sigma-min(C) is the smallest singular value of the
!&gt;  n1*n2-by-n1*n2 matrix
!&gt;
!&gt;     C  = kprod( I(n2), T11 ) - kprod( transpose(T22), I(n1) )
!&gt;
!&gt;  I(m) is an m by m identity matrix, and kprod denotes the Kronecker
!&gt;  product. We estimate sigma-min(C) by the reciprocal of an estimate of
!&gt;  the 1-norm of inverse(C). The true reciprocal 1-norm of inverse(C)
!&gt;  cannot differ from sigma-min(C) by more than a factor of sqrt(n1*n2).
!&gt;
!&gt;  When SEP is small, small changes in T can cause large changes in
!&gt;  the invariant subspace. An approximate bound on the maximum angular
!&gt;  error in the computed right invariant subspace is
!&gt;
!&gt;                      EPS * norm(T) / SEP
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
