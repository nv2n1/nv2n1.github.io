---
title: "annealing(3)"
name: "annealing"
section: "3"
letter: "a"
url: "/docs/linux/man/3-annealing/"
description: "simulation::annealing – Simulated annealing"
---

<p>simulation::annealing – Simulated annealing</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.5 9?</p><p>package require simulation::annealing 0.3</p><p>::simulation::annealing::getOption keyword</p><p>::simulation::annealing::hasOption keyword</p><p>::simulation::annealing::setOption keyword value</p><p>::simulation::annealing::findMinimum args</p><p>::simulation::annealing::findCombinatorialMinimum args</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The technique of <i>simulated annealing</i> provides methods to estimate the global optimum of a function. It is described in some detail on the Wiki <i>http://wiki.tcl.tk/...</i>. The idea is simple:</p>
<ul> <li>randomly select points within a given search space</li> <li>evaluate the function to be optimised for each of these points and select the point that has the lowest (or highest) function value or - sometimes - accept a point that has a less optimal value. The chance by which such a non-optimal point is accepted diminishes over time.</li> <li>Accepting less optimal points means the method does not necessarily get stuck in a local optimum and theoretically it is capable of finding the global optimum within the search space.</li>
</ul>
<p>The method resembles the cooling of material, hence the name.</p>
<p>The package <i>simulation::annealing</i> offers the command <i>findMinimum</i>:</p> <pre>    puts [::simulation::annealing::findMinimum  -trials 300  -parameters {x -5.0 5.0 y -5.0 5.0}  -function {$x*$x+$y*$y+sin(10.0*$x)+4.0*cos(20.0*$y)}]
</pre><p>prints the estimated minimum value of the function f(x,y) = <i>x**2+y**2+sin(10*x)+4*cos(20*y)</i> and the values of x and y where the minimum was attained:</p><pre>result -4.9112922923 x -0.181647676593 y 0.155743646974
</pre> <h2>PROCEDURES</h2>
<p>The package defines the following auxiliary procedures:</p>
<dl> 
<dt><b>::simulation::annealing::getOption</b> <i>keyword</i></dt> 
<dd>Get the value of an option given as part of the <i>findMinimum</i> command.</dd>
</dl> <dl> 
<dt>string <i>keyword</i></dt> 
<dd>Given keyword (without leading minus)</dd>
</dl> 
<dl> 
<dt><b>::simulation::annealing::hasOption</b> <i>keyword</i></dt> 
<dd>Returns 1 if the option is available, 0 if not.</dd>
</dl> <dl> 
<dt>string <i>keyword</i></dt> 
<dd>Given keyword (without leading minus)</dd>
</dl> 
<dl> 
<dt><b>::simulation::annealing::setOption</b> <i>keyword</i> <i>value</i></dt> 
<dd>Set the value of the given option.</dd>
</dl> <dl> 
<dt>string <i>keyword</i></dt> 
<dd>Given keyword (without leading minus)</dd> 
<dt>string <i>value</i></dt> 
<dd>(New) value for the option</dd>
</dl> <p>The main procedures are <i>findMinimum</i> and <i>findCombinatorialMinimum</i>:</p>
<dl> 
<dt><b>::simulation::annealing::findMinimum</b> <i>args</i></dt> 
<dd>Find the minimum of a function using simulated annealing. The function and the method's parameters is given via a list of keyword-value pairs.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>List of keyword-value pairs, all of which are available during the execution via the <i>getOption</i> command.</dd>
</dl> <dl> 
<dt><b>::simulation::annealing::findCombinatorialMinimum</b> <i>args</i></dt> 
<dd>Find the minimum of a function of discrete variables using simulated annealing. The function and the method's parameters is given via a list of keyword-value pairs.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>List of keyword-value pairs, all of which are available during the execution via the <i>getOption</i> command.</dd>
</dl> <p>The <i>findMinimum</i> command predefines the following options:</p>
<ul> <li><i>-parameters list</i>: triples defining parameters and ranges</li> <li><i>-function expr</i>: expression defining the function</li> <li><i>-code body</i>: body of code to define the function (takes precedence over <i>-function</i>). The code should set the variable &quot;result&quot;</li> <li><i>-init code</i>: code to be run at start up <i>-final code</i>: code to be run at the end <i>-trials n</i>: number of trials before reducing the temperature <i>-reduce factor</i>: reduce the temperature by this factor (between 0 and 1) <i>-initial-temp t</i>: initial temperature <i>-scale s</i>: scale of the function (order of magnitude of the values) <i>-estimate-scale y/n</i>: estimate the scale (only if <i>-scale</i> is not present) <i>-verbose y/n</i>: print detailed information on progress to the report file (1) or not (0) <i>-reportfile file</i>: opened file to print to (defaults to stdout)</li>
</ul>
<p>Any other options can be used via the getOption procedure in the body. The <i>findCombinatorialMinimum</i> command predefines the following options:</p>
<ul> <li><i>-number-params n</i>: number of binary parameters (the solution space consists of lists of 1s and 0s). This is a required option.</li> <li><i>-initial-values</i>: list of 1s and 0s constituting the start of the search.</li>
</ul>
<p>The other predefined options are identical to those of <i>findMinimum</i>.</p> <h2>TIPS</h2>
<p>The procedure <i>findMinimum</i> works by constructing a temporary procedure that does the actual work. It loops until the point representing the estimated optimum does not change anymore within the given number of trials. As the temperature gets lower and lower the chance of accepting a point with a higher value becomes lower too, so the procedure will in practice terminate.</p>
<p>It is possible to optimise over a non-rectangular region, but some care must be taken:</p>
<ul> <li>If the point is outside the region of interest, you can specify a very high value.</li> <li>This does mean that the automatic determination of a scale factor is out of the question - the high function values that force the point inside the region would distort the estimation.</li>
</ul>
<p>Here is an example of finding an optimum inside a circle:</p> <pre>    puts [::simulation::annealing::findMinimum  -trials 3000  -reduce 0.98  -parameters {x -5.0 5.0 y -5.0 5.0}  -code {
            if { hypot($x-5.0,$y-5.0) &lt; 4.0 } {
                set result [expr {$x*$x+$y*$y+sin(10.0*$x)+4.0*cos(20.0*$y)}]
            } else {
                set result 1.0e100
            }
        }]
