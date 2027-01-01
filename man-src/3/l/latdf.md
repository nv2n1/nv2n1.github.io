---
title: "latdf(3)"
name: "latdf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latdf/"
description: "latdf – latdf: Dif-estimate with complete pivoting LU, step in tgsen"
---

<p>latdf – latdf: Dif-estimate with complete pivoting LU, step in tgsen</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine clatdf (ijob, n, z, ldz, rhs, rdsum, rdscal, ipiv, jpiv) CLATDF uses the LU factorization of the n-by-n matrix computed by sgetc2 and computes a contribution to the reciprocal Dif-estimate. subroutine dlatdf (ijob, n, z, ldz, rhs, rdsum, rdscal, ipiv, jpiv) DLATDF uses the LU factorization of the n-by-n matrix computed by sgetc2 and computes a contribution to the reciprocal Dif-estimate. subroutine slatdf (ijob, n, z, ldz, rhs, rdsum, rdscal, ipiv, jpiv) SLATDF uses the LU factorization of the n-by-n matrix computed by sgetc2 and computes a contribution to the reciprocal Dif-estimate. subroutine zlatdf (ijob, n, z, ldz, rhs, rdsum, rdscal, ipiv, jpiv) ZLATDF uses the LU factorization of the n-by-n matrix computed by sgetc2 and computes a contribution to the reciprocal Dif-estimate.</p> <h2>Function Documentation</h2> <h3>subroutine clatdf (integer ijob, integer n, complex, dimension( ldz, * ) z, integer ldz, complex, dimension( * ) rhs, real rdsum, real rdscal, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv)</h3>
<p><b>CLATDF</b> uses the LU factorization of the n-by-n matrix computed by sgetc2 and computes a contribution to the reciprocal Dif-estimate.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; CLATDF computes the contribution to the reciprocal Dif-estimate
!&gt; by solving for x in Z * x = b, where b is chosen such that the norm
!&gt; of x is as large as possible. It is assumed that LU decomposition
!&gt; of Z has been computed by CGETC2. On entry RHS = f holds the
!&gt; contribution from earlier solved sub-systems, and on return RHS = x.
!&gt;
!&gt; The factorization of Z returned by CGETC2 has the form
!&gt; Z = P * L * U * Q, where P and Q are permutation matrices. L is lower
!&gt; triangular with unit diagonal elements and U is upper triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IJOB</i></p>
<pre>!&gt;          IJOB is INTEGER
!&gt;          IJOB = 2: First compute an approximative null-vector e
!&gt;              of Z using CGECON, e is normalized and solve for
!&gt;              Zx = +-e - f with the sign giving the greater value of
!&gt;              2-norm(x).  About 5 times as expensive as Default.
!&gt;          IJOB .ne. 2: Local look ahead strategy where
!&gt;              all entries of the r.h.s. b is chosen as either +1 or
!&gt;              -1.  Default.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Z.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX array, dimension (LDZ, N)
!&gt;          On entry, the LU part of the factorization of the n-by-n
!&gt;          matrix Z computed by CGETC2:  Z = P * L * U * Q
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDA &gt;= max(1, N).
!&gt; </pre>
<p><i>RHS</i></p>

<pre>!&gt;          RHS is COMPLEX array, dimension (N).
!&gt;          On entry, RHS contains contributions from other subsystems.
!&gt;          On exit, RHS contains the solution of the subsystem with
!&gt;          entries according to the value of IJOB (see above).
!&gt; </pre>
<p><i>RDSUM</i></p>

<pre>!&gt;          RDSUM is REAL
!&gt;          On entry, the sum of squares of computed contributions to
!&gt;          the Dif-estimate under computation by CTGSYL, where the
!&gt;          scaling factor RDSCAL (see below) has been factored out.
!&gt;          On exit, the corresponding sum of squares updated with the
!&gt;          contributions from the current sub-system.
!&gt;          If TRANS = 'T' RDSUM is not touched.
!&gt;          NOTE: RDSUM only makes sense when CTGSY2 is called by CTGSYL.
!&gt; </pre>
<p><i>RDSCAL</i></p>

<pre>!&gt;          RDSCAL is REAL
!&gt;          On entry, scaling factor used to prevent overflow in RDSUM.
!&gt;          On exit, RDSCAL is updated w.r.t. the current contributions
!&gt;          in RDSUM.
!&gt;          If TRANS = 'T', RDSCAL is not touched.
!&gt;          NOTE: RDSCAL only makes sense when CTGSY2 is called by
!&gt;          CTGSYL.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the
!&gt;          matrix has been interchanged with row IPIV(i).
!&gt; </pre>
<p><i>JPIV</i></p>

