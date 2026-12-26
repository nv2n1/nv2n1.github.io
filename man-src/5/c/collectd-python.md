---
title: "collectd-python(5)"
name: "collectd-python"
section: "5"
letter: "c"
url: "/docs/linux/man/5-collectd-python/"
description: "collectd-python – Documentation of collectd's \"python plugin\""
---

<p>collectd-python – Documentation of collectd's &quot;python plugin&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>  LoadPlugin python
  # ...
  &lt;Plugin python&gt;
    ModulePath "/path/to/your/python/modules"
    LogTraces true
    Interactive false
    Import "spam"
    &lt;Module spam&gt;
      spam "wonderful" "lovely"
    &lt;/Module&gt;
  &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;python plugin&quot; embeds a Python-interpreter into collectd and provides an interface to collectd's plugin system. This makes it possible to write plugins for collectd in Python. This is a lot more efficient than executing a Python-script every time you want to read a value with the &quot;exec plugin&quot; (see <b><a href="/docs/linux/man/5-collectd-exec/">collectd-exec</a></b>(5)) and provides a lot more functionality, too.</p>
<p>The minimum required Python version is <i>2.6</i>.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt><b>LoadPlugin</b> <i>Plugin</i></dt> 
<dd>Loads the Python plugin <i>Plugin</i>.</dd> 
<dt><b>Encoding</b> <i>Name</i></dt> 
<dd>The default encoding for Unicode objects you pass to collectd. If you omit this option it will default to <b>ascii</b> on <i>Python 2</i>. On <i>Python 3</i> it will always be <b>utf-8</b>, as this function was removed, so this will be silently ignored. These defaults are hardcoded in Python and will ignore everything else, including your locale.</dd> 
<dt><b>ModulePath</b> <i>Name</i></dt> 
<dd>Prepends <i>Name</i> to <b>sys.path</b>. You won't be able to import any scripts you wrote unless they are located in one of the directories in this list. Please note that it only has effect on plugins loaded after this option. You can use multiple <b>ModulePath</b> lines to add more than one directory.</dd> 
<dt><b>LogTraces</b> <i>bool</i></dt> 
<dd>If a Python script throws an exception it will be logged by collectd with the name of the exception and the message. If you set this option to true it will also log the full stacktrace just like the default output of an interactive Python interpreter. This does not apply to the CollectError exception, which will never log a stacktrace. This should probably be set to false most of the time but is very useful for development and debugging of new modules.</dd> 
<dt><b>Interactive</b> <i>bool</i></dt> 
<dd>This option will cause the module to launch an interactive Python interpreter that reads from and writes to the terminal. Note that collectd will terminate right after starting up if you try to run it as a daemon while this option is enabled so make sure to start collectd with the <b>-f</b> option. <p>The <b>collectd</b> module is <i>not</i> imported into the interpreter's globals. You have to do it manually. Be sure to read the help text of the module, it can be used as a reference guide during coding.</p> <p>This interactive session will behave slightly differently from a daemonized collectd script as well as from a normal Python interpreter:</p> </dd>
</dl> <ul> <li><b>1.</b> collectd will try to import the <b>readline</b> module to give you a decent way of entering your commands. The daemonized collectd won't do that.</li> <li><b>2.</b> Python will be handling <i>SIGINT</i>. Pressing <i>Ctrl+C</i> will usually cause collectd to shut down. This would be problematic in an interactive session, therefore Python will be handling it in interactive sessions. This allows you to use <i>Ctrl+C</i> to interrupt Python code without killing collectd. This also means you can catch <i>KeyboardInterrupt</i> exceptions which does not work during normal operation. <p>To quit collectd send <i>EOF</i> (press <i>Ctrl+D</i> at the beginning of a new line).</p> </li> <li><b>3.</b> collectd handles <i>SIGCHLD</i>. This means that Python won't be able to determine the return code of spawned processes with <b>system()</b>, <b>popen()</b> and subprocess. This will result in Python not using external programs like less to display help texts. You can override this behavior with the <b>PAGER</b> environment variable, e.g. <i>export PAGER=less</i> before starting collectd. Depending on your version of Python this might or might not result in an <b>OSError</b> exception which can be ignored. <p>If you really need to spawn new processes from Python you can register an init callback and reset the action for SIGCHLD to the default behavior. Please note that this <i>will</i> break the exec plugin. Do not even load the exec plugin if you intend to do this!</p> <p>There is an example script located in <b>contrib/python/getsigchld.py</b> to do this. If you import this from <i>collectd.conf</i> SIGCHLD will be handled normally and spawning processes from Python will work as intended.</p> </li>
</ul> 
<dl> 
<dt><b>Import</b> <i>Name</i></dt> 
<dd>Imports the python script <i>Name</i> and loads it into the collectd python process. If your python script is not found, be sure its directory exists in python's <b>sys.path</b>. You can prepend to the <b>sys.path</b> using the <b>ModulePath</b> configuration option.</dd> 
<dt>&lt;<b>Module</b> <i>Name</i>&gt; block</dt> 
<dd>This block may be used to pass on configuration settings to a Python module. The configuration is converted into an instance of the <b>Config</b> class which is passed to the registered configuration callback. See below for details about the <b>Config</b> class and how to register callbacks. <p>The <i>name</i> identifies the callback.</p> </dd>
</dl> <h2>STRINGS</h2>
<p>There are a lot of places where strings are sent from collectd to Python and from Python to collectd. How exactly this works depends on whether byte or unicode strings or Python2 or Python3 are used.</p>
<p>Python2 has <i>str</i>, which is just bytes, and <i>unicode</i>. Python3 has <i>str</i>, which is a unicode object, and <i>bytes</i>.</p>
<p>When passing strings from Python to collectd all of these object are supported in all places, however <i>str</i> should be used if possible. These strings must not contain a NUL byte. Ignoring this will result in a <i>TypeError</i> exception. If a byte string was used it will be used as is by collectd. If a unicode object was used it will be encoded using the default encoding (see above). If this is not possible Python will raise a <i>UnicodeEncodeError</i> exception.</p>
<p>When passing strings from collectd to Python the behavior depends on the Python version used. Python2 will always receive a <i>str</i> object. Python3 will usually receive a <i>str</i> object as well, however the original string will be decoded to unicode using the default encoding. If this fails because the string is not a valid sequence for this encoding a <i>bytes</i> object will be returned instead.</p> <h2>WRITING YOUR OWN PLUGINS</h2>
<p>Writing your own plugins is quite simple. collectd manages plugins by means of <b>dispatch functions</b> which call the appropriate <b>callback functions</b> registered by the plugins. Any plugin basically consists of the implementation of these callback functions and initializing code which registers the functions with collectd. See the section &quot;EXAMPLES&quot; below for a really basic example. The following types of <b>callback functions</b> are known to collectd (all of them are optional):</p>
<dl> 
<dt>configuration functions</dt> 
<dd>These are called during configuration if an appropriate <b>Module</b> block has been encountered. It is called once for each <b>Module</b> block which matches the name of the callback as provided with the <b>register_config</b> method - see below. <p>Python thread support has not been initialized at this point so do not use any threading functions here!</p> </dd> 
<dt>init functions</dt> 
<dd>These are called once after loading the module and before any calls to the read and write functions. It should be used to initialize the internal state of the plugin (e. g. open sockets, ...). This is the earliest point where you may use threads.</dd> 
<dt>read functions</dt> 
<dd>These are used to collect the actual data. It is called once per interval (see the <b>Interval</b> configuration option of collectd). Usually it will call <b>plugin_dispatch_values</b> to dispatch the values to collectd which will pass them on to all registered <b>write functions</b>. If this function throws any kind of exception the plugin will be skipped for an increasing amount of time until it returns normally again.</dd> 
<dt>write functions</dt> 
<dd>These are used to write the dispatched values. It is called once for every value that was dispatched by any plugin.</dd> 
<dt>flush functions</dt> 
<dd>These are used to flush internal caches of plugins. It is usually triggered by the user only. Any plugin which caches data before writing it to disk should provide this kind of callback function.</dd> 
<dt>log functions</dt> 
<dd>These are used to pass messages of plugins or the daemon itself to the user.</dd> 
<dt>notification function</dt> 
<dd>These are used to act upon notifications. In general, a notification is a status message that may be associated with a data instance. Usually, a notification is generated by the daemon if a configured threshold has been exceeded (see the section &quot;THRESHOLD CONFIGURATION&quot; in <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) for more details), but any plugin may dispatch notifications as well.</dd> 
<dt>shutdown functions</dt> 
<dd>These are called once before the daemon shuts down. It should be used to clean up the plugin (e.g. close sockets, ...).</dd>
</dl>
<p>Any function (except log functions) may throw an exception in case of errors. The exception will be passed on to the user using collectd's logging mechanism. If a log callback throws an exception it will be printed to standard error instead.</p>
<p>See the documentation of the various <b>register_</b> methods in the section &quot;FUNCTIONS&quot; below for the number and types of arguments passed to each <b>callback function</b>. This section also explains how to register <b>callback</b> <b>functions</b> with collectd.</p>
<p>To enable a module, copy it to a place where Python can find it (i. e. a directory listed in <b>sys.path</b>) just as any other Python plugin and add an appropriate <b>Import</b> option to the configuration file. After restarting collectd you're done.</p> <h2>CLASSES</h2>
<p>The following complex types are used to pass values between the Python plugin and collectd:</p> <h3>CollectdError</h3>
<p>This is an exception. If any Python script raises this exception it will still be treated like an error by collectd but it will be logged as a warning instead of an error and it will never generate a stacktrace.</p>

