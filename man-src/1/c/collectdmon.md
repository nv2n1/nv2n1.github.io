---

title: "collectdmon(1)"
name: "collectdmon"
section: "1"
letter: "c"
url: "/docs/linux/man/1-collectdmon/"
description: "collectdmon – Monitoring daemon for collectd"
---

<p>collectdmon – Monitoring daemon for collectd</p> <h2>SYNOPSIS</h2>
<pre><code>collectdmon [options] [-- collectd options]</code></pre><h2>DESCRIPTION</h2>
<p>collectdmon is a small &quot;wrapper&quot; daemon which starts and monitors the collectd daemon. If collectd terminates it will automatically be restarted, unless collectdmon was told to shut it down.</p> <h2>OPTIONS</h2>
<p>collectdmon supports the following options:</p>
<dl> 
<dt><b>-c</b> <i>&lt;path&gt;</i></dt> 
<dd>Specify the pathname of the collectd binary. You may either specify an absolute path or simply the name of the binary in which case the <b>PATH</b> variable will be searched for it. The default is &quot;<b>collectd</b>&quot;.</dd> 
<dt><b>-P</b> <i>&lt;pid-file&gt;</i></dt> 
<dd>Specify the pid file. The default is &quot;<i>/var/run/collectdmon.pid</i>&quot;.</dd> 
<dt><b>-h</b></dt> 
<dd>Output usage information and exit.</dd> 
<dt><i>collectd options</i></dt> 
<dd>Specify options that are passed on to collectd. If it is not already included, <b>-f</b> will be added to these options. See <b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1).</dd>
</dl> <h2>SIGNALS</h2>
<p><b>collectdmon</b> accepts the following signals:</p>
<dl> 
<dt><b>SIGINT</b>, <b>SIGTERM</b></dt> 
<dd>These signals cause <b>collectdmon</b> to terminate <b>collectd</b>, wait for its termination and then shut down.</dd> 
<dt><b>SIGHUP</b></dt> 
<dd>This signal causes <b>collectdmon</b> to terminate <b>collectd</b>, wait for its termination and then restart it.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), &lt;http://collectd.org/&gt;</p> <h2>AUTHOR</h2>
<p>collectd has been written by Florian Forster &lt;octo at collectd.org&gt; and many contributors (see `AUTHORS').</p>
<p>collectdmon has been written by Sebastian Harl &lt;sh@tokkee.org&gt;.</p>
