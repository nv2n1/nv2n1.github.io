---
title: "collectd-perl(5)"
name: "collectd-perl"
section: "5"
letter: "c"
url: "/docs/linux/man/5-collectd-perl/"
description: "collectd-perl – Documentation of collectd's \"perl plugin\""
---

<p>collectd-perl – Documentation of collectd's &quot;perl plugin&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>  LoadPlugin perl
  # ...
  &lt;Plugin perl&gt;
    IncludeDir "/path/to/perl/plugins"
    BaseName "Collectd::Plugins"
    EnableDebugger ""
    LoadPlugin "FooBar"
    &lt;Plugin FooBar&gt;
      Foo "Bar"
    &lt;/Plugin&gt;
  &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;perl plugin&quot; embeds a Perl-interpreter into collectd and provides an interface to collectd's plugin system. This makes it possible to write plugins for collectd in Perl. This is a lot more efficient than executing a Perl-script every time you want to read a value with the &quot;exec plugin&quot; (see <b><a href="/docs/linux/man/5-collectd-exec/">collectd-exec</a></b>(5)) and provides a lot more functionality, too.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt><b>LoadPlugin</b> <i>Plugin</i></dt> 
<dd>Loads the Perl plugin <i>Plugin</i>. This does basically the same as <b>use</b> would do in a Perl program. As a side effect, the first occurrence of this option causes the Perl-interpreter to be initialized.</dd> 
<dt><b>BaseName</b> <i>Name</i></dt> 
<dd>Prepends <i>Name</i><b>::</b> to all plugin names loaded after this option. This is provided for convenience to keep plugin names short. All Perl-based plugins provided with the <i>collectd</i> distributions reside in the &quot;Collectd::Plugins&quot; namespace.</dd> 
<dt>&lt;<b>Plugin</b> <i>Name</i>&gt; block</dt> 
<dd>This block may be used to pass on configuration settings to a Perl plugin. The configuration is converted into a config-item data type which is passed to the registered configuration callback. See below for details about the config-item data type and how to register callbacks. <p>The <i>name</i> identifies the callback. It is used literally and independent of the <b>BaseName</b> setting.</p> </dd> 
<dt><b>EnableDebugger</b> <i>Package</i>[=<i>option</i>,...]</dt> 
<dd>Run collectd under the control of the Perl source debugger. If <i>Package</i> is not the empty string, control is passed to the debugging, profiling, or tracing module installed as Devel::<i>Package</i>. A comma-separated list of options may be specified after the &quot;=&quot; character. Please note that you may not leave out the <i>Package</i> option even if you specify <b>&quot;&quot;</b>. This is the same as using the <b>-d:Package</b> command line option. <p>See perldebug for detailed documentation about debugging Perl.</p> <p>This option does not prevent collectd from daemonizing, so you should start collectd with the <b>-f</b> command line option. Else you will not be able to use the command line driven interface of the debugger.</p> </dd> 
<dt><b>IncludeDir</b> <i>Dir</i></dt> 
<dd>Adds <i>Dir</i> to the <b>@INC</b><b></b> array. This is the same as using the <b>-IDir</b> command line option or <b>use lib Dir</b> in the source code. Please note that it only has effect on plugins loaded after this option.</dd> 
<dt><b>RegisterLegacyFlush</b> <i>true|false</i></dt> 
<dd>The &quot;Perl plugin&quot; used to register one flush callback (called <b>&quot;perl&quot;</b>) and call all Perl-based flush handlers when this callback was called. Newer versions of the plugin wrap the Perl flush handlers and register them directly with the daemon <i>in addition</i> to the legacy <b>&quot;perl&quot;</b> callback. This allows to call specific Perl flush handlers, but has the downside that flushing <i>all</i> plugins now calls the Perl flush handlers twice (once directly and once via the legacy callback). Unfortunately, removing the <b>&quot;perl&quot;</b> callback would break backwards compatibility. <p>This option allows you to disable the legacy <b>&quot;perl&quot;</b> flush callback if you care about the double call and don't call the <b>&quot;perl&quot;</b> callback in your setup.</p> </dd>
</dl> <h2>WRITING YOUR OWN PLUGINS</h2>
<p>Writing your own plugins is quite simple. collectd manages plugins by means of <b>dispatch functions</b> which call the appropriate <b>callback functions</b> registered by the plugins. Any plugin basically consists of the implementation of these callback functions and initializing code which registers the functions with collectd. See the section &quot;EXAMPLES&quot; below for a really basic example. The following types of <b>callback functions</b> are known to collectd (all of them are optional):</p>
<dl> 
<dt>configuration functions</dt> 
<dd>This type of functions is called during configuration if an appropriate <b>Plugin</b> block has been encountered. It is called once for each <b>Plugin</b> block which matches the name of the callback as provided with the <b>plugin_register</b> method - see below.</dd> 
<dt>init functions</dt> 
<dd>This type of functions is called once after loading the module and before any calls to the read and write functions. It should be used to initialize the internal state of the plugin (e. g. open sockets, ...). If the return value evaluates to <b>false</b>, the plugin will be disabled.</dd> 
<dt>read functions</dt> 
<dd>This type of function is used to collect the actual data. It is called once per interval (see the <b>Interval</b> configuration option of collectd). Usually it will call <b>plugin_dispatch_values</b> to dispatch the values to collectd which will pass them on to all registered <b>write functions</b>. If the return value evaluates to <b>false</b> the plugin will be skipped for an increasing amount of time until it returns <b>true</b> again.</dd> 
<dt>write functions</dt> 
<dd>This type of function is used to write the dispatched values. It is called once for each call to <b>plugin_dispatch_values</b>.</dd> 
<dt>flush functions</dt> 
<dd>This type of function is used to flush internal caches of plugins. It is usually triggered by the user only. Any plugin which caches data before writing it to disk should provide this kind of callback function.</dd> 
<dt>log functions</dt> 
<dd>This type of function is used to pass messages of plugins or the daemon itself to the user.</dd> 
<dt>notification function</dt> 
<dd>This type of function is used to act upon notifications. In general, a notification is a status message that may be associated with a data instance. Usually, a notification is generated by the daemon if a configured threshold has been exceeded (see the section &quot;THRESHOLD CONFIGURATION&quot; in <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) for more details), but any plugin may dispatch notifications as well.</dd> 
<dt>shutdown functions</dt> 
<dd>This type of function is called once before the daemon shuts down. It should be used to clean up the plugin (e.g. close sockets, ...).</dd>
</dl>
<p>Any function (except log functions) may set the <b>$@</b> variable to describe errors in more detail. The message will be passed on to the user using collectd's logging mechanism.</p>
<p>See the documentation of the <b>plugin_register</b> method in the section &quot;METHODS&quot; below for the number and types of arguments passed to each <b>callback function</b>. This section also explains how to register <b>callback</b> <b>functions</b> with collectd.</p>
<p>To enable a plugin, copy it to a place where Perl can find it (i. e. a directory listed in the <b>@INC</b><b></b> array) just as any other Perl plugin and add an appropriate <b>LoadPlugin</b> option to the configuration file. After restarting collectd you're done.</p> <h2>DATA TYPES</h2>
<p>The following complex types are used to pass values between the Perl plugin and collectd:</p>
<dl> 
<dt>Config-Item</dt> 
<dd>A config-item is one structure which keeps the information provided in the configuration file. The array of children keeps one entry for each configuration option. Each such entry is another config-item structure, which may nest further if nested blocks are used.  <pre>  {
    key      =&gt; key,
    values   =&gt; [ val1, val2, ... ],
    children =&gt; [ { ... }, { ... }, ... ]
  }
    </pre> </dd> 
