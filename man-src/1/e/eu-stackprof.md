---
title: "eu-stackprof(1)"
name: "eu-stackprof"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eu-stackprof/"
description: "eu-stackprof – collect a multi-process stack profile"
---

<p>eu-stackprof – collect a multi-process stack profile</p>
 <h2>SYNOPSIS</h2>
<pre><code>eu-stackprof [-v|-vv|...] [--gmon] [-o DEST] [OPTION]... [-- CMD...]</code></pre><h2>DESCRIPTION</h2>
<p><b>eu-stackprof</b> collects stack profile data from Linux perf_events, either systemwide across all processes or targeted to a particular process (existing PID via <b>-p</b> or newly launched from provided command line arguments) and any children forked from it. Appropriate privileges are needed to access the perf_events interface, either globally or for a particular targeted process; refer to <i><a href="/docs/linux/man/2-perf_event_open/">perf_event_open</a></i>(2) section &quot;Arguments&quot; for a summary of the privilege requirements.</p>
<p>When the <b>--gmon</b> option is used, results are saved as <b>gmon.out</b> files in the <i><a href="/docs/linux/man/1-gprof/">gprof</a></i>(1) format. These are intended to be useful for statistics collection with profiledb.</p>
<p>When the <b>--gmon</b> option is not used, <b>eu-stackprof</b> will collect and print basic statistics about the profile data to standard error.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b> <i>EVENT</i>, <b>--event</b>=<i>EVENT</i></dt> 
<dd>Configure perf_events sampling according to the provided libpfm event specification (e.g. <b>perf::CPU-CLOCK:freq=1000</b>).  </dd> 
<dt><b>--event-list</b></dt> 
<dd>List available libpfm events and exit.  </dd> 
<dt><b>-f, --force</b></dt> 
<dd>If the output directory for <b>--gmon</b> already contains files identified by the encountered build-ids, overwrite them with the newly collected data.  </dd> 
<dt><b>-g, --gmon</b></dt> 
<dd>Output program counter histograms and callgraphs for each executable binary encountered during profiling in <i><a href="/docs/linux/man/1-gprof/">gprof</a></i>(1)'s <b>gmon.out</b> format.  </dd> 
<dt><b>-G</b> <i>METHOD</i>, <b>--hist-split</b>=<i>METHOD</i></dt> 
<dd>Specify the method used to divide the address space into histograms for <b>--gmon</b> output. METHOD should be one of:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Don't split: write one histogram covering the whole address range.</dd> 
<dt><b>even</b> (default)</dt> 
<dd>Split address space into histograms of equal size to satisfy <i><a href="/docs/linux/man/1-gprof/">gprof</a></i>(1)'s scale consistency check.</dd> 
<dt><b>flex</b></dt> 
<dd>Split address space into variable-sized histograms to minimize storage requirements; result will likely be rejected by the <i><a href="/docs/linux/man/1-gprof/">gprof</a></i>(1) tool, which requires all histograms to have a consistent scale, but should still be suitable for profiledb.</dd>
</dl> 
<dl> 
<dt><b>-?, --help</b></dt> 
<dd>Print a short list of options.  </dd> 
<dt><b>-n</b> <i>MAXFRAMES</i>, <b>--maxframes</b>=<i>MAXFRAMES</i></dt> 
<dd>Upper bound on the number of frames to unwind for each stack sample. Defaults to 1 if <b>--gmon</b> is enabled, since additional frames beyond the first are not needed to produce the gprof histogram and callgraph arc data; defaults to 256 otherwise.  </dd> 
<dt><b>-o</b> <i>DEST</i>, <b>--output</b>=<i>DEST</i></dt> 
<dd>Directory where to write results when <b>--gmon</b> output is enabled. Defaults to the current directory.  </dd> 
<dt><b>-p</b> <i>PID</i>, <b>--pid</b>=<i>PID</i></dt> 
<dd>Restrict the profile to process <i>PID</i> and its future children.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Output additional information. May be given once or multiple times to increase the granularity, logging each new binary, each stack sample, or each frame.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print program version.  </dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>When <b>--gmon</b> output is enabled, <b>eu-stackprof</b> produces the following files for each executable object observed among the profiled processes, identified by build-id:</p>

<dl> 
<dt><b>gmon.BUILDID.exe</b></dt> 
<dd> <p>Symlink to the executable object observed by the profiler.</p>  </dd> 
<dt><b>gmon.BUILDID.out</b></dt> 
<dd> <p>Contains a histogram of program counters and a table of callgraph arcs (observed from the top 2 frames of the stacktrace). Same format as produced by the gprof infrastructure and consumed by <i><a href="/docs/linux/man/1-gprof/">gprof</a></i>(1).</p>  </dd> 
<dt><b>gmon.BUILDID.json</b></dt> 
<dd> <p>Metadata in JSON format, including the path to the executable object and libpfm event information.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Profile system-wide; write gmon.out files to current directory: <br/>
</p> <pre>sudo eu-stackprof --gmon</pre> <p>Profile PID 1211 and children forked from it; log one line per stack sample; write gmon.out files to results/, replacing any already-existing files with the same build-ids: <br/>
</p> <pre>sudo eu-stackprof -vv --gmon -o results/ -p 1211 --force</pre> <p>Likewise, launch <b>vim</b> and profile it: <br/>
</p> <pre>sudo eu-stackprof --gmon -o results/ --force -- vim test.txt</pre> <p>Profile system-wide; log one line per stack frame: <br/>
</p> <pre>sudo eu-stackprof -vvv</pre>  <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gprof/">gprof</a></b>(1), <b><a href="/docs/linux/man/2-perf_event_open/">perf_event_open</a></b>(2)</p>