</pre><p>The method is theoretically capable of determining the global optimum, but often you need to use a large number of trials and a slow reduction of temperature to get reliable and repeatable estimates.</p><p>You can use the <i>-final</i> option to use a deterministic optimization method, once you are sure you are near the required optimum.</p>
<p>The <i>findCombinatorialMinimum</i> procedure is suited for situations where the parameters have the values 0 or 1 (and there can be many of them). Here is an example:</p>
<dl> 
<dt>•</dt> 
<dd>We have a function that attains an absolute minimum if the first ten numbers are 1 and the rest is 0:</dd>
</dl> <pre>proc cost {params} {
    set cost 0
    foreach p [lrange $params 0 9] {
        if { $p == 0 } {
            incr cost
        }
    }
    foreach p [lrange $params 10 end] {
        if { $p == 1 } {
            incr cost
        }
    }
    return $cost
}
</pre> <dl> 
<dt>•</dt> 
<dd>We want to find the solution that gives this minimum for various lengths of the solution vector <i>params</i>:</dd>
</dl> <pre>foreach n {100 1000 10000} {
    break
    puts &quot;Problem size: $n&quot;
    puts [::simulation::annealing::findCombinatorialMinimum  -trials 300  -verbose 0  -number-params $n  -code {set result [cost $params]}]
}
</pre> <dl> 
<dt>•</dt> 
<dd>As the vector grows, the computation time increases, but the procedure will stop if some kind of equilibrium is reached. To achieve a useful solution you may want to try different values of the trials parameter for instance. Also ensure that the function to be minimized depends on all or most parameters - see the source code for a counter example and run that.</dd>
</dl> <h2>KEYWORDS</h2>
<p>math, optimization, simulated annealing</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2008 Arjen Markus &lt;arjenmarkus@users.sourceforge.net&gt;
</pre>
