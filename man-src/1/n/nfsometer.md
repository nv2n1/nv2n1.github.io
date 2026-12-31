---

title: "nfsometer(1)"
name: "nfsometer"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfsometer/"
description: "nfsometer – NFS performance measurement tool"
---

<p>nfsometer – NFS performance measurement tool</p> <h2>SYNOPSIS</h2>
<pre><code>nfsometer [options] [mode] [[&lt;server:path&gt;] [workloads...]]</code></pre><h2>DESCRIPTION</h2>
<p>nfsometer is a performance measurement framework for running workloads and reporting results across NFS protocol versions, NFS options and Linux NFS client implementations</p> <h2>MODES</h2>
<p>Basic usage (no mode specified):</p>
<p> <br/> <b>nfsometer &lt;server:path&gt; [workloads...]</b></p>
<p> <br/> This will fetch needed files, run traces, and generate reports, <br/> same as running the the 'fetch', 'trace' and 'report' stages.</p>
<p>Advanced usage (specify modes):</p>
<p> <br/> <b>nfsometer list</b></p>
<p> <br/> List the contents of the results directory.</p>
<p> <br/> <b>nfsometer workloads</b></p>
<p> <br/> List available and unavailable workloads.</p>
<p> <br/> <b>nfsometer notes</b></p>
<p> <br/> Edit the notes file of the results directory. These notes will <br/> be displayed in report headers.</p>
<p> <br/> <b>nfsometer loadgen &lt;server:path&gt; &lt;workload&gt;</b></p>
<p> <br/> Run in loadgen mode: don't record any stats, just loop over <br/> &lt;workload&gt; against &lt;server:path&gt;. Only one -o option is allowed. <br/> Use the -n option to run multuple instances of the loadgen workload. <br/> When running more than one instance, the intial start times are <br/> staggered.</p>
<p> <br/> <b>nfsometer fetch [workloads...]</b></p>
<p> <br/> Fetch all needed files for the specified workload(s). If no <br/> workloads are specified, all workloads are fetched. <br/> Fetched files are only downloaded once and are cached for <br/> future runs.</p>
<p> <br/> <b>nfsometer trace &lt;server:path&gt; [workloads...]</b></p>
<p> <br/> Run traces against &lt;server:path&gt;. The traces run will be: <br/> (options + always options + tags) X (workloads) X (num runs) <br/> This will only run traces that don't already exist in the results <br/> directory.</p>
<p> <br/> <b>nfsometer report</b></p>
<p> <br/> Generate all reports available from the results directory.</p>
<p> <br/> <b>nfsometer example</b></p>
<p> <br/> Show examples from man page</p> <h2>OPTIONS</h2>
<dl> 
<dt><b> <b>-r &lt;dir&gt;</b>, <b>--resultdir=&lt;dir&gt;</b> </b></dt> 
<dd>The directory used to save results. default: '/root/nfsometer_results'   </dd> 
<dt><b> <b>-o &lt;mount.nfs options&gt;</b>, <b>--options=&lt;mount.nfs options&gt;</b> </b></dt> 
<dd>Mount options to iterate through. This option may be used multiple times. Each mount option must have a version specified.   </dd> 
<dt><b> <b>-a &lt;mount.nfs options&gt;</b>, <b>--always-options=&lt;mount.nfs options&gt;</b> </b></dt> 
<dd>Options added to every trace. This option may be used multiple times.   </dd> 
<dt><b> <b>-t &lt;tags&gt;</b>, <b>--tag=&lt;tags&gt;</b> </b></dt> 
<dd>Tag all new traces with 'tags'. This option may be used multiple times.   </dd> 
<dt><b> <b>-n &lt;num runs&gt;</b>, <b>--num-runs=&lt;num runs&gt;</b> </b></dt> 
<dd>Number of runs for each trace of &lt;options&gt; X &lt;tags&gt; X &lt;workloads&gt; default: 1   </dd> 
<dt><b> <b>--serial-graphs</b> </b></dt> 
<dd>Generate graphs inline while generating reports. Useful for debugging graphing issues.   </dd> 
<dt><b> <b>--rand</b> </b></dt> 
<dd>Randomize the order of traces   </dd> 
<dt><b> <b>-h</b>, <b>--help</b> </b></dt> 
<dd>Show the help message</dd>
</dl> <h2>EXAMPLES</h2>
<p>Example 1: See what workloads are available</p>
<p> <br/> <b>$ nfsometer workloads</b></p>
<p> <br/> This command lists available workloads and will tell you why <br/> workloads are unavailable (if any exist).</p>

<p>Example 2: Compare cthon, averaged over 3 runs, <br/> across nfs protocol versions</p>
<p> <br/> <b>nfsometer -n 3 server:/export cthon</b></p>
<p> <br/> This example uses the default for -o: &quot;-o v3 -o v4 -o v4.1&quot;. <br/> To see the results, open results/index.html in a web browser.</p>

<p>Example 3: Compare cthon, averaged over 3 runs, <br/> between v3 and v4.0 only</p>
<p> <br/> <b>nfsometer -n 3 -o v3 -o v4 server:/export cthon</b></p>
<p> <br/> This example specifies v3 and v4 only. <br/> To see the results, open results/index.html in a web browser.</p>

