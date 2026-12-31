---

title: "gmond(1)"
name: "gmond"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmond/"
description: "gmond – manual page for Ganglia Monitor Daemon"
---

<p>gmond – manual page for Ganglia Monitor Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>gmond [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>The Ganglia Monitoring Daemon (gmond) listens to the cluster message channel, stores the data in-memory and when requested will output an XML description of the state of the cluster</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-c</b>, <b>--conf</b>=<i>STRING</i></dt> 
<dd>Location of gmond configuration file (default= `/etc/ganglia/gmond.conf')</dd> 
<dt><b>-l</b>, <b>--location</b>=<i>STRING</i></dt> 
<dd>Location of this host in the cluster 'rack,rank,plane'. (default=`0,0,0')</dd> 
<dt><b>-d</b>, <b>--debug</b>=<i>INT</i></dt> 
<dd>Debug level. If greater than zero, daemon will stay in foreground. (default=`0')</dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>Run in foreground (don't daemonize) (default=off)</dd> 
<dt><b>-t</b>, <b>--default_config</b></dt> 
<dd>Print the default configuration to stdout and exit (default=off)</dd> 
<dt><b>-m</b>, <b>--metrics</b></dt> 
<dd>Print the list of metrics this gmond supports (default=off)</dd> 
<dt><b>-b</b>, <b>--bandwidth</b></dt> 
<dd>Calculate minimum bandwidth use for configuration (default=off)</dd> 
<dt><b>-r</b>, <b>--convert</b>=<i>STRING</i></dt> 
<dd>Convert a 2.5.x configuration file to the new 3.x format</dd> 
<dt><b>-p</b>, <b>--pid-file</b>=<i>STRING</i></dt> 
<dd>Write process-id to file</dd>
</dl> <h2>AUTHOR</h2>
<p>Matt Massie &lt;massie@cs.berkeley.edu&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report all bugs to the Ganglia Github project at</p>
<p> <br/> https://github.com/ganglia/monitor-core/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001, 2002, 2003, 2004, 2005 by The Regents of the University of California. All rights reserved.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose, without fee, and without written agreement is hereby granted, provided that the above copyright notice and the following two paragraphs appear in all copies of this software.</p>
<p>IN NO EVENT SHALL THE UNIVERSITY OF CALIFORNIA BE LIABLE TO ANY PARTY FOR DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OF THIS SOFTWARE AND ITS DOCUMENTATION, EVEN IF THE UNIVERSITY OF CALIFORNIA HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
<p>THE UNIVERSITY OF CALIFORNIA SPECIFICALLY DISCLAIMS ANY WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE SOFTWARE PROVIDED HEREUNDER IS ON AN &quot;AS IS&quot; BASIS, AND THE UNIVERSITY OF CALIFORNIA HAS NO OBLIGATION TO PROVIDE MAINTENANCE, SUPPORT, UPDATES, ENHANCEMENTS, OR MODIFICATIONS.</p>
