---
title: "mia-2dgroundtruthreg(1)"
name: "mia-2dgroundtruthreg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dgroundtruthreg/"
description: "mia-2dgroundtruthreg – Registration of a series of 2D images"
---

<p>mia-2dgroundtruthreg – Registration of a series of 2D images</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dgroundtruthreg -i &lt;in-file&gt; -o &lt;out-file&gt; -A &lt;alpha&gt; -B &lt;beta&gt; -R &lt;rho_thresh&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dgroundtruthreg</b> This program implements the non-linear registration based on Pseudo Ground Thruth for motion compensation of series of myocardial perfusion images as described in</p>

<p><a href="https://doi.org/10.1007/978-3-642-04268-3_21">Chao Li and Ying Sun, 'Nonrigid Registration of Myocardial Perfusion MRI Using Pseudo Ground Truth' , In Proc. Medical Image Computing and Computer-Assisted Intervention MICCAI 2009, 165-172, 2009.</a></p>
<p> <br/> Note that for this nonlinear motion correction a preceding linear registration step is usually required.</p> <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input perfusion data set  </dd> 
<dt>-o --out-file=(output, required); string</dt> 
<dd>output perfusion data set  </dd> 
<dt>-r --registered=reg</dt> 
<dd>file name base for registered files  </dd>
</dl> <h3>Preconditions</h3> <dl> 
<dt>-s --skip=2</dt> 
<dd>skip images at beginning of series  </dd> 
<dt>-P --passes=4</dt> 
<dd>number of registration passes  </dd>
</dl> <h3>Pseudo-Ground-Thruth</h3> <dl> 
<dt>-A --alpha=(required); double</dt> 
<dd>spacial neighborhood penalty weight  </dd> 
<dt>-B --beta=(required); double</dt> 
<dd>temporal second derivative penalty weight  </dd> 
<dt>-R --rho_thresh=(required); double</dt> 
<dd>correlation threshold for neighborhood analysis  </dd>
</dl> <h3>Registration</h3> <dl> 
<dt>-O --optimizer=gsl:opt=gd,step=0.1</dt> 
<dd>Optimizer used for minimization <br/> For supported plugins see PLUGINS:minimizer/singlecost</dd> 
<dt>-p --interpolator=bspline:d=3</dt> 
<dd>image interpolator kernel <br/> For supported plugins see PLUGINS:1d/splinekernel</dd> 
<dt>-l --mr-levels=3</dt> 
<dd>multi-resolution levels  </dd> 
<dt>-d --divcurl=20</dt> 
<dd>divcurl regularization weight  </dd> 
<dt> --divcurl-divider=4</dt> 
<dd>divcurl weight scaling with each new pass  </dd> 
<dt>-a --start-c-rate=32</dt> 
<dd>start coefficinet rate in spines, gets divided by --c-rate-divider with every pass  </dd> 
<dt> --c-rate-divider=4</dt> 
<dd>cofficient rate divider for each pass  </dd> 
<dt>-w --imageweight=1</dt> 
<dd>image cost weight  </dd>
</dl> <h3>Help &amp; Info</h3> <dl> 
<dt>-V --verbose=warning</dt> 
<dd>verbosity of output, print messages of given level and higher priorities. Supported priorities starting at lowest level are:  </dd>
</dl>
<p><i>trace</i> ‐ Function call trace</p>
<p><i>debug</i> ‐ Debug output</p>
<p><i>info</i> ‐ Low level messages</p>
<p><i>message</i> ‐ Normal messages</p>
<p><i>warning</i> ‐ Warnings</p>
<p><i>fail</i> ‐ Report test failures</p>
<p><i>error</i> ‐ Report errors</p>
<p><i>fatal</i> ‐ Report only fatal errors</p>
<dl> 
<dt> --copyright</dt> 
<dd>print copyright information  </dd> 
<dt>-h --help</dt> 
<dd>print this help  </dd> 
<dt>-? --usage</dt> 
<dd>print a short help  </dd> 
<dt> --version</dt> 
<dd>print the version number and exit  </dd>
</dl> <h3>Processing</h3> <dl> 
<dt> --threads=-1</dt> 
<dd>Maxiumum number of threads to use for processing,This number should be lower or equal to the number of logical processor cores in the machine. (-1: automatic estimation).  </dd>
</dl> <h2>PLUGINS: 1d/splinekernel</h2>
<dl> 
<dt><b>bspline</b></dt> 
<dd>B-spline kernel creation , supported parameters are:</dd>
</dl>