<pre> class CollectdError(Exception)
</pre>
<p>Basic exception for collectd Python scripts. Throwing this exception will not cause a stacktrace to be logged, even if LogTraces is enabled in the config.</p> <h3>Signed</h3>
<p>The Signed class is just a long. It has all its methods and behaves exactly like any other long object. It is used to indicate if an integer was or should be stored as a signed or unsigned integer object.</p>

<pre> class Signed(long)
</pre>
<p>This is a long by another name. Use it in meta data dicts to choose the way it is stored in the meta data.</p> <h3>Unsigned</h3>
<p>The Unsigned class is just a long. It has all its methods and behaves exactly like any other long object. It is used to indicate if an integer was or should be stored as a signed or unsigned integer object.</p>

<pre> class Unsigned(long)
</pre>
<p>This is a long by another name. Use it in meta data dicts to choose the way it is stored in the meta data.</p> <h3>Config</h3>
<p>The Config class is an object which keeps the information provided in the configuration file. The sequence of children keeps one entry for each configuration option. Each such entry is another Config instance, which may nest further if nested blocks are used.</p>

<pre> class Config(object)
</pre>
<p>This represents a piece of collectd's config file. It is passed to scripts with config callbacks (see <b>register_config</b>) and is of little use if created somewhere else.</p>
<p>It has no methods beyond the bare minimum and only exists for its data members.</p>
<p>Data descriptors defined here:</p>
<dl> 
<dt>parent</dt> 
<dd>This represents the parent of this node. On the root node of the config tree it will be None.</dd> 
<dt>key</dt> 
<dd>This is the keyword of this item, i.e. the first word of any given line in the config file. It will always be a string.</dd> 
<dt>values</dt> 
<dd>This is a tuple (which might be empty) of all value, i.e. words following the keyword in any given line in the config file. <p>Every item in this tuple will be either a string, a float or a boolean, depending on the contents of the configuration file.</p> </dd> 
<dt>children</dt> 
<dd>This is a tuple of child nodes. For most nodes this will be empty. If this node represents a block instead of a single line of the config file it will contain all nodes in this block.</dd>
</dl> <h3>PluginData</h3>
<p>This should not be used directly but it is the base class for both Values and Notification. It is used to identify the source of a value or notification.</p>

