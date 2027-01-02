---
title: "lmstr1_(3)"
name: "lmstr1_"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lmstr1_/"
description: "lmstr_, lmstr1_ – minimize the sum of squares of m nonlinear functions, with user supplied Jacobian and minimal storage"
---

<p>lmstr_, lmstr1_ – minimize the sum of squares of m nonlinear functions, with user supplied Jacobian and minimal storage</p> <h2>SYNOPSIS</h2>
<p>include &lt;minpack.h&gt;</p><p>void lmstr1_ ( void (*fcn) (int *m, int *n, double *x, double *fvec, double *fjrow, int *iflag),</p><pre><code>int *m, int * n, double *x, double *fvec, double *fjac, int *ldfjac,
double *tol, int *info, int *iwa,
double *wa, int *kwa);</code></pre><p>void lmstr_ ( void (*fcn)( int *m, int *n, double *x, double *fvec, double *fjrow, int *iflag),</p><pre><code>int *m, int *n, double *x, double *fvec, double *fjac, int *ldfjac,
double *ftol, double *xtol, double *gtol,
int *maxfev, double *diag, int *mode, double *factor,
int *nprint, int *info, int *nfev, int *njev,
int *ipvt, double *qtf,
double *wa1, double *wa2, double *wa3, double *wa4 );</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of <b>lmstr_</b> is to minimize the sum of the squares of <i>m</i> nonlinear functions in <i>n</i> variables by a modification of the Levenberg-Marquardt algorithm. The user must provide a function which calculates the functions and the rows of the Jacobian.</p>
<p><b>lmstr1_</b> performs the same function but has a simplified calling sequence.</p>
<p><b>lmder</b>(3) and <b>lmder1</b>(3) perform the same function but do not attempt to minimize storage. <br/>
</p> <h3>Language notes</h3>
<p>These functions are written in FORTRAN. If calling from C, keep these points in mind:</p>
<dl> 
<dt>Name mangling.</dt> 
<dd>With <b>gfortran</b>, all the function names end in an underscore.</dd> 
<dt>Compile with <b>gfortran</b>.</dt> 
<dd>Even if your program is all C code, you should link with <b>gfortran</b> so it will pull in the FORTRAN libraries automatically. It's easiest just to use <b>gfortran</b> to do all the compiling. (It handles C just fine.)</dd> 
<dt>Call by reference.</dt> 
<dd>All function parameters must be pointers.</dd> 
<dt>Column-major arrays.</dt> 
<dd>Suppose a function returns an array with 5 rows and 3 columns in an array <i>z</i> and in the call you have declared a leading dimension of 7. The FORTRAN and equivalent C references are:  <pre>	z(1,1)		z[0]
	z(2,1)		z[1]
	z(5,1)		z[4]
	z(1,2)		z[7]
	z(1,3)		z[14]
	z(i,j)		z[(i-1) + (j-1)*7]</pre> </dd>
</dl> <h3>User-supplied Function</h3>
<p><i>fcn</i> is the name of the user-supplied subroutine which calculates the functions. In FORTRAN, <i>fcn</i> must be declared in an external statement in the user calling program, and should be written as follows:</p>

<pre>  subroutine fcn(m,n,x,fvec,fjrow,iflag)
  integer m,n,iflag
  double precision x(n),fvec(m),fjrow(n)
  ----------
  if iflag = 1 calculate the functions at x and
  return this vector in fvec. Do not alter fjac.
  if iflag = i calculate row (i-1) of the
  Jacobian at x and return this vector in fjrow.
  ----------
  return
  end</pre>
<p>In C, <i>fcn</i> should be written as follows:</p>

<pre>  void fcn(int *m, int *n, double *x, double *fvec, double *fjrow,
           int *iflag)
  {
    /* If iflag = 1 calculate the functions at x and return the
       values in fvec[0] through fvec[m-1].  Do not alter fjac.
       If iflag = i calculate row (i-1) of the Jacobian
       at x and return the vector in fjrow. */
  }</pre>
