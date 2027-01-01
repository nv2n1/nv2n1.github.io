---
title: "nfsvis(1)"
name: "nfsvis"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfsvis/"
description: "nfsvis – visualize performance of NFS statistics"
---

<p><b>nfsvis</b> - visualize performance of NFS statistics</p> <h2>SYNOPSIS</h2>
<pre><code>nfsvis [-V] [-c version] [-m maxrate] [-s version] [pmview options]</code></pre><h2>DESCRIPTION</h2>
<p><b>nfsvis</b> displays a three dimensional bar chart of NFS request statistics. The display is updated with new values retrieved from the target <i>host</i> or <i>archive</i> every <i>interval</i> seconds (default is 2 seconds).</p>
<p>Two blocks of statistics are displayed - one for the NFS server and one for the NFS client requests. The height of the bars is proportional to the rate at which the various request types are processed.</p>
<p><b>nfsvis</b> generates a <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) configuration file, and passes most command line options to <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1). Therefore, the command line options <b>-A</b>, <b>-a</b>, <b>-C</b>, <b>-h</b>, <b>-n</b>, <b>-O</b>, <b>-p</b>, <b>-S</b>, <b>-t</b>, <b>-T</b>, <b>-Z</b> and <b>-z</b>, and the user interface are described in the <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) man page.</p> <h2>COMMAND LINE OPTIONS</h2>
<p>The <b>nfsvis</b> specific options are:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Monitor NFS <i>version</i> 2 or 3 client metrics. The default is version 2.</dd> 
<dt><b>-m</b></dt> 
<dd>Use <i>maxrate</i> as the maximum NFS request rate over all classes of request, from which the height of the bars is computed. This effectively specifies the height at which bars will be clipped.</dd> 
<dt><b>-s</b></dt> 
<dd>Monitor NFS <i>version</i> 2 or 3 server metrics. The default is version 2.</dd> 
<dt><b>-V</b></dt> 
<dd>Verbose mode - output the generated <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) configuration file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_VAR_DIR/config/pmlogger/config.nfsvis</b></dt> 
<dd>A <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) configuration file for <b>nfsvis</b> metrics.</dd> 
<dt><b>$PCP_SHARE_DIR/lib/pmview-args</b></dt> 
<dd>Shell procedures for parsing <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1) command line options.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b>pcp.conf</b>(4).</p> <h2>SEE ALSO</h2>
<p><b>dkvis</b>(1), <b>mpvis</b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) and <b><a href="/docs/linux/man/1-pmview/">pmview</a></b>(1).</p>
<p>The <b>NFS</b> view for <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1).</p>