<dt>Data-Set</dt> 
<dd>A data-set is a list of one or more data-sources. Each data-source defines a name, type, min- and max-value and the data-set wraps them up into one structure. The general layout looks like this:  <pre>  [{
    name =&gt; 'data_source_name',
    type =&gt; DS_TYPE_COUNTER || DS_TYPE_GAUGE || DS_TYPE_DERIVE || DS_TYPE_ABSOLUTE,
    min  =&gt; value || undef,
    max  =&gt; value || undef
  }, ...]
    </pre> </dd> 
<dt>Value-List</dt> 
<dd>A value-list is one structure which features an array of values and fields to identify the values, i. e. time and host, plugin name and plugin-instance as well as a type and type-instance. Since the &quot;type&quot; is not included in the value-list but is passed as an extra argument, the general layout looks like this:  <pre>  {
    values =&gt; [123, 0.5],
    time   =&gt; time (),
    interval =&gt; plugin_get_interval (),
    host   =&gt; $hostname_g,
    plugin =&gt; 'myplugin',
    type   =&gt; 'myplugin',
    plugin_instance =&gt; '',
    type_instance   =&gt; ''
  }
    </pre> </dd> 
<dt>Notification</dt> 
<dd>A notification is one structure defining the severity, time and message of the status message as well as an identification of a data instance. Also, it includes an optional list of user-defined meta information represented as (name, value) pairs:  <pre>  {
    severity =&gt; NOTIF_FAILURE || NOTIF_WARNING || NOTIF_OKAY,
    time     =&gt; time (),
    message  =&gt; 'status message',
    host     =&gt; $hostname_g,
    plugin   =&gt; 'myplugin',
    type     =&gt; 'mytype',
    plugin_instance =&gt; '',
    type_instance   =&gt; '',
    meta     =&gt; [ { name =&gt; &lt;name&gt;, value =&gt; &lt;value&gt; }, ... ]
  }
    </pre> </dd> 
