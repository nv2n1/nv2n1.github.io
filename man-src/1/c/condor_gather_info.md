---

title: "condor_gather_info(1)"
name: "condor_gather_info"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_gather_info/"
description: "Gather information about an HTCondor installation and a queued job"
---

<p>condor_gather_info – HTCondor Manual</p>
<p>Gather information about an HTCondor installation and a queued job</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_gather_info [--jobid ClusterId.ProcId] [--scratch /path/to/directory]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_gather_info</i> is a Linux-only tool that will collect and output information about the machine it is run upon, about the HTCondor installation local to the machine, and optionally about a specified HTCondor job. The information gathered by this tool is most often used as a debugging aid for the developers of HTCondor.</p>
<p>Without the --<b>jobid</b> option, information about the local machine and its HTCondor installation is gathered and placed into the file called <b>condor-profile.txt</b>, in the current working directory. The information gathered is under the category of Identity.</p>
<p>With the --<b>jobid</b> option, additional information is gathered about the job given in the command line argument and identified by its ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt; and ProcId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ProcId&quot;&gt; ClassAd attributes. The information includes both categories, Identity and Job information. As the quantity of information can be extensive, this information is placed into a compressed tar file. The file is placed into the current working directory, and it is named using the format</p> 
<pre>cgi-&lt;username&gt;-jid&lt;ClusterId&gt;.&lt;ProcId&gt;-&lt;year&gt;-&lt;month&gt;-&lt;day&gt;-&lt;hour&gt;_&lt;minute&gt;_&lt;second&gt;-&lt;TZ&gt;.tar.gz
</pre>
<p>All values within are substituted with current values. The building of this potentially large tar file can require a fair amount of temporary space. If the --<b>scratch</b> option is specified, it identifies a directory in which to build the tar file. If the --<b>scratch</b> option is not specified, then the directory will be <b>/tmp/cgi-&lt;PID&gt;</b>, where the process ID is that of the <i>condor_gather_info</i> executable.</p>
<p>The information gathered by this tool:</p> <dl> 
<dt>1.</dt> 
<dd>Identity</dd>
</dl> <ul> <li>User name who generated the report</li> <li>Script location and machine name</li> <li>Date of report creation</li> <li><b>uname -a</b></li> <li>Contents of <b>/etc/issue</b></li> <li>Contents of <b>/etc/redhat-release</b></li> <li>Contents of <b>/etc/debian_version</b></li> <li>Contents of <b>$(LOG)/MasterLog</b></li> <li>Contents of <b>$(LOG)/ShadowLog</b></li> <li>Contents of <b>$(LOG)/SchedLog</b></li> <li>Output of <b>ps -auxww -forest</b></li> <li>Output of <b>df -h</b></li> <li>Output of <b>iptables -L</b></li> <li>Output of <b>ls 'condor_config_val LOG'</b></li> <li>Output of <b>ldd 'condor_config_val SBIN'/condor_schedd</b></li> <li>Contents of <b>/etc/hosts</b></li> <li>Contents of <b>/etc/nsswitch.conf</b></li> <li>Output of <b>ulimit -a</b></li> <li>Output of <b>uptime</b></li> <li>Output of <b>free</b></li> <li>Network interface configuration (<b>ifconfig</b>)</li> <li>HTCondor version</li> <li>Location of HTCondor configuration files</li> <li>HTCondor configuration variables</li>
</ul> <ul> <li>All variables and values</li> <li>Definition locations for each configuration variable</li>
</ul>
<dl> 
<dt>2.</dt> 
<dd>Job Information</dd>
</dl> <ul> <li>Output of <b>condor_q jobid</b></li> <li>Output of <b>condor_q -l jobid</b></li> <li>Output of <b>condor_q -analyze jobid</b></li> <li>Job event log, if it exists</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Only events pertaining to the job ID</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>If <i>condor_gather_info</i> has the proper permissions, it runs <i>condor_fetchlog</i> on the machine where the job most recently ran, and includes the contents of the logs from the <i>condor_master</i>, <i>condor_startd</i>, and <i>condor_starter</i>.</dd>
</dl>
<h2>OPTIONS</h2> <dl> 
<dt><b>-jobid</b> <i>&lt;ClusterId.ProcId&gt;</i></dt> 
<dd>Data mine information about this HTCondor job from the local HTCondor installation and <i>condor_schedd</i>.</dd> 
<dt><b>-scratch</b> <i>/path/to/directory</i></dt> 
<dd>A path to temporary space needed when building the output tar file. Defaults to <b>/tmp/cgi-&lt;PID&gt;</b>, where <b>&lt;PID&gt;</b> is replaced by the process ID of <i>condor_gather_info</i>.</dd>
</dl>
<h2>FILES</h2> <ul> <li><b>condor-profile.txt</b> The Identity portion of the information gathered when <i>condor_gather_info</i> is run without arguments.</li> <li><b>cgi-&lt;username&gt;-jid&lt;cluster&gt;.&lt;proc&gt;-&lt;year&gt;-&lt;month&gt;-&lt;day&gt;-&lt;hour&gt;_&lt;minute&gt;_&lt;second&gt;-&lt;TZ&gt;.tar.gz</b> The output file which contains all of the information produced by this tool.</li>
</ul><h2>EXIT STATUS</h2>
<p><i>condor_gather_info</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
