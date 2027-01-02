---
title: "lbcdclient(1)"
name: "lbcdclient"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lbcdclient/"
description: "lbcdclient – Query a remote lbcd daemon for system load"
---

<p>lbcdclient – Query a remote lbcd daemon for system load</p> <h2>SYNOPSIS</h2>
<pre><code>lbcdclient [-2] [-p port] [-s service[,service ...]]
[-t timeout] host</code></pre><h2>DESCRIPTION</h2>
<p><b>lbcdclient</b> sends a query packet to a remote <b>lbcd</b> server and prints the results. The result output will look something like this:</p>

<pre>    PROTOCOL 3
    MACHINE STATUS:
    l1           = 16           (0.16)
    l5           = 5            (0.05)
    l15          = 6            (0.06)
    current_time = 1387677198   (2013-12-21 17:53:18)
    boot_time    = 1386357534   (2013-12-06 11:18:54)
    user_mtime   = 1387250916   (2013-12-16 19:28:36)
    tot_users    = 12
    uniq_users   = 1
    on_console   = false
    tmp_full     = 8%
    tmpdir_full  = 8%
    SERVICES (1):
    default (0): weight 368, increment 200
</pre>
<p>&quot;l1&quot;, &quot;l5&quot;, and &quot;l15&quot; are the one-minute, five-minute, and fifteen-minute load averages, times 100, as integers. The conventional load averages, as seen with <b>uptime</b>, are shown on the right.</p>
<p>&quot;current_time&quot; is the current system time in seconds since epoch. &quot;boot_time&quot; is the time of the last system boot. &quot;user_mtime&quot; is the time information about logged-in users was last modified. A translation into a date and time is given on the right.</p>
<p>&quot;tot_users&quot; is the total number of logged-in users, and &quot;uniq_users&quot; is the number of unique logged-in users. &quot;on_console&quot; will be &quot;true&quot; if a user is logged into the console and &quot;false&quot; otherwise.</p>
<p>&quot;tmp_full&quot; is the percentage of space used in the system <i>/tmp</i> directory and &quot;tmpdir_full&quot; full is the percentage used in the system <i>/var/tmp</i> directory.</p>
<p>Finally, for protocol version three queries (the default), the last lines give information for each service queried, using the extended service response for the version three packet format. For each service, its name, sequence number in the reply, current weight, and current increment are given.</p>
<p>If the <b>-2</b> option is used, <b>lbcdclient</b> will send a version two packet instead, and the returned results will not include the extended services output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--v2</b>, <b>-2</b></dt> 
<dd>Send a version two protocol packet instead of a version three packet. Version two doesn't support the separate service weights.</dd> 
<dt><b>-m</b>, <b>--man</b>, <b>--manual</b></dt> 
<dd>Print out this documentation (which is done simply by feeding the script to &quot;perldoc -t&quot;).</dd> 
<dt><b>--port</b>=<i>port</i>, <b>-p</b> <i>port</i></dt> 
<dd>Send the query to <i>port</i> instead of the default of 4330.</dd> 
<dt><b>--service</b>=<i>service</i>, <b>-s</b> <i>service</i>,[<i>service</i> ...]</dt> 
<dd>Request information for the specified service names. This option can be given multiple times to request information about multiple services. The services can also be specified as a comma-separated list, or a combination of multiple options and comma-separated lists.</dd> 
<dt><b>--timeout</b>=<i>timeout</i>, <b>-t</b> <i>timeout</i></dt> 
<dd>Use a timeout of <i>timeout</i> seconds instead of the default of 10 seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Send a version three query to www.example.com and print the results:</p>

<pre>    lbcdclient www.example.com
</pre>
<p>Send a version two query to foo.example.org on port 14330, asking for information about the &quot;smtp&quot; and &quot;http&quot; services in addition to the default service, with a timeout of five seconds.</p>

<pre>    lbcdclient -2 -p 14330 -t 5 -s smtp -s http foo.example.org
</pre> <h2>AUTHORS</h2>
<p>Written by Russ Allbery &lt;eagle@eyrie.org&gt; based on an earlier version by Larry Schwimmer.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2000, 2004, 2006, 2012, 2013 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p><i>lbcd</i>(8)</p>
<p>The current version of this program is available from its web page at &lt;http://www.eyrie.org/~eagle/software/lbcd/&gt;.</p>