<dt>Match-Proc</dt> 
<dd>A match-proc is one structure storing the callbacks of a &quot;match&quot; of the filter chain infrastructure. The general layout looks like this:  <pre>  {
    create  =&gt; 'my_create',
    destroy =&gt; 'my_destroy',
    match   =&gt; 'my_match'
  }
    </pre> </dd> 
<dt>Target-Proc</dt> 
<dd>A target-proc is one structure storing the callbacks of a &quot;target&quot; of the filter chain infrastructure. The general layout looks like this:  <pre>  {
    create  =&gt; 'my_create',
    destroy =&gt; 'my_destroy',
    invoke  =&gt; 'my_invoke'
  }
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p>The following functions provide the C-interface to Perl-modules. They are exported by the &quot;:plugin&quot; export tag (see the section &quot;EXPORTS&quot; below).</p>
<dl> 
<dt><b>plugin_register</b> (<i>type</i>, <i>name</i>, <i>data</i>)</dt> 
<dd>Registers a callback-function or data-set. <p><i>type</i> can be one of:</p> </dd>
</dl> <dl> 
<dt>TYPE_CONFIG</dt> 
 
<dt>TYPE_INIT</dt> 
 
<dt>TYPE_READ</dt> 
 
<dt>TYPE_WRITE</dt> 
 
<dt>TYPE_FLUSH</dt> 
 
<dt>TYPE_LOG</dt> 
 
<dt>TYPE_NOTIF</dt> 
 
<dt>TYPE_SHUTDOWN</dt> 
 
<dt>TYPE_DATASET</dt> 

</dl> <p><i>name</i> is the name of the callback-function or the type of the data-set, depending on the value of <i>type</i>. (Please note that the type of the data-set is the value passed as <i>name</i> here and has nothing to do with the <i>type</i> argument which simply tells <b>plugin_register</b> what is being registered.)</p>
<p>The last argument, <i>data</i>, is either a function name or an array-reference. If <i>type</i> is <b>TYPE_DATASET</b>, then the <i>data</i> argument must be an array-reference which points to an array of hashes. Each hash describes one data-set. For the exact layout see <b>Data-Set</b> above. Please note that there is a large number of predefined data-sets available in the <b>types.db</b> file which are automatically registered with collectd - see <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5) for a description of the format of this file.</p>
<p><b>Note</b>: Using <b>plugin_register</b> to register a data-set is deprecated. Add the new type to a custom <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5) file instead. This functionality might be removed in a future version of collectd.</p>
<p>If the <i>type</i> argument is any of the other types (<b>TYPE_INIT</b>, <b>TYPE_READ</b>, ...) then <i>data</i> is expected to be a function name. If the name is not prefixed with the plugin's package name collectd will add it automatically. The interface slightly differs from the C interface (which expects a function pointer instead) because Perl does not support to share references to subroutines between threads.</p>
<p>These functions are called in the various stages of the daemon (see the section &quot;WRITING YOUR OWN PLUGINS&quot; above) and are passed the following arguments:</p>
<dl> 
<dt>TYPE_CONFIG</dt> 
<dd>The only argument passed is <i>config-item</i>. See above for the layout of this data type.</dd> 
<dt>TYPE_INIT</dt> 
 
