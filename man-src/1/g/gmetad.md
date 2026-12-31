---

title: "gmetad(1)"
name: "gmetad"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmetad/"
description: "gmetad – manual page for Ganglia Meta Daemon"
---

<p>gmetad – manual page for Ganglia Meta Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>gmetad [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>The Ganglia Meta Daemon (gmetad) collects information from multiple gmond or gmetad data sources, saves the information to local round-robin databases, and exports XML which is the concatenation of all data sources</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-c</b>, <b>--conf</b>=<i>STRING</i></dt> 
<dd>Location of gmetad configuration file (default='/etc/ganglia/gmetad.conf')</dd> 
<dt><b>-d</b>, <b>--debug</b>=<i>INT</i></dt> 
<dd>Debug level. If greater than zero, daemon will stay in foreground. (default='0')</dd> 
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