<pre>!&gt;          JPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= j &lt;= N, column j of the
!&gt;          matrix has been interchanged with column JPIV(j).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>This routine is a further developed implementation of algorithm BSOLVE in [1] using complete pivoting in the LU factorization.</p>
<p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p>
<p>[1] Bo Kagstrom and Lars Westin, Generalized Schur Methods with Condition Estimators for Solving the Generalized Sylvester Equation, IEEE Transactions on Automatic Control, Vol. 34, No. 7, July 1989, pp 745-751.</p>
<p>[2] Peter Poromaa, On Efficient and Robust Estimators for the Separation between two Regular Matrix Pairs with Applications in Condition Estimation. Report UMINF-95.05, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, 1995.</p> <h3>subroutine dlatdf (integer ijob, integer n, double precision, dimension( ldz, * ) z, integer ldz, double precision, dimension( * ) rhs, double precision rdsum, double precision rdscal, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv)</h3>
<p><b>DLATDF</b> uses the LU factorization of the n-by-n matrix computed by sgetc2 and computes a contribution to the reciprocal Dif-estimate.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLATDF uses the LU factorization of the n-by-n matrix Z computed by
!&gt; DGETC2 and computes a contribution to the reciprocal Dif-estimate
!&gt; by solving Z * x = b for x, and choosing the r.h.s. b such that
!&gt; the norm of x is as large as possible. On entry RHS = b holds the
!&gt; contribution from earlier solved sub-systems, and on return RHS = x.
!&gt;
!&gt; The factorization of Z returned by DGETC2 has the form Z = P*L*U*Q,
!&gt; where P and Q are permutation matrices. L is lower triangular with
!&gt; unit diagonal elements and U is upper triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IJOB</i></p>
<pre>!&gt;          IJOB is INTEGER
!&gt;          IJOB = 2: First compute an approximative null-vector e
!&gt;              of Z using DGECON, e is normalized and solve for
!&gt;              Zx = +-e - f with the sign giving the greater value
!&gt;              of 2-norm(x). About 5 times as expensive as Default.
!&gt;          IJOB .ne. 2: Local look ahead strategy where all entries of
!&gt;              the r.h.s. b is chosen as either +1 or -1 (Default).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Z.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is DOUBLE PRECISION array, dimension (LDZ, N)
!&gt;          On entry, the LU part of the factorization of the n-by-n
!&gt;          matrix Z computed by DGETC2:  Z = P * L * U * Q
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDA &gt;= max(1, N).
!&gt; </pre>
<p><i>RHS</i></p>

<pre>!&gt;          RHS is DOUBLE PRECISION array, dimension (N)
!&gt;          On entry, RHS contains contributions from other subsystems.
!&gt;          On exit, RHS contains the solution of the subsystem with
!&gt;          entries according to the value of IJOB (see above).
!&gt; </pre>
<p><i>RDSUM</i></p>

<pre>!&gt;          RDSUM is DOUBLE PRECISION
!&gt;          On entry, the sum of squares of computed contributions to
!&gt;          the Dif-estimate under computation by DTGSYL, where the
!&gt;          scaling factor RDSCAL (see below) has been factored out.
!&gt;          On exit, the corresponding sum of squares updated with the
!&gt;          contributions from the current sub-system.
!&gt;          If TRANS = 'T' RDSUM is not touched.
!&gt;          NOTE: RDSUM only makes sense when DTGSY2 is called by STGSYL.
!&gt; </pre>
<p><i>RDSCAL</i></p>

<pre>!&gt;          RDSCAL is DOUBLE PRECISION
!&gt;          On entry, scaling factor used to prevent overflow in RDSUM.
!&gt;          On exit, RDSCAL is updated w.r.t. the current contributions
!&gt;          in RDSUM.
!&gt;          If TRANS = 'T', RDSCAL is not touched.
!&gt;          NOTE: RDSCAL only makes sense when DTGSY2 is called by
!&gt;                DTGSYL.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the
!&gt;          matrix has been interchanged with row IPIV(i).
!&gt; </pre>
<p><i>JPIV</i></p>

