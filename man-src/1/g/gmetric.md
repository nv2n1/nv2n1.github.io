---

title: "gmetric(1)"
name: "gmetric"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmetric/"
description: "gmetric – manual page for Ganglia Custom Metric Utility"
---

<p>gmetric – manual page for Ganglia Custom Metric Utility</p> <h2>SYNOPSIS</h2>
<pre><code>gmetric [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>The Ganglia Metric Client (gmetric) announces a metric on the list of defined send channels defined in a configuration file</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-c</b>, <b>--conf</b>=<i>STRING</i></dt> 
<dd>The configuration file to use for finding send channels (default=`/etc/ganglia/gmond.conf')</dd> 
<dt><b>-n</b>, <b>--name</b>=<i>STRING</i></dt> 
<dd>Name of the metric</dd> 
<dt><b>-v</b>, <b>--value</b>=<i>STRING</i></dt> 
<dd>Value of the metric</dd> 
<dt><b>-t</b>, <b>--type</b>=<i>STRING</i></dt> 
<dd>Either string|int8|uint8|int16|uint16|int32|uint32|float|double</dd> 
<dt><b>-u</b>, <b>--units</b>=<i>STRING</i></dt> 
<dd>Unit of measure for the value e.g. Kilobytes, Celcius (default=`')</dd> 
<dt><b>-s</b>, <b>--slope</b>=<i>STRING</i></dt> 
<dd>Either zero|positive|negative|both (default=`both')</dd> 
<dt><b>-x</b>, <b>--tmax</b>=<i>INT</i></dt> 
<dd>The maximum time in seconds between gmetric calls (default=`60')</dd> 
<dt><b>-d</b>, <b>--dmax</b>=<i>INT</i></dt> 
<dd>The lifetime in seconds of this metric (default=`0')</dd> 
<dt><b>-g</b>, <b>--group</b>=<i>STRING</i></dt> 
<dd>Group of the metric</dd> 
<dt><b>-D</b>, <b>--desc</b>=<i>STRING</i></dt> 
<dd>Description of the metric</dd> 
<dt><b>-T</b>, <b>--title</b>=<i>STRING</i></dt> 
<dd>Title of the metric</dd> 
<dt><b>-S</b>, <b>--spoof</b>=<i>STRING</i></dt> 
<dd>IP address and name of host/device (colon separated) we are spoofing (default=`')</dd> 
<dt><b>-H</b>, <b>--heartbeat</b></dt> 
<dd>spoof a heartbeat message (use with spoof option)</dd>
</dl> <h2>AUTHOR</h2>
<p>Matt Massie &lt;massie@cs.berkeley.edu&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report all bugs to the Ganglia Github project at</p>
<p> <br/> https://github.com/ganglia/monitor-core/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001, 2002, 2003, 2004, 2005 by The Regents of the University of California. All rights reserved.</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose, without fee, and without written agreement is hereby granted, provided that the above copyright notice and the following two paragraphs appear in all copies of this software.</p>
<p>IN NO EVENT SHALL THE UNIVERSITY OF CALIFORNIA BE LIABLE TO ANY PARTY FOR DIRECT, INDIRECT, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OF THIS SOFTWARE AND ITS DOCUMENTATION, EVEN IF THE UNIVERSITY OF CALIFORNIA HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
<p>THE UNIVERSITY OF CALIFORNIA SPECIFICALLY DISCLAIMS ANY WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE SOFTWARE PROVIDED HEREUNDER IS ON AN &quot;AS IS&quot; BASIS, AND THE UNIVERSITY OF CALIFORNIA HAS NO OBLIGATION TO PROVIDE MAINTENANCE, SUPPORT, UPDATES, ENHANCEMENTS, OR MODIFICATIONS.</p>
