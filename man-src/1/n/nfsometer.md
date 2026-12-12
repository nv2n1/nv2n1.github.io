---

title: "nfsometer(1)"
name: "nfsometer"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfsometer/"
description: "nfsometer – NFS performance measurement tool"
---

<p> nfsometer &#8211; NFS performance measurement tool</p>
<h2>SYNOPSIS</h2>
<p> nfsometer [options] [mode] [[&lt;server:path&gt;] [workloads&#8230;]]</p>
<h2>DESCRIPTION</h2>
<p> nfsometer is a performance measurement framework for running workloads and reporting results across NFS protocol versions, NFS options and Linux NFS client implementations</p>
<h2>MODES</h2>
<p> Basic usage (no mode specified): </p>
<p>&nbsp;<code>nfsometer&nbsp;&lt;server:path&gt;&nbsp;[workloads&#8230;]</code> </p>
<p>&nbsp;&nbsp;This will fetch needed files, run traces, and generate reports,<br/>
&nbsp;&nbsp;same as running the the&nbsp;&#8216;fetch&#8217;,&nbsp;&#8216;trace&#8217;&nbsp;and&nbsp;&#8216;report&#8217;&nbsp;stages. </p>
<p> Advanced usage (specify modes): </p>
<p>&nbsp;<code>nfsometer list</code> </p>
<p>&nbsp;List the contents of the results directory. </p>
<p>&nbsp;<code>nfsometer workloads</code> </p>
<p>&nbsp;List available and unavailable workloads. </p>
<p>&nbsp;<code>nfsometer notes</code> </p>
<p>&nbsp;Edit the notes file of the results directory. These notes will<br/>
&nbsp;be displayed in report headers. </p>
<p>&nbsp;<code>nfsometer loadgen&nbsp;&lt;server:path&gt;&nbsp;&lt;workload&gt;</code> </p>
<p>&nbsp;Run in loadgen mode: don&#8217;t record any stats, just loop over<br/>
&nbsp;&lt;workload&gt;&nbsp;against&nbsp;&lt;server:path&gt;.&nbsp;&nbsp;Only one -o option is allowed.<br/>
&nbsp;Use the -n option to run multuple instances of the loadgen workload.<br/>
&nbsp;When running more than one instance, the intial start times are<br/>
&nbsp;staggered. </p>
<p>&nbsp;<code>nfsometer fetch&nbsp;[workloads&#8230;]</code> </p>
<p>&nbsp;Fetch all needed files for the specified workload(s).&nbsp;&nbsp;If no<br/>
&nbsp;workloads are specified, all workloads are fetched.<br/>
&nbsp;Fetched files are only downloaded once and are cached for<br/>
&nbsp;future runs. </p>
<p>&nbsp;<code>nfsometer trace&nbsp;&lt;server:path&gt;&nbsp;[workloads&#8230;]</code> </p>
<p>&nbsp;Run traces against&nbsp;&lt;server:path&gt;.&nbsp;&nbsp;The traces run will be:<br/>
&nbsp;(options&nbsp;+&nbsp;always options&nbsp;+&nbsp;tags)&nbsp;X&nbsp;(workloads)&nbsp;X&nbsp;(num runs)<br/>
&nbsp;This will only run traces that don&#8217;t already exist in the results<br/>
&nbsp;directory. </p>
<p>&nbsp;<code>nfsometer report</code> </p>
<p>&nbsp;Generate all reports available from the results directory. </p>
<p>&nbsp;<code>nfsometer example</code> </p>
<p>&nbsp;Show examples from man page</p>
<h2>OPTIONS</h2>
<dl>
<dt><code> -r &lt;dir&gt;</code>, <code>--resultdir=&lt;dir&gt;</code></dt>
<dd> The directory used to save results. default: &#8216;/home/dros/nfsometer_results&#8217; </dd>
<dt><code> -o &lt;mount.nfs options&gt;</code>, <code>--options=&lt;mount.nfs options&gt;</code></dt>
<dd> Mount options to iterate through. This option may be used multiple times. Each mount option must have a version specified. </dd>
<dt><code> -a &lt;mount.nfs options&gt;</code>, <code>--always-options=&lt;mount.nfs options&gt;</code></dt>
<dd> Options added to every trace. This option may be used multiple times. </dd>
<dt><code> -t &lt;tags&gt;</code>, <code>--tag=&lt;tags&gt;</code></dt>
<dd> Tag all new traces with &#8216;tags&#8217;. This option may be used multiple times. </dd>
<dt><code> -n &lt;num runs&gt;</code>, <code>--num-runs=&lt;num runs&gt;</code></dt>
<dd> Number of runs for each trace of &lt;options&gt; X &lt;tags&gt; X &lt;workloads&gt; default: 1 </dd>
<dt><code> --serial-graphs</code></dt>
<dd> Generate graphs inline while generating reports. Useful for debugging graphing issues. </dd>
<dt><code> --rand</code></dt>
<dd> Randomize the order of traces </dd>
<dt><code> -h</code>, <code>--help</code></dt>
<dd> Show the help message</dd></dl>
<h2>EXAMPLES</h2>
<p> Example 1: See what workloads are available </p>
<p>&nbsp;&nbsp;<code>$&nbsp;nfsometer workloads</code> </p>
<p>&nbsp;&nbsp;This command lists available workloads and will tell you why<br/>
&nbsp;&nbsp;workloads are unavailable&nbsp;(if any exist). </p>
<p> Example 2: Compare cthon, averaged over 3 runs,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;across nfs protocol versions </p>
<p><code>nfsometer -n 3 server:/export cthon</code> </p>
<p>&nbsp;&nbsp;This example uses the default for -o:&nbsp;&quot;-o v3 -o v4 -o v4.1&quot;.<br/>
&nbsp;&nbsp;To see the results, open results/index.html in a web browser. </p>
<p> Example 3: Compare cthon, averaged over 3 runs,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;between v3 and v4.0 only </p>
<p>&nbsp;&nbsp;<code>nfsometer -n 3 -o v3 -o v4 server:/export cthon</code> </p>
<p>&nbsp;&nbsp;This example specifies v3 and v4 only.<br/>
&nbsp;&nbsp;To see the results, open results/index.html in a web browser. </p>
<p> Example 4: Compare two kernels running iozone workload, averaged<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;over 2 runs, across all nfs protocol versions </p>
<p>&nbsp;&nbsp;nfsometer can compare two&nbsp;(or more)&nbsp;kernel versions, but<br/>
&nbsp;&nbsp;has no way of building, installing or booting new kernels.<br/>
&nbsp;&nbsp;It&#8217;s up to the user to install new kernels.<br/>
&nbsp;&nbsp;In order for these kernels to be differentiated,&nbsp;&#8216;uname -a&#8217;<br/>
&nbsp;&nbsp;must be different. </p>
<p>1)&nbsp;boot into kernel&nbsp;#1 </p>
<p>2)&nbsp;<code>nfsometer -n 2 server:/export iozone</code> </p>
<p>3)&nbsp;boot into kernel&nbsp;#2 </p>
<p>4)&nbsp;<code>nfsometer -n 2 server:/export iozone</code> </p>
<p>5)&nbsp;open results/index.html in a web browser </p>
<p>&nbsp;&nbsp;To see the results, open results/index.html in a web browser. </p>
<p> Example 5: Using tags </p>
<p>&nbsp;&nbsp;Tags&nbsp;(the -t option)&nbsp;can be used to mark nfsometer runs as<br/>
&nbsp;&nbsp;occurring with some configuration not captured by mount options<br/>
&nbsp;&nbsp;or detectable tags, such as different sysctl settings&nbsp;(client side),<br/>
&nbsp;&nbsp;different server side options, or different network conditions. </p>
<p>&nbsp;&nbsp;1)&nbsp;set server value foo to 2.3 </p>
<p>&nbsp;&nbsp;2)&nbsp;<code>nfsometer -o v4 -o v4.1 -t foo=2.3</code> </p>
<p>&nbsp;&nbsp;3)&nbsp;set server value foo to 10 </p>
<p>&nbsp;&nbsp;4)&nbsp;<code>nfsometer -o v4 -o v4.1 -t foo=10</code> </p>
<p>&nbsp;&nbsp;What is passed to -t is entirely up to the user &#8211; it will not be<br/>
&nbsp;&nbsp;interpreted or checked by nfsometer at all, so be careful! </p>
<p>&nbsp;&nbsp;To see the results, open results/index.html in a web browser. </p>
<p> Example 6: Always options </p>
<p>&nbsp;&nbsp;The -o flag specifies distinct option sets to run, but sometimes<br/>
&nbsp;&nbsp;there are options that should be present in each.&nbsp;&nbsp;Instead of<br/>
&nbsp;&nbsp;writing each one out, you can use the -a option: </p>
<p>&nbsp;&nbsp;<code>nfsometer -o v3 -o v4 -a sec=krb5 server:/export iozone</code> </p>
<p>&nbsp;&nbsp;this is equivalent to: </p>
<p>&nbsp;&nbsp;<code>nfsometer -o v3,sec=krb5 -o v4,sec=krb5 server:/export iozone</code> </p>
<p> Example 7: Using the &quot;custom&quot; workload </p>
<p>&nbsp;&nbsp;A main use case of nfsometer is the&nbsp;&quot;custom&quot;&nbsp;workload &#8211; it allows<br/>
&nbsp;&nbsp;the user to specify the command that nfsometer is to run. </p>
<p>&nbsp;&nbsp;NOTE: the command&#8217;s cwd&nbsp;(current working directory)&nbsp;is the runroot<br/>
&nbsp;&nbsp;created on the server. </p>
<p>&nbsp;&nbsp;<code>export NFSOMETER_CMD=&quot;echo foo&nbsp;&gt;&nbsp;bar&quot;</code><br/>
&nbsp;&nbsp;<code>export NFSOMETER_NAME=&quot;echo&quot;</code><br/>
&nbsp;&nbsp;<code>export NFSOMETER_DESC=&quot;Writes 4 bytes to a file&quot;</code><br/>
&nbsp;&nbsp;<code>nfsometer server:/export custom</code> </p>
<p>&nbsp;&nbsp;This will run 3 traces&nbsp;(v3, v4, v4.1)&nbsp;against server:/export of<br/>
&nbsp;&nbsp;the command:&nbsp;<code>echo foo&nbsp;&gt;&nbsp;bar</code>. </p>
<p> Example 8: Using the loadgen mode </p>
<p>&nbsp;Loadgen runs several instances of a workload without capturing<br/>
&nbsp;traces. The idea is that you use several clients to generate<br/>
&nbsp;load, then another client to measure performance of a loaded<br/>
&nbsp;server. The&nbsp;&quot;real&quot;&nbsp;run of nfsometer&nbsp;(not loadgen)&nbsp;should mark<br/>
&nbsp;the traces using the -t option. </p>
<p>&nbsp;1)&nbsp;On client A, run the cthon workload to get a baseline of<br/>
&nbsp;a server without any load. </p>
<p><code>nfsometer trace server:/export cthon</code> </p>
<p>&nbsp;2)&nbsp;When that&#8217;s done, start loadgen on client B: </p>
<p><code>nfsometer -n 10 loadgen server:/export dd_100m_1k</code> </p>
<p>&nbsp;This runs 10 instances of dd_100m_1k workload on server:/export.<br/>
&nbsp;It can take several minutes to start in an attempt to stagger<br/>
&nbsp;all the workload instances. </p>
<p>&nbsp;3)&nbsp;once all instances are started, run the&nbsp;&quot;real&quot;&nbsp;nfsometer<br/>
&nbsp;trace on client A.&nbsp;&nbsp;Use the -t option to mark the traces<br/>
&nbsp;as having run under load conditions: </p>
<p><code>nfsometer -t&nbsp;&quot;10_dd&quot;&nbsp;trace server:/export cthon</code> </p>
<p>&nbsp;4)&nbsp;Explain how the tests were set up in the result notes.<br/>
&nbsp;This should be run on client A&nbsp;(which has the traces: </p>
<p><code>nfsometer notes</code> </p>
<p>&nbsp;5)&nbsp;Now generate the reports: </p>
<p><code>nfsometer report</code> </p>
<p> Example 8: Long running nfsometer trace </p>
<p>&nbsp;&nbsp;The nfsometer.py script currently runs in the foreground.&nbsp;&nbsp;As<br/>
&nbsp;&nbsp;such, it will be killed if the tty gets a hangup or the connection<br/>
&nbsp;&nbsp;to the client is closed. </p>
<p>&nbsp;&nbsp;For the time being, nfsometer should be run in a screen<br/>
&nbsp;&nbsp;session, or run with nohup and the output redirected to a file. </p>
<p>1)&nbsp;<code>screen -RD</code><br/>
2)&nbsp;<code>nfsometer -n 2 server:/export iozone</code><br/>
3)&nbsp;close terminal window&nbsp;(or&nbsp;^A^D)<br/>
&#8230;<br/>
4)&nbsp;reattach later with&nbsp;<code>screen -RD</code><br/>
5)&nbsp;once nfsometer.py is done, results will be in results/index.html</p>
<h2>SEE ALSO</h2>
<p> mountstats, nfsstats</p>
<h2>BUGS</h2>
<p> No known bugs.</p>
<h2>AUTHOR</h2>
<p> Weston Andros Adamson (dros [at] netapp.com) </p>
