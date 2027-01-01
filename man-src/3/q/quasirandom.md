---
title: "quasirandom(3)"
name: "quasirandom"
section: "3"
letter: "q"
url: "/docs/linux/man/3-quasirandom/"
description: "math::quasirandom – Quasi-random points for integration and Monte Carlo type methods"
---

<p>math::quasirandom – Quasi-random points for integration and Monte Carlo type methods</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require TclOO</p><p>package require math::quasirandom 1.1</p><p>::math::quasirandom::qrpoint create NAME DIM ?ARGS?</p><p>gen next</p><p>gen set-start index</p><p>gen set-evaluations number</p><p>gen integral func minmax args</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>In many applications pseudo-random numbers and pseudo-random points in a (limited) sample space play an important role. For instance in any type of Monte Carlo simulation. Pseudo-random numbers, however, may be too random and as a consequence a large number of data points is required to reduce the error or fluctuation in the results to the desired value.</p>
<p>Quasi-random numbers can be used as an alternative: instead of &quot;completely&quot; arbitrary points, points are generated that are diverse enough to cover the entire sample space in a more or less uniform way. As a consequence convergence to the limit can be much faster, when such quasi-random numbers are well-chosen.</p>
<p>The package defines a <i>class</i> &quot;qrpoint&quot; that creates a command to generate quasi-random points in 1, 2 or more dimensions. The command can either generate separate points, so that they can be used in a user-defined algorithm or use these points to calculate integrals of functions defined over 1, 2 or more dimensions. It also holds several other common algorithms. (NOTE: these are not implemented yet)</p>
<p>One particular characteristic of the generators is that there are no tuning parameters involved, which makes the use particularly simple.</p> <h2>COMMANDS</h2>
<p>A quasi-random point generator is created using the <i>qrpoint</i> class:</p>
<dl> 
<dt><b>::math::quasirandom::qrpoint create</b> <i>NAME</i> <i>DIM</i> ?ARGS?</dt> 
<dd>This command takes the following arguments:</dd>
</dl> <dl> 
<dt>string <i>NAME</i></dt> 
<dd>The name of the command to be created (alternatively: the <i>new</i> subcommand will generate a unique name)</dd> 
<dt>integer/string <i>DIM</i></dt> 
<dd>The number of dimensions or one of: &quot;circle&quot;, &quot;disk&quot;, &quot;sphere&quot; or &quot;ball&quot;</dd> 
<dt>strings <i>ARGS</i></dt> 
<dd>Zero or more key-value pairs. The supported options are:</dd>
</dl> <ul> <li><i>-start index</i>: The index for the next point to be generated (default: 1)</li> <li><i>-evaluations number</i>: The number of evaluations to be used by default (default: 100)</li>
</ul> <p>The points that are returned lie in the hyperblock [0,1[^n (n the number of dimensions) or on the unit circle, within the unit disk, on the unit sphere or within the unit ball.</p>
<p>Each generator supports the following subcommands:</p>
<dl> 
<dt><b>gen next</b></dt> 
<dd>Return the coordinates of the next quasi-random point  </dd> 
<dt><b>gen set-start</b> <i>index</i></dt> 
<dd>Reset the index for the next quasi-random point. This is useful to control which list of points is returned. Returns the new or the current value, if no value is given.  </dd> 
<dt><b>gen set-evaluations</b> <i>number</i></dt> 
<dd>Reset the default number of evaluations in compound algorithms. Note that the actual number is the smallest 4-fold larger or equal to the given number. (The 4-fold plays a role in the detailed integration routine.)  </dd> 
<dt><b>gen integral</b> <i>func</i> <i>minmax</i> <i>args</i></dt> 
<dd>Calculate the integral of the given function over the block (or the circle, sphere etc.)</dd>
</dl> <dl> 
<dt>string <i>func</i></dt> 
<dd>The name of the function to be integrated</dd> 
<dt>list <i>minmax</i></dt> 
<dd>List of pairs of minimum and maximum coordinates. This can be used to map the quasi-random coordinates to the desired hyper-block. <p>If the space is a circle, disk etc. then this argument should be a single value, the radius. The circle, disk, etc. is centred at the origin. If this is not what is required, then a coordinate transformation should be made within the function.</p> </dd> 
<dt>strings <i>args</i></dt> 
<dd>Zero or more key-value pairs. The following options are supported:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>-evaluations number</i>: The number of evaluations to be used. If not specified use the default of the generator object.</dd>
</dl> <h2>TODO</h2>
<p>Implement other algorithms and variants</p>
<p>Implement more unit tests.</p>
<p>Comparison to pseudo-random numbers for integration.</p> <h2>REFERENCES</h2>
<p>Various algorithms exist for generating quasi-random numbers. The generators created in this package are based on: <i>http://extremelearning.com.au/unreasonable-effectiveness-of-quasirandom-sequences/</i></p> <h2>KEYWORDS</h2>
<p>mathematics, quasi-random</p> <h2>CATEGORY</h2>
<p>Mathematics</p>
