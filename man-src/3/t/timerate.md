---
title: "timerate(3)"
name: "timerate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-timerate/"
description: "timerate – Calibrated performance measurements of script execution time"
---

<p>timerate – Calibrated performance measurements of script execution time</p> <h2>SYNOPSIS</h2>
<p>timerate script ?time? ?max-count?</p><p>timerate ?-direct? ?-overhead double? script ?time? ?max-count?</p><p>timerate ?-calibrate? ?-direct? script ?time? ?max-count?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>timerate</b> command does calibrated performance measurement of a Tcl command or script, <i>script</i>. The <i>script</i> should be written so that it can be executed multiple times during the performance measurement process. Time is measured in elapsed time using the finest timer resolution as possible, not CPU time; if <i>script</i> interacts with the OS, the cost of that interaction is included. This command may be used to provide information as to how well a script or Tcl command is performing, and can help determine bottlenecks and fine-tune application performance.</p>
<p>The first and second form will evaluate <i>script</i> until the interval <i>time</i> given in milliseconds elapses, or for 1000 milliseconds (1 second) if <i>time</i> is not specified.</p>
<p>The parameter <i>max-count</i> could additionally impose a further restriction by the maximal number of iterations to evaluate the script. If <i>max-count</i> is specified, the evalution will stop either this count of iterations is reached or the time is exceeded.</p>
<p>It will then return a canonical tcl-list of the form:</p>
 <pre><b>0.095977 µs/# 52095836 # 10419167 #/sec 5000.000 net-ms</b></pre> <p>which indicates:</p>
<ul> <li>the average amount of time required per iteration, in microseconds ([<b>lindex</b> $result 0])</li> <li>the count how many times it was executed ([<b>lindex</b> $result 2])</li> <li>the estimated rate per second ([<b>lindex</b> $result 4])</li> <li>the estimated real execution time without measurement overhead ([<b>lindex</b> $result 6])</li>
</ul>
<p>The following options may be supplied to the <b>timerate</b> command:</p>
<dl> 
<dt><b>-calibrate</b></dt> 
<dd>To measure very fast scripts as exactly as possible, a calibration process may be required. The <b>-calibrate</b> option is used to calibrate <b>timerate</b> itself, calculating the estimated overhead of the given script as the default overhead for future invocations of the <b>timerate</b> command. If the <i>time</i> parameter is not specified, the calibrate procedure runs for up to 10 seconds.</dd>
</dl> <p>Note that calibration is not thread safe in the current implementation.</p> <dl> 
<dt><b>-overhead </b><i>double</i></dt> 
<dd>The <b>-overhead</b> parameter supplies an estimate (in microseconds) of the measurement overhead of each iteration of the tested script. The passed value overrides, for the current invocation of <b>timerate</b>, the overhead estimated by a previous calibration. Overrides may themselves be measured using <b>timerate</b> as illustrated by a later example.</dd> 
<dt><b>-direct</b></dt> 
<dd>The <b>-direct</b> option causes direct execution of the supplied script, without compilation, in a manner similar to the <b>time</b> command. It can be used to measure the cost of <b>Tcl_EvalObjEx</b>, of the invocation of canonical lists, and of the uncompiled versions of bytecoded commands.</dd>
</dl>
<p>As opposed to the <b>time</b> commmand, which runs the tested script for a fixed number of iterations, the timerate command runs it for a fixed time. Additionally, the compiled variant of the script will be used during the entire measurement, as if the script were part of a compiled procedure, if the <b>-direct</b> option is not specified. The fixed time period and possibility of compilation allow for more precise results and prevent very long execution times by slow scripts, making it practical for measuring scripts with highly uncertain execution times.</p> <h2>EXAMPLES</h2>
<p>Estimate how fast it takes for a simple Tcl <b>for</b> loop (including operations on variable <i>i</i>) to count to ten:</p>
 <pre><i># calibrate</i>
<b>timerate</b> -calibrate {}
<i># measure</i>
<b>timerate</b> { for {set i 0} {$i&lt;10} {incr i} {} } 5000</pre> <p>Estimate how fast it takes for a simple Tcl <b>for</b> loop, ignoring the overhead of the management of the variable that controls the loop:</p>
 <pre><i># calibrate for overhead of variable operations</i>
set i 0; <b>timerate</b> -calibrate {expr {$i&lt;10}; incr i} 1000
<i># measure</i>
<b>timerate</b> {
    for {set i 0} {$i&lt;10} {incr i} {}
} 5000</pre> <p>Estimate the speed of calculating the hour of the day using <b>clock format</b> only, ignoring overhead of the portion of the script that prepares the time for it to calculate:</p>
 <pre><i># calibrate</i>
<b>timerate</b> -calibrate {}
<i># estimate overhead</i>
set tm 0
set ovh [lindex [<b>timerate -overhead 0</b> {
    incr tm [expr {24*60*60}]
}] 0]
<i># measure using estimated overhead</i>
set tm 0
<b>timerate</b> -overhead $ovh {
    clock format $tm -format %H
    incr tm [expr {24*60*60}]; # overhead for this is ignored
} 5000</pre> <p>In this last example, note that the overhead itself is measured using <b>timerate</b> invoked with <b>-overhead 0</b>. This is necessary because explicit overheads are assumed to be absolute values, and not an increment over the default calibrated overhead. It is therefore important that the calibrated overhead is excluded in the measurement of the overhead value itself. This is accomplished by passing <b>-overhead 0</b> when measuring the overhead.</p> <h2>SEE ALSO</h2>
<p>time(3tcl)</p> <h2>KEYWORDS</h2>
<p>performance measurement, script, time</p>
