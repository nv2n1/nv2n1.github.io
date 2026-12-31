---

title: "gearman(1)"
name: "gearman"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gearman/"
description: "gearman – Gearmand Documentation, http://gearman.info/"
---

<p>gearman – Gearmand Documentation, http://gearman.info/</p>
<p>Command line client for Gearmand</p> <h2>SYNOPSIS</h2>
<p>Common options</p><dl> 
<dt><b>-f &lt;function&gt;</b></dt> 
<dd>Function name to use for jobs (can give many)</dd>
</dl><dl> 
<dt><b>-h &lt;host&gt;</b></dt> 
<dd>Job server host</dd>
</dl><dl> 
<dt><b>-H</b></dt> 
<dd>Print this help menu</dd>
</dl><dl> 
<dt><b>-p &lt;port&gt;</b></dt> 
<dd>Gearman server port</dd>
</dl><dl> 
<dt><b>-t &lt;timeout&gt;</b></dt> 
<dd>Timeout in milliseconds</dd>
</dl><dl> 
<dt><b>-i &lt;pidfile&gt;</b></dt> 
<dd>Create a pidfile for the process</dd>
</dl><dl> 
<dt><b>-n</b></dt> 
<dd>In client mode run one job per line, in worker mode send data packet for each line</dd>
</dl><dl> 
<dt><b>-N</b></dt> 
<dd>Same as -n, but strip off the newline</dd>
</dl><p>Client options</p><dl> 
<dt><b>-b</b></dt> 
<dd>Run jobs in the background</dd>
</dl><dl> 
<dt><b>-I</b></dt> 
<dd>Run jobs as high priority</dd>
</dl><dl> 
<dt><b>-L</b></dt> 
<dd>Run jobs as low priority</dd>
</dl><dl> 
<dt><b>-P</b></dt> 
<dd>Prefix all output lines with functions names</dd>
</dl><dl> 
<dt><b>-s</b></dt> 
<dd>Send job without reading from standard input</dd>
</dl><dl> 
<dt><b>-u &lt;unique&gt;</b></dt> 
<dd>Unique key to use for job</dd>
</dl><p>Worker options*</p><dl> 
<dt><b>-c &lt;count&gt;</b></dt> 
<dd>Number of jobs for worker to run before exiting</dd>
</dl><dl> 
<dt><b>-w</b></dt> 
<dd>Run in worker mode</dd>
</dl><h2>DESCRIPTION</h2>
<p>With gearman you can run client and worker functions from the command line.</p>
<p>The environmental variable GEARMAN_SERVER can be used to specify multiple gearmand servers. Please see the c:func:'gearman_client_add_servers' for an explanation of the required syntax.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
