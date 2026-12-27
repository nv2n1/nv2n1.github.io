---
title: "Collectd::Unixsock(3)"
name: "collectd-unixsock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-collectd-unixsock/"
description: "Collectd::Unixsock – Abstraction layer for accessing the functionality by collectd's unixsock plugin."
---

<p>Collectd::Unixsock – Abstraction layer for accessing the functionality by collectd's unixsock plugin.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Collectd::Unixsock;
  my $sock = Collectd::Unixsock-&gt;new ($path);
  my $value = $sock-&gt;getval (%identifier);
  $sock-&gt;putval (%identifier,
                 time =&gt; time (),
                 values =&gt; [123, 234, 345]);
  $sock-&gt;destroy ();</code></pre><h2>DESCRIPTION</h2>
<p>collectd's unixsock plugin allows external programs to access the values it has collected or received and to submit own values. This Perl-module is simply a little abstraction layer over this interface to make it even easier for programmers to interact with the daemon.</p> <h2>VALUE IDENTIFIERS</h2>
<p>The values in the collectd are identified using a five-tuple (host, plugin, plugin-instance, type, type-instance) where only plugin instance and type instance may be undef. Many functions expect an <i>%identifier</i><i></i> hash that has at least the members <b>host</b>, <b>plugin</b>, and <b>type</b>, possibly completed by <b>plugin_instance</b> and <b>type_instance</b>.</p>
<p>Usually you can pass this hash as follows:</p>

<pre>  $self-&gt;method (host =&gt; $host, plugin =&gt; $plugin, type =&gt; $type, %other_args);
</pre> <h2>PUBLIC METHODS</h2>
<dl> 
<dt><i>$self</i><i></i> = Collectd::Unixsock-&gt;<b>new</b> ([<i></i><i>$path</i><i></i>]);</dt> 
<dd>Creates a new connection to the daemon. The optional <i>$path</i><i></i> argument gives the path to the UNIX socket of the &quot;unixsock plugin&quot; and defaults to <i>/var/run/collectd-unixsock</i>. Returns the newly created object on success and false on error.</dd> 
<dt><i>$res</i><i></i> = <i></i><i>$self</i><i></i>-&gt;<b>getval</b> (<i></i><i>%identifier</i><i></i>);</dt> 
<dd>Requests a value-list from the daemon. On success a hash-ref is returned with the name of each data-source as the key and the according value as, well, the value. On error false is returned.</dd> 
<dt><i>$res</i><i></i> = <i></i><i>$self</i><i></i>-&gt;<b>getthreshold</b> (<i></i><i>%identifier</i><i></i>);</dt> 
<dd>Requests a threshold from the daemon. On success a hash-ref is returned with the threshold data. On error false is returned.</dd> 
<dt><i>$self</i><i></i>-&gt;<b>putval</b> (<i></i><i>%identifier</i><i></i>, <b>time</b> =&gt; <i></i><i>$time</i><i></i>, <b>values</b> =&gt; [...]);</dt> 
<dd>Submits a value-list to the daemon. If the <b>time</b> argument is omitted time() is used. The required argument <b>values</b> is a reference to an array of values that is to be submitted. The number of values must match the number of values expected for the given <b>type</b> (see &quot;VALUE IDENTIFIERS&quot;), though this is checked by the daemon, not the Perl module. Also, gauge data-sources (e. g. system-load) may be &quot;undef&quot;. Returns true upon success and false otherwise.</dd> 
<dt><i>$res</i><i></i> = <i></i><i>$self</i><i></i>-&gt;<b>listval_filter</b> ( %identifier )</dt> 
<dd>Queries a list of values from the daemon while restricting the results to certain hosts, plugins etc. The argument may be anything that passes for an identifier (cf. &quot;VALUE IDENTIFIERS&quot;), although all fields are optional. The returned data is in the same format as from &quot;listval&quot;.</dd> 
<dt><i>$res</i><i></i> = <i></i><i>$self</i><i></i>-&gt;<b>listval</b> ()</dt> 
<dd>Queries a list of values from the daemon. The list is returned as an array of hash references, where each hash reference is a valid identifier. The &quot;time&quot; member of each hash holds the epoch value of the last update of that value.</dd> 
<dt><i>$res</i><i></i> = <i></i><i>$self</i><i></i>-&gt;<b>putnotif</b> (<b>severity</b> =&gt; <i></i><i>$severity</i><i></i>, <b>message</b> =&gt; <i></i><i>$message</i><i></i>, ...);</dt> 
<dd>Submits a notification to the daemon. <p>Valid options are:</p> </dd>
</dl> <dl> 
<dt><b>severity</b></dt> 
<dd>Sets the severity of the notification. The value must be one of the following strings: &quot;failure&quot;, &quot;warning&quot;, or &quot;okay&quot;. Case does not matter. This option is mandatory.</dd> 
<dt><b>message</b></dt> 
<dd>Sets the message of the notification. This option is mandatory.</dd> 
<dt><b>time</b></dt> 
<dd>Sets the time. If omitted, time() is used.</dd> 
<dt><i>Value identifier</i></dt> 
<dd>All the other fields of the value identifiers, <b>host</b>, <b>plugin</b>, <b>plugin_instance</b>, <b>type</b>, and <b>type_instance</b>, are optional. When given, the notification is associated with the performance data of that identifier. For more details, please see <b><a href="/docs/linux/man/5-collectd-unixsock/">collectd-unixsock</a></b>(5).</dd>
</dl> 
<dl> 
<dt><i>$self</i><i></i>-&gt;<b>flush</b> (<b>timeout</b> =&gt; <i></i><i>$timeout</i><i></i>, <b>plugins</b> =&gt; [...], <b>identifier</b> =&gt; [...]);</dt> 
<dd>Flush cached data. <p>Valid options are:</p> </dd>
</dl> <dl> 
<dt><b>timeout</b></dt> 
<dd>If this option is specified, only data older than <i>$timeout</i><i></i> seconds is flushed.</dd> 
<dt><b>plugins</b></dt> 
<dd>If this option is specified, only the selected plugins will be flushed. The argument is a reference to an array of strings.</dd> 
<dt><b>identifier</b></dt> 
<dd>If this option is specified, only the given identifier(s) will be flushed. The argument is a reference to an array of identifiers. Identifiers, in this case, are hash references and have the members as outlined in &quot;VALUE IDENTIFIERS&quot;.</dd>
</dl> 
<dl> 
<dt><i>$self</i><i></i>-&gt;destroy ();</dt> 
<dd>Closes the socket before the object is destroyed. This function is also automatically called then the object goes out of scope.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), <b><a href="/docs/linux/man/5-collectd-unixsock/">collectd-unixsock</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Florian octo Forster &lt;octo@collectd.org&gt;</p>