<pre> class PluginData(object)
</pre>
<p>This is an internal class that is the base for Values and Notification. It is pretty useless by itself and was therefore not exported to the collectd module.</p>
<p>Data descriptors defined here:</p>
<dl> 
<dt>host</dt> 
<dd>The hostname of the host this value was read from. For dispatching this can be set to an empty string which means the local hostname as defined in collectd.conf.</dd> 
<dt>plugin</dt> 
<dd>The name of the plugin that read the data. Setting this member to an empty string will insert &quot;python&quot; upon dispatching.</dd> 
<dt>plugin_instance</dt> 
<dd>Plugin instance string. May be empty.</dd> 
<dt>time</dt> 
<dd>This is the Unix timestamp of the time this value was read. For dispatching values this can be set to zero which means &quot;now&quot;. This means the time the value is actually dispatched, not the time it was set to 0.</dd> 
<dt>type</dt> 
<dd>The type of this value. This type has to be defined in your <i>types.db</i>. Attempting to set it to any other value will raise a <i>TypeError</i> exception. Assigning a type is mandatory, calling dispatch without doing so will raise a <i>RuntimeError</i> exception.</dd> 
<dt>type_instance</dt> 
<dd>Type instance string. May be empty.</dd>
</dl> <h3>Values</h3>
<p>A Value is an object which features a sequence of values. It is based on the <i>PluginData</i> type and uses its members to identify the values.</p>

