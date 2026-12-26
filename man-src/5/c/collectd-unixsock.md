---
title: "collectd-unixsock(5)"
name: "collectd-unixsock"
section: "5"
letter: "c"
url: "/docs/linux/man/5-collectd-unixsock/"
description: "collectd-unixsock – Documentation of collectd's \"unixsock plugin\""
---

<p>collectd-unixsock – Documentation of collectd's &quot;unixsock plugin&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>  # See collectd.conf(5)
  LoadPlugin unixsock
  # ...
  &lt;Plugin unixsock&gt;
    SocketFile "/path/to/socket"
    SocketGroup "collectd"
    SocketPerms "0770"
    DeleteSocket false
  &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;unixsock plugin&quot; opens an UNIX-socket over which one can interact with the daemon. This can be used to use the values collected by collectd in other applications, such as monitoring solutions, or submit externally collected values to collectd.</p>
<p>For example, this plugin is used by <b><a href="/docs/linux/man/1-collectd-nagios/">collectd-nagios</a></b>(1) to check if some value is in a certain range and exit with a Nagios-compatible exit code.</p> <h2>COMMANDS</h2>
<p>Upon start the &quot;unixsock plugin&quot; opens a UNIX-socket and waits for connections. Once a connection is established the client can send commands to the daemon which it will answer, if it understand them.</p>
<p>In general the plugin answers with a status line of the following form:</p>
<p><i>Status</i> <i>Message</i></p>
<p>If <i>Status</i> is greater than or equal to zero the message indicates success, if <i>Status</i> is less than zero the message indicates failure. <i>Message</i> is a human-readable string that further describes the return value.</p>
<p>On success, <i>Status</i> furthermore indicates the number of subsequent lines of output (not including the status line). Each such lines usually contains a single return value. See the description of each command for details.</p>
<p>The following commands are implemented:</p>
<dl> 
<dt><b>GETVAL</b> <i>Identifier</i></dt> 
<dd>If the value identified by <i>Identifier</i> (see below) is found the complete value-list is returned. The response is a list of name-value-pairs, each pair on its own line (the number of lines is indicated by the status line - see above). Each name-value-pair is of the form <i>name</i><b>=</b><i>value</i>. Counter-values are converted to a rate, e. g. bytes per second. Undefined values are returned as <b>NaN</b>. <p>Example: <br/> -&gt; | GETVAL myhost/cpu-0/cpu-user <br/> &lt;- | 1 Value found <br/> &lt;- | value=1.260000e+00</p> </dd> 
<dt><b>LISTVAL</b></dt> 
<dd>Returns a list of the values available in the value cache together with the time of the last update, so that querying applications can issue a <b>GETVAL</b> command for the values that have changed. Each return value consists of the update time as an epoch value and the identifier, separated by a space. The update time is the time of the last value, as provided by the collecting instance and may be very different from the time the server considers to be &quot;now&quot;. <p>Example: <br/> -&gt; | LISTVAL <br/> &lt;- | 69 Values found <br/> &lt;- | 1182204284 myhost/cpu-0/cpu-idle <br/> &lt;- | 1182204284 myhost/cpu-0/cpu-nice <br/> &lt;- | 1182204284 myhost/cpu-0/cpu-system <br/> &lt;- | 1182204284 myhost/cpu-0/cpu-user <br/> ...</p> </dd> 
<dt><b>PUTVAL</b> <i>Identifier</i> [<i>OptionList</i>] <i>Valuelist</i></dt> 
<dd>Submits one or more values (identified by <i>Identifier</i>, see below) to the daemon which will dispatch it to all its write-plugins. <p>An <i>Identifier</i> is of the form &quot;<i>host</i><b>/</b><i>plugin</i><b>-</b><i>instance</i><b>/</b><i>type</i><b>-</b><i>instance</i>&quot; with both <i>instance</i>-parts being optional. If they're omitted the hyphen must be omitted, too. <i>plugin</i> and each <i>instance</i>-part may be chosen freely as long as the tuple (plugin, plugin instance, type instance) uniquely identifies the plugin within collectd. <i>type</i> identifies the type and number of values (i. e. data-set) passed to collectd. A large list of predefined data-sets is available in the <b>types.db</b> file.</p> <p>The <i>OptionList</i> is an optional list of <i>Options</i>, where each option is a key-value-pair. A list of currently understood options can be found below, all other options will be ignored. Values that contain spaces must be quoted with double quotes.</p> <p><i>Valuelist</i> is a colon-separated list of the time and the values, each either an integer if the data-source is a counter, or a double if the data-source is of type &quot;gauge&quot;. You can submit an undefined gauge-value by using <b>U</b>. When submitting <b>U</b> to a counter the behavior is undefined. The time is given as epoch (i. e. standard UNIX time).</p> <p>You can mix options and values, but the order is important: Options only effect following values, so specifying an option as last field is allowed, but useless. Also, an option applies to <b>all</b> following values, so you don't need to re-set an option over and over again.</p> <p>The currently defined <b>Options</b> are:</p> </dd>
</dl> <dl> 
<dt><b>interval=</b><i>seconds</i></dt> 
<dd>Gives the interval in which the data identified by <i>Identifier</i> is being collected.</dd> 
<dt>meta:<b>key</b>=<i>value</i></dt> 
<dd>Add meta data with the key <b>key</b> and the value <i>value</i>.</dd>
</dl> <p>Please note that this is the same format as used in the <b>exec plugin</b>, see <b><a href="/docs/linux/man/5-collectd-exec/">collectd-exec</a></b>(5).</p>
<p>Example: <br/> -&gt; | PUTVAL testhost/interface/if_octets-test0 interval=10 1179574444:123:456 <br/> &lt;- | 0 Success</p> <dl> 
<dt><b>PUTNOTIF</b> [<i>OptionList</i>] <b>message=</b><i>Message</i></dt> 
<dd>Submits a notification to the daemon which will then dispatch it to all plugins which have registered for receiving notifications. <p>The <b>PUTNOTIF</b> command is followed by a list of options which further describe the notification. The <b>message</b> option is special in that it will consume the rest of the line as its value. The <b>message</b>, <b>severity</b>, and <b>time</b> options are mandatory.</p> <p>Valid options are:</p> </dd>
</dl> <dl> 
<dt><b>message=</b><i>Message</i> (<b>REQUIRED</b>)</dt> 
<dd>Sets the message of the notification. This is the message that will be made accessible to the user, so it should contain some useful information. As with all options: If the message includes spaces, it must be quoted with double quotes. This option is mandatory.</dd> 
<dt><b>severity=failure</b>|<b>warning</b>|<b>okay</b> (<b>REQUIRED</b>)</dt> 
<dd>Sets the severity of the notification. This option is mandatory.</dd> 
<dt><b>time=</b><i>Time</i> (<b>REQUIRED</b>)</dt> 
<dd>Sets the time of the notification. The time is given as &quot;epoch&quot;, i. e. as seconds since January 1st, 1970, 00:00:00. This option is mandatory.</dd> 
<dt><b>host=</b><i>Hostname</i></dt> 
 
