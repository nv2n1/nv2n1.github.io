---
title: "probopt(3)"
name: "probopt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probopt/"
description: "math::probopt – Probabilistic optimisation methods"
---

<p>math::probopt – Probabilistic optimisation methods</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require TclOO</p><p>package require math::probopt 1.1</p><p>::math::probopt::pso function bounds args</p><p>::math::probopt::sce function bounds args</p><p>::math::probopt::diffev function bounds args</p><p>::math::probopt::lipoMax function bounds args</p><p>::math::probopt::adaLipoMax function bounds args</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The purpose of the <b>math::probopt</b> package is to provide various optimisation algorithms that are based on probabilistic techniques. The results of these algorithms may therefore vary from one run to the next. The algorithms are all well-known and well described and proponents generally claim they are efficient and reliable.</p>
<p>As most of these algorithms have one or more tunable parameters or even variations, the interface to each accepts options to set these parameters or the select the variation. These take the form of key-value pairs, for instance, <i>-iterations 100</i>.</p>
<p>This manual does not offer any recommendations with regards to these algorithms, nor does it provide much in the way of guidelines for the parameters. For this we refer to online articles on the algorithms in question.</p>
<p>A few notes, however:</p>
<ul> <li>With the exception of LIPO, the algorithms are capable of dealing with irregular (non-smooth) and even discontinuous functions.</li> <li>The results depend on the random number seeding and are likely not to be very accurate, especially if the function varies slowly in the vicinty of the optimum. They do give a good starting point for a deterministic algorithm.</li>
</ul>
<p>The collection consists of the following algorithms:</p>
<ul> <li>PSO - particle swarm optimisation</li> <li>SCE - shuffled complexes evolution</li> <li>DE - differential evolution</li> <li>LIPO - Lipschitz optimisation</li>
</ul>
<p>The various procedures have a uniform interface:</p> <pre>   set result [::math::probopt::algorithm function bounds args]
</pre><p>The arguments have the following meaning:</p><dl> 
<dt>•</dt> 
<dd>The argument <i>function</i> is the name of the procedure that evaluates the function. Its interface is:</dd>
</dl> <pre>    set value [function coords]
</pre> <dl> 
 