<dt>TYPE_READ</dt> 
 
<dt>TYPE_SHUTDOWN</dt> 
<dd>No arguments are passed.</dd> 
<dt>TYPE_WRITE</dt> 
<dd>The arguments passed are <i>type</i>, <i>data-set</i>, and <i>value-list</i>. <i>type</i> is a string. For the layout of <i>data-set</i> and <i>value-list</i> see above.</dd> 
<dt>TYPE_FLUSH</dt> 
<dd>The arguments passed are <i>timeout</i> and <i>identifier</i>. <i>timeout</i> indicates that only data older than <i>timeout</i> seconds is to be flushed. <i>identifier</i> specifies which values are to be flushed.</dd> 
<dt>TYPE_LOG</dt> 
<dd>The arguments are <i>log-level</i> and <i>message</i>. The log level is small for important messages and high for less important messages. The least important level is <b>LOG_DEBUG</b>, the most important level is <b>LOG_ERR</b>. In between there are (from least to most important): <b>LOG_INFO</b>, <b>LOG_NOTICE</b>, and <b>LOG_WARNING</b>. <i>message</i> is simply a string <b>without</b> a newline at the end.</dd> 
<dt>TYPE_NOTIF</dt> 
<dd>The only argument passed is <i>notification</i>. See above for the layout of this data type.</dd>
</dl> 
<dl> 
<dt><b>plugin_unregister</b> (<i>type</i>, <i>plugin</i>)</dt> 
<dd>Removes a callback or data-set from collectd's internal list of functions / datasets.</dd> 
<dt><b>plugin_dispatch_values</b> (<i>value-list</i>)</dt> 
<dd>Submits a <i>value-list</i> to the daemon. If the data-set identified by <i>value-list</i>-&gt;{<i>type</i>} is found (and the number of values matches the number of data-sources) then the type, data-set and value-list is passed to all write-callbacks that are registered with the daemon.</dd> 
<dt><b>plugin_write</b> ([<b>plugins</b> =&gt; <i>...</i>][, <b>datasets</b> =&gt; <i>...</i>], <b>valuelists</b> =&gt; <i>...</i>)</dt> 
<dd>Calls the write function of the given <i>plugins</i> with the provided <i>data</i> <i>sets</i> and <i>value lists</i>. In contrast to <b>plugin_dispatch_values</b>, it does not update collectd's internal cache and bypasses the filter mechanism (see <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) for details). If the <b>plugins</b> argument has been omitted, the values will be dispatched to all registered write plugins. If the <b>datasets</b> argument has been omitted, the required data sets are looked up according to the &quot;type&quot; member in the appropriate value list. The value of all three arguments may either be a single scalar or a reference to an array. If the <b>datasets</b> argument has been specified, the number of data sets has to equal the number of specified value lists.</dd> 
<dt><b>plugin_flush</b> ([<b>timeout</b> =&gt; <i>timeout</i>][, <b>plugins</b> =&gt; <i>...</i>][, <b>identifiers</b> =&gt; <i>...</i>])</dt> 
<dd>Flush one or more plugins. <i>timeout</i> and the specified <i>identifiers</i> are passed on to the registered flush-callbacks. If omitted, the timeout defaults to -1. The identifier defaults to the undefined value. If the <b>plugins</b> argument has been specified, only named plugins will be flushed. The value of the <b>plugins</b> and <b>identifiers</b> arguments may either be a string or a reference to an array of strings.</dd> 
<dt><b>plugin_dispatch_notification</b> (<i>notification</i>)</dt> 
<dd>Submits a <i>notification</i> to the daemon which will then pass it to all notification-callbacks that are registered.</dd> 
<dt><b>plugin_log</b> (<i>log-level</i>, <i>message</i>)</dt> 
<dd>Submits a <i>message</i> of level <i>log-level</i> to collectd's logging mechanism. The message is passed to all log-callbacks that are registered with collectd.</dd> 
<dt><b>ERROR</b>, <b>WARNING</b>, <b>NOTICE</b>, <b>INFO</b>, <b>DEBUG</b> (<i>message</i>)</dt> 
<dd>Wrappers around <b>plugin_log</b>, using <b>LOG_ERR</b>, <b>LOG_WARNING</b>, <b>LOG_NOTICE</b>, <b>LOG_INFO</b> and <b>LOG_DEBUG</b> respectively as <i>log-level</i>.</dd> 
<dt><b>plugin_get_interval</b> ()</dt> 
<dd>Returns the interval of the current plugin as a floating point number in seconds. This value depends on the interval configured within the &quot;LoadPlugin perl&quot; block or the global interval (see <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) for details).</dd>
</dl>
<p>The following function provides the filter chain C-interface to Perl-modules. It is exported by the &quot;:filter_chain&quot; export tag (see the section &quot;EXPORTS&quot; below).</p>
<dl> 
<dt><b>fc_register</b> (<i>type</i>, <i>name</i>, <i>proc</i>)</dt> 
<dd>Registers filter chain callbacks with collectd. <p><i>type</i> may be any of:</p> </dd>
</dl> <dl> 
<dt>FC_MATCH</dt> 
 
