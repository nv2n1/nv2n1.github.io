---
title: "collectd-exec(5)"
name: "collectd-exec"
section: "5"
letter: "c"
url: "/docs/linux/man/5-collectd-exec/"
description: "collectd-exec – Documentation of collectd's \"exec plugin\""
---

<p>collectd-exec – Documentation of collectd's &quot;exec plugin&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>  # See collectd.conf(5)
  LoadPlugin exec
  # ...
  &lt;Plugin exec&gt;
    Exec "myuser:mygroup" "myprog"
    Exec "otheruser" "/path/to/another/binary" "arg0" "arg1"
    NotificationExec "user" "/usr/lib/collectd/exec/handle_notification"
  &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;exec plugin&quot; forks off an executable either to receive values or to dispatch notifications to the outside world. The syntax of the configuration is explained in <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) but summarized in the above synopsis.</p>
<p>If you want/need better performance or more functionality you should take a long look at the &quot;perl plugin&quot;, <b><a href="/docs/linux/man/5-collectd-perl/">collectd-perl</a></b>(5).</p> <h2>EXECUTABLE TYPES</h2>
<p>There are currently two types of executables that can be executed by the &quot;exec plugin&quot;:</p>
<dl> 
<dt>&quot;Exec&quot;</dt> 
<dd>These programs are forked and values that it writes to &quot;STDOUT&quot; are read back. The executable is forked in a fashion similar to init: It is forked once and not again until it exits. If it exited, it will be forked again after at most <i>Interval</i> seconds. It is perfectly legal for the executable to run for a long time and continuously write values to &quot;STDOUT&quot;. <p>See &quot;EXEC DATA FORMAT&quot; below for a description of the output format expected from these programs.</p> <p><b>Warning:</b> If the executable only writes one value and then exits it will be executed every <i>Interval</i> seconds. If <i>Interval</i> is short (the default is 10 seconds) this may result in serious system load.</p> </dd> 
<dt>&quot;NotificationExec&quot;</dt> 
<dd>The program is forked once for each notification that is handled by the daemon. The notification is passed to the program on &quot;STDIN&quot; in a fashion similar to HTTP-headers. In contrast to programs specified with &quot;Exec&quot; the execution of this program is not serialized, so that several instances of this program may run at once if multiple notifications are received. <p>See &quot;NOTIFICATION DATA FORMAT&quot; below for a description of the data passed to these programs.</p> </dd>
</dl> <h2>EXEC DATA FORMAT</h2>
<p>The forked executable is expected to print values to &quot;STDOUT&quot;. The expected format is as follows:</p>
<dl> 
<dt>Comments</dt> 
<dd>Each line beginning with a &quot;#&quot; (hash mark) is ignored.</dd> 
<dt><b>PUTVAL</b> <i>Identifier</i> [<i>OptionList</i>] <i>Valuelist</i></dt> 
<dd>Submits one or more values (identified by <i>Identifier</i>, see below) to the daemon which will dispatch it to all its write-plugins. <p>An <i>Identifier</i> is of the form &quot;<i>host</i><b>/</b><i>plugin</i><b>-</b><i>instance</i><b>/</b><i>type</i><b>-</b><i>instance</i>&quot; with both <i>instance</i>-parts being optional. If they're omitted the hyphen must be omitted, too. <i>plugin</i> and each <i>instance</i>-part may be chosen freely as long as the tuple (plugin, plugin instance, type instance) uniquely identifies the plugin within collectd. <i>type</i> identifies the type and number of values (i. e. data-set) passed to collectd. A large list of predefined data-sets is available in the <b>types.db</b> file. See <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5) for a description of the format of this file.</p> <p>The <i>OptionList</i> is an optional list of <i>Options</i>, where each option is a key-value-pair. A list of currently understood options can be found below, all other options will be ignored. Values that contain spaces must be quoted with double quotes.</p> <p><i>Valuelist</i> is a colon-separated list of the time and the values, each either an integer if the data-source is a counter, or a double if the data-source is of type &quot;gauge&quot;. You can submit an undefined gauge-value by using <b>U</b>. When submitting <b>U</b> to a counter the behavior is undefined. The time is given as epoch (i. e. standard UNIX time) or <b>N</b> to use the current time.</p> <p>You can mix options and values, but the order is important: Options only effect following values, so specifying an option as last field is allowed, but useless. Also, an option applies to <b>all</b> following values, so you don't need to re-set an option over and over again.</p> <p>The currently defined <b>Options</b> are:</p> </dd>
</dl> <dl> 
<dt><b>interval=</b><i>seconds</i></dt> 
<dd>Gives the interval in which the data identified by <i>Identifier</i> is being collected.</dd> 
<dt>meta:<b>key</b>=<i>value</i></dt> 
<dd>Add meta data with the key <b>key</b> and the value <i>value</i>.</dd>
</dl> <p>Please note that this is the same format as used in the <b>unixsock plugin</b>, see <b><a href="/docs/linux/man/5-collectd-unixsock/">collectd-unixsock</a></b>(5). There's also a bit more information on identifiers in case you're confused.</p>
<p>Since examples usually let one understand a lot better, here are some:</p>

