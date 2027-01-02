---
title: "heaptrack_print(1)"
name: "heaptrack_print"
section: "1"
letter: "h"
url: "/docs/linux/man/1-heaptrack_print/"
description: "heaptrack_print – heap memory profiler for linux, print utility"
---

<p>heaptrack_print – heap memory profiler for linux, print utility</p> <h2>DESCRIPTION</h2>
<p>heaptrack_print - analyze heaptrack data files.</p>
<p>heaptrack is a heap memory profiler which records information about calls to heap allocation functions such as malloc, operator new etc. pp. This print utility can then be used to analyze the generated data files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> [ <b>--file</b> ] arg</dt> 
<dd>The heaptrack data file to print.</dd> 
<dt><b>-d</b> [ <b>--diff</b> ] arg</dt> 
<dd>Find the differences to this file.</dd> 
<dt><b>-t</b> [ <b>--shorten-templates</b> ] [=arg(=1)] (=1)</dt> 
<dd>Shorten template identifiers.</dd> 
<dt><b>-m</b> [ <b>--merge-backtraces</b> ] [=arg(=1)] (=1)</dt> 
<dd>Merge backtraces. NOTE: the merged peak consumption is not correct.</dd> 
<dt><b>-p</b> [ <b>--print-peaks</b> ] [=arg(=1)] (=1)</dt> 
<dd>Print backtraces to top allocators, sorted by peak consumption.</dd> 
<dt><b>-a</b> [ <b>--print-allocators</b> ] [=arg(=1)] (=1)</dt> 
<dd>Print backtraces to top allocators, sorted by number of calls to allocation functions.</dd> 
<dt><b>-T</b> [ <b>--print-temporary</b> ] [=arg(=1)] (=1)</dt> 
<dd>Print backtraces to top allocators, sorted by number of temporary allocations.</dd> 
<dt><b>-l</b> [ <b>--print-leaks</b> ] [=arg(=1)] (=0)</dt> 
<dd>Print backtraces to leaked memory allocations.</dd>
</dl>
<p><b>-o</b> [ <b>--print-overall-allocated</b> ] [=arg(=1)] (=0) Print top overall allocators, ignoring memory frees.</p>
<dl> 
<dt><b>-n</b> [ <b>--peak-limit</b> ] [=arg(=10)] (=10)</dt> 
<dd>Limit the number of reported peaks.</dd> 
<dt><b>-s</b> [ <b>--sub-peak-limit</b> ] [=arg(=5)] (=5)</dt> 
<dd>Limit the number of reported backtraces of merged peak locations.</dd> 
<dt><b>-H</b> [ <b>--print-histogram</b> ] arg</dt> 
<dd>Path to output file where an allocation size histogram will be written to.</dd> 
<dt><b>-F</b> [ <b>--print-flamegraph</b> ] arg</dt> 
<dd>Path to output file where a flame-graph compatible stack file will be written to. To visualize the resulting file, use flamegraph.pl from https://github.com/brendangregg/FlameGraph:</dd> 
<dt>heaptrack_print heaptrack.someapp.PID.gz <b>-F</b> stacks.txt</dt> 
<dd># optionally pass <b>--reverse</b> to flamegraph.pl flamegraph.pl <b>--title</b> &quot;heaptrack: allocations&quot; <b>--colors</b> mem \</dd> 
<dt><b>--countname</b> allocations &lt; stacks.txt &gt; heaptrack.someapp.PID.svg</dt> 
<dd>[firefox|chromium] heaptrack.someapp.PID.svg</dd> 
<dt><b>-M</b> [ <b>--print-massif</b> ] arg</dt> 
<dd>Path to output file where a massif compatible data file will be written to.</dd> 
<dt><b>--massif-threshold</b> arg (=1)</dt> 
<dd>Percentage of current memory usage, below which allocations are aggregated into a 'below threshold' entry. This is only used in the massif output file so far.</dd> 
<dt><b>--massif-detailed-freq</b> arg (=2)</dt> 
<dd>Frequency of detailed snapshots in the massif output file. Increase this to reduce the file size. You can set the value to zero to disable detailed snapshots.</dd> 
<dt><b>--filter-bt-function</b> arg</dt> 
<dd>Only print allocations where the backtrace contains the given function.</dd> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>Show this help message.</dd> 
<dt><b>-v</b> [ <b>--version</b> ]</dt> 
<dd>Displays version information.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>heaptrack_print</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>heaptrack_print</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info heaptrack_print</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
