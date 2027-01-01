---
title: "tgsna(3)"
name: "tgsna"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tgsna/"
description: "tgsna – tgsna: reciprocal cond est"
---

<p>tgsna – tgsna: reciprocal cond est</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine ctgsna (job, howmny, select, n, a, lda, b, ldb, vl, ldvl, vr, ldvr, s, dif, mm, m, work, lwork, iwork, info) CTGSNA subroutine dtgsna (job, howmny, select, n, a, lda, b, ldb, vl, ldvl, vr, ldvr, s, dif, mm, m, work, lwork, iwork, info) DTGSNA subroutine stgsna (job, howmny, select, n, a, lda, b, ldb, vl, ldvl, vr, ldvr, s, dif, mm, m, work, lwork, iwork, info) STGSNA subroutine ztgsna (job, howmny, select, n, a, lda, b, ldb, vl, ldvl, vr, ldvr, s, dif, mm, m, work, lwork, iwork, info) ZTGSNA</p> <h2>Function Documentation</h2> <h3>subroutine ctgsna (character job, character howmny, logical, dimension( * ) select, integer n, complex, dimension( lda, * ) a, integer lda, complex, dimension( ldb, * ) b, integer ldb, complex, dimension( ldvl, * ) vl, integer ldvl, complex, dimension( ldvr, * ) vr, integer ldvr, real, dimension( * ) s, real, dimension( * ) dif, integer mm, integer m, complex, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>CTGSNA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CTGSNA estimates reciprocal condition numbers for specified
!&gt; eigenvalues and/or eigenvectors of a matrix pair (A, B).
!&gt;
!&gt; (A, B) must be in generalized Schur canonical form, that is, A and
!&gt; B are both upper triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for
!&gt;          eigenvalues (S) or eigenvectors (DIF):
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for eigenvectors only (DIF);
!&gt;          = 'B': for both eigenvalues and eigenvectors (S and DIF).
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
!&gt;          for the corresponding j-th eigenvalue and/or eigenvector,
!&gt;          SELECT(j) must be set to .TRUE..
!&gt;          If HOWMNY = 'A', SELECT is not referenced.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the square matrix pair (A, B). N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX array, dimension (LDA,N)
!&gt;          The upper triangular matrix A in the pair (A,B).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX array, dimension (LDB,N)
!&gt;          The upper triangular matrix B in the pair (A, B).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX array, dimension (LDVL,M)
!&gt;          IF JOB = 'E' or 'B', VL must contain left eigenvectors of
!&gt;          (A, B), corresponding to the eigenpairs specified by HOWMNY
!&gt;          and SELECT.  The eigenvectors must be stored in consecutive
!&gt;          columns of VL, as returned by CTGEVC.
!&gt;          If JOB = 'V', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL. LDVL &gt;= 1; and
!&gt;          If JOB = 'E' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX array, dimension (LDVR,M)
!&gt;          IF JOB = 'E' or 'B', VR must contain right eigenvectors of
!&gt;          (A, B), corresponding to the eigenpairs specified by HOWMNY
!&gt;          and SELECT.  The eigenvectors must be stored in consecutive
!&gt;          columns of VR, as returned by CTGEVC.
!&gt;          If JOB = 'V', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR. LDVR &gt;= 1;
!&gt;          If JOB = 'E' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (MM)
!&gt;          If JOB = 'E' or 'B', the reciprocal condition numbers of the
!&gt;          selected eigenvalues, stored in consecutive elements of the
!&gt;          array.
!&gt;          If JOB = 'V', S is not referenced.
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is REAL array, dimension (MM)
!&gt;          If JOB = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the selected eigenvectors, stored in consecutive
!&gt;          elements of the array.
!&gt;          If the eigenvalues cannot be reordered to compute DIF(j),
!&gt;          DIF(j) is set to 0; this can only occur when the true value
!&gt;          would be very small anyway.
!&gt;          For each eigenvalue/vector specified by SELECT, DIF stores
!&gt;          a Frobenius norm-based estimate of Difl.
!&gt;          If JOB = 'E', DIF is not referenced.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of elements in the arrays S and DIF. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of elements of the arrays S and DIF used to store
!&gt;          the specified condition numbers; for each selected eigenvalue
!&gt;          one element is used. If HOWMNY = 'A', M is set to N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N).
!&gt;          If JOB = 'V' or 'B', LWORK &gt;= max(1,2*N*N).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N+2)
!&gt;          If JOB = 'E', IWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: Successful exit
!&gt;          &lt; 0: If INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The reciprocal of the condition number of the i-th generalized
!&gt;  eigenvalue w = (a, b) is defined as
!&gt;
!&gt;          S(I) = (|v**HAu|**2 + |v**HBu|**2)**(1/2) / (norm(u)*norm(v))
!&gt;
!&gt;  where u and v are the right and left eigenvectors of (A, B)
!&gt;  corresponding to w; |z| denotes the absolute value of the complex
!&gt;  number, and norm(u) denotes the 2-norm of the vector u. The pair
!&gt;  (a, b) corresponds to an eigenvalue w = a/b (= v**HAu/v**HBu) of the
!&gt;  matrix pair (A, B). If both a and b equal zero, then (A,B) is
!&gt;  singular and S(I) = -1 is returned.
!&gt;
!&gt;  An approximate error bound on the chordal distance between the i-th
!&gt;  computed generalized eigenvalue w and the corresponding exact
!&gt;  eigenvalue lambda is
!&gt;
!&gt;          chord(w, lambda) &lt;=   EPS * norm(A, B) / S(I),
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal of the condition number of the right eigenvector u
!&gt;  and left eigenvector v corresponding to the generalized eigenvalue w
!&gt;  is defined as follows. Suppose
!&gt;
!&gt;                   (A, B) = ( a   *  ) ( b  *  )  1
!&gt;                            ( 0  A22 ),( 0 B22 )  n-1
!&gt;                              1  n-1     1 n-1
!&gt;
!&gt;  Then the reciprocal condition number DIF(I) is
!&gt;
!&gt;          Difl[(a, b), (A22, B22)]  = sigma-min( Zl )
!&gt;
!&gt;  where sigma-min(Zl) denotes the smallest singular value of
!&gt;
!&gt;         Zl = [ kron(a, In-1) -kron(1, A22) ]
!&gt;              [ kron(b, In-1) -kron(1, B22) ].
!&gt;
!&gt;  Here In-1 is the identity matrix of size n-1 and X**H is the conjugate
!&gt;  transpose of X. kron(X, Y) is the Kronecker product between the
!&gt;  matrices X and Y.
!&gt;
!&gt;  We approximate the smallest singular value of Zl with an upper
!&gt;  bound. This is done by CLATDF.
!&gt;
!&gt;  An approximate error bound for a computed eigenvector VL(i) or
!&gt;  VR(i) is given by
!&gt;
!&gt;                      EPS * norm(A, B) / DIF(i).
!&gt;
!&gt;  See ref. [2-3] for more details and further references.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;  [1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the
!&gt;      Generalized Real Schur Form of a Regular Matrix Pair (A, B), in
!&gt;      M.S. Moonen et al (eds), Linear Algebra for Large Scale and
!&gt;      Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
!&gt;
!&gt;  [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified
!&gt;      Eigenvalues of a Regular Matrix Pair (A, B) and Condition
!&gt;      Estimation: Theory, Algorithms and Software, Report
!&gt;      UMINF - 94.04, Department of Computing Science, Umea University,
!&gt;      S-901 87 Umea, Sweden, 1994. Also as LAPACK Working Note 87.
!&gt;      To appear in Numerical Algorithms, 1996.
!&gt;
!&gt;  [3] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software
!&gt;      for Solving the Generalized Sylvester Equation and Estimating the
!&gt;      Separation between Regular Matrix Pairs, Report UMINF - 93.23,
!&gt;      Department of Computing Science, Umea University, S-901 87 Umea,
!&gt;      Sweden, December 1993, Revised April 1994, Also as LAPACK Working
!&gt;      Note 75.
!&gt;      To appear in ACM Trans. on Math. Software, Vol 22, No 1, 1996.
!&gt; </pre> <h3>subroutine dtgsna (character job, character howmny, logical, dimension( * ) select, integer n, double precision, dimension( lda, * ) a, integer lda, double precision, dimension( ldb, * ) b, integer ldb, double precision, dimension( ldvl, * ) vl, integer ldvl, double precision, dimension( ldvr, * ) vr, integer ldvr, double precision, dimension( * ) s, double precision, dimension( * ) dif, integer mm, integer m, double precision, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>DTGSNA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DTGSNA estimates reciprocal condition numbers for specified
!&gt; eigenvalues and/or eigenvectors of a matrix pair (A, B) in
!&gt; generalized real Schur canonical form (or of any matrix pair
!&gt; (Q*A*Z**T, Q*B*Z**T) with orthogonal matrices Q and Z, where
!&gt; Z**T denotes the transpose of Z.
!&gt;
!&gt; (A, B) must be in generalized real Schur form (as returned by DGGES),
!&gt; i.e. A is block upper triangular with 1-by-1 and 2-by-2 diagonal
!&gt; blocks. B is upper triangular.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for
!&gt;          eigenvalues (S) or eigenvectors (DIF):
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for eigenvectors only (DIF);
!&gt;          = 'B': for both eigenvalues and eigenvectors (S and DIF).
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
!&gt;          The order of the square matrix pair (A, B). N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,N)
!&gt;          The upper quasi-triangular matrix A in the pair (A,B).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,N)
!&gt;          The upper triangular matrix B in the pair (A,B).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is DOUBLE PRECISION array, dimension (LDVL,M)
!&gt;          If JOB = 'E' or 'B', VL must contain left eigenvectors of
!&gt;          (A, B), corresponding to the eigenpairs specified by HOWMNY
!&gt;          and SELECT. The eigenvectors must be stored in consecutive
!&gt;          columns of VL, as returned by DTGEVC.
!&gt;          If JOB = 'V', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL. LDVL &gt;= 1.
!&gt;          If JOB = 'E' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is DOUBLE PRECISION array, dimension (LDVR,M)
!&gt;          If JOB = 'E' or 'B', VR must contain right eigenvectors of
!&gt;          (A, B), corresponding to the eigenpairs specified by HOWMNY
!&gt;          and SELECT. The eigenvectors must be stored in consecutive
!&gt;          columns ov VR, as returned by DTGEVC.
!&gt;          If JOB = 'V', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR. LDVR &gt;= 1.
!&gt;          If JOB = 'E' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (MM)
!&gt;          If JOB = 'E' or 'B', the reciprocal condition numbers of the
!&gt;          selected eigenvalues, stored in consecutive elements of the
!&gt;          array. For a complex conjugate pair of eigenvalues two
!&gt;          consecutive elements of S are set to the same value. Thus
!&gt;          S(j), DIF(j), and the j-th columns of VL and VR all
!&gt;          correspond to the same eigenpair (but not in general the
!&gt;          j-th eigenpair, unless all eigenpairs are selected).
!&gt;          If JOB = 'V', S is not referenced.
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is DOUBLE PRECISION array, dimension (MM)
!&gt;          If JOB = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the selected eigenvectors, stored in consecutive
!&gt;          elements of the array. For a complex eigenvector two
!&gt;          consecutive elements of DIF are set to the same value. If
!&gt;          the eigenvalues cannot be reordered to compute DIF(j), DIF(j)
!&gt;          is set to 0; this can only occur when the true value would be
!&gt;          very small anyway.
!&gt;          If JOB = 'E', DIF is not referenced.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of elements in the arrays S and DIF. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of elements of the arrays S and DIF used to store
!&gt;          the specified condition numbers; for each selected real
!&gt;          eigenvalue one element is used, and for each selected complex
!&gt;          conjugate pair of eigenvalues, two elements are used.
!&gt;          If HOWMNY = 'A', M is set to N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is DOUBLE PRECISION array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N).
!&gt;          If JOB = 'V' or 'B' LWORK &gt;= 2*N*(N+2)+16.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N + 6)
!&gt;          If JOB = 'E', IWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          =0: Successful exit
!&gt;          &lt;0: If INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The reciprocal of the condition number of a generalized eigenvalue
!&gt;  w = (a, b) is defined as
!&gt;
!&gt;       S(w) = (|u**TAv|**2 + |u**TBv|**2)**(1/2) / (norm(u)*norm(v))
!&gt;
!&gt;  where u and v are the left and right eigenvectors of (A, B)
!&gt;  corresponding to w; |z| denotes the absolute value of the complex
!&gt;  number, and norm(u) denotes the 2-norm of the vector u.
!&gt;  The pair (a, b) corresponds to an eigenvalue w = a/b (= u**TAv/u**TBv)
!&gt;  of the matrix pair (A, B). If both a and b equal zero, then (A B) is
!&gt;  singular and S(I) = -1 is returned.
!&gt;
!&gt;  An approximate error bound on the chordal distance between the i-th
!&gt;  computed generalized eigenvalue w and the corresponding exact
!&gt;  eigenvalue lambda is
!&gt;
!&gt;       chord(w, lambda) &lt;= EPS * norm(A, B) / S(I)
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal of the condition number DIF(i) of right eigenvector u
!&gt;  and left eigenvector v corresponding to the generalized eigenvalue w
!&gt;  is defined as follows:
!&gt;
!&gt;  a) If the i-th eigenvalue w = (a,b) is real
!&gt;
!&gt;     Suppose U and V are orthogonal transformations such that
!&gt;
!&gt;              U**T*(A, B)*V  = (S, T) = ( a   *  ) ( b  *  )  1
!&gt;                                        ( 0  S22 ),( 0 T22 )  n-1
!&gt;                                          1  n-1     1 n-1
!&gt;
!&gt;     Then the reciprocal condition number DIF(i) is
!&gt;
!&gt;                Difl((a, b), (S22, T22)) = sigma-min( Zl ),
!&gt;
!&gt;     where sigma-min(Zl) denotes the smallest singular value of the
!&gt;     2(n-1)-by-2(n-1) matrix
!&gt;
!&gt;         Zl = [ kron(a, In-1)  -kron(1, S22) ]
!&gt;              [ kron(b, In-1)  -kron(1, T22) ] .
!&gt;
!&gt;     Here In-1 is the identity matrix of size n-1. kron(X, Y) is the
!&gt;     Kronecker product between the matrices X and Y.
!&gt;
!&gt;     Note that if the default method for computing DIF(i) is wanted
!&gt;     (see DLATDF), then the parameter DIFDRI (see below) should be
!&gt;     changed from 3 to 4 (routine DLATDF(IJOB = 2 will be used)).
!&gt;     See DTGSYL for more details.
!&gt;
!&gt;  b) If the i-th and (i+1)-th eigenvalues are complex conjugate pair,
!&gt;
!&gt;     Suppose U and V are orthogonal transformations such that
!&gt;
!&gt;              U**T*(A, B)*V = (S, T) = ( S11  *   ) ( T11  *  )  2
!&gt;                                       ( 0    S22 ),( 0    T22) n-2
!&gt;                                         2    n-2     2    n-2
!&gt;
!&gt;     and (S11, T11) corresponds to the complex conjugate eigenvalue
!&gt;     pair (w, conjg(w)). There exist unitary matrices U1 and V1 such
!&gt;     that
!&gt;
!&gt;       U1**T*S11*V1 = ( s11 s12 ) and U1**T*T11*V1 = ( t11 t12 )
!&gt;                      (  0  s22 )                    (  0  t22 )
!&gt;
!&gt;     where the generalized eigenvalues w = s11/t11 and
!&gt;     conjg(w) = s22/t22.
!&gt;
!&gt;     Then the reciprocal condition number DIF(i) is bounded by
!&gt;
!&gt;         min( d1, max( 1, |real(s11)/real(s22)| )*d2 )
!&gt;
!&gt;     where, d1 = Difl((s11, t11), (s22, t22)) = sigma-min(Z1), where
!&gt;     Z1 is the complex 2-by-2 matrix
!&gt;
!&gt;              Z1 =  [ s11  -s22 ]
!&gt;                    [ t11  -t22 ],
!&gt;
!&gt;     This is done by computing (using real arithmetic) the
!&gt;     roots of the characteristical polynomial det(Z1**T * Z1 - lambda I),
!&gt;     where Z1**T denotes the transpose of Z1 and det(X) denotes
!&gt;     the determinant of X.
!&gt;
!&gt;     and d2 is an upper bound on Difl((S11, T11), (S22, T22)), i.e. an
!&gt;     upper bound on sigma-min(Z2), where Z2 is (2n-2)-by-(2n-2)
!&gt;
!&gt;              Z2 = [ kron(S11**T, In-2)  -kron(I2, S22) ]
!&gt;                   [ kron(T11**T, In-2)  -kron(I2, T22) ]
!&gt;
!&gt;     Note that if the default method for computing DIF is wanted (see
!&gt;     DLATDF), then the parameter DIFDRI (see below) should be changed
!&gt;     from 3 to 4 (routine DLATDF(IJOB = 2 will be used)). See DTGSYL
!&gt;     for more details.
!&gt;
!&gt;  For each eigenvalue/vector specified by SELECT, DIF stores a
!&gt;  Frobenius norm-based estimate of Difl.
!&gt;
!&gt;  An approximate error bound for the i-th computed eigenvector VL(i) or
!&gt;  VR(i) is given by
!&gt;
!&gt;             EPS * norm(A, B) / DIF(i).
!&gt;
!&gt;  See ref. [2-3] for more details and further references.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;  [1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the
!&gt;      Generalized Real Schur Form of a Regular Matrix Pair (A, B), in
!&gt;      M.S. Moonen et al (eds), Linear Algebra for Large Scale and
!&gt;      Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
!&gt;
!&gt;  [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified
!&gt;      Eigenvalues of a Regular Matrix Pair (A, B) and Condition
!&gt;      Estimation: Theory, Algorithms and Software,
!&gt;      Report UMINF - 94.04, Department of Computing Science, Umea
!&gt;      University, S-901 87 Umea, Sweden, 1994. Also as LAPACK Working
!&gt;      Note 87. To appear in Numerical Algorithms, 1996.
!&gt;
!&gt;  [3] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software
!&gt;      for Solving the Generalized Sylvester Equation and Estimating the
!&gt;      Separation between Regular Matrix Pairs, Report UMINF - 93.23,
!&gt;      Department of Computing Science, Umea University, S-901 87 Umea,
!&gt;      Sweden, December 1993, Revised April 1994, Also as LAPACK Working
!&gt;      Note 75.  To appear in ACM Trans. on Math. Software, Vol 22,
!&gt;      No 1, 1996.
!&gt; </pre> <h3>subroutine stgsna (character job, character howmny, logical, dimension( * ) select, integer n, real, dimension( lda, * ) a, integer lda, real, dimension( ldb, * ) b, integer ldb, real, dimension( ldvl, * ) vl, integer ldvl, real, dimension( ldvr, * ) vr, integer ldvr, real, dimension( * ) s, real, dimension( * ) dif, integer mm, integer m, real, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>STGSNA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; STGSNA estimates reciprocal condition numbers for specified
!&gt; eigenvalues and/or eigenvectors of a matrix pair (A, B) in
!&gt; generalized real Schur canonical form (or of any matrix pair
!&gt; (Q*A*Z**T, Q*B*Z**T) with orthogonal matrices Q and Z, where
!&gt; Z**T denotes the transpose of Z.
!&gt;
!&gt; (A, B) must be in generalized real Schur form (as returned by SGGES),
!&gt; i.e. A is block upper triangular with 1-by-1 and 2-by-2 diagonal
!&gt; blocks. B is upper triangular.
!&gt;
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for
!&gt;          eigenvalues (S) or eigenvectors (DIF):
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for eigenvectors only (DIF);
!&gt;          = 'B': for both eigenvalues and eigenvectors (S and DIF).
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
!&gt;          The order of the square matrix pair (A, B). N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,N)
!&gt;          The upper quasi-triangular matrix A in the pair (A,B).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,N)
!&gt;          The upper triangular matrix B in the pair (A,B).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is REAL array, dimension (LDVL,M)
!&gt;          If JOB = 'E' or 'B', VL must contain left eigenvectors of
!&gt;          (A, B), corresponding to the eigenpairs specified by HOWMNY
!&gt;          and SELECT. The eigenvectors must be stored in consecutive
!&gt;          columns of VL, as returned by STGEVC.
!&gt;          If JOB = 'V', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL. LDVL &gt;= 1.
!&gt;          If JOB = 'E' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is REAL array, dimension (LDVR,M)
!&gt;          If JOB = 'E' or 'B', VR must contain right eigenvectors of
!&gt;          (A, B), corresponding to the eigenpairs specified by HOWMNY
!&gt;          and SELECT. The eigenvectors must be stored in consecutive
!&gt;          columns ov VR, as returned by STGEVC.
!&gt;          If JOB = 'V', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR. LDVR &gt;= 1.
!&gt;          If JOB = 'E' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is REAL array, dimension (MM)
!&gt;          If JOB = 'E' or 'B', the reciprocal condition numbers of the
!&gt;          selected eigenvalues, stored in consecutive elements of the
!&gt;          array. For a complex conjugate pair of eigenvalues two
!&gt;          consecutive elements of S are set to the same value. Thus
!&gt;          S(j), DIF(j), and the j-th columns of VL and VR all
!&gt;          correspond to the same eigenpair (but not in general the
!&gt;          j-th eigenpair, unless all eigenpairs are selected).
!&gt;          If JOB = 'V', S is not referenced.
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is REAL array, dimension (MM)
!&gt;          If JOB = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the selected eigenvectors, stored in consecutive
!&gt;          elements of the array. For a complex eigenvector two
!&gt;          consecutive elements of DIF are set to the same value. If
!&gt;          the eigenvalues cannot be reordered to compute DIF(j), DIF(j)
!&gt;          is set to 0; this can only occur when the true value would be
!&gt;          very small anyway.
!&gt;          If JOB = 'E', DIF is not referenced.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of elements in the arrays S and DIF. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of elements of the arrays S and DIF used to store
!&gt;          the specified condition numbers; for each selected real
!&gt;          eigenvalue one element is used, and for each selected complex
!&gt;          conjugate pair of eigenvalues, two elements are used.
!&gt;          If HOWMNY = 'A', M is set to N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is REAL array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N).
!&gt;          If JOB = 'V' or 'B' LWORK &gt;= 2*N*(N+2)+16.
!&gt;
!&gt;          If LWORK = -1, then a workspace query is assumed; the routine
!&gt;          only calculates the optimal size of the WORK array, returns
!&gt;          this value as the first entry of the WORK array, and no error
!&gt;          message related to LWORK is issued by XERBLA.
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N + 6)
!&gt;          If JOB = 'E', IWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          =0: Successful exit
!&gt;          &lt;0: If INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The reciprocal of the condition number of a generalized eigenvalue
!&gt;  w = (a, b) is defined as
!&gt;
!&gt;       S(w) = (|u**TAv|**2 + |u**TBv|**2)**(1/2) / (norm(u)*norm(v))
!&gt;
!&gt;  where u and v are the left and right eigenvectors of (A, B)
!&gt;  corresponding to w; |z| denotes the absolute value of the complex
!&gt;  number, and norm(u) denotes the 2-norm of the vector u.
!&gt;  The pair (a, b) corresponds to an eigenvalue w = a/b (= u**TAv/u**TBv)
!&gt;  of the matrix pair (A, B). If both a and b equal zero, then (A B) is
!&gt;  singular and S(I) = -1 is returned.
!&gt;
!&gt;  An approximate error bound on the chordal distance between the i-th
!&gt;  computed generalized eigenvalue w and the corresponding exact
!&gt;  eigenvalue lambda is
!&gt;
!&gt;       chord(w, lambda) &lt;= EPS * norm(A, B) / S(I)
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal of the condition number DIF(i) of right eigenvector u
!&gt;  and left eigenvector v corresponding to the generalized eigenvalue w
!&gt;  is defined as follows:
!&gt;
!&gt;  a) If the i-th eigenvalue w = (a,b) is real
!&gt;
!&gt;     Suppose U and V are orthogonal transformations such that
!&gt;
!&gt;              U**T*(A, B)*V  = (S, T) = ( a   *  ) ( b  *  )  1
!&gt;                                        ( 0  S22 ),( 0 T22 )  n-1
!&gt;                                          1  n-1     1 n-1
!&gt;
!&gt;     Then the reciprocal condition number DIF(i) is
!&gt;
!&gt;                Difl((a, b), (S22, T22)) = sigma-min( Zl ),
!&gt;
!&gt;     where sigma-min(Zl) denotes the smallest singular value of the
!&gt;     2(n-1)-by-2(n-1) matrix
!&gt;
!&gt;         Zl = [ kron(a, In-1)  -kron(1, S22) ]
!&gt;              [ kron(b, In-1)  -kron(1, T22) ] .
!&gt;
!&gt;     Here In-1 is the identity matrix of size n-1. kron(X, Y) is the
!&gt;     Kronecker product between the matrices X and Y.
!&gt;
!&gt;     Note that if the default method for computing DIF(i) is wanted
!&gt;     (see SLATDF), then the parameter DIFDRI (see below) should be
!&gt;     changed from 3 to 4 (routine SLATDF(IJOB = 2 will be used)).
!&gt;     See STGSYL for more details.
!&gt;
!&gt;  b) If the i-th and (i+1)-th eigenvalues are complex conjugate pair,
!&gt;
!&gt;     Suppose U and V are orthogonal transformations such that
!&gt;
!&gt;              U**T*(A, B)*V = (S, T) = ( S11  *   ) ( T11  *  )  2
!&gt;                                       ( 0    S22 ),( 0    T22) n-2
!&gt;                                         2    n-2     2    n-2
!&gt;
!&gt;     and (S11, T11) corresponds to the complex conjugate eigenvalue
!&gt;     pair (w, conjg(w)). There exist unitary matrices U1 and V1 such
!&gt;     that
!&gt;
!&gt;       U1**T*S11*V1 = ( s11 s12 ) and U1**T*T11*V1 = ( t11 t12 )
!&gt;                      (  0  s22 )                    (  0  t22 )
!&gt;
!&gt;     where the generalized eigenvalues w = s11/t11 and
!&gt;     conjg(w) = s22/t22.
!&gt;
!&gt;     Then the reciprocal condition number DIF(i) is bounded by
!&gt;
!&gt;         min( d1, max( 1, |real(s11)/real(s22)| )*d2 )
!&gt;
!&gt;     where, d1 = Difl((s11, t11), (s22, t22)) = sigma-min(Z1), where
!&gt;     Z1 is the complex 2-by-2 matrix
!&gt;
!&gt;              Z1 =  [ s11  -s22 ]
!&gt;                    [ t11  -t22 ],
!&gt;
!&gt;     This is done by computing (using real arithmetic) the
!&gt;     roots of the characteristical polynomial det(Z1**T * Z1 - lambda I),
!&gt;     where Z1**T denotes the transpose of Z1 and det(X) denotes
!&gt;     the determinant of X.
!&gt;
!&gt;     and d2 is an upper bound on Difl((S11, T11), (S22, T22)), i.e. an
!&gt;     upper bound on sigma-min(Z2), where Z2 is (2n-2)-by-(2n-2)
!&gt;
!&gt;              Z2 = [ kron(S11**T, In-2)  -kron(I2, S22) ]
!&gt;                   [ kron(T11**T, In-2)  -kron(I2, T22) ]
!&gt;
!&gt;     Note that if the default method for computing DIF is wanted (see
!&gt;     SLATDF), then the parameter DIFDRI (see below) should be changed
!&gt;     from 3 to 4 (routine SLATDF(IJOB = 2 will be used)). See STGSYL
!&gt;     for more details.
!&gt;
!&gt;  For each eigenvalue/vector specified by SELECT, DIF stores a
!&gt;  Frobenius norm-based estimate of Difl.
!&gt;
!&gt;  An approximate error bound for the i-th computed eigenvector VL(i) or
!&gt;  VR(i) is given by
!&gt;
!&gt;             EPS * norm(A, B) / DIF(i).
!&gt;
!&gt;  See ref. [2-3] for more details and further references.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;  [1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the
!&gt;      Generalized Real Schur Form of a Regular Matrix Pair (A, B), in
!&gt;      M.S. Moonen et al (eds), Linear Algebra for Large Scale and
!&gt;      Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
!&gt;
!&gt;  [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified
!&gt;      Eigenvalues of a Regular Matrix Pair (A, B) and Condition
!&gt;      Estimation: Theory, Algorithms and Software,
!&gt;      Report UMINF - 94.04, Department of Computing Science, Umea
!&gt;      University, S-901 87 Umea, Sweden, 1994. Also as LAPACK Working
!&gt;      Note 87. To appear in Numerical Algorithms, 1996.
!&gt;
!&gt;  [3] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software
!&gt;      for Solving the Generalized Sylvester Equation and Estimating the
!&gt;      Separation between Regular Matrix Pairs, Report UMINF - 93.23,
!&gt;      Department of Computing Science, Umea University, S-901 87 Umea,
!&gt;      Sweden, December 1993, Revised April 1994, Also as LAPACK Working
!&gt;      Note 75.  To appear in ACM Trans. on Math. Software, Vol 22,
!&gt;      No 1, 1996.
!&gt; </pre> <h3>subroutine ztgsna (character job, character howmny, logical, dimension( * ) select, integer n, complex*16, dimension( lda, * ) a, integer lda, complex*16, dimension( ldb, * ) b, integer ldb, complex*16, dimension( ldvl, * ) vl, integer ldvl, complex*16, dimension( ldvr, * ) vr, integer ldvr, double precision, dimension( * ) s, double precision, dimension( * ) dif, integer mm, integer m, complex*16, dimension( * ) work, integer lwork, integer, dimension( * ) iwork, integer info)</h3>
<p><b>ZTGSNA</b></p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZTGSNA estimates reciprocal condition numbers for specified
!&gt; eigenvalues and/or eigenvectors of a matrix pair (A, B).
!&gt;
!&gt; (A, B) must be in generalized Schur canonical form, that is, A and
!&gt; B are both upper triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>JOB</i></p>
<pre>!&gt;          JOB is CHARACTER*1
!&gt;          Specifies whether condition numbers are required for
!&gt;          eigenvalues (S) or eigenvectors (DIF):
!&gt;          = 'E': for eigenvalues only (S);
!&gt;          = 'V': for eigenvectors only (DIF);
!&gt;          = 'B': for both eigenvalues and eigenvectors (S and DIF).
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
!&gt;          for the corresponding j-th eigenvalue and/or eigenvector,
!&gt;          SELECT(j) must be set to .TRUE..
!&gt;          If HOWMNY = 'A', SELECT is not referenced.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The order of the square matrix pair (A, B). N &gt;= 0.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is COMPLEX*16 array, dimension (LDA,N)
!&gt;          The upper triangular matrix A in the pair (A,B).
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of the array A. LDA &gt;= max(1,N).
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is COMPLEX*16 array, dimension (LDB,N)
!&gt;          The upper triangular matrix B in the pair (A, B).
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of the array B. LDB &gt;= max(1,N).
!&gt; </pre>
<p><i>VL</i></p>

<pre>!&gt;          VL is COMPLEX*16 array, dimension (LDVL,M)
!&gt;          IF JOB = 'E' or 'B', VL must contain left eigenvectors of
!&gt;          (A, B), corresponding to the eigenpairs specified by HOWMNY
!&gt;          and SELECT.  The eigenvectors must be stored in consecutive
!&gt;          columns of VL, as returned by ZTGEVC.
!&gt;          If JOB = 'V', VL is not referenced.
!&gt; </pre>
<p><i>LDVL</i></p>

<pre>!&gt;          LDVL is INTEGER
!&gt;          The leading dimension of the array VL. LDVL &gt;= 1; and
!&gt;          If JOB = 'E' or 'B', LDVL &gt;= N.
!&gt; </pre>
<p><i>VR</i></p>

<pre>!&gt;          VR is COMPLEX*16 array, dimension (LDVR,M)
!&gt;          IF JOB = 'E' or 'B', VR must contain right eigenvectors of
!&gt;          (A, B), corresponding to the eigenpairs specified by HOWMNY
!&gt;          and SELECT.  The eigenvectors must be stored in consecutive
!&gt;          columns of VR, as returned by ZTGEVC.
!&gt;          If JOB = 'V', VR is not referenced.
!&gt; </pre>
<p><i>LDVR</i></p>

<pre>!&gt;          LDVR is INTEGER
!&gt;          The leading dimension of the array VR. LDVR &gt;= 1;
!&gt;          If JOB = 'E' or 'B', LDVR &gt;= N.
!&gt; </pre>
<p><i>S</i></p>

<pre>!&gt;          S is DOUBLE PRECISION array, dimension (MM)
!&gt;          If JOB = 'E' or 'B', the reciprocal condition numbers of the
!&gt;          selected eigenvalues, stored in consecutive elements of the
!&gt;          array.
!&gt;          If JOB = 'V', S is not referenced.
!&gt; </pre>
<p><i>DIF</i></p>

<pre>!&gt;          DIF is DOUBLE PRECISION array, dimension (MM)
!&gt;          If JOB = 'V' or 'B', the estimated reciprocal condition
!&gt;          numbers of the selected eigenvectors, stored in consecutive
!&gt;          elements of the array.
!&gt;          If the eigenvalues cannot be reordered to compute DIF(j),
!&gt;          DIF(j) is set to 0; this can only occur when the true value
!&gt;          would be very small anyway.
!&gt;          For each eigenvalue/vector specified by SELECT, DIF stores
!&gt;          a Frobenius norm-based estimate of Difl.
!&gt;          If JOB = 'E', DIF is not referenced.
!&gt; </pre>
<p><i>MM</i></p>

<pre>!&gt;          MM is INTEGER
!&gt;          The number of elements in the arrays S and DIF. MM &gt;= M.
!&gt; </pre>
<p><i>M</i></p>

<pre>!&gt;          M is INTEGER
!&gt;          The number of elements of the arrays S and DIF used to store
!&gt;          the specified condition numbers; for each selected eigenvalue
!&gt;          one element is used. If HOWMNY = 'A', M is set to N.
!&gt; </pre>
<p><i>WORK</i></p>

<pre>!&gt;          WORK is COMPLEX*16 array, dimension (MAX(1,LWORK))
!&gt;          On exit, if INFO = 0, WORK(1) returns the optimal LWORK.
!&gt; </pre>
<p><i>LWORK</i></p>

<pre>!&gt;          LWORK is INTEGER
!&gt;          The dimension of the array WORK. LWORK &gt;= max(1,N).
!&gt;          If JOB = 'V' or 'B', LWORK &gt;= max(1,2*N*N).
!&gt; </pre>
<p><i>IWORK</i></p>

<pre>!&gt;          IWORK is INTEGER array, dimension (N+2)
!&gt;          If JOB = 'E', IWORK is not referenced.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          = 0: Successful exit
!&gt;          &lt; 0: If INFO = -i, the i-th argument had an illegal value
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p> 

<pre>!&gt;
!&gt;  The reciprocal of the condition number of the i-th generalized
!&gt;  eigenvalue w = (a, b) is defined as
!&gt;
!&gt;          S(I) = (|v**HAu|**2 + |v**HBu|**2)**(1/2) / (norm(u)*norm(v))
!&gt;
!&gt;  where u and v are the right and left eigenvectors of (A, B)
!&gt;  corresponding to w; |z| denotes the absolute value of the complex
!&gt;  number, and norm(u) denotes the 2-norm of the vector u. The pair
!&gt;  (a, b) corresponds to an eigenvalue w = a/b (= v**HAu/v**HBu) of the
!&gt;  matrix pair (A, B). If both a and b equal zero, then (A,B) is
!&gt;  singular and S(I) = -1 is returned.
!&gt;
!&gt;  An approximate error bound on the chordal distance between the i-th
!&gt;  computed generalized eigenvalue w and the corresponding exact
!&gt;  eigenvalue lambda is
!&gt;
!&gt;          chord(w, lambda) &lt;=   EPS * norm(A, B) / S(I),
!&gt;
!&gt;  where EPS is the machine precision.
!&gt;
!&gt;  The reciprocal of the condition number of the right eigenvector u
!&gt;  and left eigenvector v corresponding to the generalized eigenvalue w
!&gt;  is defined as follows. Suppose
!&gt;
!&gt;                   (A, B) = ( a   *  ) ( b  *  )  1
!&gt;                            ( 0  A22 ),( 0 B22 )  n-1
!&gt;                              1  n-1     1 n-1
!&gt;
!&gt;  Then the reciprocal condition number DIF(I) is
!&gt;
!&gt;          Difl[(a, b), (A22, B22)]  = sigma-min( Zl )
!&gt;
!&gt;  where sigma-min(Zl) denotes the smallest singular value of
!&gt;
!&gt;         Zl = [ kron(a, In-1) -kron(1, A22) ]
!&gt;              [ kron(b, In-1) -kron(1, B22) ].
!&gt;
!&gt;  Here In-1 is the identity matrix of size n-1 and X**H is the conjugate
!&gt;  transpose of X. kron(X, Y) is the Kronecker product between the
!&gt;  matrices X and Y.
!&gt;
!&gt;  We approximate the smallest singular value of Zl with an upper
!&gt;  bound. This is done by ZLATDF.
!&gt;
!&gt;  An approximate error bound for a computed eigenvector VL(i) or
!&gt;  VR(i) is given by
!&gt;
!&gt;                      EPS * norm(A, B) / DIF(i).
!&gt;
!&gt;  See ref. [2-3] for more details and further references.
!&gt; </pre> <p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;  [1] B. Kagstrom; A Direct Method for Reordering Eigenvalues in the
!&gt;      Generalized Real Schur Form of a Regular Matrix Pair (A, B), in
!&gt;      M.S. Moonen et al (eds), Linear Algebra for Large Scale and
!&gt;      Real-Time Applications, Kluwer Academic Publ. 1993, pp 195-218.
!&gt;
!&gt;  [2] B. Kagstrom and P. Poromaa; Computing Eigenspaces with Specified
!&gt;      Eigenvalues of a Regular Matrix Pair (A, B) and Condition
!&gt;      Estimation: Theory, Algorithms and Software, Report
!&gt;      UMINF - 94.04, Department of Computing Science, Umea University,
!&gt;      S-901 87 Umea, Sweden, 1994. Also as LAPACK Working Note 87.
!&gt;      To appear in Numerical Algorithms, 1996.
!&gt;
!&gt;  [3] B. Kagstrom and P. Poromaa, LAPACK-Style Algorithms and Software
!&gt;      for Solving the Generalized Sylvester Equation and Estimating the
!&gt;      Separation between Regular Matrix Pairs, Report UMINF - 93.23,
!&gt;      Department of Computing Science, Umea University, S-901 87 Umea,
!&gt;      Sweden, December 1993, Revised April 1994, Also as LAPACK Working
!&gt;      Note 75.
!&gt;      To appear in ACM Trans. on Math. Software, Vol 22, No 1, 1996.
!&gt; </pre> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