<pre> class Values(PluginData)
</pre>
<p>A Values object used for dispatching values to collectd and receiving values from write callbacks.</p>
<p>Method resolution order:</p>
<dl> 
<dt>Values</dt> 
 
<dt>PluginData</dt> 
 
<dt>object</dt> 

</dl>
<p>Methods defined here:</p>
<dl> 
<dt><b>dispatch</b>([type][, values][, plugin_instance][, type_instance][, plugin][, host][, time][, interval]) -&gt; None.</dt> 
<dd>Dispatch this instance to the collectd process. The object has members for each of the possible arguments for this method. For a detailed explanation of these parameters see the member of the same same. <p>If you do not submit a parameter the value saved in its member will be submitted. If you do provide a parameter it will be used instead, without altering the member.</p> </dd> 
<dt><b>write</b>([destination][, type][, values][, plugin_instance][, type_instance][, plugin][, host][, time][, interval]) -&gt; None.</dt> 
<dd>Write this instance to a single plugin or all plugins if &quot;destination&quot; is omitted. This will bypass the main collectd process and all filtering and caching. Other than that it works similar to &quot;dispatch&quot;. In most cases &quot;dispatch&quot; should be used instead of &quot;write&quot;.</dd>
</dl>
<p>Data descriptors defined here:</p>
<dl> 
<dt>interval</dt> 
<dd>The interval is the timespan in seconds between two submits for the same data source. This value has to be a positive integer, so you can't submit more than one value per second. If this member is set to a non-positive value, the default value as specified in the config file will be used (default: 10). <p>If you submit values more often than the specified interval, the average will be used. If you submit less values, your graphs will have gaps.</p> </dd> 
<dt>values</dt> 
<dd>These are the actual values that get dispatched to collectd. It has to be a sequence (a tuple or list) of numbers. The size of the sequence and the type of its content depend on the type member your <i>types.db</i> file. For more information on this read the <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5) manual page. <p>If the sequence does not have the correct size upon dispatch a <i>RuntimeError</i> exception will be raised. If the content of the sequence is not a number, a <i>TypeError</i> exception will be raised.</p> </dd> 
<dt>meta</dt> 
<dd>These are the meta data for this Value object. It has to be a dictionary of numbers, strings or bools. All keys must be strings. <i>int</i> and &lt;long&gt; objects will be dispatched as signed integers unless they are between 2**63 and 2**64-1, which will result in a unsigned integer. You can force one of these storage classes by using the classes <b>collectd.Signed</b> and <b>collectd.Unsigned</b>. A meta object received by a write callback will always contain <b>Signed</b> or <b>Unsigned</b> objects.</dd>
</dl> <h3>Notification</h3>
<p>A notification is an object defining the severity and message of the status message as well as an identification of a data instance by means of the members of <i>PluginData</i> on which it is based.</p>
<p>class Notification(PluginData) The Notification class is a wrapper around the collectd notification. It can be used to notify other plugins about bad stuff happening. It works similar to Values but has a severity and a message instead of interval and time. Notifications can be dispatched at any time and can be received with register_notification.</p>
<p>Method resolution order:</p>
<dl> 
<dt>Notification</dt> 
 
<dt>PluginData</dt> 
 
<dt>object</dt> 

