---
title: "laln2(3)"
name: "laln2"
section: "3"
letter: "l"
url: "/docs/linux/man/3-laln2/"
description: "laln2 – laln2: 1x1 or 2x2 solve, step in trevc"
---

<p>laln2 – laln2: 1x1 or 2x2 solve, step in trevc</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>subroutine dlaln2 (ltrans, na, nw, smin, ca, a, lda, d1, d2, b, ldb, wr, wi, x, ldx, scale, xnorm, info) DLALN2 solves a 1-by-1 or 2-by-2 linear system of equations of the specified form. subroutine slaln2 (ltrans, na, nw, smin, ca, a, lda, d1, d2, b, ldb, wr, wi, x, ldx, scale, xnorm, info) SLALN2 solves a 1-by-1 or 2-by-2 linear system of equations of the specified form.</p> <h2>Function Documentation</h2> <h3>subroutine dlaln2 (logical ltrans, integer na, integer nw, double precision smin, double precision ca, double precision, dimension( lda, * ) a, integer lda, double precision d1, double precision d2, double precision, dimension( ldb, * ) b, integer ldb, double precision wr, double precision wi, double precision, dimension( ldx, * ) x, integer ldx, double precision scale, double precision xnorm, integer info)</h3>
<p><b>DLALN2</b> solves a 1-by-1 or 2-by-2 linear system of equations of the specified form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; DLALN2 solves a system of the form  (ca A - w D ) X = s B
!&gt; or (ca A**T - w D) X = s B   with possible scaling () and
!&gt; perturbation of A.  (A**T means A-transpose.)
!&gt;
!&gt; A is an NA x NA real matrix, ca is a real scalar, D is an NA x NA
!&gt; real diagonal matrix, w is a real or complex value, and X and B are
!&gt; NA x 1 matrices -- real if w is real, complex if w is complex.  NA
!&gt; may be 1 or 2.
!&gt;
!&gt; If w is complex, X and B are represented as NA x 2 matrices,
!&gt; the first column of each being the real part and the second
!&gt; being the imaginary part.
!&gt;
!&gt;  is a scaling factor (&lt;= 1), computed by DLALN2, which is
!&gt; so chosen that X can be computed without overflow.  X is further
!&gt; scaled if necessary to assure that norm(ca A - w D)*norm(X) is less
!&gt; than overflow.
!&gt;
!&gt; If both singular values of (ca A - w D) are less than SMIN,
!&gt; SMIN*identity will be used instead of (ca A - w D).  If only one
!&gt; singular value is less than SMIN, one element of (ca A - w D) will be
!&gt; perturbed enough to make the smallest singular value roughly SMIN.
!&gt; If both singular values are at least SMIN, (ca A - w D) will not be
!&gt; perturbed.  In any case, the perturbation will be at most some small
!&gt; multiple of max( SMIN, ulp*norm(ca A - w D) ).  The singular values
!&gt; are computed by infinity-norm approximations, and thus will only be
!&gt; correct to a factor of 2 or so.
!&gt;
!&gt; Note: all input quantities are assumed to be smaller than overflow
!&gt; by a reasonable factor.  (See BIGNUM.)
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>LTRANS</i></p>
<pre>!&gt;          LTRANS is LOGICAL
!&gt;          =.TRUE.:  A-transpose will be used.
!&gt;          =.FALSE.: A will be used (not transposed.)
!&gt; </pre>
<p><i>NA</i></p>

<pre>!&gt;          NA is INTEGER
!&gt;          The size of the matrix A.  It may (only) be 1 or 2.
!&gt; </pre>
<p><i>NW</i></p>

<pre>!&gt;          NW is INTEGER
!&gt;          1 if  is real, 2 if  is complex.  It may only be 1
!&gt;          or 2.
!&gt; </pre>
<p><i>SMIN</i></p>

<pre>!&gt;          SMIN is DOUBLE PRECISION
!&gt;          The desired lower bound on the singular values of A.  This
!&gt;          should be a safe distance away from underflow or overflow,
!&gt;          say, between (underflow/machine precision) and  (machine
!&gt;          precision * overflow ).  (See BIGNUM and ULP.)
!&gt; </pre>
<p><i>CA</i></p>

<pre>!&gt;          CA is DOUBLE PRECISION
!&gt;          The coefficient c, which A is multiplied by.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is DOUBLE PRECISION array, dimension (LDA,NA)
!&gt;          The NA x NA matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  It must be at least NA.
!&gt; </pre>
<p><i>D1</i></p>

<pre>!&gt;          D1 is DOUBLE PRECISION
!&gt;          The 1,1 element in the diagonal matrix D.
!&gt; </pre>
<p><i>D2</i></p>