<p><i>iflag</i> is an input integer which specifies whether a function value or Jacobian row is to be calculated. The value of <i>iflag</i> should not be changed by <i>fcn</i> unless the user wants to terminate execution of <b>lmstr_</b> (or <b>lmstr1_</b>). In this case set <i>iflag</i> to a negative integer.</p> <h3>Parameters for both <b>lmstr_</b> and <b>lmstr1_</b></h3>
<p><i>m</i> is a positive integer input variable set to the number of functions.</p>
<p><i>n</i> is a positive integer input variable set to the number of variables. <i>n</i> must not exceed <i>m</i>.</p>
<p><i>x</i> is an array of length <i>n</i>. On input <i>x</i> must contain an initial estimate of the solution vector. On output <i>x</i> contains the final estimate of the solution vector.</p>
<p><i>fvec</i> is an output array of length <i>m</i> which contains the functions evaluated at the output <i>x</i>.</p>
<p><i>fjrow</i> is an output array of length <i>n</i> which is set to one row of the Jacobian evaluated at <i>x</i>.</p>
<p><i>fjac</i> is an output <i>m</i> by <i>n</i> array. The upper <i>n</i> by <i>n</i> submatrix of <i>fjac</i> contains an upper triangular matrix <b>r</b> with diagonal elements of nonincreasing magnitude such that</p>
<p> <br/> t t t <br/> p *(jac *jac)*p = r *r,</p>
<p>where <i>p</i> is a permutation matrix and <b>jac</b> is the final calculated Jacobian. Column <b>j</b> of <i>p</i> is column <i>ipvt</i>(<b>j</b>) (see below) of the identity matrix. The lower trapezoidal part of <i>fjac</i> contains information generated during the computation of <b>r</b>.</p>
<p><i>ldfjac</i> is a positive integer input variable not less than <i>m</i> which specifies the leading dimension of the array <i>fjac</i>.</p> <h3>Parameters for <b>lmstr1_</b></h3>
<p><i>tol</i> is a nonnegative input variable. Termination occurs when the algorithm estimates either that the relative error in the sum of squares is at most <i>tol</i> or that the relative error between <i>x</i> and the solution is at most <i>tol</i>.</p>
<p><i>info</i> is an integer output variable. if the user has terminated execution, <i>info</i> is set to the (negative) value of iflag. see description of <i>fcn</i>. otherwise, <i>info</i> is set as follows.</p>
<p> <br/> <i>info</i> = 0 improper input parameters.</p>
<p> <br/> <i>info</i> = 1 algorithm estimates that the relative error in the sum of squares is at most <i>tol</i>.</p>
<p> <br/> <i>info</i> = 2 algorithm estimates that the relative error between x and the solution is at most <i>tol</i>.</p>
<p> <br/> <i>info</i> = 3 conditions for <i>info</i> = 1 and <i>info</i> = 2 both hold.</p>
<p> <br/> <i>info</i> = 4 <i>fvec</i> is orthogonal to the columns of the Jacobian to machine precision.</p>
<p> <br/> <i>info</i> = 5 number of calls to <i>fcn</i> has reached or exceeded 100*(<i>n</i>+1).</p>
<p> <br/> <i>info</i> = 6 <i>tol</i> is too small. no further reduction in the sum of squares is possible.</p>
<p> <br/> <i>info</i> = 7 <i>tol</i> is too small. no further improvement in the approximate solution x is possible.</p>
<p><i>wa</i> is a work array of length <i>lwa</i>.</p>
<p><i>lwa</i> is an integer input variable not less than <i>m</i>*<i>n</i> + 5*<i>n</i> + <i>m</i> for <b>lmder1</b>, or 5*<i>n</i>+<i>m</i> for <b>lmstr1_</b>.</p> <h3>Parameters for <b>lmstr_</b></h3>
<p><i>ftol</i> is a nonnegative input variable. Termination occurs when both the actual and predicted relative reductions in the sum of squares are at most <i>ftol</i>. Therefore, <i>ftol</i> measures the relative error desired in the sum of squares.</p>
<p><i>xtol</i> is a nonnegative input variable. Termination occurs when the relative error between two consecutive iterates is at most <i>xtol</i>. Therefore, <i>xtol</i> measures the relative error desired in the approximate solution.</p>
<p><i>gtol</i> is a nonnegative input variable. Termination occurs when the cosine of the angle between <i>fvec</i> and any column of the Jacobian is at most <i>gtol</i> in absolute value. Therefore, <i>gtol</i> measures the orthogonality desired between the function vector and the columns of the Jacobian.</p>
<p><i>maxfev</i> is a positive integer input variable. Termination occurs when the number of calls to <i>fcn</i> is at least <i>maxfev</i> by the end of an iteration.</p>
<p><i>diag</i> is an array of length <i>n</i>. If <i>mode</i> = 1 (see below), <i>diag</i> is internally set. If <i>mode</i> = 2, <i>diag</i> must contain positive entries that serve as multiplicative scale factors for the variables.</p>
<p><i>mode</i> is an integer input variable. If <i>mode</i> = 1, the variables will be scaled internally. If <i>mode</i> = 2, the scaling is specified by the input <i>diag</i>. Other values of mode are equivalent to <i>mode</i> = 1.</p>
<p><i>factor</i> is a positive input variable used in determining the initial step bound. This bound is set to the product of <i>factor</i> and the euclidean norm of <i>diag</i>*<i>x</i> if the latter is nonzero, or else to <i>factor</i> itself. In most cases factor should lie in the interval (.1,100.). 100. is a generally recommended value.</p>
<p><i>nprint</i> is an integer input variable that enables controlled printing of iterates if it is positive. In this case, fcn is called with <i>iflag</i> = 0 at the beginning of the first iteration and every <i>nprint</i> iterations thereafter and immediately prior to return, with <i>x</i> and <i>fvec</i> available for printing. If <i>nprint</i> is not positive, no special calls of fcn with <i>iflag</i> = 0 are made.</p>
<p><i>info</i> is an integer output variable. If the user has terminated execution, info is set to the (negative) value of iflag. See description of fcn. Otherwise, info is set as follows.</p>
<p> <br/> <i>info</i> = 0 improper input parameters.</p>
<p> <br/> <i>info</i> = 1 both actual and predicted relative reductions in the sum of squares are at most <i>ftol</i>.</p>
<p> <br/> <i>info</i> = 2 relative error between two consecutive iterates is at most <i>xtol</i>.</p>
<p> <br/> <i>info</i> = 3 conditions for <i>info</i> = 1 and <i>info</i> = 2 both hold.</p>
<p> <br/> <i>info</i> = 4 the cosine of the angle between fvec and any column of the Jacobian is at most gtol in absolute value.</p>
<p> <br/> <i>info</i> = 5 number of calls to <i>fcn</i> has reached or exceeded maxfev.</p>
<p> <br/> <i>info</i> = 6 <i>ftol</i> is too small. No further reduction in the sum of squares is possible.</p>
<p> <br/> <i>info</i> = 7 <i>xtol</i> is too small. No further improvement in the approximate solution x is possible.</p>
<p> <br/> <i>info</i> = 8 <i>gtol</i> is too small. <i>fvec</i> is orthogonal to the columns of the Jacobian to machine precision.</p>
<p><i>nfev</i> is an integer output variable set to the number of calls to <i>fcn</i> with <i>iflag</i> = 1.</p>
<p><i>njev</i> is an integer output variable set to the number of calls to fcn with <i>iflag</i> = 2.</p>
<p><i>ipvt</i> is an integer output array of length <i>n</i>. <i>ipvt</i> defines a permutation matrix <i>p</i> such that <i>jac</i>*<i>p</i> = <i>q</i>*<i>r</i>, where <i>jac</i> is the final calculated Jacobian, <i>q</i> is orthogonal (not stored), and <i>r</i> is upper triangular with diagonal elements of nonincreasing magnitude. Column <b>j</b> of <i>p</i> is column <i>ipvt</i>(<b>j</b>) of the identity matrix.</p>
<p><i>qtf</i> is an output array of length <i>n</i> which contains the first <i>n</i> elements of the vector (<i>q</i> transpose)*<i>fvec</i>.</p>
<p><i>wa1</i>, <i>wa2</i>, and <i>wa3</i> are work arrays of length <i>n</i>.</p>
<p><i>wa4</i> is a work array of length <i>m</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-lmdif/">lmdif</a></b>(3), <b>lmdif1</b>(3), <b>lmder</b>(3), <b>lmder1</b>(3).</p> <h2>AUTHORS</h2>
<p>Jorge More', Burt Garbow, and Ken Hillstrom at Argonne National Laboratory. This manual page was written by Jim Van Zandt &lt;jrv@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
