---
title: "nlopt_minimize_constrained(3)"
name: "nlopt_minimize_constrained"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nlopt_minimize_constrained/"
description: "nlopt_minimize_constrained – Minimize a multivariate nonlinear function subject to nonlinear constraints"
---

<p>nlopt_minimize_constrained – Minimize a multivariate nonlinear function subject to nonlinear constraints</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nlopt.h&gt;
nlopt_result nlopt_minimize_constrained(nlopt_algorithm algorithm,
                            int n,
                            nlopt_func f,
                            void* f_data,
                            int m,
                            nlopt_func fc,
                            void* fc_data,
                            ptrdiff_t fc_datum_size,
                            const double* lb,
                            const double* ub,
                            double* x,
                            double* minf,
                            double minf_max,
                            double ftol_rel,
                            double ftol_abs,
                            double xtol_rel,
                            const double* xtol_abs,
                            int maxeval,
                            double maxtime);
You should link the resulting program with the linker flags
-lnlopt -lm on Unix.</code></pre><h2>DESCRIPTION</h2>
<p><b>nlopt_minimize_constrained</b>() attempts to minimize a nonlinear function <i>f</i> of <i>n</i> design variables, subject to <i>m</i> nonlinear constraints described by the function <i>fc</i> (see below), using the specified <i>algorithm</i>. The minimum function value found is returned in <i>minf</i>, with the corresponding design variable values returned in the array <i>x</i> of length <i>n</i>. The input values in <i>x</i> should be a starting guess for the optimum. The inputs <i>lb</i> and <i>ub</i> are arrays of length <i>n</i> containing lower and upper bounds, respectively, on the design variables <i>x</i>. The other parameters specify stopping criteria (tolerances, the maximum number of function evaluations, etcetera) and other information as described in more detail below. The return value is a integer code indicating success (positive) or failure (negative), as described below.</p>
<p>By changing the parameter <i>algorithm</i> among several predefined constants described below, one can switch easily between a variety of minimization algorithms. Some of these algorithms require the gradient (derivatives) of the function to be supplied via <i>f</i>, and other algorithms do not require derivatives. Some of the algorithms attempt to find a global minimum within the given bounds, and others find only a local minimum. Most of the algorithms only handle the case where <i>m</i> is zero (no explicit nonlinear constraints); the only algorithms that currently support positive <i>m</i> are <b>NLOPT_LD_MMA</b> and <b>NLOPT_LN_COBYLA</b>.</p>
<p>The <b>nlopt_minimize_constrained</b> function is a wrapper around several free/open-source minimization packages, as well as some new implementations of published optimization algorithms. You could, of course, compile and call these packages separately, and in some cases this will provide greater flexibility than is available via the <b>nlopt_minimize_constrained</b> interface. However, depending upon the specific function being minimized, the different algorithms will vary in effectiveness. The intent of <b>nlopt_minimize_constrained</b> is to allow you to quickly switch between algorithms in order to experiment with them for your problem, by providing a simple unified interface to these subroutines.</p> <h2>OBJECTIVE FUNCTION</h2>
<p><b>nlopt_minimize_constrained</b>() minimizes an objective function <i>f</i> of the form:</p>
<p><b> double f(int </b><i>n</i><b>,</b> <br/> <b> const double* </b><i>x</i><b>,</b> <br/> <b> double* </b><i>grad</i><b>,</b> <br/> <b> void* </b><i>f_data</i><b>);</b></p>
<p>The return value should be the value of the function at the point <i>x</i>, where <i>x</i> points to an array of length <i>n</i> of the design variables. The dimension <i>n</i> is identical to the one passed to <b>nlopt_minimize_constrained</b>().</p>
<p>In addition, if the argument <i>grad</i> is not NULL, then <i>grad</i> points to an array of length <i>n</i> which should (upon return) be set to the gradient of the function with respect to the design variables at <i>x</i>. That is, <i>grad[i]</i> should upon return contain the partial derivative df/dx[i], for 0 &lt;= i &lt; n, if <i>grad</i> is non-NULL. Not all of the optimization algorithms (below) use the gradient information: for algorithms listed as &quot;derivative-free,&quot; the <i>grad</i> argument will always be NULL and need never be computed. (For algorithms that do use gradient information, however, <i>grad</i> may still be NULL for some calls.)</p>
<p>The <i>f_data</i> argument is the same as the one passed to <b>nlopt_minimize_constrained</b>(), and may be used to pass any additional data through to the function. (That is, it may be a pointer to some caller-defined data structure/type containing information your function needs, which you convert from void* by a typecast.)</p>
 <h2>BOUND CONSTRAINTS</h2>