<pre>!&gt;          D2 is DOUBLE PRECISION
!&gt;          The 2,2 element in the diagonal matrix D.  Not used if NA=1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is DOUBLE PRECISION array, dimension (LDB,NW)
!&gt;          The NA x NW matrix B (right-hand side).  If NW=2 ( is
!&gt;          complex), column 1 contains the real part of B and column 2
!&gt;          contains the imaginary part.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of B.  It must be at least NA.
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is DOUBLE PRECISION
!&gt;          The real part of the scalar .
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is DOUBLE PRECISION
!&gt;          The imaginary part of the scalar .  Not used if NW=1.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is DOUBLE PRECISION array, dimension (LDX,NW)
!&gt;          The NA x NW matrix X (unknowns), as computed by DLALN2.
!&gt;          If NW=2 ( is complex), on exit, column 1 will contain
!&gt;          the real part of X and column 2 will contain the imaginary
!&gt;          part.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of X.  It must be at least NA.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is DOUBLE PRECISION
!&gt;          The scale factor that B must be multiplied by to insure
!&gt;          that overflow does not occur when computing X.  Thus,
!&gt;          (ca A - w D) X  will be SCALE*B, not B (ignoring
!&gt;          perturbations of A.)  It will be at most 1.
!&gt; </pre>
<p><i>XNORM</i></p>

<pre>!&gt;          XNORM is DOUBLE PRECISION
!&gt;          The infinity-norm of X, when X is regarded as an NA x NW
!&gt;          real matrix.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          An error flag.  It will be set to zero if no error occurs,
!&gt;          a negative number if an argument is in error, or a positive
!&gt;          number if  ca A - w D  had to be perturbed.
!&gt;          The possible values are:
!&gt;          = 0: No error occurred, and (ca A - w D) did not have to be
!&gt;                 perturbed.
!&gt;          = 1: (ca A - w D) had to be perturbed to make its smallest
!&gt;               (or only) singular value greater than SMIN.
!&gt;          NOTE: In the interests of speed, this routine does not
!&gt;                check the inputs for errors.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h3>subroutine slaln2 (logical ltrans, integer na, integer nw, real smin, real ca, real, dimension( lda, * ) a, integer lda, real d1, real d2, real, dimension( ldb, * ) b, integer ldb, real wr, real wi, real, dimension( ldx, * ) x, integer ldx, real scale, real xnorm, integer info)</h3>
<p><b>SLALN2</b> solves a 1-by-1 or 2-by-2 linear system of equations of the specified form.</p>
<p><b>Purpose:</b></p> 

<pre>!&gt;
!&gt; SLALN2 solves a system of the form  (ca A - w D ) X = s B
!&gt; or (ca A**T - w D) X = s B   with possible scaling () and
!&gt; perturbation of A.  (A**T means A-transpose.)
!&gt;
!&gt; A is an NA x NA real matrix, ca is a real scalar, D is an NA x NA
!&gt; real diagonal matrix, w is a real or complex value, and X and B are
!&gt; NA x 1 matrices -- real if w is real, complex if w is complex.  NA
!&gt; may be 1 or 2.
!&gt;
!&gt; If w is complex, X and B are represented as NA x 2 matrices,
!&gt; the first column of each being the real part and the second
!&gt; being the imaginary part.
!&gt;
!&gt;  is a scaling factor (&lt;= 1), computed by SLALN2, which is
!&gt; so chosen that X can be computed without overflow.  X is further
!&gt; scaled if necessary to assure that norm(ca A - w D)*norm(X) is less
!&gt; than overflow.
!&gt;
!&gt; If both singular values of (ca A - w D) are less than SMIN,
!&gt; SMIN*identity will be used instead of (ca A - w D).  If only one
!&gt; singular value is less than SMIN, one element of (ca A - w D) will be
!&gt; perturbed enough to make the smallest singular value roughly SMIN.
!&gt; If both singular values are at least SMIN, (ca A - w D) will not be
!&gt; perturbed.  In any case, the perturbation will be at most some small
!&gt; multiple of max( SMIN, ulp*norm(ca A - w D) ).  The singular values
!&gt; are computed by infinity-norm approximations, and thus will only be
!&gt; correct to a factor of 2 or so.
!&gt;
!&gt; Note: all input quantities are assumed to be smaller than overflow
!&gt; by a reasonable factor.  (See BIGNUM.)
!&gt; </pre> <p><b>Parameters</b></p>
<p><i>LTRANS</i></p>
<pre>!&gt;          LTRANS is LOGICAL
!&gt;          =.TRUE.:  A-transpose will be used.
!&gt;          =.FALSE.: A will be used (not transposed.)
!&gt; </pre>
<p><i>NA</i></p>

