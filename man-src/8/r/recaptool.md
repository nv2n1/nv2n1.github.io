---
title: "recaptool(8)"
name: "recaptool"
section: "8"
letter: "r"
url: "/docs/linux/man/8-recaptool/"
description: "recaptool – parses the logs and prints specific information about memory, processes, network connections or queries to a mysql db."
---

<p>recaptool – parses the logs and prints specific information about memory, processes, network connections or queries to a mysql db.</p>
 <h2>SYNOPSIS</h2>
<pre><code>recaptool OPTIONS...</code></pre><h2>DESCRIPTION</h2>
<p>recaptool is a parsing tool for recap logs that shows specific information like processes, memory, network or querycount. Useful for seeing trends on a particular option in the logs.</p>
 <h2>OPTIONS</h2>
<p>Note: Different options can be combined to get more information.</p>

<dl> 
<dt><b>-m, --mem </b><i>PROCESS_NAME</i></dt> 
<dd>Shows the memory consumption for <i>PROCESS_NAME</i> from the logs.  </dd> 
<dt><b>-p, --proc </b><i>PROCESS_NAME</i></dt> 
<dd>Shows the amount of processes found for <i>PROCESS_NAME</i> from the logs.  </dd> 
<dt><b>-b, --memproc </b><i>PROCESS_NAME</i></dt> 
<dd>Shows both process count and memory consumption for <i>PROCESS_NAME</i> from the logs.  </dd> 
<dt><b>-c, --connections </b><i>PORT</i></dt> 
<dd>Shows the amount of connections to <i>PORT</i> from the logs.  </dd> 
<dt><b>-e, --established </b><i>PORT</i></dt> 
<dd>Shows the amount of <b>ESTABLISHED</b> connections to <i>PORT</i> from the logs.  </dd> 
<dt><b>-q, --querycount</b></dt> 
<dd>Shows the amount of <b>mysql</b> connections from the logs.  </dd> 
<dt><b>-d, --path </b><i>PATH</i></dt> 
<dd>Overrides the recap log <b>PATH</b>. Default uses BASEDIR <i>/var/log/recap/</i> (can be changed in config file).  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version and exit.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Prints the help information and exit.  </dd>
</dl> <h2>FILES</h2>
<p><i>/var/log/recap/*.log</i> (unless overridden by 'path' option)</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>Show the memory and amount of processes running for httpd:</dt> 
<dd> <pre>$ sudo recaptool --memproc http
Information: Using /var/log/recap as recap log path
Information: Executing memproc http
2016-10-07_00:00:01     1101    3032.535 M
2016-10-07_00:10:01     1120    3132.832 M
2016-10-07_00:20:01     1128    3186.153 M</pre>  </dd> 
<dt>Show the amount of <b>established </b>connections on port 443:</dt> 
<dd> <pre>$ sudo recaptool -e 443
Information: Using /var/log/recap as recap log path
Information: Executing established 443
2016-10-07_00:00:01     302
2016-10-07_00:10:01     311
2016-10-07_00:20:01     312</pre>  </dd> 
<dt>Show the amount of query connections to the mysql db:</dt> 
<dd> <pre>$ sudo recaptool --querycount
Information: Using /var/log/recap as recap log path
Information: Executing querycount
2016-10-07_00:00:01     124
2016-10-07_00:10:01     125
2016-10-07_00:20:01     128</pre>  </dd> 
<dt>Show all of the above in a single command:</dt> 
<dd> <pre>$ sudo recaptool --memproc http -e 443 --querycount
Information: Using /var/log/recap as recap log path
Information: Executing memproc http
2016-10-07_00:00:01     1101    3032.535 M
2016-10-07_00:10:01     1120    3132.832 M
2016-10-07_00:20:01     1128    3186.153 M
Information: Executing established 443
2016-10-07_00:00:01     302
2016-10-07_00:10:01     311
2016-10-07_00:20:01     312
Information: Executing querycount
2016-10-07_00:00:01     124
2016-10-07_00:10:01     125
2016-10-07_00:20:01     128</pre>  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Bugs and issues to be submitted via github &lt;https://github.com/rackerlabs/recap/issues&gt;.</p>
 <h2>AUTHOR</h2>
<p>The recap scripts are maintained by Rackspace, the list of contributors is available at https://github.com/rackerlabs/recap/blob/master/CHANGELOG.md#contributors.</p>
 <h2>SEE ALSO</h2>
<p><b>recap.conf</b>(5), <b>recap</b>(8),</p>
