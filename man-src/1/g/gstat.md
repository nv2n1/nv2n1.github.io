---

title: "gstat(1)"
name: "gstat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gstat/"
description: "gstat – manual page for Ganglia Status Tool"
---

<p>gstat – manual page for Ganglia Status Tool</p> <h2>SYNOPSIS</h2>
<pre><code>gstat [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>The Ganglia Status Client (gstat) connects with a Ganglia Monitoring Daemon (gmond) and outputs a load-balanced list of hosts</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>List all hosts. Not just hosts running gexec (default=off)</dd> 
<dt><b>-d</b>, <b>--dead</b></dt> 
<dd>Print only the hosts which are dead (default=off)</dd> 
<dt><b>-m</b>, <b>--mpifile</b></dt> 
<dd>Print a load-balanced mpifile (default=off)</dd> 
<dt><b>-1</b>, <b>--single_line</b></dt> 
<dd>Print host and information all on one line (default= off)</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Print ONLY the host list (default=off)</dd> 
<dt><b>-n</b>, <b>--numeric</b></dt> 
<dd>Print numeric addresses instead of hostnames (default=off)</dd> 
<dt><b>-i</b>, <b>--gmond_ip</b>=<i>STRING</i></dt> 
<dd>Specify the ip address of the gmond to query (default=`localhost')</dd> 
<dt><b>-p</b>, <b>--gmond_port</b>=<i>INT</i></dt> 
<dd>Specify the gmond port to query (default=`8649')</dd>
</dl> <h2>AUTHOR</h2>
<p>Matt Massie &lt;massie@cs.berkeley.edu&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report all bugs to the Ganglia Github project at</p>
<p> <br/> https://github.com/ganglia/monitor-core/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001, 2002, 2003, 2004, 2005 by The Regents of the University of California. All rights reserved.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose, without fee, and without written agreement is hereby granted, provided that the above copyright notice and the following two paragraphs appear in all copies of this software.</p>
<p>IN NO EVENT SHALL THE UNIVERSITY OF CALIFORNIA BE LIABLE TO ANY PARTY FOR DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OF THIS SOFTWARE AND ITS DOCUMENTATION, EVEN IF THE UNIVERSITY OF CALIFORNIA HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
<p>THE UNIVERSITY OF CALIFORNIA SPECIFICALLY DISCLAIMS ANY WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE SOFTWARE PROVIDED HEREUNDER IS ON AN &quot;AS IS&quot; BASIS, AND THE UNIVERSITY OF CALIFORNIA HAS NO OBLIGATION TO PROVIDE MAINTENANCE, SUPPORT, UPDATES, ENHANCEMENTS, OR MODIFICATIONS.</p>
