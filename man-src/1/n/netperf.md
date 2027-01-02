---
title: "netperf(1)"
name: "netperf"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netperf/"
description: "netperf – a network performance benchmark"
---

<p>netperf – a network performance benchmark</p>
 <h2>SYNOPSIS</h2>
<pre><code>netperf [global options] -- [test specific options]</code></pre><h2>DESCRIPTION</h2>
<p><b>Netperf</b> is a benchmark that can be used to measure various aspects of networking performance. Currently, its focus is on bulk data transfer and request/response performance using either TCP or UDP, and the Berkeley Sockets interface. In addition, tests for DLPI, and Unix Domain Sockets, tests for IPv6 may be conditionally compiled-in.</p>
 <h3>GLOBAL OPTIONS</h3>
<dl> 
<dt><b>-4</b></dt> 
<dd>Use AF_INET (aka IPv4) addressing for the control and possibly data connections.</dd> 
<dt><b>-6</b></dt> 
<dd>Use AF_INET6 (aka IPv6) addressing for the control and possibly data connections.</dd> 
<dt><b>-a sizespec</b></dt> 
<dd>Alter the send and receive buffer alignments on the local system. This defaults to 8 bytes.</dd> 
<dt><b>-A sizespec</b></dt> 
<dd>As -a, but for the remote system.</dd> 
<dt><b>-B brandstr</b></dt> 
<dd>Add brandstr to the output of a test with banners disabled.</dd> 
<dt><b>-c [rate]</b></dt> 
<dd>Request CPU utilization and service demand calculations for the local system. If the optional rate parameter is specified, <b>netperf</b> will use that instead of calculating the rate itself.</dd> 
<dt><b>-C [rate]</b></dt> 
<dd>As -c, but for the remote system.</dd> 
<dt><b>-d</b></dt> 
<dd>Increase the quantity of debugging output displayed during a test (possibly at the expense of performance).</dd> 
<dt><b>-D [secs,units] (*)</b></dt> 
<dd>Display interim results at least every secs seconds uning units as the initial guess for units per second. This is only available when netperf has been configured with --enable-demo.</dd> 
<dt><b>-f GMKgmk</b></dt> 
<dd>Change the units of measure for *_STREAM tests. Capital letters are powers of two, lowercase are powers of ten.</dd> 
<dt><b>-F fill_file</b></dt> 
<dd>Pre-fill the send buffers with data from the named file. This is intended to provide a means for avoiding buffers that are filled with data which is trivially easy to compress. A good choice for a file that should be present on any system is this manpage - netperf.man. Other files may be provided as part of the distribution.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a usage string, and exit.</dd> 
<dt><b>-H name|ip,family (*)</b></dt> 
<dd>Set the hostname (or IP address) and address family to use to establish the control connection to the remote system. Passing a single name with no comma will only set remote_host and will leave selection of address family for the control connection to the stack or by a -4 -r -6 command line option.</dd> 
<dt><b>-i max,min</b></dt> 
<dd>Set the maximum and minimum number of iterations when trying to reach certain confidence levels.</dd> 
<dt><b>-j</b></dt> 
<dd>Instruct netperf to calculate additional statistics on timing when running an omni test. Display of said statistics will depend on the presence of the corresponding output selectors in the output selection. These are MIN_LATENCY, MAX_LATENCY, P50_LATENCY, P90_LATENCY, P99_LATENCY, MEAN_LATENCY and STDDEV_LATENCY.</dd> 
<dt><b>-I lvl,[,intvl]</b></dt> 
<dd>Specify the confidence level (either 95 or 99 - 99 is the default) and the width of the confidence interval as a percentage (default 10)</dd> 
<dt><b>-l testlen</b></dt> 
<dd>Specify the length of the test (default 10 seconds). A negative value sets the number of request/response transactions, or the number of bytes for a stream test.</dd> 
<dt><b>-L name|ip,fam (*)</b></dt> 
<dd>Set the local name|IP and/or address family for the socket used for the control connection to the remote netserver.</dd> 
<dt><b>-n numcpus</b></dt> 
<dd>Specify the number of CPU's in the system on those systems for which netperf has no way to find the number of CPU's programatically.</dd> 
<dt><b>-N</b></dt> 
<dd>This option will tell netperf to not establish a control connection to a remote netserver. Instead it will try to establish a data connection directly, using only the information supplied by the command line parameters and/or internal defaults. Unless other ports are provided by the command line, by default the data connection will be to the &quot;discard&quot; port for a &quot;STREAM&quot; or &quot;SENDFILE&quot; test, the &quot;echo&quot; port for an &quot;RR&quot; test or the &quot;chargen&quot; port for a &quot;MAERTS&quot; test.</dd> 
<dt><b>-o sizespec</b></dt> 
<dd>Set an offset from the alignment specified with -a.</dd> 
<dt><b>-O sizespec</b></dt> 
<dd>As -o, but for the remote system.</dd> 
<dt><b>-p portnum,locport (*)</b></dt> 
<dd>Direct the control connection to a netserver listening on the specified port, rather than using a &quot;netperf&quot; entry in /etc/services or the internal default (port 12865). If &quot;,locport&quot; is specified the control connection will be established from that local port number. Specifying a single port number with no comma will specify only the remote netserver port number and will leave local port number selection to the stack.</dd> 
<dt><b>-P 0|1</b></dt> 
<dd>Show (1) or suppress (0) the test banner.</dd> 
<dt><b>-S</b></dt> 
<dd>This option will cause an attempt to set SO_KEEPALIVE on the ends of the data connection for tests using BSD Sockets. It will be made on the netperf side of classic tests, and both netperf and netserver side of an omni or migrated test.</dd> 
<dt><b>-s seconds</b></dt> 
<dd>This will cause netperf to sleep &quot;seconds&quot; seconds before transferring data over the data connection.</dd> 
<dt><b>-t testname</b></dt> 
<dd>Specify the test to perform. Valid testnames include, but are not limited to, nor always compiled-in:</dd>
</dl> <pre><i>TCP_STREAM</i>
<i>TCP_SENDFILE</i>
<i>TCP_MAERTS</i>
<i>TCP_RR</i>
<i>TCP_CRR</i>
<i>UDP_STREAM</i>
<i>UDP_RR</i>
<i>DLCO_STREAM</i>
<i>DLCO_RR</i>
<i>DLCL_STREAM</i>
<i>DLCL_RR</i>
<i>STREAM_STREAM</i>
<i>STREAM_RR</i>
<i>DG_STREAM</i>
<i>DG_RR</i>
<i>SCTP_STREAM</i>
<i>SCTP_STREAM_MANY</i>
<i>SCTP_RR</i>
<i>SCTP_RR_MANY</i>
<i>LOC_CPU</i>
<i>REM_CPU</i></pre> <dl> 
<dt><b>-T lcpu,remcpu</b></dt> 
<dd>Request that netperf be bound to CPU lcpu and/or netserver be bound to CPU rcpu.</dd> 
<dt><b>-v verbosity</b></dt> 
<dd>Set the verbosity level for the test (only with -P).</dd> 
<dt><b>-V</b></dt> 
<dd>Display the netperf version and exit.  </dd>
</dl> <h3>TEST SPECIFIC OPTIONS</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display a usage string based on the test name set with -t, and exit. <p>Please consult the netperf manual <i>Care and Feeding of Netperf 2.5.X</i> (doc/netperf.[pdf|html|txt]) for more information. Or you can join and send email to netperf-talk@netperf.org.</p>  </dd>
</dl> <h2>NOTE</h2>
<p>For those options taking two parms, at least one must be specified; specifying one value without a comma will set both parms to that value, specifying a value with a leading comma will set just the second parm, a value with a trailing comma will set just the first. To set each parm to unique values, specify both and separate them with a comma.</p>
<p>* For these options taking two parms, specifying one value with no comma will only set the first parm and will leave the second at the default value. To set the second value it must be preceded with a comma or be a comma-separated pair. This is to retain previous netperf behaviour.</p>

 <h2>BUGS</h2>
<p>There are bound to be bugs. If you think you have found a bug, please mention it in netperf-talk@netperf.org. List membership is required to send email to the list. See http://www.netperf.org/cgi-bin/mailman/listinfo/netperf-talk . If all else fails send email to netperf-feedback@netperf.org.</p>
 <h2>SEE ALSO</h2>
<p><b>netserver</b>(1) <br/> <i>Care and Feeding of Netperf 2.5.X</i> <br/> http://www.netperf.org/</p>
 <h2>AUTHORS</h2>
<p>HP Information Networks Division - Networking Performance Team. <br/> Rick Jones	&lt;rick.jones2@hp.com&gt; <br/> Karen Choy	HP IND <br/> Dave Shield	&lt;daves@csc.liv.ac.uk&gt;	(man pages) <br/> Others too numerous to mention here - see the AUTHORS file</p>