<dt>FC_TARGET</dt> 

</dl> <p><i>name</i> is the name of the match or target. By this name, the callbacks are identified in the configuration file when specifying a <b>Match</b> or <b>Target</b> block (see <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) for details).</p>
<p><i>proc</i> is a hash reference. The hash includes up to three callbacks: an optional constructor (<b>create</b>) and destructor (<b>destroy</b>) and a mandatory <b>match</b> or <b>invoke</b> callback. <b>match</b> is called whenever processing an appropriate match, while <b>invoke</b> is called whenever processing an appropriate target (see the section &quot;FILTER CONFIGURATION&quot; in <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) for details). Just like any other callbacks, filter chain callbacks are identified by the function name rather than a function pointer because Perl does not support to share references to subroutines between threads. The following arguments are passed to the callbacks:</p>
<dl> 
<dt>create</dt> 
<dd>The arguments passed are <i>config-item</i> and <i>user-data</i>. See above for the layout of the config-item data-type. <i>user-data</i> is a reference to a scalar value that may be used to store any information specific to this particular instance. The daemon does not care about this information at all. It's for the plugin's use only.</dd> 
<dt>destroy</dt> 
<dd>The only argument passed is <i>user-data</i> which is a reference to the user data initialized in the <b>create</b> callback. This callback may be used to cleanup instance-specific information and settings.</dd> 
<dt>match, invoke</dt> 
<dd>The arguments passed are <i>data-set</i>, <i>value-list</i>, <i>meta</i> and <i>user-data</i>. See above for the layout of the data-set and value-list data-types. <i>meta</i> is a pointer to an array of meta information, just like the <b>meta</b> member of the notification data-type (see above). <i>user-data</i> is a reference to the user data initialized in the <b>create</b> callback.</dd>
</dl>  <h2>GLOBAL VARIABLES</h2>
<dl> 
<dt><b>$hostname_g</b><b></b></dt> 
<dd>As the name suggests this variable keeps the hostname of the system collectd is running on. The value might be influenced by the <b>Hostname</b> or <b>FQDNLookup</b> configuration options (see <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) for details).</dd> 
<dt><b>$interval_g</b><b></b></dt> 
<dd>This variable keeps the interval in seconds in which the read functions are queried (see the <b>Interval</b> configuration option). <p><b>Note:</b> This variable should no longer be used in favor of plugin_get_interval() (see above). This function takes any plugin-specific interval settings into account (see the &quot;Interval&quot; option of &quot;LoadPlugin&quot; in <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) for details).</p> </dd>
</dl>
<p>Any changes to these variables will be globally visible in collectd.</p> <h2>EXPORTS</h2>
<p>By default no symbols are exported. However, the following export tags are available (<b>:all</b> will export all of them):</p>
<dl> 
<dt><b>:plugin</b></dt> 

