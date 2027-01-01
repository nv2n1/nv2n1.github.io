---
title: "simulation_random(3)"
name: "simulation_random"
section: "3"
letter: "s"
url: "/docs/linux/man/3-simulation_random/"
description: "simulation::random – Pseudo-random number generators"
---

<p>simulation::random – Pseudo-random number generators</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.5 9?</p><p>package require simulation::random 0.4</p><p>::simulation::random::prng_Bernoulli p</p><p>::simulation::random::prng_Discrete n</p><p>::simulation::random::prng_Poisson lambda</p><p>::simulation::random::prng_Uniform min max</p><p>::simulation::random::prng_Triangular min max</p><p>::simulation::random::prng_SymmTriangular min max</p><p>::simulation::random::prng_Exponential min mean</p><p>::simulation::random::prng_Normal mean stdev</p><p>::simulation::random::prng_Pareto min steep</p><p>::simulation::random::prng_Gumbel min f</p><p>::simulation::random::prng_chiSquared df</p><p>::simulation::random::prng_Disk rad</p><p>::simulation::random::prng_Sphere rad</p><p>::simulation::random::prng_Ball rad</p><p>::simulation::random::prng_Rectangle length width</p><p>::simulation::random::prng_Block length width depth</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package consists of commands to generate pseudo-random number generators. These new commands deliver</p>
<ul> <li>numbers that are distributed normally, uniformly, according to a Pareto or Gumbel distribution and so on</li> <li>coordinates of points uniformly spread inside a sphere or a rectangle</li>
</ul>
<p>For example:</p> <pre>    set p [::simulation::random::prng_Normal -1.0 10.0]
</pre><p>produces a new command (whose name is stored in the variable &quot;p&quot;) that generates normally distributed numbers with a mean of -1.0 and a standard deviation of 10.0.</p><h2>PROCEDURES</h2>
<p>The package defines the following public procedures for <i>discrete</i> distributions:</p>
<dl> 
<dt><b>::simulation::random::prng_Bernoulli</b> <i>p</i></dt> 
<dd>Create a command (PRNG) that generates numbers with a Bernoulli distribution: the value is either 1 or 0, with a chance p to be 1</dd>
</dl> <dl> 
<dt>float <i>p</i></dt> 
<dd>Chance the outcome is 1</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_Discrete</b> <i>n</i></dt> 
<dd>Create a command (PRNG) that generates numbers 0 to n-1 with equal probability.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>Number of different values (ranging from 0 to n-1)</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_Poisson</b> <i>lambda</i></dt> 
<dd>Create a command (PRNG) that generates numbers according to the Poisson distribution.</dd>
</dl> <dl> 
<dt>float <i>lambda</i></dt> 
<dd>Mean number per time interval</dd>
</dl> <p>The package defines the following public procedures for <i>continuous</i> distributions:</p>
<dl> 
<dt><b>::simulation::random::prng_Uniform</b> <i>min</i> <i>max</i></dt> 
<dd>Create a command (PRNG) that generates uniformly distributed numbers between &quot;min&quot; and &quot;max&quot;.</dd>
</dl> <dl> 
<dt>float <i>min</i></dt> 
<dd>Minimum number that will be generated</dd> 
<dt>float <i>max</i></dt> 
<dd>Maximum number that will be generated</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_Triangular</b> <i>min</i> <i>max</i></dt> 
<dd>Create a command (PRNG) that generates triangularly distributed numbers between &quot;min&quot; and &quot;max&quot;. If the argument min is lower than the argument max, then smaller values have higher probability and vice versa. In the first case the probability density function is of the form <i>f(x) = 2(1-x)</i> and the other case it is of the form <i>f(x) = 2x</i>.</dd>
</dl> <dl> 
<dt>float <i>min</i></dt> 
<dd>Minimum number that will be generated</dd> 
<dt>float <i>max</i></dt> 
<dd>Maximum number that will be generated</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_SymmTriangular</b> <i>min</i> <i>max</i></dt> 
<dd>Create a command (PRNG) that generates numbers distributed according to a symmetric triangle around the mean of &quot;min&quot; and &quot;max&quot;.</dd>
</dl> <dl> 
<dt>float <i>min</i></dt> 
<dd>Minimum number that will be generated</dd> 
<dt>float <i>max</i></dt> 
<dd>Maximum number that will be generated</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_Exponential</b> <i>min</i> <i>mean</i></dt> 
<dd>Create a command (PRNG) that generates exponentially distributed numbers with a given minimum value and a given mean value.</dd>
</dl> <dl> 
<dt>float <i>min</i></dt> 
<dd>Minimum number that will be generated</dd> 
<dt>float <i>mean</i></dt> 
<dd>Mean value for the numbers</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_Normal</b> <i>mean</i> <i>stdev</i></dt> 
<dd>Create a command (PRNG) that generates normally distributed numbers with a given mean value and a given standard deviation.</dd>
</dl> <dl> 
<dt>float <i>mean</i></dt> 
<dd>Mean value for the numbers</dd> 
<dt>float <i>stdev</i></dt> 
<dd>Standard deviation</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_Pareto</b> <i>min</i> <i>steep</i></dt> 
<dd>Create a command (PRNG) that generates numbers distributed according to Pareto with a given minimum value and a given distribution steepness.</dd>
</dl> <dl> 
<dt>float <i>min</i></dt> 
<dd>Minimum number that will be generated</dd> 
<dt>float <i>steep</i></dt> 
<dd>Steepness of the distribution</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_Gumbel</b> <i>min</i> <i>f</i></dt> 
<dd>Create a command (PRNG) that generates numbers distributed according to Gumbel with a given minimum value and a given scale factor. The probability density function is:</dd>
</dl> <pre>     P(v) = exp( -exp(f*(v-min)))
</pre> <dl> 
<dt>float <i>min</i></dt> 
<dd>Minimum number that will be generated</dd> 
<dt>float <i>f</i></dt> 
<dd>Scale factor for the values</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_chiSquared</b> <i>df</i></dt> 
<dd>Create a command (PRNG) that generates numbers distributed according to the chi-squared distribution with df degrees of freedom. The mean is 0 and the standard deviation is 1.</dd>
</dl> <dl> 
<dt>float <i>df</i></dt> 
<dd>Degrees of freedom</dd>
</dl> <p>The package defines the following public procedures for random point sets:</p>
<dl> 
<dt><b>::simulation::random::prng_Disk</b> <i>rad</i></dt> 
<dd>Create a command (PRNG) that generates (x,y)-coordinates for points uniformly spread over a disk of given radius.</dd>
</dl> <dl> 
<dt>float <i>rad</i></dt> 
<dd>Radius of the disk</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_Sphere</b> <i>rad</i></dt> 
<dd>Create a command (PRNG) that generates (x,y,z)-coordinates for points uniformly spread over the surface of a sphere of given radius.</dd>
</dl> <dl> 
<dt>float <i>rad</i></dt> 
<dd>Radius of the disk</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_Ball</b> <i>rad</i></dt> 
<dd>Create a command (PRNG) that generates (x,y,z)-coordinates for points uniformly spread within a ball of given radius.</dd>
</dl> <dl> 
<dt>float <i>rad</i></dt> 
<dd>Radius of the ball</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_Rectangle</b> <i>length</i> <i>width</i></dt> 
<dd>Create a command (PRNG) that generates (x,y)-coordinates for points uniformly spread over a rectangle.</dd>
</dl> <dl> 
<dt>float <i>length</i></dt> 
<dd>Length of the rectangle (x-direction)</dd> 
<dt>float <i>width</i></dt> 
<dd>Width of the rectangle (y-direction)</dd>
</dl> 
<dl> 
<dt><b>::simulation::random::prng_Block</b> <i>length</i> <i>width</i> <i>depth</i></dt> 
<dd>Create a command (PRNG) that generates (x,y,z)-coordinates for points uniformly spread over a block</dd>
</dl> <dl> 
<dt>float <i>length</i></dt> 
<dd>Length of the block (x-direction)</dd> 
<dt>float <i>width</i></dt> 
<dd>Width of the block (y-direction)</dd> 
<dt>float <i>depth</i></dt> 
<dd>Depth of the block (z-direction)</dd>
</dl> <h2>KEYWORDS</h2>
<p>math, random numbers, simulation, statistical distribution</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Arjen Markus &lt;arjenmarkus@users.sourceforge.net&gt;
</pre>
