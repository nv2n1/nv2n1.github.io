---
title: "hybrd1_(3)"
name: "hybrd1_"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hybrd1_/"
description: "hybrd_, hybrd1_ – find a zero of a system of nonlinear function"
---

<p>hybrd_, hybrd1_ – find a zero of a system of nonlinear function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;minpack.h&gt;</code></pre><p>void hybrd1_ ( void (*fcn)( int *n, double *x, double *fvec, int *iflag),</p><pre><code>int *n, double *x, double *fvec,
double *tol, int *info, double *wa,
int *lwa);</code></pre><p>void hybrd_ ( void (*fcn)( int * n, double *x, double *fvec, int *iflag),</p><pre><code>int *n, double *x, double *fvec,
double *xtol, int *maxfev, int *ml, int *mu,
double *epsfcn, double *diag, int *mode, double *factor, int *nprint, int *info,
int *nfev, double *fjac, int *ldfjac,
double *r, int *lr, double *qtf,
double *wa1, double *wa2, double *wa3, double *wa4);</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of <b>hybrd_</b> is to find a zero of a system of <i>n</i> nonlinear functions in <i>n</i> variables by a modification of the Powell hybrid method. The user must provide a subroutine which calculates the functions. The Jacobian is then calculated by a forward-difference approximation.</p>
<p><b>hybrd1_</b> serves the same function but has a simplified calling sequence. <br/>
</p> <h3>Language notes</h3>
<p><b>hybrd_</b> and <b>hybrd1_</b> are written in FORTRAN. If calling from C, keep these points in mind:</p>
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
</dl> <h3>Parameters for both functions</h3>
<p><i>fcn</i> is the name of the user-supplied subroutine which calculates the functions. In FORTRAN, <i>fcn</i> must be declared in an external statement in the user calling program, and should be written as follows:</p>

<pre>subroutine fcn(n,x,fvec,iflag)
integer n,iflag
double precision x(n),fvec(n)
----------
calculate the functions at x and
return this vector in fvec.
---------
return
end</pre>

<p>In C, <i>fcn</i> should be written as follows:</p>

<pre>  void fcn(int *n, double *x, double *fvec, int *iflag)
  {
    /* calculate the functions at x and
       return this vector in fvec. */
  }</pre>