<p><i>d</i> = 3; int in [0, 5]</p><p>Spline degree.</p> <dl> 
<dt><b>omoms</b></dt> 
<dd>OMoms-spline kernel creation, supported parameters are:</dd>
</dl>

<p><i>d</i> = 3; int in [3, 3]</p><p>Spline degree.</p> <h2>PLUGINS: minimizer/singlecost</h2>
<dl> 
<dt><b>gdas</b></dt> 
<dd>Gradient descent with automatic step size correction., supported parameters are:</dd>
</dl>

<p><i>ftolr</i> = 0; double in [0, inf)</p><p>Stop if the relative change of the criterion is below..</p> <p><i>max-step</i> = 2; double in (0, inf)</p><p>Maximal absolute step size.</p> <p><i>maxiter</i> = 200; uint in [1, inf)</p><p>Stopping criterion: the maximum number of iterations.</p> <p><i>min-step</i> = 0.1; double in (0, inf)</p><p>Minimal absolute step size.</p> <p><i>xtola</i> = 0.01; double in [0, inf)</p><p>Stop if the inf-norm of the change applied to x is below this value..</p> <dl> 
<dt><b>gdsq</b></dt> 
<dd>Gradient descent with quadratic step estimation, supported parameters are:</dd>
</dl>

<p><i>ftolr</i> = 0; double in [0, inf)</p><p>Stop if the relative change of the criterion is below..</p> <p><i>gtola</i> = 0; double in [0, inf)</p><p>Stop if the inf-norm of the gradient is below this value..</p> <p><i>maxiter</i> = 100; uint in [1, inf)</p><p>Stopping criterion: the maximum number of iterations.</p> <p><i>scale</i> = 2; double in (1, inf)</p><p>Fallback fixed step size scaling.</p> <p><i>step</i> = 0.1; double in (0, inf)</p><p>Initial step size.</p> <p><i>xtola</i> = 0; double in [0, inf)</p><p>Stop if the inf-norm of x-update is below this value..</p> <dl> 
<dt><b>gsl</b></dt> 
<dd>optimizer plugin based on the multimin optimizers of the GNU Scientific Library (GSL) https://www.gnu.org/software/gsl/, supported parameters are:</dd>
</dl>

<p><i>eps</i> = 0.01; double in (0, inf)</p><p>gradient based optimizers: stop when |grad| &lt; eps, simplex: stop when simplex size &lt; eps..</p> <p><i>iter</i> = 100; uint in [1, inf)</p><p>maximum number of iterations.</p> <p><i>opt</i> = gd; dict</p><p>Specific optimizer to be used.. Supported values are:</p><p><i>simplex</i> ‐ Simplex algorithm of Nelder and Mead</p>
<p><i>cg-fr</i> ‐ Flecher-Reeves conjugate gradient algorithm</p>
<p><i>cg-pr</i> ‐ Polak-Ribiere conjugate gradient algorithm</p>
<p><i>bfgs</i> ‐ Broyden-Fletcher-Goldfarb-Shann</p>
<p><i>bfgs2</i> ‐ Broyden-Fletcher-Goldfarb-Shann (most efficient version)</p>
<p><i>gd</i> ‐ Gradient descent.</p>
 <p><i>step</i> = 0.001; double in (0, inf)</p><p>initial step size.</p> <p><i>tol</i> = 0.1; double in (0, inf)</p><p>some tolerance parameter.</p> <dl> 
