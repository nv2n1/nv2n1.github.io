---

title: "collectdctl(1)"
name: "collectdctl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-collectdctl/"
description: "collectdctl – Control interface for collectd"
---

<p>collectdctl – Control interface for collectd</p> <h2>SYNOPSIS</h2>
<pre><code>collectdctl [options] &lt;command&gt; [command options]</code></pre><h2>DESCRIPTION</h2>
<p>collectdctl provides a control interface for collectd, which may be used to interact with the daemon using the &quot;unixsock plugin&quot;.</p> <h2>OPTIONS</h2>
<p>collectdctl supports the following options:</p>
<dl> 
<dt><b>-s</b> <i>socket</i></dt> 
<dd>Path to the UNIX socket opened by collectd's &quot;unixsock plugin&quot;. Default: /var/run/collectd-unixsock</dd> 
<dt><b>-h</b></dt> 
<dd>Display usage information and exit.</dd>
</dl> <h2>AVAILABLE COMMANDS</h2>
<p>The following commands are supported:</p>
<dl> 
<dt><b>getval</b> <i>&lt;identifier&gt;</i></dt> 
<dd>Query the latest collected value identified by the specified <i>&lt;identifier&gt;</i> (see below). The value-list associated with that data-set is returned as a list of key-value-pairs, each on its own line. Keys and values are separated by the equal sign (&quot;=&quot;).</dd> 
<dt><b>flush</b> [<b>timeout=</b><i>&lt;seconds&gt;</i>] [<b>plugin=</b><i>&lt;name&gt;</i>] [<b>identifier=</b><i>&lt;id&gt;</i>]</dt> 
<dd>Flush the daemon. This is useful, e. g., to make sure that the latest values have been written to the respective RRD file before graphing them or copying them to somewhere else. <p>The following options are supported by the flush command:</p> </dd>
</dl> <dl> 
<dt><b>timeout=</b><i>&lt;seconds&gt;</i></dt> 
<dd>Flush values older than the specified timeout (in seconds) only.</dd> 
<dt><b>plugin=</b><i>&lt;name&gt;</i></dt> 
<dd>Flush the specified plugin only. I. e., data cached by the specified plugin is written to disk (or network or whatever), if the plugin supports that operation. <p>Example: <b>rrdtool</b>.</p> </dd> 
<dt><b>identifier=</b><i>&lt;id&gt;</i></dt> 
<dd>If this option is present, only the data specified by the specified identifier (see below) will be flushed. Note that this option is not supported by all plugins (e. g., the &quot;network&quot; plugin does not support this).</dd>
</dl> <p>The <b>plugin</b> and <b>identifier</b> options may be specified more than once. In that case, all combinations of specified plugins and identifiers will be flushed only.</p> <dl> 
<dt><b>listval</b></dt> 
<dd>Returns a list of all values (by their identifier) available to the &quot;unixsock&quot; plugin. Each value is printed on its own line. I. e., this command returns a list of valid identifiers that may be used with the other commands.</dd> 
<dt><b>putval</b> <i>&lt;identifier&gt;</i> [<b>interval=</b><i>&lt;seconds&gt;</i>] <i>&lt;value-list(s)&gt;</i></dt> 
<dd>Submit one or more values (identified by <i>&lt;identifier&gt;</i>, see below) to the daemon which will then dispatch them to the write plugins. <b>interval</b> specifies the interval (in seconds) used to collect the values following that option. It defaults to the default of the running collectd instance receiving the data. Multiple <i>&lt;value-list(s)&gt;</i> (see below) may be specified. Each of them will be submitted to the daemon. The values have to match the data-set definition specified by the type as given in the identifier (see <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5) for details).</dd>
</dl> <h2>IDENTIFIERS</h2>
<p>An identifier has the following format:</p>
<p>[<i>hostname</i>/]<i>plugin</i>[-<i>plugin_instance</i>]/<i>type</i>[-<i>type_instance</i>]</p>
<p>Examples: <br/> somehost/cpu-0/cpu-idle <br/> uptime/uptime <br/> otherhost/memory/memory-used</p>
<p>Hostname defaults to the local (non-fully qualified) hostname if omitted. No error is returned if the specified identifier does not exist (this is a limitation in the &quot;libcollectdclient&quot; library).</p> <h2>VALUE-LIST</h2>
<p>A value list describes one data-set as handled by collectd. It is a colon (&quot;:&quot;) separated list of the time and the values. Each value is either given as an integer if the data-type is a counter, or as a double if the data-type is a gauge value. A literal &quot;U&quot; is interpreted as an undefined gauge value. The number of values and the data-types have to match the type specified in the identifier (see <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5) for details). The time is specified as epoch (i. e., standard UNIX time) or as a literal &quot;N&quot; which will be interpreted as now.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>&quot;collectdctl flush plugin=rrdtool identifier=somehost/cpu-0/cpu-wait&quot;</dt> 
<dd>Flushes all CPU wait RRD values of the first CPU of the local host. I. e., writes all pending RRD updates of that data-source to disk.</dd> 
<dt>&quot;for ident in `collectdctl listval | grep users/users`; do collectdctl getval $ident; done&quot;</dt> 
<dd>Query the latest number of logged in users on all hosts known to the local collectd instance.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), <b><a href="/docs/linux/man/5-collectd-unixsock/">collectd-unixsock</a></b>(5), <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5)</p> <h2>AUTHOR</h2>
<p>collectd has been written by Florian Forster &lt;octo at collectd.org&gt; and many contributors (see `AUTHORS').</p>
<p>collectdctl has been written by H�kon J Dugstad Johnsen &lt;hakon-dugstad.johnsen at telenor.com&gt; and Sebastian Harl &lt;sh at tokkee.org&gt;.</p>