<p>Example 4: Compare two kernels running iozone workload, averaged <br/> over 2 runs, across all nfs protocol versions</p>
<p> <br/> nfsometer can compare two (or more) kernel versions, but <br/> has no way of building, installing or booting new kernels. <br/> It's up to the user to install new kernels. <br/> In order for these kernels to be differentiated, 'uname -a' <br/> must be different.</p>
<p> <br/> 1) boot into kernel #1</p>
<p> <br/> 2) <b>nfsometer -n 2 server:/export iozone</b></p>
<p> <br/> 3) boot into kernel #2</p>
<p> <br/> 4) <b>nfsometer -n 2 server:/export iozone</b></p>
<p> <br/> 5) open results/index.html in a web browser</p>
<p> <br/> To see the results, open results/index.html in a web browser.</p>

<p>Example 5: Using tags</p>
<p> <br/> Tags (the -t option) can be used to mark nfsometer runs as <br/> occurring with some configuration not captured by mount options <br/> or detectable tags, such as different sysctl settings (client side), <br/> different server side options, or different network conditions.</p>
<p> <br/> 1) set server value foo to 2.3</p>
<p> <br/> 2) <b>nfsometer -o v4 -o v4.1 -t foo=2.3</b></p>
<p> <br/> 3) set server value foo to 10</p>
<p> <br/> 4) <b>nfsometer -o v4 -o v4.1 -t foo=10</b></p>
<p> <br/> What is passed to -t is entirely up to the user - it will not be <br/> interpreted or checked by nfsometer at all, so be careful!</p>
<p> <br/> To see the results, open results/index.html in a web browser.</p>

<p>Example 6: Always options</p>
<p> <br/> The -o flag specifies distinct option sets to run, but sometimes <br/> there are options that should be present in each. Instead of <br/> writing each one out, you can use the -a option:</p>
<p> <br/> <b>nfsometer -o v3 -o v4 -a sec=krb5 server:/export iozone</b></p>
<p> <br/> this is equivalent to:</p>
<p> <br/> <b>nfsometer -o v3,sec=krb5 -o v4,sec=krb5 server:/export iozone</b></p>

<p>Example 7: Using the &quot;custom&quot; workload</p>
<p> <br/> A main use case of nfsometer is the &quot;custom&quot; workload - it allows <br/> the user to specify the command that nfsometer is to run.</p>
<p> <br/> NOTE: the command's cwd (current working directory) is the runroot <br/> created on the server.</p>
<p> <br/> <b>export NFSOMETER_CMD=&quot;echo foo &gt; bar&quot;</b> <br/> <b>export NFSOMETER_NAME=&quot;echo&quot;</b> <br/> <b>export NFSOMETER_DESC=&quot;Writes 4 bytes to a file&quot;</b> <br/> <b>nfsometer server:/export custom</b></p>
<p> <br/> This will run 3 traces (v3, v4, v4.1) against server:/export of <br/> the command: <b>echo foo &gt; bar</b>.</p>

<p>Example 8: Using the loadgen mode</p>
<p> <br/> Loadgen runs several instances of a workload without capturing <br/> traces. The idea is that you use several clients to generate <br/> load, then another client to measure performance of a loaded <br/> server. The &quot;real&quot; run of nfsometer (not loadgen) should mark <br/> the traces using the -t option.</p>
<p> <br/> 1) On client A, run the cthon workload to get a baseline of <br/> a server without any load.</p>
<p> <br/> <b>nfsometer trace server:/export cthon</b></p>
<p> <br/> 2) When that's done, start loadgen on client B:</p>
<p> <br/> <b>nfsometer -n 10 loadgen server:/export dd_100m_1k</b></p>
<p> <br/> This runs 10 instances of dd_100m_1k workload on server:/export. <br/> It can take several minutes to start in an attempt to stagger <br/> all the workload instances.</p>
<p> <br/> 3) once all instances are started, run the &quot;real&quot; nfsometer <br/> trace on client A. Use the -t option to mark the traces <br/> as having run under load conditions:</p>
<p> <br/> <b>nfsometer -t &quot;10_dd&quot; trace server:/export cthon</b></p>
<p> <br/> 4) Explain how the tests were set up in the result notes. <br/> This should be run on client A (which has the traces:</p>
<p> <br/> <b>nfsometer notes</b></p>
<p> <br/> 5) Now generate the reports:</p>
<p> <br/> <b>nfsometer report</b></p>
<p>Example 8: Long running nfsometer trace</p>
<p> <br/> The nfsometer.py script currently runs in the foreground. As <br/> such, it will be killed if the tty gets a hangup or the connection <br/> to the client is closed.</p>
<p> <br/> For the time being, nfsometer should be run in a screen <br/> session, or run with nohup and the output redirected to a file.</p>
<p> <br/> 1) <b>screen -RD</b> <br/> 2) <b>nfsometer -n 2 server:/export iozone</b> <br/> 3) close terminal window (or ^A^D) <br/> ... <br/> 4) reattach later with <b>screen -RD</b> <br/> 5) once nfsometer.py is done, results will be in results/index.html</p> <h2>SEE ALSO</h2>
<p>mountstats, nfsstats</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Weston Andros Adamson (dros@netapp.com)</p>