</dl> <dl> 
<dt><b>plugin_register</b> ()</dt> 
 
<dt><b>plugin_unregister</b> ()</dt> 
 
<dt><b>plugin_dispatch_values</b> ()</dt> 
 
<dt><b>plugin_flush</b> ()</dt> 
 
<dt><b>plugin_flush_one</b> ()</dt> 
 
<dt><b>plugin_flush_all</b> ()</dt> 
 
<dt><b>plugin_dispatch_notification</b> ()</dt> 
 
<dt><b>plugin_log</b> ()</dt> 

</dl> 
<dl> 
<dt><b>:types</b></dt> 

</dl> <dl> 
<dt><b>TYPE_CONFIG</b></dt> 
 
<dt><b>TYPE_INIT</b></dt> 
 
<dt><b>TYPE_READ</b></dt> 
 
<dt><b>TYPE_WRITE</b></dt> 
 
<dt><b>TYPE_FLUSH</b></dt> 
 
<dt><b>TYPE_SHUTDOWN</b></dt> 
 
<dt><b>TYPE_LOG</b></dt> 
 
<dt><b>TYPE_DATASET</b></dt> 

</dl> 
<dl> 
<dt><b>:ds_types</b></dt> 

</dl> <dl> 
<dt><b>DS_TYPE_COUNTER</b></dt> 
 
<dt><b>DS_TYPE_GAUGE</b></dt> 
 
<dt><b>DS_TYPE_DERIVE</b></dt> 
 
<dt><b>DS_TYPE_ABSOLUTE</b></dt> 

</dl> 
<dl> 
<dt><b>:log</b></dt> 

</dl> <dl> 
<dt><b>ERROR</b> ()</dt> 
 
<dt><b>WARNING</b> ()</dt> 
 
<dt><b>NOTICE</b> ()</dt> 
 
<dt><b>INFO</b> ()</dt> 
 
<dt><b>DEBUG</b> ()</dt> 
 
<dt><b>LOG_ERR</b></dt> 
 
<dt><b>LOG_WARNING</b></dt> 
 
<dt><b>LOG_NOTICE</b></dt> 
 
<dt><b>LOG_INFO</b></dt> 
 
<dt><b>LOG_DEBUG</b></dt> 

</dl> 
<dl> 
<dt><b>:filter_chain</b></dt> 

</dl> <dl> 
<dt><b>fc_register</b></dt> 
 
<dt><b>FC_MATCH_NO_MATCH</b></dt> 
 
<dt><b>FC_MATCH_MATCHES</b></dt> 
 
<dt><b>FC_TARGET_CONTINUE</b></dt> 
 
<dt><b>FC_TARGET_STOP</b></dt> 
 
<dt><b>FC_TARGET_RETURN</b></dt> 

</dl> 
<dl> 
<dt><b>:fc_types</b></dt> 

</dl> <dl> 
<dt><b>FC_MATCH</b></dt> 
 
<dt><b>FC_TARGET</b></dt> 

</dl> 
<dl> 
<dt><b>:notif</b></dt> 

</dl> <dl> 
<dt><b>NOTIF_FAILURE</b></dt> 
 
<dt><b>NOTIF_WARNING</b></dt> 
 
<dt><b>NOTIF_OKAY</b></dt> 

</dl> 
<dl> 
<dt><b>:globals</b></dt> 

</dl> <dl> 
<dt><b>$hostname_g</b><b></b></dt> 
 
<dt><b>$interval_g</b><b></b></dt> 

</dl>  <h2>EXAMPLES</h2>
<p>Any Perl plugin will start similar to:</p>

<pre>  package Collectd::Plugins::FooBar;
  use strict;
  use warnings;
  use Collectd qw( :all );
