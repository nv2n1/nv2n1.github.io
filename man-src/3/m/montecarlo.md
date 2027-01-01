---
title: "montecarlo(3)"
name: "montecarlo"
section: "3"
letter: "m"
url: "/docs/linux/man/3-montecarlo/"
description: "simulation::montecarlo – Monte Carlo simulations"
---

<p>simulation::montecarlo – Monte Carlo simulations</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.5 9?</p><p>package require simulation::montecarlo 0.2</p><p>package require simulation::random</p><p>package require math::statistics</p><p>::simulation::montecarlo::getOption keyword</p><p>::simulation::montecarlo::hasOption keyword</p><p>::simulation::montecarlo::setOption keyword value</p><p>::simulation::montecarlo::setTrialResult values</p><p>::simulation::montecarlo::setExpResult values</p><p>::simulation::montecarlo::getTrialResults</p><p>::simulation::montecarlo::getExpResult</p><p>::simulation::montecarlo::transposeData values</p><p>::simulation::montecarlo::integral2D ...</p><p>::simulation::montecarlo::singleExperiment args</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The technique of <i>Monte Carlo simulations</i> is basically simple:</p>
<ul> <li>generate random values for one or more parameters.</li> <li>evaluate the model of some system you are interested in and record the interesting results for each realisation of these parameters.</li> <li>after a suitable number of such trials, deduce an overall characteristic of the model.</li>
</ul>
<p>You can think of a model of a network of computers, an ecosystem of some kind or in fact anything that can be quantitatively described and has some stochastic element in it.</p>
<p>The package <i>simulation::montecarlo</i> offers a basic framework for such a modelling technique:</p> <pre>#
# MC experiments:
# Determine the mean and median of a set of points and compare them
#
::simulation::montecarlo::singleExperiment -init {
    package require math::statistics
    set prng [::simulation::random::prng_Normal 0.0 1.0]
} -loop {
    set numbers {}
    for { set i 0 } { $i &lt; [getOption samples] } { incr i } {
        lappend numbers [$prng]
    }
    set mean   [::math::statistics::mean $numbers]
    set median [::math::statistics::median $numbers] ;# ? Exists?
    setTrialResult [list $mean $median]
} -final {
    set result [getTrialResults]
    set means   {}
    set medians {}
    foreach r $result {
        foreach {m M} $r break
        lappend means   $m
        lappend medians $M
    }
    puts [getOption reportfile] &quot;Correlation: [::math::statistics::corr $means $medians]&quot;
} -trials 100 -samples 10 -verbose 1 -columns {Mean Median}
</pre><p>This example attemps to find out how well the median value and the mean value of a random set of numbers correlate. Sometimes a median value is a more robust characteristic than a mean value - especially if you have a statistical distribution with &quot;fat&quot; tails.</p><h2>PROCEDURES</h2>
<p>The package defines the following auxiliary procedures:</p>
<dl> 
<dt><b>::simulation::montecarlo::getOption</b> <i>keyword</i></dt> 
<dd>Get the value of an option given as part of the <i>singleExperiment</i> command.</dd>
</dl> <dl> 
<dt>string <i>keyword</i></dt> 
<dd>Given keyword (without leading minus)</dd>
</dl> 
<dl> 
<dt><b>::simulation::montecarlo::hasOption</b> <i>keyword</i></dt> 
<dd>Returns 1 if the option is available, 0 if not.</dd>
</dl> <dl> 
<dt>string <i>keyword</i></dt> 
<dd>Given keyword (without leading minus)</dd>
</dl> 
<dl> 
<dt><b>::simulation::montecarlo::setOption</b> <i>keyword</i> <i>value</i></dt> 
<dd>Set the value of the given option.</dd>
</dl> <dl> 
<dt>string <i>keyword</i></dt> 
<dd>Given keyword (without leading minus)</dd> 
<dt>string <i>value</i></dt> 
<dd>(New) value for the option</dd>
</dl> 
<dl> 
<dt><b>::simulation::montecarlo::setTrialResult</b> <i>values</i></dt> 
<dd>Store the results of the trial for later analysis</dd>
</dl> <dl> 
<dt>list <i>values</i></dt> 
<dd>List of values to be stored</dd>
</dl> 
<dl> 
<dt><b>::simulation::montecarlo::setExpResult</b> <i>values</i></dt> 
<dd>Set the results of the entire experiment (typically used in the final phase).</dd>
</dl> <dl> 
<dt>list <i>values</i></dt> 
<dd>List of values to be stored</dd>
</dl> 
<dl> 
<dt><b>::simulation::montecarlo::getTrialResults</b></dt> 
<dd>Get the results of all individual trials for analysis (typically used in the final phase or after completion of the command).  </dd> 
<dt><b>::simulation::montecarlo::getExpResult</b></dt> 
<dd>Get the results of the entire experiment (typically used in the final phase or even after completion of the <i>singleExperiment</i> command).  </dd> 
<dt><b>::simulation::montecarlo::transposeData</b> <i>values</i></dt> 
<dd>Interchange columns and rows of a list of lists and return the result.</dd>
</dl> <dl> 
<dt>list <i>values</i></dt> 
<dd>List of lists of values</dd>
</dl> <p>There are two main procedures: <i>integral2D</i> and <i>singleExperiment</i>.</p>
<dl> 
<dt><b>::simulation::montecarlo::integral2D</b> <i>...</i></dt> 
<dd>Integrate a function over a two-dimensional region using a Monte Carlo approach. <p>Arguments PM</p>  </dd> 
<dt><b>::simulation::montecarlo::singleExperiment</b> <i>args</i></dt> 
<dd>Iterate code over a number of trials and store the results. The iteration is gouverned by parameters given via a list of keyword-value pairs.</dd>
</dl> <dl> 
<dt>int <i>n</i></dt> 
<dd>List of keyword-value pairs, all of which are available during the execution via the <i>getOption</i> command.</dd>
</dl> <p>The <i>singleExperiment</i> command predefines the following options:</p>
<ul> <li><i>-init code</i>: code to be run at start up</li> <li><i>-loop body</i>: body of code that defines the computation to be run time and again. The code should use <i>setTrialResult</i> to store the results of each trial (typically a list of numbers, but the interpretation is up to the implementation). Note: Required keyword.</li> <li><i>-final code</i>: code to be run at the end</li> <li><i>-trials n</i>: number of trials in the experiment (required)</li> <li><i>-reportfile file</i>: opened file to send the output to (default: stdout)</li> <li><i>-verbose</i>: write the intermediate results (1) or not (0) (default: 0)</li> <li><i>-analysis proc</i>: either &quot;none&quot; (no automatic analysis), standard (basic statistics of the trial results and a correlation matrix) or the name of a procedure that will take care of the analysis.</li> <li><i>-columns list</i>: list of column names, useful for verbose output and the analysis</li>
</ul>
<p>Any other options can be used via the getOption procedure in the body.</p> <h2>TIPS</h2>
<p>The procedure <i>singleExperiment</i> works by constructing a temporary procedure that does the actual work. It loops for the given number of trials.</p>
<p>As it constructs a temporary procedure, local variables defined at the start continue to exist in the loop.</p> <h2>KEYWORDS</h2>
<p>math, montecarlo simulation, stochastic modelling</p> <h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2008 Arjen Markus &lt;arjenmarkus@users.sourceforge.net&gt;
</pre>