<pre>!&gt;          NA is INTEGER
!&gt;          The size of the matrix A.  It may (only) be 1 or 2.
!&gt; </pre>
<p><i>NW</i></p>

<pre>!&gt;          NW is INTEGER
!&gt;          1 if  is real, 2 if  is complex.  It may only be 1
!&gt;          or 2.
!&gt; </pre>
<p><i>SMIN</i></p>

<pre>!&gt;          SMIN is REAL
!&gt;          The desired lower bound on the singular values of A.  This
!&gt;          should be a safe distance away from underflow or overflow,
!&gt;          say, between (underflow/machine precision) and  (machine
!&gt;          precision * overflow ).  (See BIGNUM and ULP.)
!&gt; </pre>
<p><i>CA</i></p>

<pre>!&gt;          CA is REAL
!&gt;          The coefficient c, which A is multiplied by.
!&gt; </pre>
<p><i>A</i></p>

<pre>!&gt;          A is REAL array, dimension (LDA,NA)
!&gt;          The NA x NA matrix A.
!&gt; </pre>
<p><i>LDA</i></p>

<pre>!&gt;          LDA is INTEGER
!&gt;          The leading dimension of A.  It must be at least NA.
!&gt; </pre>
<p><i>D1</i></p>

<pre>!&gt;          D1 is REAL
!&gt;          The 1,1 element in the diagonal matrix D.
!&gt; </pre>
<p><i>D2</i></p>

<pre>!&gt;          D2 is REAL
!&gt;          The 2,2 element in the diagonal matrix D.  Not used if NA=1.
!&gt; </pre>
<p><i>B</i></p>

<pre>!&gt;          B is REAL array, dimension (LDB,NW)
!&gt;          The NA x NW matrix B (right-hand side).  If NW=2 ( is
!&gt;          complex), column 1 contains the real part of B and column 2
!&gt;          contains the imaginary part.
!&gt; </pre>
<p><i>LDB</i></p>

<pre>!&gt;          LDB is INTEGER
!&gt;          The leading dimension of B.  It must be at least NA.
!&gt; </pre>
<p><i>WR</i></p>

<pre>!&gt;          WR is REAL
!&gt;          The real part of the scalar .
!&gt; </pre>
<p><i>WI</i></p>

<pre>!&gt;          WI is REAL
!&gt;          The imaginary part of the scalar .  Not used if NW=1.
!&gt; </pre>
<p><i>X</i></p>

<pre>!&gt;          X is REAL array, dimension (LDX,NW)
!&gt;          The NA x NW matrix X (unknowns), as computed by SLALN2.
!&gt;          If NW=2 ( is complex), on exit, column 1 will contain
!&gt;          the real part of X and column 2 will contain the imaginary
!&gt;          part.
!&gt; </pre>
<p><i>LDX</i></p>

<pre>!&gt;          LDX is INTEGER
!&gt;          The leading dimension of X.  It must be at least NA.
!&gt; </pre>
<p><i>SCALE</i></p>

<pre>!&gt;          SCALE is REAL
!&gt;          The scale factor that B must be multiplied by to insure
!&gt;          that overflow does not occur when computing X.  Thus,
!&gt;          (ca A - w D) X  will be SCALE*B, not B (ignoring
!&gt;          perturbations of A.)  It will be at most 1.
!&gt; </pre>
<p><i>XNORM</i></p>

<pre>!&gt;          XNORM is REAL
!&gt;          The infinity-norm of X, when X is regarded as an NA x NW
!&gt;          real matrix.
!&gt; </pre>
<p><i>INFO</i></p>

<pre>!&gt;          INFO is INTEGER
!&gt;          An error flag.  It will be set to zero if no error occurs,
!&gt;          a negative number if an argument is in error, or a positive
!&gt;          number if  ca A - w D  had to be perturbed.
!&gt;          The possible values are:
!&gt;          = 0: No error occurred, and (ca A - w D) did not have to be
!&gt;                 perturbed.
!&gt;          = 1: (ca A - w D) had to be perturbed to make its smallest
!&gt;               (or only) singular value greater than SMIN.
!&gt;          NOTE: In the interests of speed, this routine does not
!&gt;                check the inputs for errors.
!&gt; </pre> <p><b>Author</b></p>
<p>Univ. of Tennessee</p>
<p>Univ. of California Berkeley</p>

<p>Univ. of Colorado Denver</p>

<p>NAG Ltd.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LAPACK from the source code.</p>
