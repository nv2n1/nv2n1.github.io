---

title: "condor_gather_info(1)"
name: "condor_gather_info"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_gather_info/"
description: "condor_gather_info Gather information about an HTCondor installation and a queued job"
---

<p> <i>condor_gather_info</i> Gather information about an HTCondor installation and a queued job </p>
<h2>Synopsis</h2>
<p> <i>condor_gather_info</i> [ &#8212; <code>jobid</code> <i>ClusterId.ProcId</i> ] [ &#8212; <code>scratch</code> <i>/path/to/directory</i> ] </p>
<h2>Description</h2>
<p> <i>condor_gather_info</i> is a Linux-only tool that will collect and output information about the machine it is run upon, about the HTCondor installation local to the machine, and optionally about a specified HTCondor job. The information gathered by this tool is most often used as a debugging aid for the developers of HTCondor. </p>
<p> Without the &#8212; <code>jobid</code> option, information about the local machine and its HTCondor installation is gathered and placed into the file called condor-profile.txt , in the current working directory. The information gathered is under the category of Identity. </p>
<p> With the &#8212; <code>jobid</code> option, additional information is gathered about the job given in the command line argument and identified by its ClusterId and ProcId ClassAd attributes. The information includes both categories, Identity and Job information. As the quantity of information can be extensive, this information is placed into a compressed tar file. The file is placed into the current working directory, and it is named using the format </p>
<p> cgi-&lt;username&gt;-jid&lt;ClusterId&gt;.&lt;ProcId&gt;-&lt;year&gt;-&lt;month&gt;-&lt;day&gt;-&lt;hour&gt;_&lt;minute&gt;_&lt;second&gt;-&lt;TZ&gt;.tar.gz </p>
<p> All values within &lt;&gt; are substituted with current values. The building of this potentially large tar file can require a fair amount of temporary space. If the &#8212; <code>scratch</code> option is specified, it identifies a directory in which to build the tar file. If the &#8212; <code>scratch</code> option is <i>not</i> specified, then the directory will be /tmp/cgi-&lt;PID&gt; , where the process ID is that of the <i>condor_gather_info</i> executable. </p>
<p> The information gathered by this tool:</p>
<dl>
<dd> 1. Identity</dd>
<dd> * User name who generated the report</dd>
<dd> * Script location and machine name</dd>
<dd> * Date of report creation</dd>
<dd> * uname -a</dd>
<dd> * Contents of /etc/issue</dd>
<dd> * Contents of /etc/redhat-release</dd>
<dd> * Contents of /etc/debian_version</dd>
<dd> * Contents of $(LOG)/MasterLog</dd>
<dd> * Contents of $(LOG)/ShadowLog</dd>
<dd> * Contents of $(LOG)/SchedLog</dd>
<dd> * Output of ps -auxww -forest</dd>
<dd> * Output of df -h</dd>
<dd> * Output of iptables -L</dd>
<dd> * Output of ls `condor_config_val LOG`</dd>
<dd> * Output of ldd `condor_config_val SBIN`/condor_schedd</dd>
<dd> * Contents of /etc/hosts</dd>
<dd> * Contents of /etc/nsswitch.conf</dd>
<dd> * Output of ulimit -a</dd>
<dd> * Output of uptime</dd>
<dd> * Output of free</dd>
<dd> * Network interface configuration ( ifconfig )</dd>
<dd> * HTCondor version</dd>
<dd> * Location of HTCondor configuration files</dd>
<dd> * HTCondor configuration variables</dd>
<dd> * All variables and values</dd>
<dd> * Definition locations for each configuration variable</dd>
<dd> 2. Job Information</dd>
<dd> * Output of condor_q jobid</dd>
<dd> * Output of condor_q -l jobid</dd>
<dd> * Output of condor_q -analyze jobid</dd>
<dd> * Job event log, if it exists</dd>
<dd> * Only events pertaining to the job ID</dd>
<dd> * If <i>condor_gather_info</i> has the proper permissions, it runs <i>condor_fetchlog</i> on the machine where the job most recently ran, and includes the contents of the logs from the <i>condor_master</i> , <i>condor_startd</i> , and <i>condor_starter</i> .</dd></dl>
<h2>Options</h2>
<p> <code>--jobid </code> <i>&lt;ClusterId.ProcId&gt;</i></p>
<dl>
<dd> Data mine information about this HTCondor job from the local HTCondor installation and <i>condor_schedd</i> .</dd>
</dl>
<p> <code>--scratch </code> <i>/path/to/directory</i></p>
<dl>
<dd> A path to temporary space needed when building the output tar file. Defaults to /tmp/cgi-&lt;PID&gt; , where &lt;PID&gt; is replaced by the process ID of <i>condor_gather_info</i> .</dd>
</dl>
<h2>Files</h2>
<dl>
<dd> * condor-profile.txt The Identity portion of the information gathered when <i>condor_gather_info</i> is run without arguments.</dd>
<dd> * cgi-&lt;username&gt;-jid&lt;cluster&gt;.&lt;proc&gt;-&lt;year&gt;-&lt;month&gt;-&lt;day&gt;-&lt;hour&gt;_&lt;minute&gt;_&lt;second&gt;-&lt;TZ&gt;.tar.gz The output file which contains all of the information produced by this tool.</dd></dl>
<h2>Exit Status</h2>
<p> <i>condor_gather_info</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure. </p>
<h2>Author</h2>
<p> Center for High Throughput Computing, University of Wisconsin-Madison</p>
<h2>Copyright</h2>
<p> Copyright (C) 1990-2015 Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI. All Rights Reserved. Licensed under the Apache License, Version 2.0. </p>