<p>Most of the algorithms in NLopt are designed for minimization of functions with simple bound constraints on the inputs. That is, the input vectors x[i] are constrainted to lie in a hyperrectangle lb[i] &lt;= x[i] &lt;= ub[i] for 0 &lt;= i &lt; n, where <i>lb</i> and <i>ub</i> are the two arrays passed to <b>nlopt_minimize_constrained</b>().</p>
<p>However, a few of the algorithms support partially or totally unconstrained optimization, as noted below, where a (totally or partially) unconstrained design variable is indicated by a lower bound equal to -Inf and/or an upper bound equal to +Inf. Here, Inf is the IEEE-754 floating-point infinity, which (in ANSI C99) is represented by the macro INFINITY in math.h. Alternatively, for older C versions you may also use the macro HUGE_VAL (also in math.h).</p>
<p>With some of the algorithms, especially those that do not require derivative information, a simple (but not especially efficient) way to implement arbitrary nonlinear constraints is to return Inf (see above) whenever the constraints are violated by a given input <i>x</i>. More generally, there are various ways to implement constraints by adding &quot;penalty terms&quot; to your objective function, which are described in the optimization literature. A much more efficient way to specify nonlinear constraints is described below, but is only supported by a small subset of the algorithms.</p> <h2>NONLINEAR CONSTRAINTS</h2>
<p>The <b>nlopt_minimize_constrained</b> function also allows you to specify <i>m</i> nonlinear constraints via the function <i>fc</i>, where <i>m</i> is any nonnegative integer. However, nonzero <i>m</i> is currently only supported by the <b>NLOPT_LD_MMA</b> and <b>NLOPT_LN_COBYLA</b> algorithms below.</p>
<p>In particular, the nonlinear constraints are of the form <i>fc</i>(<i>x</i>) &lt;= 0, where the function <i>fc</i> is of the same form as the objective function described above:</p>
<p><b> double fc(int </b><i>n</i><b>,</b> <br/> <b> const double* </b><i>x</i><b>,</b> <br/> <b> double* </b><i>grad</i><b>,</b> <br/> <b> void* </b><i>fc_datum</i><b>);</b></p>
<p>The return value should be the value of the constraint at the point <i>x</i>, where the dimension <i>n</i> is identical to the one passed to <b>nlopt_minimize_constrained</b>(). As for the objective function, if the argument <i>grad</i> is not NULL, then <i>grad</i> points to an array of length <i>n</i> which should (upon return) be set to the gradient of the function with respect to <i>x</i>. (For any algorithm listed as &quot;derivative-free&quot; below, the <i>grad</i> argument will always be NULL and need never be computed.)</p>
<p>The <i>fc_datum</i> argument is based on the <i>fc_data</i> argument passed to <b>nlopt_minimize_constrained</b>(), and may be used to pass any additional data through to the function, and is used to distinguish between different constraints.</p>
<p>In particular, the constraint function <i>fc</i> will be called (at most) <i>m</i> times for each <i>x</i>, and the i-th constraint (0 &lt;= i &lt; <i>m</i>) will be passed an <i>fc_datum</i> argument equal to <i>fc_data</i> offset by i * <i>fc_datum_size</i>. For example, suppose that you have a data structure of type &quot;foo&quot; that describes the data needed by each constraint, and you store the information for the constraints in an array &quot;foo data[m]&quot;. In this case, you would pass &quot;data&quot; as the <i>fc_data</i> parameter to <b>nlopt_minimize_constrained</b>, and &quot;sizeof(foo)&quot; as the <i>fc_datum_size</i> parameter. Then, your <i>fc</i> function would be called <i>m</i> times for each point, and be passed &amp;data[0] through &amp;data[m-1] in sequence.</p> <h2>ALGORITHMS</h2>
<p>The <i>algorithm</i> parameter specifies the optimization algorithm (for more detail on these, see the README files in the source-code subdirectories), and can take on any of the following constant values. Constants with <b>_G{N,D}_</b> in their names refer to global optimization methods, whereas <b>_L{N,D}_</b> refers to local optimization methods (that try to find a local minimum starting from the starting guess <i>x</i>). Constants with <b>_{G,L}N_</b> refer to non-gradient (derivative-free) algorithms that do not require the objective function to supply a gradient, whereas <b>_{G,L}D_</b> refers to derivative-based algorithms that require the objective function to supply a gradient. (Especially for local optimization, derivative-based algorithms are generally superior to derivative-free ones: the gradient is good to have <i>if</i> you can compute it cheaply, e.g. via an adjoint method.)</p>
<dl> 
<dt><b>NLOPT_GN_DIRECT_L</b></dt> 
<dd>Perform a global (G) derivative-free (N) optimization using the DIRECT-L search algorithm by Jones et al. as modified by Gablonsky et al. to be more weighted towards local search. Does not support unconstrainted optimization. There are also several other variants of the DIRECT algorithm that are supported: <b>NLOPT_GN_DIRECT</b>, which is the original DIRECT algorithm; <b>NLOPT_GN_DIRECT_L_RAND</b>, a slightly randomized version of DIRECT-L that may be better in high-dimensional search spaces; <b>NLOPT_GN_DIRECT_NOSCAL</b>, <b>NLOPT_GN_DIRECT_L_NOSCAL</b>, and <b>NLOPT_GN_DIRECT_L_RAND_NOSCAL</b>, which are versions of DIRECT where the dimensions are not rescaled to a unit hypercube (which means that dimensions with larger bounds are given more weight).</dd> 
<dt><b>NLOPT_GN_ORIG_DIRECT_L</b></dt> 
<dd>A global (G) derivative-free optimization using the DIRECT-L algorithm as above, along with <b>NLOPT_GN_ORIG_DIRECT</b> which is the original DIRECT algorithm. Unlike <b>NLOPT_GN_DIRECT_L</b> above, these two algorithms refer to code based on the original Fortran code of Gablonsky et al., which has some hard-coded limitations on the number of subdivisions etc. and does not support all of the NLopt stopping criteria, but on the other hand supports arbitrary nonlinear constraints as described above.</dd> 
<dt><b>NLOPT_GD_STOGO</b></dt> 
<dd>Global (G) optimization using the StoGO algorithm by Madsen et al. StoGO exploits gradient information (D) (which must be supplied by the objective) for its local searches, and performs the global search by a branch-and-bound technique. Only bound-constrained optimization is supported. There is also another variant of this algorithm, <b>NLOPT_GD_STOGO_RAND</b>, which is a randomized version of the StoGO search scheme. The StoGO algorithms are only available if NLopt is compiled with C++ enabled, and should be linked via -lnlopt_cxx (via a C++ compiler, in order to link the C++ standard libraries).</dd> 
<dt><b>NLOPT_LN_NELDERMEAD</b></dt> 
<dd>Perform a local (L) derivative-free (N) optimization, starting at <i>x</i>, using the Nelder-Mead simplex algorithm, modified to support bound constraints. Nelder-Mead, while popular, is known to occasionally fail to converge for some objective functions, so it should be used with caution. Anecdotal evidence, on the other hand, suggests that it works fairly well for discontinuous objectives. See also <b>NLOPT_LN_SBPLX</b> below.</dd> 
<dt><b>NLOPT_LN_SBPLX</b></dt> 
<dd>Perform a local (L) derivative-free (N) optimization, starting at <i>x</i>, using an algorithm based on the Subplex algorithm of Rowan et al., which is an improved variant of Nelder-Mead (above). Our implementation does not use Rowan's original code, and has some minor modifications such as explicit support for bound constraints. (Like Nelder-Mead, Subplex often works well in practice, even for discontinuous objectives, but there is no rigorous guarantee that it will converge.) Nonlinear constraints can be crudely supported by returning +Inf when the constraints are violated, as explained above.</dd> 
<dt><b>NLOPT_LN_PRAXIS</b></dt> 
<dd>Local (L) derivative-free (N) optimization using the principal-axis method, based on code by Richard Brent. Designed for unconstrained optimization, although bound constraints are supported too (via the inefficient method of returning +Inf when the constraints are violated).</dd> 
<dt><b>NLOPT_LD_LBFGS</b></dt> 
<dd>Local (L) gradient-based (D) optimization using the limited-memory BFGS (L-BFGS) algorithm. (The objective function must supply the gradient.) Unconstrained optimization is supported in addition to simple bound constraints (see above). Based on an implementation by Luksan et al.</dd> 
<dt><b>NLOPT_LD_VAR2</b></dt> 
<dd>Local (L) gradient-based (D) optimization using a shifted limited-memory variable-metric method based on code by Luksan et al., supporting both unconstrained and bound-constrained optimization. <b>NLOPT_LD_VAR2</b> uses a rank-2 method, while <b>.B NLOPT_LD_VAR1</b> is another variant using a rank-1 method.</dd> 
<dt><b>NLOPT_LD_TNEWTON_PRECOND_RESTART</b></dt> 
<dd>Local (L) gradient-based (D) optimization using an LBFGS-preconditioned truncated Newton method with steepest-descent restarting, based on code by Luksan et al., supporting both unconstrained and bound-constrained optimization. There are several other variants of this algorithm: <b>NLOPT_LD_TNEWTON_PRECOND</b> (same without restarting), <b>NLOPT_LD_TNEWTON_RESTART</b> (same without preconditioning), and <b>NLOPT_LD_TNEWTON</b> (same without restarting or preconditioning).</dd> 
<dt><b>NLOPT_GN_CRS2_LM</b></dt> 
<dd>Global (G) derivative-free (N) optimization using the controlled random search (CRS2) algorithm of Price, with the &quot;local mutation&quot; (LM) modification suggested by Kaelo and Ali.</dd> 
<dt><b>NLOPT_GD_MLSL_LDS</b>, <b>NLOPT_GN_MLSL_LDS</b></dt> 
<dd>Global (G) derivative-based (D) or derivative-free (N) optimization using the multi-level single-linkage (MLSL) algorithm with a low-discrepancy sequence (LDS). This algorithm executes a quasi-random (LDS) sequence of local searches, with a clustering heuristic to avoid multiple local searches for the same local minimum. The local search uses the derivative/nonderivative algorithm set by <i>nlopt_set_local_search_algorithm</i> (currently defaulting to <i>NLOPT_LD_MMA</i> and <i>NLOPT_LN_COBYLA</i> for derivative/nonderivative searches, respectively). There are also two other variants, <b>NLOPT_GD_MLSL</b> and <b>NLOPT_GN_MLSL</b>, which use pseudo-random numbers (instead of an LDS) as in the original MLSL algorithm.</dd> 
<dt><b>NLOPT_LD_MMA</b></dt> 
<dd>Local (L) gradient-based (D) optimization using the method of moving asymptotes (MMA), or rather a refined version of the algorithm as published by Svanberg (2002). (NLopt uses an independent free-software/open-source implementation of Svanberg's algorithm.) The <b>NLOPT_LD_MMA</b> algorithm supports both bound-constrained and unconstrained optimization, and also supports an arbitrary number (<i>m</i>) of nonlinear constraints as described above.</dd> 
<dt><b>NLOPT_LN_COBYLA</b></dt> 
<dd>Local (L) derivative-free (N) optimization using the COBYLA algorithm of Powell (Constrained Optimization BY Linear Approximations). The <b>NLOPT_LN_COBYLA</b> algorithm supports both bound-constrained and unconstrained optimization, and also supports an arbitrary number (<i>m</i>) of nonlinear constraints as described above.</dd> 
<dt><b>NLOPT_LN_NEWUOA</b></dt> 
<dd>Local (L) derivative-free (N) optimization using a variant of the the NEWUOA algorithm of Powell, based on successive quadratic approximations of the objective function. We have modified the algorithm to support bound constraints. The original NEWUOA algorithm is also available, as <b>NLOPT_LN_NEWUOA</b>, but this algorithm ignores the bound constraints <i>lb</i> and <i>ub</i>, and so it should only be used for unconstrained problems.</dd>
</dl> <h2>STOPPING CRITERIA</h2>
<p>Multiple stopping criteria for the optimization are supported, as specified by the following arguments to <b>nlopt_minimize_constrained</b>(). The optimization halts whenever any one of these criteria is satisfied. In some cases, the precise interpretation of the stopping criterion depends on the optimization algorithm above (although we have tried to make them as consistent as reasonably possible), and some algorithms do not support all of the stopping criteria.</p>
<p>Important: you do not need to use all of the stopping criteria! In most cases, you only need one or two, and can set the remainder to values where they do nothing (as described below).</p>
<dl> 
<dt><b>minf_max</b></dt> 
<dd>Stop when a function value less than or equal to <i>minf_max</i> is found. Set to -Inf or NaN (see constraints section above) to disable.</dd> 
<dt><b>ftol_rel</b></dt> 
<dd>Relative tolerance on function value: stop when an optimization step (or an estimate of the minimum) changes the function value by less than <i>ftol_rel</i> multiplied by the absolute value of the function value. (If there is any chance that your minimum function value is close to zero, you might want to set an absolute tolerance with <i>ftol_abs</i> as well.) Disabled if non-positive.</dd> 
<dt><b>ftol_abs</b></dt> 
<dd>Absolute tolerance on function value: stop when an optimization step (or an estimate of the minimum) changes the function value by less than <i>ftol_abs</i>. Disabled if non-positive.</dd> 
<dt><b>xtol_rel</b></dt> 
<dd>Relative tolerance on design variables: stop when an optimization step (or an estimate of the minimum) changes every design variable by less than <i>xtol_rel</i> multiplied by the absolute value of the design variable. (If there is any chance that an optimal design variable is close to zero, you might want to set an absolute tolerance with <i>xtol_abs</i> as well.) Disabled if non-positive.</dd> 
<dt><b>xtol_abs</b></dt> 
<dd>Pointer to an array of length <i>n giving absolute tolerances on design variables: stop when an</i> optimization step (or an estimate of the minimum) changes every design variable <i>x</i>[i] by less than <i>xtol_abs</i>[i]. Disabled if non-positive, or if <i>xtol_abs</i> is NULL.</dd> 
<dt><b>maxeval</b></dt> 
<dd>Stop when the number of function evaluations exceeds <i>maxeval</i>. (This is not a strict maximum: the number of function evaluations may exceed <i>maxeval</i> slightly, depending upon the algorithm.) Disabled if non-positive.</dd> 
<dt><b>maxtime</b></dt> 
<dd>Stop when the optimization time (in seconds) exceeds <i>maxtime</i>. (This is not a strict maximum: the time may exceed <i>maxtime</i> slightly, depending upon the algorithm and on how slow your function evaluation is.) Disabled if non-positive.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The value returned is one of the following enumerated constants.</p> <h3>Successful termination (positive return values):</h3>
<dl> 
<dt><b>NLOPT_SUCCESS</b></dt> 
<dd>Generic success return value.</dd> 
<dt><b>NLOPT_MINF_MAX_REACHED</b></dt> 
<dd>Optimization stopped because <i>minf_max</i> (above) was reached.</dd> 
<dt><b>NLOPT_FTOL_REACHED</b></dt> 
<dd>Optimization stopped because <i>ftol_rel</i> or <i>ftol_abs</i> (above) was reached.</dd> 
<dt><b>NLOPT_XTOL_REACHED</b></dt> 
<dd>Optimization stopped because <i>xtol_rel</i> or <i>xtol_abs</i> (above) was reached.</dd> 
<dt><b>NLOPT_MAXEVAL_REACHED</b></dt> 
<dd>Optimization stopped because <i>maxeval</i> (above) was reached.</dd> 
<dt><b>NLOPT_MAXTIME_REACHED</b></dt> 
<dd>Optimization stopped because <i>maxtime</i> (above) was reached.</dd>
</dl> <h3>Error codes (negative return values):</h3>
<dl> 
<dt><b>NLOPT_FAILURE</b></dt> 
<dd>Generic failure code.</dd> 
<dt><b>NLOPT_INVALID_ARGS</b></dt> 
<dd>Invalid arguments (e.g. lower bounds are bigger than upper bounds, an unknown algorithm was specified, etcetera).</dd> 
<dt><b>NLOPT_OUT_OF_MEMORY</b></dt> 
<dd>Ran out of memory.</dd>
</dl> <h2>PSEUDORANDOM NUMBERS</h2>
<p>For stochastic optimization algorithms, we use pseudorandom numbers generated by the Mersenne Twister algorithm, based on code from Makoto Matsumoto. By default, the seed for the random numbers is generated from the system time, so that they will be different each time you run the program. If you want to use deterministic random numbers, you can set the seed by calling:</p>
<p><b> void nlopt_srand(unsigned long </b><i>seed</i><b>);</b></p>
<p>Some of the algorithms also support using low-discrepancy sequences (LDS), sometimes known as quasi-random numbers. NLopt uses the Sobol LDS, which is implemented for up to 1111 dimensions.</p> <h2>AUTHORS</h2>
<p>Written by Steven G. Johnson.</p>
<p>Copyright (c) 2007-2014 Massachusetts Institute of Technology.</p> <h2>SEE ALSO</h2>
<p>nlopt_minimize(3)</p>