<p>The value of <i>iflag</i> should not be changed by <i>fcn</i> unless the user wants to terminate execution of <b>hybrd_</b>. In this case set <i>iflag</i> to a negative integer.</p>
<p><i>n</i> is a positive integer input variable set to the number of functions and variables.</p>
<p><i>x</i> is an array of length <i>n</i>. On input <i>x</i> must contain an initial estimate of the solution vector. On output <i>x</i> contains the final estimate of the solution vector.</p>
<p><i>fvec</i> is an output array of length <i>n</i> which contains the functions evaluated at the output <i>x</i>.</p> <h3>Parameters for <b>hybrd1_</b></h3>
<p><i>tol</i> is a nonnegative input variable. Termination occurs when the algorithm estimates that the relative error between <i>x</i> and the solution is at most <i>tol</i>.</p>
<p><i>info</i> is an integer output variable. If the user has terminated execution, <i>info</i> is set to the (negative) value of <i>iflag</i>. See description of <i>fcn</i>. Otherwise, <i>info</i> is set as follows.</p>
<p><i>info</i> = 0 improper input parameters.</p>
<p><i>info</i> = 1 algorithm estimates that the relative error <br/> between <i>x</i> and the solution is at most <i>tol</i>.</p>
<p><i>info</i> = 2 number of calls to fcn has reached or exceeded <br/> 200*(<i>n</i>+1).</p>
<p><i>info</i> = 3 <i>tol</i> is too small. No further improvement in <br/> the approximate solution <i>x</i> is possible.</p>
<p><i>info</i> = 4 iteration is not making good progress.</p>
<p><i>wa</i> is a work array of length <i>lwa</i>.</p>
<p><i>lwa</i> is a positive integer input variable not less than (<i>n</i>*(3*<i>n</i>+13))/2.</p> <h3>Parameters for <b>hybrd_</b></h3>
<p><i>xtol</i> is a nonnegative input variable. Termination occurs when the relative error between two consecutive iterates is at most <i>xtol</i>.</p>
<p><i>maxfev</i> is a positive integer input variable. Termination occurs when the number of calls to <i>fcn</i> is at least <i>maxfev</i> by the end of an iteration.</p>
<p><i>ml</i> is a nonnegative integer input variable which specifies the number of subdiagonals within the band of the jacobian matrix. If the Jacobian is not banded, set <i>ml</i> to at least <i>n</i> - 1.</p>
<p><i>mu</i> is a nonnegative integer input variable which specifies the number of superdiagonals within the band of the jacobian matrix. If the jacobian is not banded, set mu to at least <i>n</i> - 1.</p>
<p><i>epsfcn</i> is an input variable used in determining a suitable step length for the forward-difference approximation. This approximation assumes that the relative errors in the functions are of the order of <i>epsfcn</i>. If <i>epsfcn</i> is less than the machine precision, it is assumed that the relative errors in the functions are of the order of the machine precision.</p>
<p><i>diag</i> is an array of length <i>n</i>. If <i>mode</i> = 1 (see below), <i>diag</i> is internally set. If <i>mode</i> = 2, <i>diag</i> must contain positive entries that serve as multiplicative scale factors for the variables.</p>
<p><i>mode</i> is an integer input variable. If <i>mode</i> = 1, the variables will be scaled internally. If <i>mode</i> = 2, the scaling is specified by the input <i>diag</i>. Other values of mode are equivalent to <i>mode</i> = 1.</p>
<p><i>factor</i> is a positive input variable used in determining the initial step bound. This bound is set to the product of <i>factor</i> and the euclidean norm of diag*x if nonzero, or else to <i>factor</i> itself. In most cases factor should lie in the interval (.1,100.). 100. Is a generally recommended value.</p>
<p><i>nprint</i> is an integer input variable that enables controlled printing of iterates if it is positive. In this case, <i>fcn</i> is called with <i>iflag</i> = 0 at the beginning of the first iteration and every nprint iterations thereafter and immediately prior to return, with <i>x</i> and <i>fvec</i> available for printing. If <i>nprint</i> is not positive, no special calls of <i>fcn</i> with <i>iflag</i> = 0 are made.</p>
<p><i>info</i> is an integer output variable. If the user has terminated execution, <i>info</i> is set to the (negative) value of <i>iflag</i>. See description of <i>fcn</i>. Otherwise, <i>info</i> is set as follows.</p>
<p><i>info</i> = 0 improper input parameters.</p>
<p><i>info</i> = 1 relative error between two consecutive iterates <br/> is at most <i>xtol</i>.</p>
<p><i>info</i> = 2 number of calls to <i>fcn</i> has reached or exceeded <br/> <i>maxfev</i>.</p>
<p><i>info</i> = 3 <i>xtol</i> is too small. No further improvement in <br/> the approximate solution <i>x</i> is possible.</p>
<p><i>info</i> = 4 iteration is not making good progress, as <br/> measured by the improvement from the last <br/> five jacobian evaluations.</p>
<p><i>info</i> = 5 iteration is not making good progress, as <br/> measured by the improvement from the last <br/> ten iterations.</p>
<p><i>nfev</i> is an integer output variable set to the number of calls to <i>fcn</i>.</p>
<p><i>fjac</i> is an output <i>n</i> by <i>n</i> array which contains the orthogonal matrix <i>q</i> produced by the <i>qr</i> factorization of the final approximate jacobian.</p>
<p><i>ldfjac</i> is a positive integer input variable not less than <i>n</i> which specifies the leading dimension of the array <i>fjac</i>.</p>
<p><i>r</i> is an output array of length <i>lr</i> which contains the upper triangular matrix produced by the <i>qr</i> factorization of the final approximate Jacobian, stored rowwise.</p>
<p><i>lr</i> is a positive integer input variable not less than (<i>n</i>*(<i>n</i>+1))/2.</p>
<p><i>qtf</i> is an output array of length <i>n</i> which contains the vector (q transpose)*<i>fvec</i>.</p>
<p><i>wa1</i>, <i>wa2</i>, <i>wa3</i>, and <i>wa4</i> are work arrays of length <i>n</i>.</p>
 <h2>SEE ALSO</h2>
<p><b>hybrj</b>(3), <b>hybrj1</b>(3).</p>
 <h2>AUTHORS</h2>
<p>Burton S. Garbow, Kenneth E. Hillstrom, Jorge J. More. <br/> This manual page was written by Jim Van Zandt &lt;jrv@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