<pre>!&gt;          JPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= j &lt;= N, column j of the
!&gt;          matrix has been interchanged with column JPIV(j).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>This routine is a further developed implementation of algorithm BSOLVE in [1] using complete pivoting in the LU factorization.</p>
<p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;
!&gt;  [1] Bo Kagstrom and Lars Westin,
!&gt;      Generalized Schur Methods with Condition Estimators for
!&gt;      Solving the Generalized Sylvester Equation, IEEE Transactions
!&gt;      on Automatic Control, Vol. 34, No. 7, July 1989, pp 745-751.
!&gt;
!&gt;  [2] Peter Poromaa,
!&gt;      On Efficient and Robust Estimators for the Separation
!&gt;      between two Regular Matrix Pairs with Applications in
!&gt;      Condition Estimation. Report IMINF-95.05, Departement of
!&gt;      Computing Science, Umea University, S-901 87 Umea, Sweden, 1995.
!&gt; </pre> <h3>subroutine slatdf (integer ijob, integer n, real, dimension( ldz, * ) z, integer ldz, real, dimension( * ) rhs, real rdsum, real rdscal, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv)</h3>
<p><b>SLATDF</b> uses the LU factorization of the n-by-n matrix computed by sgetc2 and computes a contribution to the reciprocal Dif-estimate.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLATDF uses the LU factorization of the n-by-n matrix Z computed by
!&gt; SGETC2 and computes a contribution to the reciprocal Dif-estimate
!&gt; by solving Z * x = b for x, and choosing the r.h.s. b such that
!&gt; the norm of x is as large as possible. On entry RHS = b holds the
!&gt; contribution from earlier solved sub-systems, and on return RHS = x.
!&gt;
!&gt; The factorization of Z returned by SGETC2 has the form Z = P*L*U*Q,
!&gt; where P and Q are permutation matrices. L is lower triangular with
!&gt; unit diagonal elements and U is upper triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IJOB</i></p>
<pre>!&gt;          IJOB is INTEGER
!&gt;          IJOB = 2: First compute an approximative null-vector e
!&gt;              of Z using SGECON, e is normalized and solve for
!&gt;              Zx = +-e - f with the sign giving the greater value
!&gt;              of 2-norm(x). About 5 times as expensive as Default.
!&gt;          IJOB .ne. 2: Local look ahead strategy where all entries of
!&gt;              the r.h.s. b is chosen as either +1 or -1 (Default).
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Z.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is REAL array, dimension (LDZ, N)
!&gt;          On entry, the LU part of the factorization of the n-by-n
!&gt;          matrix Z computed by SGETC2:  Z = P * L * U * Q
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDA &gt;= max(1, N).
!&gt; </pre>
<p><i>RHS</i></p>

<pre>!&gt;          RHS is REAL array, dimension N.
!&gt;          On entry, RHS contains contributions from other subsystems.
!&gt;          On exit, RHS contains the solution of the subsystem with
!&gt;          entries according to the value of IJOB (see above).
!&gt; </pre>
<p><i>RDSUM</i></p>

<pre>!&gt;          RDSUM is REAL
!&gt;          On entry, the sum of squares of computed contributions to
!&gt;          the Dif-estimate under computation by STGSYL, where the
!&gt;          scaling factor RDSCAL (see below) has been factored out.
!&gt;          On exit, the corresponding sum of squares updated with the
!&gt;          contributions from the current sub-system.
!&gt;          If TRANS = 'T' RDSUM is not touched.
!&gt;          NOTE: RDSUM only makes sense when STGSY2 is called by STGSYL.
!&gt; </pre>
<p><i>RDSCAL</i></p>

<pre>!&gt;          RDSCAL is REAL
!&gt;          On entry, scaling factor used to prevent overflow in RDSUM.
!&gt;          On exit, RDSCAL is updated w.r.t. the current contributions
!&gt;          in RDSUM.
!&gt;          If TRANS = 'T', RDSCAL is not touched.
!&gt;          NOTE: RDSCAL only makes sense when STGSY2 is called by
!&gt;                STGSYL.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the
!&gt;          matrix has been interchanged with row IPIV(i).
!&gt; </pre>
<p><i>JPIV</i></p>

<pre>!&gt;          JPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= j &lt;= N, column j of the
!&gt;          matrix has been interchanged with column JPIV(j).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>This routine is a further developed implementation of algorithm BSOLVE in [1] using complete pivoting in the LU factorization.</p>
<p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p> 