<dt><b>nlopt</b></dt> 
<dd>Minimizer algorithms using the NLOPT library, for a description of the optimizers please see 'http://ab-initio.mit.edu/wiki/index.php/NLopt_Algorithms', supported parameters are:</dd>
</dl>

<p><i>ftola</i> = 0; double in [0, inf)</p><p>Stopping criterion: the absolute change of the objective value is below this value.</p> <p><i>ftolr</i> = 0; double in [0, inf)</p><p>Stopping criterion: the relative change of the objective value is below this value.</p> <p><i>higher</i> = inf; double</p><p>Higher boundary (equal for all parameters).</p> <p><i>local-opt</i> = none; dict</p><p>local minimization algorithm that may be required for the main minimization algorithm.. Supported values are:</p><p><i>gn-direct</i> ‐ Dividing Rectangles</p>
<p><i>gn-direct-l</i> ‐ Dividing Rectangles (locally biased)</p>
<p><i>gn-direct-l-rand</i> ‐ Dividing Rectangles (locally biased, randomized)</p>
<p><i>gn-direct-noscal</i> ‐ Dividing Rectangles (unscaled)</p>
<p><i>gn-direct-l-noscal</i> ‐ Dividing Rectangles (unscaled, locally biased)</p>
<p><i>gn-direct-l-rand-noscale</i> ‐ Dividing Rectangles (unscaled, locally biased, randomized)</p>
<p><i>gn-orig-direct</i> ‐ Dividing Rectangles (original implementation)</p>
<p><i>gn-orig-direct-l</i> ‐ Dividing Rectangles (original implementation, locally biased)</p>
<p><i>ld-lbfgs-nocedal</i> ‐ None</p>
<p><i>ld-lbfgs</i> ‐ Low-storage BFGS</p>
<p><i>ln-praxis</i> ‐ Gradient-free Local Optimization via the Principal-Axis Method</p>
<p><i>ld-var1</i> ‐ Shifted Limited-Memory Variable-Metric, Rank 1</p>
<p><i>ld-var2</i> ‐ Shifted Limited-Memory Variable-Metric, Rank 2</p>
<p><i>ld-tnewton</i> ‐ Truncated Newton</p>
<p><i>ld-tnewton-restart</i> ‐ Truncated Newton with steepest-descent restarting</p>
<p><i>ld-tnewton-precond</i> ‐ Preconditioned Truncated Newton</p>
<p><i>ld-tnewton-precond-restart</i> ‐ Preconditioned Truncated Newton with steepest-descent restarting</p>
<p><i>gn-crs2-lm</i> ‐ Controlled Random Search with Local Mutation</p>
<p><i>ld-mma</i> ‐ Method of Moving Asymptotes</p>
<p><i>ln-cobyla</i> ‐ Constrained Optimization BY Linear Approximation</p>
<p><i>ln-newuoa</i> ‐ Derivative-free Unconstrained Optimization by Iteratively Constructed Quadratic Approximation</p>
<p><i>ln-newuoa-bound</i> ‐ Derivative-free Bound-constrained Optimization by Iteratively Constructed Quadratic Approximation</p>
<p><i>ln-neldermead</i> ‐ Nelder-Mead simplex algorithm</p>
<p><i>ln-sbplx</i> ‐ Subplex variant of Nelder-Mead</p>
<p><i>ln-bobyqa</i> ‐ Derivative-free Bound-constrained Optimization</p>
<p><i>gn-isres</i> ‐ Improved Stochastic Ranking Evolution Strategy</p>
<p><i>none</i> ‐ don't specify algorithm</p>
 <p><i>lower</i> = -inf; double</p><p>Lower boundary (equal for all parameters).</p> <p><i>maxiter</i> = 100; int in [1, inf)</p><p>Stopping criterion: the maximum number of iterations.</p> <p><i>opt</i> = ld-lbfgs; dict</p><p>main minimization algorithm. Supported values are:</p><p><i>gn-direct</i> ‐ Dividing Rectangles</p>