</dl>
<p>Methods defined here:</p>
<dl> 
<dt><b>dispatch</b>([type][, message][, plugin_instance][, type_instance][, plugin][, host][, time][, severity][, meta]) -&gt; None. Dispatch a notification.</dt> 
<dd>Dispatch this instance to the collectd process. The object has members for each of the possible arguments for this method. For a detailed explanation of these parameters see the member of the same same. <p>If you do not submit a parameter the value saved in its member will be submitted. If you do provide a parameter it will be used instead, without altering the member.</p> </dd>
</dl>
<p>Data descriptors defined here:</p>
<dl> 
<dt>message</dt> 
<dd>Some kind of description of what's going on and why this Notification was generated.</dd> 
<dt>severity</dt> 
<dd>The severity of this notification. Assign or compare to <i>NOTIF_FAILURE</i>, <i>NOTIF_WARNING</i> or <i>NOTIF_OKAY</i>.</dd> 
<dt>meta</dt> 
<dd>These are the meta data for the Notification object. It has to be a dictionary of numbers, strings or bools. All keys must be strings. <i>int</i> and <i>long</i> objects will be dispatched as signed integers unless they are between 2**63 and 2**64-1, which will result in a unsigned integer. One of these storage classes can be forced by using the classes <b>collectd.Signed</b> and <b>collectd.Unsigned</b>. A meta object received by a notification callback will always contain <b>Signed</b> or <b>Unsigned</b> objects.</dd>
</dl> <h2>FUNCTIONS</h2>
<p>The following functions provide the C-interface to Python-modules.</p>
<dl> 
<dt><b>register_*</b>(<i>callback</i>[, <i>data</i>][, <i>name</i>]) -&gt; identifier</dt> 
<dd>There are eight different register functions to get callback for eight different events. With one exception all of them are called as shown above.</dd>
</dl> <ul> <li><i>callback</i> is a callable object that will be called every time the event is triggered.</li> <li><i>data</i> is an optional object that will be passed back to the callback function every time it is called. If you omit this parameter no object is passed back to your callback, not even None.</li> <li><i>name</i> is an optional identifier for this callback. The default name is <b>python</b>.<i>module</i>. <i>module</i> is taken from the <b>__module__</b> attribute of your callback function. Every callback needs a unique identifier, so if you want to register the same callback multiple times in the same module you need to specify a name here. Otherwise it's safe to ignore this parameter.</li> <li><i>identifier</i> is the full identifier assigned to this callback.</li>
</ul> <p>These functions are called in the various stages of the daemon (see the section &quot;WRITING YOUR OWN PLUGINS&quot; above) and are passed the following arguments:</p>
<dl> 
<dt>register_config</dt> 
<dd>The only argument passed is a <i>Config</i> object. See above for the layout of this data type. Note that you cannot receive the whole config files this way, only <b>Module</b> blocks inside the Python configuration block. Additionally you will only receive blocks where your callback identifier matches <b>python.</b><i>blockname</i>.</dd> 
<dt>register_init</dt> 
<dd>The callback will be called without arguments.</dd> 
<dt>register_read(callback[, interval][, data][, name]) -&gt; <i>identifier</i></dt> 
<dd>This function takes an additional parameter: <i>interval</i>. It specifies the time between calls to the callback function. <p>The callback will be called without arguments.</p> </dd> 
<dt>register_shutdown</dt> 
<dd>The callback will be called without arguments.</dd> 
<dt>register_write</dt> 
<dd>The callback function will be called with one argument passed, which will be a <i>Values</i> object. For the layout of <i>Values</i> see above. If this callback function throws an exception the next call will be delayed by an increasing interval.</dd> 
<dt>register_flush</dt> 
<dd>Like <b>register_config</b> is important for this callback because it determines what flush requests the plugin will receive. <p>The arguments passed are <i>timeout</i> and <i>identifier</i>. <i>timeout</i> indicates that only data older than <i>timeout</i> seconds is to be flushed. <i>identifier</i> specifies which values are to be flushed.</p> </dd> 
<dt>register_log</dt> 
<dd>The arguments are <i>severity</i> and <i>message</i>. The severity is an integer and small for important messages and high for less important messages. The least important level is <b>LOG_DEBUG</b>, the most important level is <b>LOG_ERR</b>. In between there are (from least to most important): <b>LOG_INFO</b>, <b>LOG_NOTICE</b>, and <b>LOG_WARNING</b>. <i>message</i> is simply a string <b>without</b> a newline at the end. <p>If this callback throws an exception it will <b>not</b> be logged. It will just be printed to <b>sys.stderr</b> which usually means silently ignored.</p> </dd> 
<dt>register_notification</dt> 
<dd>The only argument passed is a <i>Notification</i> object. See above for the layout of this data type.</dd>
</dl> 
<dl> 
<dt><b>unregister_*</b>(<i>identifier</i>) -&gt; None</dt> 
<dd>Removes a callback or data-set from collectd's internal list of callback functions. Every <i>register_*</i> function has an <i>unregister_*</i> function. <i>identifier</i> is either the string that was returned by the register function or a callback function. The identifier will be constructed in the same way as for the register functions.</dd> 
<dt><b>get_dataset</b>(<i>name</i>) -&gt; <i>definition</i></dt> 
<dd>Returns the definition of a dataset specified by <i>name</i>. <i>definition</i> is a list of tuples, each representing one data source. Each tuple has 4 values:</dd>
</dl> <dl> 
<dt>name</dt> 
<dd>A string, the name of the data source.</dd> 
<dt>type</dt> 
<dd>A string that is equal to either of the variables <b>DS_TYPE_COUNTER</b>, <b>DS_TYPE_GAUGE</b>, <b>DS_TYPE_DERIVE</b> or <b>DS_TYPE_ABSOLUTE</b>.</dd> 
<dt>min</dt> 
<dd>A float or None, the minimum value.</dd> 
<dt>max</dt> 
<dd>A float or None, the maximum value.</dd>
</dl> 
<dl> 
<dt><b>flush</b>(<i>plugin[, timeout][, identifier]) -</i> None</dt> 
<dd>Flush one or all plugins. <i>timeout</i> and the specified <i>identifiers</i> are passed on to the registered flush-callbacks. If omitted, the timeout defaults to -1. The identifier defaults to None. If the <b>plugin</b> argument has been specified, only named plugin will be flushed.</dd> 
<dt><b>error</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, <b>debug</b>(<i>message</i>)</dt> 
<dd>Log a message with the specified severity.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Any Python module will start similar to:</p>