<pre>!&gt;
!&gt;
!&gt;  [1] Bo Kagstrom and Lars Westin,
!&gt;      Generalized Schur Methods with Condition Estimators for
!&gt;      Solving the Generalized Sylvester Equation, IEEE Transactions
!&gt;      on Automatic Control, Vol. 34, No. 7, July 1989, pp 745-751.
!&gt;
!&gt;  [2] Peter Poromaa,
!&gt;      On Efficient and Robust Estimators for the Separation
!&gt;      between two Regular Matrix Pairs with Applications in
!&gt;      Condition Estimation. Report IMINF-95.05, Departement of
!&gt;      Computing Science, Umea University, S-901 87 Umea, Sweden, 1995.
!&gt; </pre> <h3>subroutine zlatdf (integer ijob, integer n, complex*16, dimension( ldz, * ) z, integer ldz, complex*16, dimension( * ) rhs, double precision rdsum, double precision rdscal, integer, dimension( * ) ipiv, integer, dimension( * ) jpiv)</h3>
<p><b>ZLATDF</b> uses the LU factorization of the n-by-n matrix computed by sgetc2 and computes a contribution to the reciprocal Dif-estimate.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; ZLATDF computes the contribution to the reciprocal Dif-estimate
!&gt; by solving for x in Z * x = b, where b is chosen such that the norm
!&gt; of x is as large as possible. It is assumed that LU decomposition
!&gt; of Z has been computed by ZGETC2. On entry RHS = f holds the
!&gt; contribution from earlier solved sub-systems, and on return RHS = x.
!&gt;
!&gt; The factorization of Z returned by ZGETC2 has the form
!&gt; Z = P * L * U * Q, where P and Q are permutation matrices. L is lower
!&gt; triangular with unit diagonal elements and U is upper triangular.
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>IJOB</i></p>
<pre>!&gt;          IJOB is INTEGER
!&gt;          IJOB = 2: First compute an approximative null-vector e
!&gt;              of Z using ZGECON, e is normalized and solve for
!&gt;              Zx = +-e - f with the sign giving the greater value of
!&gt;              2-norm(x).  About 5 times as expensive as Default.
!&gt;          IJOB .ne. 2: Local look ahead strategy where
!&gt;              all entries of the r.h.s. b is chosen as either +1 or
!&gt;              -1.  Default.
!&gt; </pre>
<p><i>N</i></p>

<pre>!&gt;          N is INTEGER
!&gt;          The number of columns of the matrix Z.
!&gt; </pre>
<p><i>Z</i></p>

<pre>!&gt;          Z is COMPLEX*16 array, dimension (LDZ, N)
!&gt;          On entry, the LU part of the factorization of the n-by-n
!&gt;          matrix Z computed by ZGETC2:  Z = P * L * U * Q
!&gt; </pre>
<p><i>LDZ</i></p>

<pre>!&gt;          LDZ is INTEGER
!&gt;          The leading dimension of the array Z.  LDA &gt;= max(1, N).
!&gt; </pre>
<p><i>RHS</i></p>

<pre>!&gt;          RHS is COMPLEX*16 array, dimension (N).
!&gt;          On entry, RHS contains contributions from other subsystems.
!&gt;          On exit, RHS contains the solution of the subsystem with
!&gt;          entries according to the value of IJOB (see above).
!&gt; </pre>
<p><i>RDSUM</i></p>

<pre>!&gt;          RDSUM is DOUBLE PRECISION
!&gt;          On entry, the sum of squares of computed contributions to
!&gt;          the Dif-estimate under computation by ZTGSYL, where the
!&gt;          scaling factor RDSCAL (see below) has been factored out.
!&gt;          On exit, the corresponding sum of squares updated with the
!&gt;          contributions from the current sub-system.
!&gt;          If TRANS = 'T' RDSUM is not touched.
!&gt;          NOTE: RDSUM only makes sense when ZTGSY2 is called by CTGSYL.
!&gt; </pre>
<p><i>RDSCAL</i></p>

<pre>!&gt;          RDSCAL is DOUBLE PRECISION
!&gt;          On entry, scaling factor used to prevent overflow in RDSUM.
!&gt;          On exit, RDSCAL is updated w.r.t. the current contributions
!&gt;          in RDSUM.
!&gt;          If TRANS = 'T', RDSCAL is not touched.
!&gt;          NOTE: RDSCAL only makes sense when ZTGSY2 is called by
!&gt;          ZTGSYL.
!&gt; </pre>
<p><i>IPIV</i></p>

<pre>!&gt;          IPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= i &lt;= N, row i of the
!&gt;          matrix has been interchanged with row IPIV(i).
!&gt; </pre>
<p><i>JPIV</i></p>

<pre>!&gt;          JPIV is INTEGER array, dimension (N).
!&gt;          The pivot indices; for 1 &lt;= j &lt;= N, column j of the
!&gt;          matrix has been interchanged with column JPIV(j).
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <p><b>Further Details:</b></p>
<p>This routine is a further developed implementation of algorithm BSOLVE in [1] using complete pivoting in the LU factorization.</p>
<p><b>Contributors:</b></p>
<p>Bo Kagstrom and Peter Poromaa, Department of Computing Science, Umea University, S-901 87 Umea, Sweden.</p>
<p><b>References:</b></p>
<p>[1] Bo Kagstrom and Lars Westin, Generalized Schur Methods with Condition Estimators for Solving the Generalized Sylvester Equation, IEEE Transactions on Automatic Control, Vol. 34, No. 7, July 1989, pp 745-751.
<br/> [2] Peter Poromaa, On Efficient and Robust Estimators for the Separation between two Regular Matrix Pairs with Applications in Condition Estimation. Report UMINF-95.05, Department of Computing Science, Umea University, S-901 87 Umea, Sweden, 1995.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