<dd>where <i>coords</i> is a list of coordinates at which to evaluate the function. It is supposed to return the function value.</dd>
</dl>
<ul> <li>The argument <i>bounds</i> is a list of pairs of minimum and maximum for each coordinate. This list implicitly determines the dimension of the coordinate space in which the optimum is to be sought, for instance for a function like <i>x**2 + (y-1)**4</i>, you may specify the bounds as <i>{{-1 1} {-1 1}}</i>, that is, two pairs for the two coordinates.</li> <li>The rest (<i>args</i>) consists of zero or more key-value pairs to specify the options. Which options are supported by which algorithm, is documented below.</li>
</ul>
<p>The result of the various optimisation procedures is a dictionary containing at least the following elements:</p>
<ul> <li><i>optimum-coordinates</i> is a list containing the coordinates of the optimum that was found.</li> <li><i>optimum-value</i> is the function value at those coordinates.</li> <li><i>evaluations</i> is the number of function evaluations.</li> <li><i>best-values</i> is a list of successive best values, obtained as part of the iterations.</li>
</ul> <h2>DETAILS ON THE ALGORITHMS</h2>
<p>The algorithms in the package are the following:</p>
<dl> 
<dt><b>::math::probopt::pso</b> <i>function</i> <i>bounds</i> <i>args</i></dt> 
<dd>The &quot;particle swarm optimisation&quot; algorithm uses the idea that the candidate optimum points should swarm around the best point found so far, with variations to allow for improvements. <p>It recognises the following options:</p> </dd>
</dl> <ul> <li><i>-swarmsize number</i>: Number of particles to consider (default: 50)</li> <li><i>-vweight value</i>: Weight for the current &quot;velocity&quot; (0-1, default: 0.5)</li> <li><i>-pweight value</i>: Weight for the individual particle's best position (0-1, default: 0.3)</li> <li><i>-gweight value</i>: Weight for the &quot;best&quot; overall position as per particle (0-1, default: 0.3)</li> <li><i>-type local/global</i>: Type of optimisation</li> <li><i>-neighbours number</i>: Size of the neighbourhood (default: 5, used if &quot;local&quot;)</li> <li><i>-iterations number</i>: Maximum number of iterations</li> <li><i>-tolerance value</i>: Absolute minimal improvement for minimum value</li>
</ul> <dl> 
<dt><b>::math::probopt::sce</b> <i>function</i> <i>bounds</i> <i>args</i></dt> 
<dd>The &quot;shuffled complex evolution&quot; algorithm is an extension of the Nelder-Mead algorithm that uses multiple complexes and reorganises these complexes to find the &quot;global&quot; optimum. <p>It recognises the following options:</p> </dd>
</dl> <ul> <li><i>-complexes number</i>: Number of particles to consider (default: 2)</li> <li><i>-mincomplexes number</i>: Minimum number of complexes (default: 2; not currently used)</li> <li><i>-newpoints number</i>: Number of new points to be generated (default: 1)</li> <li><i>-shuffle number</i>: Number of iterations after which to reshuffle the complexes (if set to 0, the default, a number will be calculated from the number of dimensions)</li> <li><i>-pointspercomplex number</i>: Number of points per complex (if set to 0, the default, a number will be calculated from the number of dimensions)</li> <li><i>-pointspersubcomplex number</i>: Number of points per subcomplex (used to select the best points in each complex; if set to 0, the default, a number will be calculated from the number of dimensions)</li> <li><i>-iterations number</i>: Maximum number of iterations (default: 100)</li> <li><i>-maxevaluations number</i>: Maximum number of function evaluations (when this number is reached the iteration is broken off. Default: 1000 million)</li> <li><i>-abstolerance value</i>: Absolute minimal improvement for minimum value (default: 0.0)</li> <li><i>-reltolerance value</i>: Relative minimal improvement for minimum value (default: 0.001)</li>
</ul> <dl> 
<dt><b>::math::probopt::diffev</b> <i>function</i> <i>bounds</i> <i>args</i></dt> 
<dd>The &quot;differential evolution&quot; algorithm uses a number of initial points that are then updated using randomly selected points. It is more or less akin to genetic algorithms. It is controlled by two parameters, factor and lambda, where the first determines the update via random points and the second the update with the best point found sofar. <p>It recognises the following options:</p> </dd>
</dl> <ul> <li><i>-iterations number</i>: Maximum number of iterations (default: 100)</li> <li><i>-number number</i>: Number of point to work with (if set to 0, the default, it is calculated from the number of dimensions)</li> <li><i>-factor value</i>: Weight of randomly selected points in the updating (0-1, default: 0.6)</li> <li><i>-lambda value</i>: Weight of the best point found so far in the updating (0-1, default: 0.0)</li> <li><i>-crossover value</i>: Fraction of new points to be considered for replacing the old ones (0-1, default: 0.5)</li> <li><i>-maxevaluations number</i>: Maximum number of function evaluations (when this number is reached the iteration is broken off. Default: 1000 million)</li> <li><i>-abstolerance value</i>: Absolute minimal improvement for minimum value (default: 0.0)</li> <li><i>-reltolerance value</i>: Relative minimal improvement for minimum value (default: 0.001)</li>
</ul> <dl> 
<dt><b>::math::probopt::lipoMax</b> <i>function</i> <i>bounds</i> <i>args</i></dt> 
<dd>The &quot;Lipschitz optimisation&quot; algorithm uses the &quot;Lipschitz&quot; property of the given function to find a <i>maximum</i> in the given bounding box. There are two variants, <i>lipoMax</i> assumes a fixed estimate for the Lipschitz parameter. <p>It recognises the following options:</p> </dd>
</dl> <ul> <li><i>-iterations number</i>: Number of iterations (equals the actual number of function evaluations, default: 100)</li> <li><i>-lipschitz value</i>: Estimate of the Lipschitz parameter (default: 10.0)</li>
</ul> <dl> 
<dt><b>::math::probopt::adaLipoMax</b> <i>function</i> <i>bounds</i> <i>args</i></dt> 
<dd>The &quot;adaptive Lipschitz optimisation&quot; algorithm uses the &quot;Lipschitz&quot; property of the given function to find a <i>maximum</i> in the given bounding box. The adaptive variant actually uses two phases to find a suitable estimate for the Lipschitz parameter. This is controlled by the &quot;Bernoulli&quot; parameter. <p>When you specify a large number of iterations, the algorithm may take a very long time to complete as it is trying to improve on the Lipschitz parameter and the chances of hitting a better estimate diminish fast.</p> <p>It recognises the following options:</p> </dd>
</dl> <ul> <li><i>-iterations number</i>: Number of iterations (equals the actual number of function evaluations, default: 100)</li> <li><i>-bernoulli value</i>: Parameter for random decisions (exploration versus exploitation, default: 0.1)</li>
</ul> <h2>REFERENCES</h2>
<p>The various algorithms have been described in on-line publications. Here are a few:</p>
<ul> <li><i>PSO</i>: Maurice Clerc, Standard Particle Swarm Optimisation (2012) <i>https://hal.archives-ouvertes.fr/file/index/docid/764996/filename/SPSO_descriptions.pdf</i> <p>Alternatively: <i>https://en.wikipedia.org/wiki/Particle_swarm_optimization</i></p> </li> <li><i>SCE</i>: Qingyuan Duan, Soroosh Sorooshian, Vijai K. Gupta, Optimal use offo the SCE-UA global optimization method for calibrating watershed models (1994), Journal of Hydrology 158, pp 265-284 <p><i>https://www.researchgate.net/publication/223408756_Optimal_Use_of_the_SCE-UA_Global_Optimization_Method_for_Calibrating_Watershed_Models</i></p> </li> <li><i>DE</i>: Rainer Storn and Kenneth Price, Differential Evolution - A simple and efficient adaptivescheme for globaloptimization over continuous spaces (1996) <p><i>http://www1.icsi.berkeley.edu/~storn/TR-95-012.pdf</i></p> </li> <li><i>LIPO</i>: Cedric Malherbe and Nicolas Vayatis, Global optimization of Lipschitz functions, (june 2017) <p><i>https://arxiv.org/pdf/1703.02628.pdf</i></p> </li>
</ul> <h2>KEYWORDS</h2>
<p>mathematics, optimisation, probabilistic calculations</p> <h2>CATEGORY</h2>
<p>Mathematics</p>
