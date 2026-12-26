---
title: "collectd-lua(5)"
name: "collectd-lua"
section: "5"
letter: "c"
url: "/docs/linux/man/5-collectd-lua/"
description: "collectd-lua – Documentation of collectd's \"Lua plugin\""
---

<p>collectd-lua – Documentation of collectd's &quot;Lua plugin&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>  LoadPlugin lua
  # ...
  &lt;Plugin lua&gt;
    BasePath "/path/to/your/lua/scripts"
    Script "script1.lua"
    Script "script2.lua"
  &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Lua plugin&quot; embeds a Lua interpreter into collectd and provides an interface to collectd's plugin system. This makes it possible to write plugins for collectd in Lua. This is a lot more efficient than executing a Lua script every time you want to read a value with the &quot;exec plugin&quot; (see <b><a href="/docs/linux/man/5-collectd-exec/">collectd-exec</a></b>(5)) and provides a lot more functionality, too.</p>
<p>The minimum required Lua version is <i>5.1</i>.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt><b>LoadPlugin</b> <i>Lua</i></dt> 
<dd>Loads the Lua plugin.</dd> 
<dt><b>BasePath</b> <i>Name</i></dt> 
<dd>The directory the &quot;Lua plugin&quot; looks in to find script <b>Script</b>. If set, this is also prepended to <b>package.path</b>.</dd> 
<dt><b>Script</b> <i>Name</i></dt> 
<dd>The script the &quot;Lua plugin&quot; is going to run. If <b>BasePath</b> is not specified, this needs to be an absolute path.</dd>
</dl> <h2>WRITING YOUR OWN PLUGINS</h2>
<p>Writing your own plugins is quite simple. collectd manages plugins by means of <b>dispatch functions</b> which call the appropriate <b>callback functions</b> registered by the plugins. Any plugin basically consists of the implementation of these callback functions and initializing code which registers the functions with collectd. See the section &quot;EXAMPLES&quot; below for a really basic example. The following types of <b>callback functions</b> are implemented in the Lua plugin (all of them are optional):</p>
<dl> 
<dt>read functions</dt> 
<dd>These are used to collect the actual data. It is called once per interval (see the <b>Interval</b> configuration option of collectd). Usually it will call <b>collectd.dispatch_values</b> to dispatch the values to collectd which will pass them on to all registered <b>write functions</b>. If this function does not return 0, interval between its calls will grow until function returns 0 again. See the <b>MaxReadInterval</b> configuration option of collectd.</dd> 
<dt>write functions</dt> 
<dd>These are used to write the dispatched values. They are called once for every value that was dispatched by any plugin.</dd>
</dl> <h2>FUNCTIONS</h2>
<p>The following functions are provided to Lua modules:</p>
<dl> 
<dt>register_read(callback)</dt> 
<dd>Function to register read callbacks. The callback will be called without arguments. If this callback function does not return 0 the next call will be delayed by an increasing interval.</dd> 
<dt>register_write(callback)</dt> 
<dd>Function to register write callbacks. The callback function will be called with one argument passed, which will be a table of values. If this callback function does not return 0 next call will be delayed by an increasing interval.</dd> 
<dt>log_error, log_warning, log_notice, log_info, log_debug(<i>message</i>)</dt> 
<dd>Log a message with the specified severity.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A very simple read function might look like:</p>
<pre>  function read()
    collectd.log_info(&quot;read function called&quot;)
    t = {
        host = 'localhost',
        plugin = 'myplugin',
        type = 'counter',
        values = {42},
    }
    collectd.dispatch_values(t)
    return 0
  end
</pre>
<p>A very simple write function might look like:</p>

<pre>  function write(vl)
    for i = 1, #vl.values do
      collectd.log_info(vl.host .. '.' .. vl.plugin .. '.' .. vl.type .. ' ' .. vl.values[i])
    end
    return 0
  end
</pre>
<p>To register those functions with collectd:</p>

<pre>  collectd.register_read(read)     -- pass function as variable
  collectd.register_write(&quot;write&quot;) -- pass by global-scope function name
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), <b><a href="/docs/linux/man/1-lua/">lua</a></b>(1),</p> <h2>AUTHOR</h2>
<p>The &quot;Lua plugin&quot; has been written by Julien Ammous &lt;j.ammous at gmail.com&gt;, Florian Forster &lt;octo at collectd.org&gt; and Ruben Kerkhof &lt;ruben at rubenkerkhof.com&gt;.</p>
<p>This manpage has been written by Ruben Kerkhof &lt;ruben at rubenkerkhof.com&gt;. It is based on the <b><a href="/docs/linux/man/5-collectd-perl/">collectd-perl</a></b>(5) manual page by Florian Forster &lt;octo at collectd.org&gt; and Sebastian Harl &lt;sh at tokkee.org&gt;.</p>