<p><i>gn-direct-l</i> ‐ Dividing Rectangles (locally biased)</p>
<p><i>gn-direct-l-rand</i> ‐ Dividing Rectangles (locally biased, randomized)</p>
<p><i>gn-direct-noscal</i> ‐ Dividing Rectangles (unscaled)</p>
<p><i>gn-direct-l-noscal</i> ‐ Dividing Rectangles (unscaled, locally biased)</p>
<p><i>gn-direct-l-rand-noscale</i> ‐ Dividing Rectangles (unscaled, locally biased, randomized)</p>
<p><i>gn-orig-direct</i> ‐ Dividing Rectangles (original implementation)</p>
<p><i>gn-orig-direct-l</i> ‐ Dividing Rectangles (original implementation, locally biased)</p>
<p><i>ld-lbfgs-nocedal</i> ‐ None</p>
<p><i>ld-lbfgs</i> ‐ Low-storage BFGS</p>
<p><i>ln-praxis</i> ‐ Gradient-free Local Optimization via the Principal-Axis Method</p>
<p><i>ld-var1</i> ‐ Shifted Limited-Memory Variable-Metric, Rank 1</p>
<p><i>ld-var2</i> ‐ Shifted Limited-Memory Variable-Metric, Rank 2</p>
<p><i>ld-tnewton</i> ‐ Truncated Newton</p>
<p><i>ld-tnewton-restart</i> ‐ Truncated Newton with steepest-descent restarting</p>
<p><i>ld-tnewton-precond</i> ‐ Preconditioned Truncated Newton</p>
<p><i>ld-tnewton-precond-restart</i> ‐ Preconditioned Truncated Newton with steepest-descent restarting</p>
<p><i>gn-crs2-lm</i> ‐ Controlled Random Search with Local Mutation</p>
<p><i>ld-mma</i> ‐ Method of Moving Asymptotes</p>
<p><i>ln-cobyla</i> ‐ Constrained Optimization BY Linear Approximation</p>
<p><i>ln-newuoa</i> ‐ Derivative-free Unconstrained Optimization by Iteratively Constructed Quadratic Approximation</p>
<p><i>ln-newuoa-bound</i> ‐ Derivative-free Bound-constrained Optimization by Iteratively Constructed Quadratic Approximation</p>
<p><i>ln-neldermead</i> ‐ Nelder-Mead simplex algorithm</p>
<p><i>ln-sbplx</i> ‐ Subplex variant of Nelder-Mead</p>
<p><i>ln-bobyqa</i> ‐ Derivative-free Bound-constrained Optimization</p>
<p><i>gn-isres</i> ‐ Improved Stochastic Ranking Evolution Strategy</p>
<p><i>auglag</i> ‐ Augmented Lagrangian algorithm</p>
<p><i>auglag-eq</i> ‐ Augmented Lagrangian algorithm with equality constraints only</p>
<p><i>g-mlsl</i> ‐ Multi-Level Single-Linkage (require local optimization and bounds)</p>
<p><i>g-mlsl-lds</i> ‐ Multi-Level Single-Linkage (low-discrepancy-sequence, require local gradient based optimization and bounds)</p>
<p><i>ld-slsqp</i> ‐ Sequential Least-Squares Quadratic Programming</p>
 <p><i>step</i> = 0; double in [0, inf)</p><p>Initial step size for gradient free methods.</p> <p><i>stop</i> = -inf; double</p><p>Stopping criterion: function value falls below this value.</p> <p><i>xtola</i> = 0; double in [0, inf)</p><p>Stopping criterion: the absolute change of all x-values is below this value.</p> <p><i>xtolr</i> = 0; double in [0, inf)</p><p>Stopping criterion: the relative change of all x-values is below this value.</p> <h2>EXAMPLE</h2>
<p>Register the perfusion series given by images imageXXXX.exr by using Pseudo Ground Truth estimation. Skip two images at the beginning and otherwiese use the default parameters. Store the result images to 'regXXXX.exr'.</p>
<p>mia-2dgroundtruthreg -i imageXXXX.exr -o regXXXX.exr -k 2</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
