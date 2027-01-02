---
title: "polyimport(1)"
name: "polyimport"
section: "1"
letter: "p"
url: "/docs/linux/man/1-polyimport/"
description: "polyimport – the Poly/ML import program"
---

<p>polyimport – the Poly/ML import program</p> <h2>SYNOPSIS</h2>
<pre><code>polyimport importfile</code></pre><h2>DESCRIPTION</h2>
<p><i>polyimport</i> reads in a Poly/ML import file and runs it. Import files are generated using the PolyML.exportPortable function.</p> <h2>OPTIONS</h2>
<p><b>-H size</b> Sets the initial heap size. The size may be written as a number optionally followed by K, M or G representing kilobytes, megabytes or gigabytes. If none of these is given the number is taken as megabytes.</p>
<dl> 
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
