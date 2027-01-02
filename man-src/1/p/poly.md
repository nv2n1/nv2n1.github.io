---
title: "poly(1)"
name: "poly"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poly/"
description: "poly – the Poly/ML Standard ML implementation"
---

<p>poly – the Poly/ML Standard ML implementation</p> <h2>SYNOPSIS</h2>
<pre><code>poly</code></pre><h2>DESCRIPTION</h2>
<p><i>poly</i> starts the Poly/ML shell. Poly/ML is an implementation of Standard ML written by David Matthews originally at the University of Cambridge and maintained as a project supported by contributors.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print the version of Poly/ML and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a list of the arguments and exit.</dd> 
<dt><b>-q</b></dt> 
<dd>Suppress the start-up message.</dd> 
<dt><b>-i</b></dt> 
<dd>Interactive mode. Output a prompt for each input line. This is the default if input is from a terminal.</dd> 
<dt><b>--use FILE</b></dt> 
<dd>Reads input from FILE as though executing the ML command 'use &quot;FILE&quot;;' before the ML shell starts.</dd> 
<dt><b>--eval STRING</b></dt> 
<dd>Compiles and executes STRING as ML before the ML shell starts.</dd> 
<dt><b>--error-exit</b></dt> 
<dd>Normally if the ML code raises an unhandled exception control returns to the ML shell. With this option the shell exits on an unhandled exception.</dd> 
<dt><b>--with-markup</b></dt> 
<dd>Include extra mark-up information when printing. This is only suitable when Poly/ML is run under an environment that is able to decode the additional information.</dd> 
<dt><b>--ideprotocol</b></dt> 
<dd>Run the IDE communications protocol rather than the normal read-eval-print loop. Only suitable for running within a development environment.</dd> 
<dt><b>--script</b></dt> 
<dd>The input is a shell script. The first line is skipped if it begins with #!.</dd> 
<dt><b>-H size</b></dt> 
<dd>Sets the initial heap size. The size may be written as a number optionally followed by K, M or G representing kilobytes, megabytes or gigabytes. If none of these is given the number is taken as megabytes.</dd> 
<dt><b>--minheap</b><i> size</i></dt> 
<dd>Set the minimum heap size. The heap will not shrink below this value.</dd> 
<dt><b>--maxheap</b><i> size</i></dt> 
<dd>Set the maximum heap size. The heap will not grow above this value.</dd> 
<dt><b>--gcpercent</b><i> percent</i></dt> 
<dd>Set the target percentage of time that the code should spend in the garbage collector. The heap sizer will attempt to set the heap size to achieve this target consistent with the minimum and maximum heap sizes given by the arguments and also consistent with keeping paging under control.</dd> 
<dt><b>--gcthreads</b><i> threads</i></dt> 
<dd>Sets the number of threads used in the parallel garbage collector. Setting this to 1 forces the garbage collector to be single-threaded. The value 0, the default, is taken to be the number of processors (cores) available.</dd> 
<dt><b>--debug</b><i> options</i></dt> 
<dd>Set various debugging options for the run-time system.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>http://www.polyml.org</b> The Poly/ML web site.</p>