<dt><b>plugin=</b><i>Plugin</i></dt> 
 
<dt><b>plugin_instance=</b><i>Plugin-Instance</i></dt> 
 
<dt><b>type=</b><i>Type</i></dt> 
 
<dt><b>type_instance=</b><i>Type-Instance</i></dt> 
<dd>These &quot;associative&quot; options establish a relation between this notification and collected performance data. This connection is purely informal, i. e. the daemon itself doesn't do anything with this information. However, websites or GUIs may use this information to place notifications near the affected graph or table. All the options are optional, but <b>plugin_instance</b> without <b>plugin</b> or <b>type_instance</b> without <b>type</b> doesn't make much sense and should be avoided.</dd> 
<dt><b>type:key=</b><i>value</i></dt> 
<dd>Sets user defined meta information. The <b>type</b> key is a single character defining the type of the meta information. <p>The current supported types are:</p> </dd>
</dl> <dl> 
<dt><b>s</b> A string passed as-is.</dt> 

</dl>  <p>Please note that this is the same format as used in the <b>exec plugin</b>, see <b><a href="/docs/linux/man/5-collectd-exec/">collectd-exec</a></b>(5).</p>
<p>Example: <br/> -&gt; | PUTNOTIF type=temperature severity=warning time=1201094702 message=The roof is on fire! <br/> &lt;- | 0 Success</p> <dl> 
<dt><b>FLUSH</b> [<b>timeout=</b><i>Timeout</i>] [<b>plugin=</b><i>Plugin</i> [...]] [<b>identifier=</b><i>Ident</i> [...]]</dt> 
<dd>Flushes all cached data older than <i>Timeout</i> seconds. If no timeout has been specified, it defaults to -1 which causes all data to be flushed. <p>If the <b>plugin</b> option has been specified, only the <i>Plugin</i> plugin will be flushed. You can have multiple <b>plugin</b> options to flush multiple plugins in one go. If the <b>plugin</b> option is not given all plugins providing a flush callback will be flushed.</p> <p>If the <b>identifier</b> option is given only the specified values will be flushed. This is meant to be used by graphing or displaying frontends which want to have the latest values for a specific graph. Again, you can specify the <b>identifier</b> option multiple times to flush several values. If this option is not specified at all, all values will be flushed.</p> <p>Example: <br/> -&gt; | FLUSH plugin=rrdtool identifier=localhost/df/df-root identifier=localhost/df/df-var <br/> &lt;- | 0 Done: 2 successful, 0 errors</p> </dd>
</dl> <h3>Identifiers</h3>
<p>Value or value-lists are identified in a uniform fashion:</p>
<p><i>Hostname</i>/<i>Plugin</i>/<i>Type</i></p>
<p>Where <i>Plugin</i> and <i>Type</i> are both either of type &quot;<i>Name</i>&quot; or &quot;<i>Name</i>-<i>Instance</i>&quot;. If the identifier includes spaces, it must be quoted using double quotes. This sounds more complicated than it is, so here are some examples:</p>

<pre>  myhost/cpu-0/cpu-user
  myhost/load/load
  myhost/memory/memory-used
  myhost/disk-sda/disk_octets
  &quot;myups/snmp/temperature-Outlet 1&quot;
</pre> <h2>ABSTRACTION LAYER</h2>
<p><b>collectd</b> ships the Perl-Module Collectd::Unixsock which provides an abstraction layer over the actual socket connection. It can be found in the directory <i>bindings/perl/</i> in the source distribution or (usually) somewhere near <i>/usr/share/perl5/</i> if you're using a package. If you want to use Perl to communicate with the daemon, you're encouraged to use and expand this module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), <b><a href="/docs/linux/man/1-collectd-nagios/">collectd-nagios</a></b>(1), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Florian Forster &lt;octo@collectd.org&gt;</p>
