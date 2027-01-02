---
title: "mia-2dmyoica-nonrigid2(1)"
name: "mia-2dmyoica-nonrigid2"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dmyoica-nonrigid2/"
description: "mia-2dmyoica-nonrigid2 – Run a registration of a series of 2D images."
---

<p>mia-2dmyoica-nonrigid2 – Run a registration of a series of 2D images.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dmyoica-nonrigid2 -i &lt;in-file&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dmyoica-nonrigid2</b> This program runs the non-rigid registration of an perfusion image series.In each pass, first an ICA analysis is run to estimate and eliminate the periodic movement and create reference images with intensities similar to the corresponding original image. Then non-rigid registration is run using the an &quot;ssd + divcurl&quot; cost model. The B-spline c-rate and the divcurl cost weight are changed in each pass according to given parameters.In the first pass a bounding box around the LV myocardium may be extractedto speed up computation Special note to this implemnentation: the registration is always run from the original images to avoid the accumulation of interpolation errors.</p> <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input perfusion data set  </dd> 
<dt>-o --out-file=(output, required); string</dt> 
<dd>output perfusion data set  </dd> 
<dt>-r --registered=reg</dt> 
<dd>file name base for registered fiels  </dd> 
<dt> --save-cropped=</dt> 
<dd>save cropped set to this file  </dd> 
<dt> --save-feature=</dt> 
<dd>save segmentation feature images and initial ICA mixing matrix  </dd>
</dl> <h3>ICA</h3> <dl> 
<dt> --fastica=internal</dt> 
<dd>FastICA implementationto be used <br/> For supported plugins see PLUGINS:fastica/implementation</dd> 
<dt>-C --components=0</dt> 
<dd>ICA components 0 = automatic estimation  </dd> 
<dt> --normalize</dt> 
<dd>don't normalized ICs  </dd> 
<dt> --no-meanstrip</dt> 
<dd>don't strip the mean from the mixing curves  </dd> 
<dt>-s --segscale=0</dt> 
<dd>segment and scale the crop box around the LV (0=no segmentation)  </dd> 
<dt>-k --skip=0</dt> 
<dd>skip images at the beginning of the series e.g. because as they are of other modalities  </dd> 
<dt>-m --max-ica-iter=400</dt> 
<dd>maximum number of iterations in ICA  </dd> 
<dt>-E --segmethod=features</dt> 
<dd>Segmentation method  </dd>
</dl>
<p><i>delta-feature</i> ‐ difference of the feature images</p>
<p><i>delta-peak</i> ‐ difference of the peak enhancement images</p>
<p><i>features</i> ‐ feature images</p> <h3>Registration</h3> <dl> 
<dt>-O --optimizer=gsl:opt=gd,step=0.1</dt> 
<dd>Optimizer used for minimization <br/> For supported plugins see PLUGINS:minimizer/singlecost</dd> 
<dt>-a --start-c-rate=32</dt> 
<dd>start coefficinet rate in spines, gets divided by --c-rate-divider with every pass  </dd> 
<dt> --c-rate-divider=4</dt> 
<dd>cofficient rate divider for each pass  </dd> 
<dt>-d --start-divcurl=20</dt> 
<dd>start divcurl weight, gets divided by --divcurl-divider with every pass  </dd> 
<dt> --divcurl-divider=4</dt> 
<dd>divcurl weight scaling with each new pass  </dd> 
<dt>-w --imageweight=1</dt> 
<dd>image cost weight  </dd> 
<dt>-p --interpolator=bspline:d=3</dt> 
<dd>image interpolator kernel <br/> For supported plugins see PLUGINS:1d/splinekernel</dd> 
<dt>-l --mg-levels=3</dt> 
<dd>multi-resolution levels  </dd> 
<dt>-P --passes=3</dt> 
<dd>registration passes  </dd>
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

<p><i>d</i> = 3; int in [3, 3]</p><p>Spline degree.</p> <h2>PLUGINS: fastica/implementation</h2>
<dl> 
<dt><b>internal</b></dt> 
<dd>This is the MIA implementation of the FastICA algorithm.</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>itpp</b></dt> 
<dd>This is the IT++ implementation of the FastICA algorithm.</dd>
</dl>

<p>(no parameters)</p> <h2>PLUGINS: minimizer/singlecost</h2>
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
<p>Register the perfusion series given in 'segment.set' by using automatic ICA estimation. Skip two images at the beginning and otherwiese use the default parameters. Store the result in 'registered.set'.</p>
<p>mia-2dmyoica-nonrigid2 -i segment.set -o registered.set -k 2</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>