<pre>  PUTVAL leeloo/cpu-0/cpu-idle N:2299366
  PUTVAL alice/interface/if_octets-eth0 interval=10 1180647081:421465:479194
</pre> <dl> 
<dt><b>PUTNOTIF</b> [<i>OptionList</i>] <b>message=</b><i>Message</i></dt> 
<dd>Submits a notification to the daemon which will then dispatch it to all plugins which have registered for receiving notifications. <p>The <b>PUTNOTIF</b> if followed by a list of options which further describe the notification. The <b>message</b> option is special in that it will consume the rest of the line as its value. The <b>message</b>, <b>severity</b>, and <b>time</b> options are mandatory.</p> <p>Valid options are:</p> </dd>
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

</dl>  
<p>Please note that this is the same format as used in the <b>unixsock plugin</b>, see <b><a href="/docs/linux/man/5-collectd-unixsock/">collectd-unixsock</a></b>(5).</p>
<p>When collectd exits it sends a <b>SIGTERM</b> to all still running child-processes upon which they have to quit.</p> <h2>NOTIFICATION DATA FORMAT</h2>
<p>The notification executables receive values rather than providing them. In fact, after the program is started &quot;STDOUT&quot; is connected to &quot;/dev/null&quot;.</p>
<p>The data is passed to the executables over &quot;STDIN&quot; in a format very similar to HTTP: At first there is a &quot;header&quot; with one line per field. Every line consists of a field name, ended by a colon, and the associated value until end-of-line. The &quot;header&quot; is ended by two newlines immediately following another, i.e. an empty line. The rest, basically the &quot;body&quot;, is the message of the notification.</p>
<p>The following is an example notification passed to a program:</p>

<pre>  Severity: FAILURE
  Time: 1200928930.515
  Host: myhost.mydomain.org
  \n
  This is a test notification to demonstrate the format
</pre>
<p>The following header files are currently used. Please note, however, that you should ignore unknown header files to be as forward-compatible as possible.</p>
<dl> 
<dt><b>Severity</b></dt> 
<dd>Severity of the notification. May either be <b>FAILURE</b>, <b>WARNING</b>, or <b>OKAY</b>.</dd> 
<dt><b>Time</b></dt> 
<dd>The time in epoch, i.e. as seconds since 1970-01-01 00:00:00 UTC. The value currently has millisecond precision (i.e. three decimal places), but scripts should accept arbitrary numbers of decimal places, including no decimal places.</dd> 
<dt><b>Host</b></dt> 
 
<dt><b>Plugin</b></dt> 
 
<dt><b>PluginInstance</b></dt> 
 
<dt><b>Type</b></dt> 
 
<dt><b>TypeInstance</b></dt> 
<dd>Identification of the performance data this notification is associated with. All of these fields are optional because notifications do not <b>need</b> to be associated with a certain value.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables are set by the plugin before calling <i>exec</i>:</p>
<dl> 
<dt>COLLECTD_INTERVAL</dt> 
<dd>Value of the global interval setting.</dd> 
<dt>COLLECTD_HOSTNAME</dt> 
<dd>Hostname used by <i>collectd</i> to dispatch local values.</dd>
</dl> <h2>USING NAGIOS PLUGINS</h2>
<p>Though the interface is far from perfect, there are tons of plugins for Nagios. You can use these plugins with collectd by using a simple transition layer, &quot;exec-nagios.px&quot;, which is shipped with the collectd distribution in the &quot;contrib/&quot; directory. It is a simple Perl script that comes with embedded documentation. To see it, run the following command:</p>

<pre>  perldoc exec-nagios.px
</pre>
<p>This script expects a configuration file, &quot;exec-nagios.conf&quot;. You can find an example in the &quot;contrib/&quot; directory, too.</p>
<p>Even a simple mechanism to submit &quot;performance data&quot; to collectd is implemented. If you need a more sophisticated setup, please rewrite the plugin to make use of collectd's more powerful interface.</p> <h2>CAVEATS</h2>
<ul> <li>The user, the binary is executed as, may not have root privileges, i. e. must have an UID that is non-zero. This is for your own good.</li> <li>Early versions of the plugin did not use a command but treated all lines as if they were arguments to the <i>PUTVAL</i> command. When the <i>PUTNOTIF</i> command was implemented, this behavior was kept for lines which start with an unknown command for backwards compatibility. This compatibility code has been removed in <i>collectd 5</i>.</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), <b><a href="/docs/linux/man/5-collectd-perl/">collectd-perl</a></b>(5), <b><a href="/docs/linux/man/5-collectd-unixsock/">collectd-unixsock</a></b>(5), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Florian Forster &lt;octo@collectd.org&gt;</p>