</pre>
<p>A very simple read function might look like:</p>

<pre>  sub foobar_read
  {
    my $vl = { plugin =&gt; 'foobar', type =&gt; 'gauge' };
    $vl-&gt;{'values'} = [ rand(42) ];
    plugin_dispatch_values ($vl);
    return 1;
  }
</pre>
<p>A very simple write function might look like:</p>

<pre>  sub foobar_write
  {
    my ($type, $ds, $vl) = @_;
    for (my $i = 0; $i &lt; scalar (@$ds); ++$i) {
      print &quot;$vl-&gt;{'plugin'} ($vl-&gt;{'type'}): $vl-&gt;{'values'}-&gt;[$i]\n&quot;;
    }
    return 1;
  }
</pre>
<p>A very simple match callback might look like:</p>

<pre>  sub foobar_match
  {
    my ($ds, $vl, $meta, $user_data) = @_;
    if (matches($ds, $vl)) {
      return FC_MATCH_MATCHES;
    } else {
      return FC_MATCH_NO_MATCH;
    }
  }
</pre>
<p>To register those functions with collectd:</p>

<pre>  plugin_register (TYPE_READ, &quot;foobar&quot;, &quot;foobar_read&quot;);
  plugin_register (TYPE_WRITE, &quot;foobar&quot;, &quot;foobar_write&quot;);
  fc_register (FC_MATCH, &quot;foobar&quot;, &quot;foobar_match&quot;);
</pre>
<p>See the section &quot;DATA TYPES&quot; above for a complete documentation of the data types used by the read, write and match functions.</p> <h2>NOTES</h2>
<dl> 
<dt>•</dt> 
<dd>Please feel free to send in new plugins to collectd's mailing list at &lt;collectd at collectd.org&gt; for review and, possibly, inclusion in the main distribution. In the latter case, we will take care of keeping the plugin up to date and adapting it to new versions of collectd. <p>Before submitting your plugin, please take a look at &lt;http://collectd.org/dev-info.shtml&gt;.</p> </dd>
</dl> <h2>CAVEATS</h2>
<ul> <li>collectd is heavily multi-threaded. Each collectd thread accessing the perl plugin will be mapped to a Perl interpreter thread (see <b>threads</b>(3perl)). Any such thread will be created and destroyed transparently and on-the-fly. <p>Hence, any plugin has to be thread-safe if it provides several entry points from collectd (i. e. if it registers more than one callback or if a registered callback may be called more than once in parallel). Please note that no data is shared between threads by default. You have to use the <b>threads::shared</b> module to do so.</p> </li> <li>Each function name registered with collectd has to be available before the first thread has been created (i. e. basically at compile time). This basically means that hacks (yes, I really consider this to be a hack) like &quot;*foo = \&amp;bar; plugin_register (TYPE_READ, &quot;plugin&quot;, &quot;foo&quot;);&quot; most likely will not work. This is due to the fact that the symbol table is not shared across different threads.</li> <li>Each plugin is usually only loaded once and kept in memory for performance reasons. Therefore, END blocks are only executed once when collectd shuts down. You should not rely on END blocks anyway - use <b>shutdown functions</b> instead.</li> <li>The perl plugin exports the internal API of collectd which is considered unstable and subject to change at any time. We try hard to not break backwards compatibility in the Perl API during the life cycle of one major release. However, this cannot be guaranteed at all times. Watch out for warnings dispatched by the perl plugin after upgrades.</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), <b><a href="/docs/linux/man/5-collectd-exec/">collectd-exec</a></b>(5), <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>threads</b>(3perl), <b>threads::shared</b>(3perl), <b><a href="/docs/linux/man/1-perldebug/">perldebug</a></b>(1)</p> <h2>AUTHOR</h2>
<p>The &quot;perl plugin&quot; has been written by Sebastian Harl &lt;sh at tokkee.org&gt;.</p>
<p>This manpage has been written by Florian Forster &lt;octo at collectd.org&gt; and Sebastian Harl &lt;sh at tokkee.org&gt;.</p>