<pre>  import collectd
</pre>
<p>A very simple read function might look like:</p>

<pre>  import random
  def read(data=None):
    vl = collectd.Values(type='gauge')
    vl.plugin='python.spam'
    vl.dispatch(values=[random.random() * 100])
</pre>
<p>A very simple write function might look like:</p>

<pre>  def write(vl, data=None):
    for i in vl.values:
      print &quot;%s (%s): %f&quot; % (vl.plugin, vl.type, i)
</pre>
<p>To register those functions with collectd:</p>

<pre>  collectd.register_read(read)
  collectd.register_write(write)
</pre>
<p>See the section &quot;CLASSES&quot; above for a complete documentation of the data types used by the read, write and match functions.</p> <h2>CAVEATS</h2>
<ul> <li>collectd is heavily multi-threaded. Each collectd thread accessing the Python plugin will be mapped to a Python interpreter thread. Any such thread will be created and destroyed transparently and on-the-fly. <p>Hence, any plugin has to be thread-safe if it provides several entry points from collectd (i. e. if it registers more than one callback or if a registered callback may be called more than once in parallel).</p> </li> <li>The Python thread module is initialized just before calling the init callbacks. This means you must not use Python's threading module prior to this point. This includes all config and possibly other callback as well.</li> <li>The python plugin exports the internal API of collectd which is considered unstable and subject to change at any time. We try hard to not break backwards compatibility in the Python API during the life cycle of one major release. However, this cannot be guaranteed at all times. Watch out for warnings dispatched by the python plugin after upgrades.</li>
</ul> <h2>KNOWN BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Not all aspects of the collectd API are accessible from Python. This includes but is not limited to filters.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), <b><a href="/docs/linux/man/5-collectd-perl/">collectd-perl</a></b>(5), <b><a href="/docs/linux/man/5-collectd-exec/">collectd-exec</a></b>(5), <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5), <b><a href="/docs/linux/man/1-python/">python</a></b>(1),</p> <h2>AUTHOR</h2>
<p>The &quot;python plugin&quot; has been written by Sven Trenkel &lt;collectd at semidefinite.de&gt;.</p>
<p>This manpage has been written by Sven Trenkel &lt;collectd at semidefinite.de&gt;. It is based on the <b><a href="/docs/linux/man/5-collectd-perl/">collectd-perl</a></b>(5) manual page by Florian Forster &lt;octo at collectd.org&gt; and Sebastian Harl &lt;sh at tokkee.org&gt;.</p>
