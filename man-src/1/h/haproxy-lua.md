---
title: "haproxy-lua(1)"
name: "haproxy-lua"
section: "1"
letter: "h"
url: "/docs/linux/man/1-haproxy-lua/"
description: "haproxy-lua – haproxy-lua Documentation"
---

<p>haproxy-lua – haproxy-lua Documentation</p> <h2>HAPROXY LUA RUNNING CONTEXTS</h2>
<p>The Lua code executed in HAProxy can be processed in 2 main modes. The first one is the <b>initialisation mode</b>, and the second is the <b>runtime mode</b>.</p> <ul> <li>In the <b>initialisation mode</b>, we can perform DNS solves, but we cannot perform socket I/O. In this initialisation mode, HAProxy still blocked during the execution of the Lua program.</li> <li>In the <b>runtime mode</b>, we cannot perform DNS solves, but we can use sockets. The execution of the Lua code is multiplexed with the requests processing, so the Lua code seems to be run in blocking, but it is not the case.</li>
</ul><p>The Lua code is loaded in one or more files. These files contains main code and functions. Lua has 8 execution contexts.</p> <dl> 
<dt>1.</dt> 
<dd>The Lua file <b>body context</b>. It is executed during the load of the Lua file in the HAProxy <i>[global]</i> section with the directive <i>lua-load</i>. It is executed in initialisation mode. This section is use for configuring Lua bindings in HAProxy.</dd> 
<dt>2.</dt> 
<dd>The Lua <b>init context</b>. It is a Lua function executed just after the HAProxy configuration parsing. The execution is in initialisation mode. In this context the HAProxy environment are already initialized. It is useful to check configuration, or initializing socket connections or tasks. These functions are declared in the body context with the Lua function <i>core.register_init()</i>. The prototype of the function is a simple function without return value and without parameters, like this: <i>function fcn()</i>.</dd> 
<dt>3.</dt> 
<dd>The Lua <b>task context</b>. It is a Lua function executed after the start of the HAProxy scheduler, and just after the declaration of the task with the Lua function <i>core.register_task()</i>. This context can be concurrent with the traffic processing. It is executed in runtime mode. The prototype of the function is a simple function without return value and without parameters, like this: <i>function fcn()</i>.</dd> 
<dt>4.</dt> 
<dd>The <b>action context</b>. It is a Lua function conditionally executed. These actions are registered by the Lua directives &quot;<i>core.register_action()</i>&quot;. The prototype of the Lua called function is a function with doesn't returns anything and that take an object of class TXN as entry. <i>function fcn(txn)</i>.</dd> 
<dt>5.</dt> 
<dd>The <b>sample-fetch context</b>. This function takes a TXN object as entry argument and returns a string. These types of function cannot execute any blocking function. They are useful to aggregate some of original HAProxy sample-fetches and return the result. The prototype of the function is <i>function string fcn(txn)</i>. These functions can be registered with the Lua function <i>core.register_fetches()</i>. Each declared sample-fetch is prefixed by the string &quot;lua.&quot;. <p><b>Note:</b></p> </dd>
</dl> <p>It is possible that this function cannot found the required data in the original HAProxy sample-fetches, in this case, it cannot return the result. This case is not yet supported</p><dl> 
<dt>6.</dt> 
<dd>The <b>converter context</b>. It is a Lua function that takes a string as input and returns another string as output. These types of function are stateless, it cannot access to any context. They don't execute any blocking function. The call prototype is <i>function string fcn(string)</i>. This function can be registered with the Lua function <i>core.register_converters()</i>. Each declared converter is prefixed by the string &quot;lua.&quot;.</dd> 
<dt>7.</dt> 
<dd>The <b>filter context</b>: It is a Lua object based on a class defining filter callback functions. Lua filters are registered using <i>core.register_filter()</i>. Each declared filter is prefixed by the string &quot;lua.&quot;.</dd> 
<dt>8.</dt> 
<dd>The <b>event context</b>: Inside a function that handles events subscribed through <i>core.event_sub()</i> or <i>Server.event_sub()</i>.</dd>
</dl><h2>HAPROXY LUA HELLO WORLD</h2>
<p>HAProxy configuration file (<i>hello_world.conf</i>):</p> 
<pre>global
   lua-load hello_world.lua
listen proxy
   bind 127.0.0.1:10001
   tcp-request inspect-delay 1s
   tcp-request content use-service lua.hello_world
</pre>
<p>HAProxy Lua file (<i>hello_world.lua</i>):</p> 
<pre>core.register_service(&quot;hello_world&quot;, &quot;tcp&quot;, function(applet)
   applet:send(&quot;hello world\n&quot;)
end)
</pre>
<p>How to start HAProxy for testing this configuration:</p> 
<pre>./haproxy -f hello_world.conf
</pre>
<p>On other terminal, you can test with telnet:</p> 
<pre>#:~ telnet 127.0.0.1 10001
hello world
</pre>
<h2>USAGE OF LOAD PARAMETERS</h2>
<p>HAProxy lua-load(-per-thread) directives allow a list of parameters after the lua file name. These parameters are accessible through an array of args using this code <i>local args = table.pack(...)</i> in the body of loaded file.</p>
<p>Below, a new version of the hello world using load parameters</p>
<p>HAProxy configuration file (<i>hello_world.conf</i>):</p> 
<pre>global
   lua-load hello_world.lua &quot;this is not an hello world&quot;
listen proxy
   bind 127.0.0.1:10001
   tcp-request inspect-delay 1s
   tcp-request content use-service lua.hello_world
</pre>
<p>HAProxy Lua file (<i>hello_world.lua</i>):</p> 
<pre>local args = table.pack(...)
core.register_service(&quot;hello_world&quot;, &quot;tcp&quot;, function(applet)
   applet:send(args[1] .. &quot;\n&quot;)
end)
</pre>
<dl> 
<dt><b>class core()</b></dt> 
<dd>The &quot;core&quot; class contains all the HAProxy core functions. These function are useful for the controlling of the execution flow, registering hooks, manipulating global maps or ACL, ... <p>&quot;core&quot; class is basically provided with HAProxy. No <i>require</i> line is required to uses these function.</p> <p>The &quot;core&quot; class is static, it is not possible to create a new object of this type.</p> </dd>
</dl><dl> 
<dt><b>core.silent</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<p>This attribute is an integer, it contains the value -1. It is a special value used to disable logging.</p><dl> 
<dt><b>core.emerg</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<p>This attribute is an integer, it contains the value of the loglevel &quot;emergency&quot; (0).</p><dl> 
<dt><b>core.alert</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<p>This attribute is an integer, it contains the value of the loglevel &quot;alert&quot; (1).</p><dl> 
<dt><b>core.crit</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<p>This attribute is an integer, it contains the value of the loglevel &quot;critical&quot; (2).</p><dl> 
<dt><b>core.err</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<p>This attribute is an integer, it contains the value of the loglevel &quot;error&quot; (3).</p><dl> 
<dt><b>core.warning</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<p>This attribute is an integer, it contains the value of the loglevel &quot;warning&quot; (4).</p><dl> 
<dt><b>core.notice</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<p>This attribute is an integer, it contains the value of the loglevel &quot;notice&quot; (5).</p><dl> 
<dt><b>core.info</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<p>This attribute is an integer, it contains the value of the loglevel &quot;info&quot; (6).</p><dl> 
<dt><b>core.debug</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<p>This attribute is an integer, it contains the value of the loglevel &quot;debug&quot; (7).</p><dl> 
<dt><b>core.proxies</b></dt> 
<dd><b>context</b>: init, task, action, sample-fetch, converter <p>This attribute is a table of declared proxies (frontend and backends). Each proxy give an access to his list of listeners and servers. The table is indexed by proxy name, and each entry is of type Proxy class.</p> <p><b>Warning:</b></p> </dd>
</dl> <p>if you declared a frontend and backend with the same name, only one of them will be listed.</p>
<dl> 
<dt><b>See</b></dt> 
<dd><b>core.backends</b></dd> 
<dt><b>See</b></dt> 
<dd><b>core.frontends</b></dd>
</dl>
<dl> 
<dt><b>core.backends</b></dt> 
<dd><b>context</b>: init, task, action, sample-fetch, converter <p>This attribute is a table of declared proxies with backend capability. Each proxy give an access to his list of listeners and servers. The table is indexed by the backend name, and each entry is of type Proxy class.</p> </dd>
</dl> <dl> 
<dt><b>See</b></dt> 
<dd><b>core.proxies</b></dd> 
<dt><b>See</b></dt> 
<dd><b>core.frontends</b></dd>
</dl>
<dl> 
<dt><b>core.frontends</b></dt> 
<dd><b>context</b>: init, task, action, sample-fetch, converter <p>This attribute is a table of declared proxies with frontend capability. Each proxy give an access to his list of listeners and servers. The table is indexed by the frontend name, and each entry is of type Proxy class.</p> </dd>
</dl> <dl> 
<dt><b>See</b></dt> 
<dd><b>core.proxies</b></dd> 
<dt><b>See</b></dt> 
<dd><b>core.backends</b></dd>
</dl>
<dl> 
<dt><b>core.thread</b></dt> 
<dd><b>context</b>: task, action, sample-fetch, converter, applet <p>This variable contains the executing thread number starting at 1. 0 is a special case for the common lua context. So, if thread is 0, Lua scope is shared by all threads, otherwise the scope is dedicated to a single thread. A program which needs to execute some parts exactly once regardless of the number of threads can check that core.thread is 0 or 1.</p> </dd>
</dl><dl> 
<dt><b>core.log(loglevel, msg)</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter <p>This function sends a log. The log is sent, according with the HAProxy configuration file, to the loggers relevant to the current context and/or to stderr if it is allowed.</p> <p>The exact behaviour depends on tune.lua.log.loggers and tune.lua.log.stderr.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>loglevel</b> (<b>integer</b>) -- Is the log level associated with the message. It is a number between 0 and 7.</li> <li><b>msg</b> (<b>string</b>) -- The log content.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>core.emerg</b>, <b>core.alert</b>, <b>core.crit</b>, <b>core.err</b>, <b>core.warning</b>, <b>core.notice</b>, <b>core.info</b>, <b>core.debug</b> (log level definitions)</dd> 
<dt><b>See</b></dt> 
<dd><b>core.Debug()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>core.Info()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>core.Warning()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>core.Alert()</b></dd>
</dl>
<dl> 
<dt><b>core.Debug(msg)</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>msg</b> (<b>string</b>) -- The log content.</dd>
</dl>
<dl> 
<dt><b>See</b></dt> 
<dd><b>core.log()</b></dd>
</dl>
<p>Does the same job than:</p>
<pre>function Debug(msg)
  core.log(core.debug, msg)
end
</pre>
<dl> 
<dt><b>core.Info(msg)</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>msg</b> (<b>string</b>) -- The log content.</dd>
</dl>
<dl> 
<dt><b>See</b></dt> 
<dd><b>core.log()</b></dd>
</dl>

<pre>function Info(msg)
  core.log(core.info, msg)
end
</pre>
<dl> 
<dt><b>core.Warning(msg)</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>msg</b> (<b>string</b>) -- The log content.</dd>
</dl>
<dl> 
<dt><b>See</b></dt> 
<dd><b>core.log()</b></dd>
</dl>

<pre>function Warning(msg)
  core.log(core.warning, msg)
end
</pre>
<dl> 
<dt><b>core.Alert(msg)</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>msg</b> (<b>string</b>) -- The log content.</dd>
</dl>
<dl> 
<dt><b>See</b></dt> 
<dd><b>core.log()</b></dd>
</dl>

<pre>function Alert(msg)
  core.log(core.alert, msg)
end
</pre>
<dl> 
<dt><b>core.get_patref(name)</b></dt> 
<dd><b>context</b>: init, task, action, sample-fetch, converter <p>Find the pattern object <i>name</i> used by HAProxy. It corresponds to the generic pattern reference used to handle both ACL ands Maps.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b> (<b>string</b>) -- reference name</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A Patref class object.</dd>
</dl>
<dl> 
<dt><b>core.add_acl(name, key)</b></dt> 
<dd><b>LEGACY</b> <p><b>context</b>: init, task, action, sample-fetch, converter</p> <p>Add the ACL <i>key</i> in the ACLs list referenced by <i>name</i>.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name that reference the ACL entries.</li> <li><b>key</b> (<b>string</b>) -- the key which will be added.</li>
</ul>
<p><b>Note:</b></p> <p>This function is not optimal due to systematic Map reference lookup. It is recommended to use <b>Patref.add()</b> instead.</p><dl> 
<dt><b>core.del_acl(name, key)</b></dt> 
<dd><b>LEGACY</b> <p><b>context</b>: init, task, action, sample-fetch, converter</p> <p>Delete the ACL entry referenced by the key <i>key</i> in the list of ACLs referenced by <i>name</i>.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name that reference the ACL entries.</li> <li><b>key</b> (<b>string</b>) -- the key which will be deleted.</li>
</ul>
<p><b>Note:</b></p> <p>This function is not optimal due to systematic Map reference lookup. It is recommended to use <b>Patref.del()</b> instead.</p><dl> 
<dt><b>core.del_map(name, key)</b></dt> 
<dd><b>LEGACY</b> <p><b>context</b>: init, task, action, sample-fetch, converter</p> <p>Delete the map entry indexed with the specified key in the list of maps referenced by his name.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name that reference the map entries.</li> <li><b>key</b> (<b>string</b>) -- the key which will be deleted.</li>
</ul>
<p><b>Note:</b></p> <p>This function is not optimal due to systematic Map reference lookup. It is recommended to use <b>Patref.del()</b> instead.</p><dl> 
<dt><b>core.get_info()</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter <p>Returns HAProxy core information. We can find information like the uptime, the pid, memory pool usage, tasks number, ...</p> <p>This information is also returned by the management socket via the command &quot;show info&quot;. See the management socket documentation for more information about the content of these variables.</p> </dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>an array of values.</dd>
</dl>
<dl> 
<dt><b>core.get_var()</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter <p>Returns data stored in the variable &lt;var&gt; converter in Lua type. This is limited to &quot;proc.&quot; scoped variables.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>var</b> (<b>string</b>) -- The variable name in &quot;proc.&quot; scope according with the HAProxy variable syntax.</dd>
</dl>
<dl> 
<dt><b>core.now()</b></dt> 
<dd><b>context</b>: body, init, task, action <p>This function returns the current time. The time returned is fixed by the HAProxy core and assures than the hour will be monotonic and that the system call 'gettimeofday' will not be called too. The time is refreshed between each Lua execution or resume, so two consecutive call to the function &quot;now&quot; will probably returns the same result.</p> </dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>a table which contains two entries &quot;sec&quot; and &quot;usec&quot;. &quot;sec&quot; contains the current at the epoch format, and &quot;usec&quot; contains the current microseconds.</dd>
</dl>
<dl> 
<dt><b>core.http_date(date)</b></dt> 
<dd><b>context</b>: body, init, task, action <p>This function take a string representing http date, and returns an integer containing the corresponding date with a epoch format. A valid http date me respect the format IMF, RFC850 or ASCTIME.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>date</b> (<b>string</b>) -- a date http-date formatted</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>integer containing epoch date</dd> 
<dt><b>See</b></dt> 
<dd><b>core.imf_date()</b>.</dd> 
<dt><b>See</b></dt> 
<dd><b>core.rfc850_date()</b>.</dd> 
<dt><b>See</b></dt> 
<dd><b>core.asctime_date()</b>.</dd> 
<dt><b>See</b></dt> 
<dd>&lt;https://tools.ietf.org/html/rfc7231#section-7.1.1.1&gt;</dd>
</dl>
<dl> 
<dt><b>core.imf_date(date)</b></dt> 
<dd><b>context</b>: body, init, task, action <p>This function take a string representing IMF date, and returns an integer containing the corresponding date with a epoch format.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>date</b> (<b>string</b>) -- a date IMF formatted</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>integer containing epoch date</dd> 
<dt><b>See</b></dt> 
<dd>&lt;https://tools.ietf.org/html/rfc7231#section-7.1.1.1&gt;</dd>
</dl>
<p>The IMF format is like this:</p>
<pre>Sun, 06 Nov 1994 08:49:37 GMT
</pre>
<dl> 
<dt><b>core.rfc850_date(date)</b></dt> 
<dd><b>context</b>: body, init, task, action <p>This function take a string representing RFC850 date, and returns an integer containing the corresponding date with a epoch format.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>date</b> (<b>string</b>) -- a date RFC859 formatted</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>integer containing epoch date</dd> 
<dt><b>See</b></dt> 
<dd>&lt;https://tools.ietf.org/html/rfc7231#section-7.1.1.1&gt;</dd>
</dl>
<p>The RFC850 format is like this:</p>
<pre>Sunday, 06-Nov-94 08:49:37 GMT
</pre>
<dl> 
<dt><b>core.asctime_date(date)</b></dt> 
<dd><b>context</b>: body, init, task, action <p>This function take a string representing ASCTIME date, and returns an integer containing the corresponding date with a epoch format.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>date</b> (<b>string</b>) -- a date ASCTIME formatted</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>integer containing epoch date</dd> 
<dt><b>See</b></dt> 
<dd>&lt;https://tools.ietf.org/html/rfc7231#section-7.1.1.1&gt;</dd>
</dl>
<p>The ASCTIME format is like this:</p>
<pre>Sun Nov  6 08:49:37 1994
</pre>
<dl> 
<dt><b>core.msleep(milliseconds)</b></dt> 
<dd><b>context</b>: task, action <p>The <i>core.msleep()</i> stops the Lua execution between specified milliseconds.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>milliseconds</b> (<b>integer</b>) -- the required milliseconds.</dd>
</dl>
<dl> 
<dt><b>core.register_action(name, actions, func[, nb_args])</b></dt> 
<dd><b>context</b>: body <p>Register a Lua function executed as action. All the registered action can be used in HAProxy with the prefix &quot;lua.&quot;. An action gets a TXN object class as input.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- is the name of the action.</li> <li><b>actions</b> (<b>table</b>) -- is a table of string describing the HAProxy actions facilities where to expose the new action. Expected facilities are: 'tcp-req', 'tcp-res', 'http-req', 'http-res', 'http-after-res'.</li> <li><b>func</b> (<b>function</b>) -- is the Lua function called to work as an action.</li> <li><b>nb_args</b> (<b>integer</b>) -- is the expected number of argument for the action. By default the value is 0.</li>
</ul>
<p>The prototype of the Lua function used as argument is:</p>
<pre>function(txn [, arg1 [, arg2]])
</pre>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>txn</b> (TXN class): this is a TXN object used for manipulating the</dt> 
<dd>current request or TCP stream.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>argX</b>: this is argument provided through the HAProxy configuration file.</dd>
</dl>
<p>Here, an example of action registration. The action just send an 'Hello world' in the logs.</p>

<pre>core.register_action(&quot;hello-world&quot;, { &quot;tcp-req&quot;, &quot;http-req&quot; }, function(txn)
   txn:Info(&quot;Hello world&quot;)
end)
</pre>
<p>This example code is used in HAProxy configuration like this:</p>
<pre>frontend tcp_frt
  mode tcp
  tcp-request content lua.hello-world
frontend http_frt
  mode http
  http-request lua.hello-world
</pre>
<p>A second example using arguments</p>
<pre>function hello_world(txn, arg)
   txn:Info(&quot;Hello world for &quot; .. arg)
end
core.register_action(&quot;hello-world&quot;, { &quot;tcp-req&quot;, &quot;http-req&quot; }, hello_world, 2)
</pre>
<p>This example code is used in HAProxy configuration like this:</p>
<pre>frontend tcp_frt
  mode tcp
  tcp-request content lua.hello-world everybody
</pre>
<dl> 
<dt><b>core.register_converters(name, func)</b></dt> 
<dd><b>context</b>: body <p>Register a Lua function executed as converter. All the registered converters can be used in HAProxy with the prefix &quot;lua.&quot;. A converter gets a string as input and returns a string as output. The registered function can take up to 9 values as parameter. All the values are strings.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- is the name of the converter.</li> <li><b>func</b> (<b>function</b>) -- is the Lua function called to work as converter.</li>
</ul>
<p>The prototype of the Lua function used as argument is:</p>
<pre>function(str, [p1 [, p2 [, ... [, p5]]]])
</pre>
<ul> <li><b>str</b> (<i>string</i>): this is the input value automatically converted in string.</li> <li><b>p1</b> .. <b>p5</b> (<i>string</i>): this is a list of string arguments declared in the HAProxy configuration file. The number of arguments doesn't exceed 5. The order and the nature of these is conventionally chosen by the developer.</li>
</ul>
<dl> 
<dt><b>core.register_fetches(name, func)</b></dt> 
<dd><b>context</b>: body <p>Register a Lua function executed as sample fetch. All the registered sample fetch can be used in HAProxy with the prefix &quot;lua.&quot;. A Lua sample fetch returns a string as output. The registered function can take up to 9 values as parameter. All the values are strings.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- is the name of the sample fetch.</li> <li><b>func</b> (<b>function</b>) -- is the Lua function called to work as sample fetch.</li>
</ul>
<p>The prototype of the Lua function used as argument is:</p>
<pre>string function(txn, [p1 [, p2 [, ... [, p5]]]])
</pre>
<ul> <li><b>txn</b> (TXN class): this is the txn object associated with the current request.</li> <li><b>p1</b> .. <b>p5</b> (<i>string</i>): this is a list of string arguments declared in the HAProxy configuration file. The number of arguments doesn't exceed 5. The order and the nature of these is conventionally chosen by the developer.</li> <li><b>Returns</b>: A string containing some data, or nil if the value cannot be returned now.</li>
</ul>
<p>lua example code:</p>

<pre>core.register_fetches(&quot;hello&quot;, function(txn)
    return &quot;hello&quot;
end)
</pre>
<p>HAProxy example configuration:</p>
<pre>frontend example
   http-request redirect location /%[lua.hello]
</pre>
<dl> 
<dt><b>core.register_filter(name, Flt, func)</b></dt> 
<dd><b>context</b>: body <p>Register a Lua function used to declare a filter. All the registered filters can by used in HAProxy with the prefix &quot;lua.&quot;.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- is the name of the filter.</li> <li><b>Flt</b> (<b>table</b>) -- is a Lua class containing the filter definition (id, flags, callbacks).</li> <li><b>func</b> (<b>function</b>) -- is the Lua function called to create the Lua filter.</li>
</ul>
<p>The prototype of the Lua function used as argument is:</p>
<pre>function(flt, args)
</pre>
<ul> <li><b>flt</b> : Is a filter object based on the class provided in <b>core.register_filter()</b> function.</li> <li><b>args</b>: Is a table of strings containing all arguments provided through the HAProxy configuration file, on the filter line.</li>
</ul>
<p>It must return the filter to use or nil to ignore it. Here, an example of filter registration.</p>

<pre>core.register_filter(&quot;my-filter&quot;, MyFilter, function(flt, args)
   flt.args = args -- Save arguments
   return flt
end)
</pre>
<p>This example code is used in HAProxy configuration like this:</p>
<pre>frontend http
  mode http
  filter lua.my-filter arg1 arg2 arg3
</pre>
<dl> 
<dt><b>see</b></dt> 
<dd><b>Filter</b></dd>
</dl>
<dl> 
<dt><b>core.register_service(name, mode, func)</b></dt> 
<dd><b>context</b>: body <p>Register a Lua function executed as a service. All the registered services can be used in HAProxy with the prefix &quot;lua.&quot;. A service gets an object class as input according with the required mode.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- is the name of the service.</li> <li><b>mode</b> (<b>string</b>) -- is string describing the required mode. Only 'tcp' or 'http' are allowed.</li> <li><b>func</b> (<b>function</b>) -- is the Lua function called to work as service.</li>
</ul>
<p>The prototype of the Lua function used as argument is:</p>
<pre>function(applet)
</pre>
<dl> 
<dt>•</dt> 
<dd><b>applet</b> <i>applet</i> will be a AppletTCP class or a AppletHTTP class. It depends the type of registered applet. An applet registered with the 'http' value for the <i>mode</i> parameter will gets a AppletHTTP class. If the <i>mode</i> value is 'tcp', the applet will gets a AppletTCP class.</dd>
</dl>
<p><b>Warning:</b></p> <p>Applets of type 'http' cannot be called from 'tcp-<i>' rulesets. Only the</i> <i>'http-</i>' rulesets are authorized, this means that is not possible to call a HTTP applet from a proxy in tcp mode. Applets of type 'tcp' can be called from anywhere.</p><p>Here, an example of service registration. The service just send an 'Hello world' as an http response.</p>

<pre>core.register_service(&quot;hello-world&quot;, &quot;http&quot;, function(applet)
   local response = &quot;Hello World !&quot;
   applet:set_status(200)
   applet:add_header(&quot;content-length&quot;, string.len(response))
   applet:add_header(&quot;content-type&quot;, &quot;text/plain&quot;)
   applet:start_response()
   applet:send(response)
end)
</pre>
<p>This example code is used in HAProxy configuration like this:</p>
<pre>frontend example
   http-request use-service lua.hello-world
</pre>
<dl> 
<dt><b>core.register_init(func)</b></dt> 
<dd><b>context</b>: body <p>Register a function executed after the configuration parsing. This is useful to check any parameters.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>func</b> (<b>function</b>) -- is the Lua function called to work as initializer.</dd>
</dl>
<p>The prototype of the Lua function used as argument is:</p>
<pre>function()
</pre>
<p>It takes no input, and no output is expected.</p><dl> 
<dt><b>core.register_task(func[, arg1[, arg2[, ...[, arg4]]]])</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter, event <p>Register and start independent task. The task is started when the HAProxy main scheduler starts. For example this type of tasks can be executed to perform complex health checks.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>func</b> (<b>function</b>) -- is the Lua function called to work as an async task.</dd>
</dl>
<p>Up to 4 optional arguments (all types supported) may be passed to the function. (They will be passed as-is to the task function)</p>
<p>The prototype of the Lua function used as argument is:</p>
<pre>function([arg1[, arg2[, ...[, arg4]]]])
</pre>
<p>It takes up to 4 optional arguments (provided when registering), and no output is expected.</p><p>See also <b>core.queue()</b> to dynamically pass data between main context and tasks or even between tasks.</p>
<dl> 
<dt><b>core.register_cli([path], usage, func)</b></dt> 
<dd><b>context</b>: body <p>Register a custom cli that will be available from haproxy stats socket.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>array</b>) -- is the sequence of word for which the cli execute the Lua binding.</li> <li><b>usage</b> (<b>string</b>) -- is the usage message displayed in the help.</li> <li><b>func</b> (<b>function</b>) -- is the Lua function called to handle the CLI commands.</li>
</ul>
<p>The prototype of the Lua function used as argument is:</p>
<pre>function(AppletTCP, [arg1, [arg2, [...]]])
</pre>
<p>I/O are managed with the AppletTCP class object. Args are given as parameter. The args embed the registered path. If the path is declared like this:</p>
<pre>core.register_cli({&quot;show&quot;, &quot;ssl&quot;, &quot;stats&quot;}, &quot;Display SSL stats..&quot;, function(applet, arg1, arg2, arg3, arg4, arg5)
     end)
</pre>
<p>And we execute this in the prompt:</p>
<pre>&gt; prompt
&gt; show ssl stats all
</pre>
<p>Then, arg1, arg2 and arg3 will contains respectively &quot;show&quot;, &quot;ssl&quot; and &quot;stats&quot;. arg4 will contain &quot;all&quot;. arg5 contains nil.</p><dl> 
<dt><b>core.set_nice(nice)</b></dt> 
<dd><b>context</b>: task, action, sample-fetch, converter <p>Change the nice of the current task or current session.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>nice</b> (<b>integer</b>) -- the nice value, it must be between -1024 and 1024.</dd>
</dl>
<dl> 
<dt><b>core.set_map(name, key, value)</b></dt> 
<dd><b>LEGACY</b> <p><b>context</b>: init, task, action, sample-fetch, converter</p> <p>Set the value <i>value</i> associated to the key <i>key</i> in the map referenced by <i>name</i>.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the Map reference</li> <li><b>key</b> (<b>string</b>) -- the key to set or replace</li> <li><b>value</b> (<b>string</b>) -- the associated value</li>
</ul>
<p><b>Note:</b></p> <p>This function is not optimal due to systematic Map reference lookup. It is recommended to use <b>Patref.set()</b> instead.</p><dl> 
<dt><b>core.sleep(int seconds)</b></dt> 
<dd><b>context</b>: task, action <p>The <i>core.sleep()</i> functions stop the Lua execution between specified seconds.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>seconds</b> (<b>integer</b>) -- the required seconds.</dd>
</dl>
<dl> 
<dt><b>core.tcp()</b></dt> 
<dd><b>context</b>: task, action <p>This function returns a new object of a <i>socket</i> class.</p> </dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A Socket class object.</dd>
</dl>
<dl> 
<dt><b>core.httpclient()</b></dt> 
<dd><b>context</b>: task, action <p>This function returns a new object of a <i>httpclient</i> class. An <i>httpclient</i> object must be used to process one and only one request. It must never be reused to process several requests.</p> </dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A HTTPClient class object.</dd>
</dl>
<dl> 
<dt><b>core.concat()</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter <p>This function returns a new concat object.</p> </dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A Concat class object.</dd>
</dl>
<dl> 
<dt><b>core.queue()</b></dt> 
<dd><b>context</b>: body, init, task, event, action, sample-fetch, converter <p>This function returns a new queue object.</p> </dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A Queue class object.</dd>
</dl>
<dl> 
<dt><b>core.done(data)</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>any</b>) -- Return some data for the caller. It is useful with sample-fetches and sample-converters.</dd>
</dl>
<p>Immediately stops the current Lua execution and returns to the caller which may be a sample fetch, a converter or an action and returns the specified value (ignored for actions and init). It is used when the LUA process finishes its work and wants to give back the control to HAProxy without executing the remaining code. It can be seen as a multi-level &quot;return&quot;.</p><dl> 
<dt><b>core.wait([milliseconds])</b></dt> 
<dd><b>context</b>: task, action <p>Give back the hand at the HAProxy scheduler. Unlike <b>core.yield()</b> the task will not be woken up automatically to resume as fast as possible. Instead, it will wait for an event to wake the task. If milliseconds argument is provided then the Lua execution will be automatically resumed passed this delay even if no event caused the task to wake itself up.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>milliseconds</b> (<b>integer</b>) -- automatic wakeup passed this delay. (optional)</dd>
</dl>
<dl> 
<dt><b>core.yield()</b></dt> 
<dd><b>context</b>: task, action <p>Give back the hand at the HAProxy scheduler. It is used when the LUA processing consumes a lot of processing time. Lua execution will be resumed automatically (automatic reschedule).</p> </dd>
</dl><dl> 
<dt><b>core.parse_addr(address)</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>network</b> -- is a string describing an ipv4 or ipv6 address and optionally its network length, like this: &quot;127.0.0.1/8&quot; or &quot;aaaa::1234/32&quot;.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a userdata containing network or nil if an error occurs.</dd>
</dl>
<p>Parse ipv4 or ipv6 addresses and its facultative associated network.</p><dl> 
<dt><b>core.match_addr(addr1, addr2)</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>addr1</b> -- is an address created with &quot;core.parse_addr&quot;.</li> <li><b>addr2</b> -- is an address created with &quot;core.parse_addr&quot;.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>boolean, true if the network of the addresses match, else returns false.</dd>
</dl>
<p>Match two networks. For example &quot;127.0.0.1/32&quot; matches &quot;127.0.0.0/8&quot;. The order of network is not important.</p><dl> 
<dt><b>core.tokenize(str, separators[, noblank])</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter <p>This function is useful for tokenizing an entry, or splitting some messages. :param string str: The string which will be split. :param string separators: A string containing a list of separators. :param boolean noblank: Ignore empty entries. :returns: an array of string.</p> <p>For example:</p> </dd>
</dl>
<pre>local array = core.tokenize(&quot;This function is useful, for tokenizing an entry.&quot;, &quot;., &quot;, true)
print_r(array)
</pre>
<p>Returns this array:</p>
<pre>(table) table: 0x21c01e0 [
    1: (string) &quot;This&quot;
    2: (string) &quot;function&quot;
    3: (string) &quot;is&quot;
    4: (string) &quot;useful&quot;
    5: (string) &quot;for&quot;
    6: (string) &quot;tokenizing&quot;
    7: (string) &quot;an&quot;
    8: (string) &quot;entry&quot;
]
</pre>
<dl> 
<dt><b>core.event_sub(event_types, func)</b></dt> 
<dd><b>context</b>: body, init, task, action, sample-fetch, converter <p>Register a function that will be called on specific system events.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>event_types</b> (<b>array</b>) -- array of string containing the event types you want to subscribe to</li> <li><b>func</b> (<b>function</b>) -- is the Lua function called when one of the subscribed events occur.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A EventSub class object.</dd> 
<dt><b>See</b></dt> 
<dd><b>Server.event_sub()</b>.</dd>
</dl>
<p>List of available event types :</p> <p><b>SERVER</b> Family:</p> <ul> <li><b>SERVER_ADD</b>: when a server is added</li> <li><b>SERVER_DEL</b>: when a server is removed</li> <li><b>SERVER_DOWN</b>: when a server state goes from UP to DOWN</li> <li><b>SERVER_UP</b>: when a server state goes from DOWN to UP</li> <li><b>SERVER_STATE</b>: when a server state changes</li> <li><b>SERVER_ADMIN</b>: when a server administrative state changes</li> <li><b>SERVER_CHECK</b>: when a server's check status change is reported. Be careful when subscribing to this type since many events might be generated.</li>
</ul>
<p><b>Note:</b></p> <p>Use <b>SERVER</b> in <b>event_types</b> to subscribe to all server events types at once. Note that this should only be used for testing purposes since a single event source could result in multiple events types being generated. (e.g.: SERVER_STATE will always be generated for each SERVER_DOWN or SERVER_UP)</p><p>The prototype of the Lua function used as argument is:</p>
<pre>function(event, event_data, sub, when)
</pre>
<ul> <li><b>event</b> (<i>string</i>): the event type (one of the <b>event_types</b> specified when subscribing)</li> <li><b>event_data</b>: specific to each event family (For <b>SERVER</b> family, a ServerEvent class object)</li> <li><b>sub</b>: class to manage the subscription from within the event (a EventSub class object)</li> <li><b>when</b>: timestamp corresponding to the date when the event was generated. It is an integer representing the number of seconds elapsed since Epoch. It may be provided as optional argument to <i>os.date()</i> lua function to convert it to a string according to a given format string.</li>
</ul>
<p><b>Warning:</b></p> <p>The callback function will only be scheduled on the very same thread that performed the subscription.</p><p>Moreover, each thread treats events sequentially. It means that if you have, let's say SERVER_UP followed by a SERVER_DOWN in a short timelapse, then the cb function will first be called with SERVER_UP, and once it's done handling the event, the cb function will be called again with SERVER_DOWN.</p>
<p>This is to ensure event consistency when it comes to logging / triggering logic from lua.</p>
<p>Your lua cb function may yield if needed, but you're pleased to process the event as fast as possible to prevent the event queue from growing up, depending on the event flow that is expected for the given subscription.</p>
<p>To prevent abuses, if the event queue for the current subscription goes over a certain amount of unconsumed events, the subscription will pause itself automatically for as long as it takes for your handler to catch up. This would lead to events being missed, so an error will be reported in the logs to warn you about that. This is not something you want to let happen too often, it may indicate that you subscribed to an event that is occurring too frequently or/and that your callback function is too slow to keep up the pace and you should review it.</p>
<p>If you want to do some parallel processing because your callback functions are slow: you might want to create subtasks from lua using <b>core.register_task()</b> from within your callback function to perform the heavy job in a dedicated task and allow remaining events to be processed more quickly.</p>
<dl> 
<dt><b>core.use_native_mailers_config()</b></dt> 
<dd><b>context</b>: body <p>Inform haproxy that the script will make use of the native &quot;mailers&quot; config section (although legacy). In other words, inform haproxy that <b>Proxy.get_mailers()</b> will be used later in the program.</p> </dd>
</dl><dl> 
<dt><b>class Proxy()</b></dt> 
<dd>This class provides a way for manipulating proxy and retrieving information like statistics.</dd>
</dl><dl> 
<dt><b>Proxy.name</b></dt> 
<dd>Contain the name of the proxy. <p><b>Warning:</b></p> </dd>
</dl> <p>This attribute is now deprecated and will eventually be removed. Please use <b>Proxy.get_name()</b> function instead.</p><dl> 
<dt><b>Proxy.get_name()</b></dt> 
<dd>Returns the name of the proxy.</dd>
</dl><dl> 
<dt><b>Proxy.uuid</b></dt> 
<dd>Contain the unique identifier of the proxy. <p><b>Warning:</b></p> </dd>
</dl> <p>This attribute is now deprecated and will eventually be removed. Please use <b>Proxy.get_uuid()</b> function instead.</p><dl> 
<dt><b>Proxy.get_uuid()</b></dt> 
<dd>Returns the unique identifier of the proxy.</dd>
</dl><dl> 
<dt><b>Proxy.servers</b></dt> 
<dd>Contain a table with the attached servers. The table is indexed by server name, and each server entry is an object of type Server class.</dd>
</dl><dl> 
<dt><b>Proxy.stktable</b></dt> 
<dd>Contains a stick table object of type StickTable class attached to the proxy.</dd>
</dl><dl> 
<dt><b>Proxy.listeners</b></dt> 
<dd>Contain a table with the attached listeners. The table is indexed by listener name, and each each listeners entry is an object of type Listener class.</dd>
</dl><dl> 
<dt><b>Proxy.pause(px)</b></dt> 
<dd>Pause the proxy. See the management socket documentation for more information.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>px</b> (<b>class_proxy</b>) -- A Proxy class which indicates the manipulated proxy.</dd>
</dl>
<dl> 
<dt><b>Proxy.resume(px)</b></dt> 
<dd>Resume the proxy. See the management socket documentation for more information.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>px</b> (<b>class_proxy</b>) -- A Proxy class which indicates the manipulated proxy.</dd>
</dl>
<dl> 
<dt><b>Proxy.stop(px)</b></dt> 
<dd>Stop the proxy. See the management socket documentation for more information.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>px</b> (<b>class_proxy</b>) -- A Proxy class which indicates the manipulated proxy.</dd>
</dl>
<dl> 
<dt><b>Proxy.shut_bcksess(px)</b></dt> 
<dd>Kill the session attached to a backup server. See the management socket documentation for more information.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>px</b> (<b>class_proxy</b>) -- A Proxy class which indicates the manipulated proxy.</dd>
</dl>
<dl> 
<dt><b>Proxy.get_cap(px)</b></dt> 
<dd>Returns a string describing the capabilities of the proxy.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>px</b> (<b>class_proxy</b>) -- A Proxy class which indicates the manipulated proxy.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string &quot;frontend&quot;, &quot;backend&quot;, &quot;proxy&quot; or &quot;ruleset&quot;.</dd>
</dl>
<dl> 
<dt><b>Proxy.get_mode(px)</b></dt> 
<dd>Returns a string describing the mode of the current proxy.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>px</b> (<b>class_proxy</b>) -- A Proxy class which indicates the manipulated proxy.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string &quot;tcp&quot;, &quot;http&quot;, &quot;syslog&quot; or &quot;unknown&quot;</dd>
</dl>
<dl> 
<dt><b>Proxy.get_srv_act(px)</b></dt> 
<dd>Returns the number of current active servers for the current proxy that are eligible for LB.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>px</b> (<b>class_proxy</b>) -- A Proxy class which indicates the manipulated proxy.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer</dd>
</dl>
<dl> 
<dt><b>Proxy.get_srv_bck(px)</b></dt> 
<dd>Returns the number backup servers for the current proxy that are eligible for LB.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>px</b> (<b>class_proxy</b>) -- A Proxy class which indicates the manipulated proxy.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer</dd>
</dl>
<dl> 
<dt><b>Proxy.get_stats(px)</b></dt> 
<dd>Returns a table containing the proxy statistics. The statistics returned are not the same if the proxy is frontend or a backend.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>px</b> (<b>class_proxy</b>) -- A Proxy class which indicates the manipulated proxy.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a key/value table containing stats</dd>
</dl>
<dl> 
<dt><b>Proxy.get_mailers(px)</b></dt> 
<dd><b>LEGACY</b> <p>Returns a table containing legacy mailers config (from haproxy configuration file) for the current proxy or nil if mailers are not available for the proxy.</p> <p><b>Warning:</b></p> </dd>
</dl> <p>When relying on <b>Proxy.get_mailers()</b> to retrieve mailers configuration, <b>core.use_native_mailers_config()</b> must be called first from body or init context to inform haproxy that Lua makes use of the legacy mailers config.</p>
<dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>px</b> (<b>class_proxy</b>) -- A Proxy class which indicates the manipulated proxy.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a ProxyMailers class containing proxy mailers config</dd>
</dl>
<p><b>LEGACY</b></p> <dl> 
<dt><b>class ProxyMailers()</b></dt> 
<dd>This class provides mailers config for a given proxy.</dd>
</dl><dl> 
<dt><b>ProxyMailers.track_server_health</b></dt> 
<dd>Boolean set to true if the option &quot;log-health-checks&quot; is configured on the proxy, meaning that all server checks event should trigger email alerts.</dd>
</dl><dl> 
<dt><b>ProxyMailers.log_level</b></dt> 
<dd>An integer, the maximum log level that triggers email alerts. It is a number between 0 and 7 as defined by option &quot;email-alert level&quot;.</dd>
</dl><dl> 
<dt><b>ProxyMailers.mailservers</b></dt> 
<dd>An array containing the list of mail servers that should receive email alerts. Each array entry is a name:desc pair where desc represents the full server address (including port) as described in haproxy's configuration file.</dd>
</dl><dl> 
<dt><b>ProxyMailers.mailservers_timeout</b></dt> 
<dd>An integer representing the maximum time in milliseconds to wait for the email to be sent. See &quot;timeout mail&quot; directive from &quot;mailers&quot; section in haproxy configuration file.</dd>
</dl><dl> 
<dt><b>ProxyMailers.smtp_hostname</b></dt> 
<dd>A string containing the hostname to use for the SMTP transaction. (option &quot;email-alert myhostname&quot;)</dd>
</dl><dl> 
<dt><b>ProxyMailers.smtp_from</b></dt> 
<dd>A string containing the &quot;MAIL FROM&quot; address to use for the SMTP transaction. (option &quot;email-alert from&quot;)</dd>
</dl><dl> 
<dt><b>ProxyMailers.smtp_to</b></dt> 
<dd>A string containing the &quot;RCPT TO&quot; address to use for the SMTP transaction. (option &quot;email-alert to&quot;)</dd>
</dl><dl> 
<dt><b>class Server()</b></dt> 
<dd>This class provides a way for manipulating servers and retrieving information.</dd>
</dl><dl> 
<dt><b>Server.name</b></dt> 
<dd>Contain the name of the server. <p><b>Warning:</b></p> </dd>
</dl> <p>This attribute is now deprecated and will eventually be removed. Please use <b>Server.get_name()</b> function instead.</p><dl> 
<dt><b>Server.get_name(sv)</b></dt> 
<dd>Returns the name of the server.</dd>
</dl><dl> 
<dt><b>Server.puid</b></dt> 
<dd>Contain the proxy unique identifier of the server. <p><b>Warning:</b></p> </dd>
</dl> <p>This attribute is now deprecated and will eventually be removed. Please use <b>Server.get_puid()</b> function instead.</p><dl> 
<dt><b>Server.get_puid(sv)</b></dt> 
<dd>Returns the proxy unique identifier of the server.</dd>
</dl><dl> 
<dt><b>Server.get_rid(sv)</b></dt> 
<dd>Returns the rid (revision ID) of the server. It is an unsigned integer that is set upon server creation. Value is derived from a global counter that starts at 0 and is incremented each time one or multiple server deletions are followed by a server addition (meaning that old name/id reuse could occur). <p>Combining server name/id with server rid yields a process-wide unique identifier.</p> </dd>
</dl><dl> 
<dt><b>Server.is_draining(sv)</b></dt> 
<dd>Return true if the server is currently draining sticky connections.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a boolean</dd>
</dl>
<dl> 
<dt><b>Server.is_backup(sv)</b></dt> 
<dd>Return true if the server is a backup server</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a boolean</dd>
</dl>
<dl> 
<dt><b>Server.is_dynamic(sv)</b></dt> 
<dd>Return true if the server was instantiated at runtime (e.g.: from the cli)</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a boolean</dd>
</dl>
<dl> 
<dt><b>Server.get_cur_sess(sv)</b></dt> 
<dd>Return the number of currently active sessions on the server</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer</dd>
</dl>
<dl> 
<dt><b>Server.get_pend_conn(sv)</b></dt> 
<dd>Return the number of pending connections to the server</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer</dd>
</dl>
<dl> 
<dt><b>Server.set_maxconn(sv, weight)</b></dt> 
<dd>Dynamically change the maximum connections of the server. See the management socket documentation for more information about the format of the string.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</li> <li><b>maxconn</b> (<b>string</b>) -- A string describing the server maximum connections.</li>
</ul>
<dl> 
<dt><b>Server.get_maxconn(sv, weight)</b></dt> 
<dd>This function returns an integer representing the server maximum connections.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer.</dd>
</dl>
<dl> 
<dt><b>Server.set_weight(sv, weight)</b></dt> 
<dd>Dynamically change the weight of the server. See the management socket documentation for more information about the format of the string.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</li> <li><b>weight</b> (<b>string</b>) -- A string describing the server weight.</li>
</ul>
<dl> 
<dt><b>Server.get_weight(sv)</b></dt> 
<dd>This function returns an integer representing the server weight.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer.</dd>
</dl>
<dl> 
<dt><b>Server.set_addr(sv, addr[, port])</b></dt> 
<dd>Dynamically change the address of the server. See the management socket documentation for more information about the format of the string.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</li> <li><b>addr</b> (<b>string</b>) -- A string describing the server address.</li>
</ul>
<dl> 
<dt><b>Server.get_addr(sv)</b></dt> 
<dd>Returns a string describing the address of the server.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A string</dd>
</dl>
<dl> 
<dt><b>Server.get_stats(sv)</b></dt> 
<dd>Returns server statistics.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a key/value table containing stats</dd>
</dl>
<dl> 
<dt><b>Server.get_proxy(sv)</b></dt> 
<dd>Returns the parent proxy to which the server belongs.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a Proxy class or nil if not available</dd>
</dl>
<dl> 
<dt><b>Server.shut_sess(sv)</b></dt> 
<dd>Shutdown all the sessions attached to the server. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.set_drain(sv)</b></dt> 
<dd>Drain sticky sessions. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.set_maint(sv)</b></dt> 
<dd>Set maintenance mode. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.set_ready(sv)</b></dt> 
<dd>Set normal mode. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.check_enable(sv)</b></dt> 
<dd>Enable health checks. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.check_disable(sv)</b></dt> 
<dd>Disable health checks. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.check_force_up(sv)</b></dt> 
<dd>Force health-check up. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.check_force_nolb(sv)</b></dt> 
<dd>Force health-check nolb mode. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.check_force_down(sv)</b></dt> 
<dd>Force health-check down. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.agent_enable(sv)</b></dt> 
<dd>Enable agent check. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.agent_disable(sv)</b></dt> 
<dd>Disable agent check. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.agent_force_up(sv)</b></dt> 
<dd>Force agent check up. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.agent_force_down(sv)</b></dt> 
<dd>Force agent check down. See the management socket documentation for more information about this function.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Server.tracking(sv)</b></dt> 
<dd>Check if the current server is tracking another server.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A Server class which indicates the tracked server or nil if the server doesn't track another one.</dd>
</dl>
<dl> 
<dt><b>Server.get_trackers(sv)</b></dt> 
<dd>Check if the current server is being tracked by other servers.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sv</b> (<b>class_server</b>) -- A Server class which indicates the manipulated server.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>An array of Server class which indicates the tracking servers (might be empty)</dd>
</dl>
<dl> 
<dt><b>Server.event_sub(sv, event_types, func)</b></dt> 
<dd>Register a function that will be called on specific server events. It works exactly like <b>core.event_sub()</b> except that the subscription will be performed within the server dedicated subscription list instead of the global one. (Your callback function will only be called for server events affecting sv) <p>See <b>core.event_sub()</b> for function usage.</p> <p>A key advantage to using <b>Server.event_sub()</b> over <b>core.event_sub()</b> for servers is that <b>Server.event_sub()</b> allows you to be notified for servers events of a single server only. It removes the needs for extra filtering in your callback function if you only care about a single server, and also prevents useless wakeups.</p> <p>For instance, if you want to be notified for UP/DOWN events on a given set of servers, it is recommended to perform multiple per-server subscriptions since it will be more efficient that doing a single global subscription that will filter the received events. Unless you really want to be notified for servers events of ALL servers of course, which could make sense given you setup but should be avoided if you have an important number of servers as it will add a significant load on your haproxy process in case of multiple servers state change in a short amount of time.</p> <p><b>Note:</b></p> </dd>
</dl> <p>You may also combine <b>core.event_sub()</b> with <b>Server.event_sub()</b>.</p><p>Also, don't forget that you can use <b>core.register_task()</b> from your callback function if needed. (ie: parallel work)</p>
<p>Here is a working example combining <b>core.event_sub()</b> with <b>Server.event_sub()</b> and <b>core.register_task()</b> (This only serves as a demo, this is not necessarily useful to do so)</p>
<pre>core.event_sub({&quot;SERVER_ADD&quot;}, function(event, data, sub)
  -- in the global event handler
  if data[&quot;reference&quot;] ~= nil then
    print(&quot;Tracking new server: &quot;, data[&quot;name&quot;])
    data[&quot;reference&quot;]:event_sub({&quot;SERVER_UP&quot;, &quot;SERVER_DOWN&quot;}, function(event, data, sub)
      -- in the per-server event handler
      if data[&quot;reference&quot;] ~= nil then
        core.register_task(function(server)
          -- subtask to perform some async work (e.g.: HTTP API calls, sending emails...)
          print(&quot;ASYNC: SERVER &quot;, server:get_name(), &quot; is &quot;, event == &quot;SERVER_UP&quot; and &quot;UP&quot; or &quot;DOWN&quot;)
        end, data[&quot;reference&quot;])
      end
    end)
  end
end)
</pre>
<p>In this example, we will first track global server addition events. For each newly added server (&quot;add server&quot; on the cli), we will register a UP/DOWN server subscription. Then, the callback function will schedule the event handling in an async subtask which will receive the server reference as an argument.</p><dl> 
<dt><b>Listener.get_stats(ls)</b></dt> 
<dd>Returns server statistics.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>ls</b> (<b>class_listener</b>) -- A Listener class which indicates the manipulated listener.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a key/value table containing stats</dd>
</dl>
<dl> 
<dt><b>EventSub.unsub()</b></dt> 
<dd>End the subscription, the callback function will not be called again.</dd>
</dl><dl> 
<dt><b>class ServerEvent()</b></dt> 

</dl><p>This class is provided with every <b>SERVER</b> events.</p>
<p>See <b>core.event_sub()</b> for more info.</p> <dl> 
<dt><b>ServerEvent.name</b></dt> 
<dd>Contains the name of the server.</dd>
</dl><dl> 
<dt><b>ServerEvent.puid</b></dt> 
<dd>Contains the proxy-unique uid of the server</dd>
</dl><dl> 
<dt><b>ServerEvent.rid</b></dt> 
<dd>Contains the revision ID of the server</dd>
</dl><dl> 
<dt><b>ServerEvent.proxy_name</b></dt> 
<dd>Contains the name of the proxy to which the server belongs</dd>
</dl><dl> 
<dt><b>ServerEvent.proxy_uuid</b></dt> 
<dd>Contains the uuid of the proxy to which the server belongs</dd>
</dl><dl> 
<dt><b>ServerEvent.reference</b></dt> 
<dd>Reference to the live server (A Server class). <p><b>Warning:</b></p> </dd>
</dl> <p>Not available if the server was removed in the meantime. (Will never be set for SERVER_DEL event since the server does not exist anymore)</p><dl> 
<dt><b>ServerEvent.state</b></dt> 
<dd>A ServerEventState class <p><b>Note:</b></p> </dd>
</dl> <p>Only available for SERVER_STATE event</p><dl> 
<dt><b>ServerEvent.admin</b></dt> 
<dd>A ServerEventAdmin class <p><b>Note:</b></p> </dd>
</dl> <p>Only available for SERVER_ADMIN event</p><dl> 
<dt><b>ServerEvent.check</b></dt> 
<dd>A ServerEventCheckRes class <p><b>Note:</b></p> </dd>
</dl> <p>Only available for SERVER_CHECK event</p><dl> 
<dt><b>class ServerEventCheckRes()</b></dt> 

</dl><p>This class describes the result of a server's check.</p> <dl> 
<dt><b>ServerEventCheckRes.result</b></dt> 
<dd>Effective check result.</dd>
</dl> <dl> 
<dt><b>Check result is a string and will be set to one of the following values:</b></dt> 

</dl> <ul> <li>&quot;FAILED&quot;: the check failed</li> <li>&quot;PASSED&quot;: the check succeeded</li> <li>&quot;CONDPASS&quot;: the check conditionally passed</li>
</ul>
<dl> 
<dt><b>ServerEventCheckRes.agent</b></dt> 
<dd>Boolean set to true if the check is an agent check. Else it is a health check.</dd>
</dl><dl> 
<dt><b>ServerEventCheckRes.duration</b></dt> 
<dd>Check's duration in milliseconds</dd>
</dl><dl> 
<dt><b>ServerEventCheckRes.reason</b></dt> 

</dl> <dl> 
<dt><b>Check's status. An array containing three fields:</b></dt> 

</dl> <ul> <li><b>short</b>: a string representing check status short name</li> <li><b>desc</b>: a string representing check status description</li> <li><b>code</b>: an integer, this extra information is provided for checks that went through the data analysis stage (&gt;= layer 5)</li>
</ul>
<dl> 
<dt><b>ServerEventCheckRes.health</b></dt> 

</dl> <dl> 
<dt><b>An array containing values about check's health (integers):</b></dt> 

</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>cur</b>: current health counter:</dt> 

</dl> <ul> <li>0 to (<b>rise</b> - 1) = BAD</li> <li><b>rise</b> to (<b>rise</b> + <b>fall</b> - 1) = GOOD</li>
</ul>
<ul> <li><b>rise</b>: server will be considered as operational after <b>rise</b> consecutive successful checks</li> <li><b>fall</b>: server will be considered as dead after <b>fall</b> consecutive unsuccessful checks</li>
</ul>
<dl> 
<dt><b>class ServerEventState()</b></dt> 

</dl><p>This class contains additional info related to <b>SERVER_STATE</b> event.</p> <dl> 
<dt><b>ServerEventState.admin</b></dt> 
<dd>Boolean set to true if the server state change is due to an administrative change. Else it is an operational change.</dd>
</dl><dl> 
<dt><b>ServerEventState.check</b></dt> 
<dd>A ServerEventCheckRes class, provided if the state change is due to a server check (must be an operational change).</dd>
</dl><dl> 
<dt><b>ServerEventState.cause</b></dt> 
<dd>Printable state change cause. Might be empty.</dd>
</dl><dl> 
<dt><b>ServerEventState.new_state</b></dt> 
<dd>New server state due to operational or admin change.</dd>
</dl> <dl> 
<dt><b>It is a string that can be any of the following values:</b></dt> 

</dl> <ul> <li>&quot;STOPPED&quot;: The server is down</li> <li>&quot;STOPPING&quot;: The server is up but soft-stopping</li> <li>&quot;STARTING&quot;: The server is warming up</li> <li>&quot;RUNNING&quot;: The server is fully up</li>
</ul>
<dl> 
<dt><b>ServerEventState.old_state</b></dt> 
<dd>Previous server state prior to the operational or admin change. <p>Can be any value described in <b>new_state</b>, but they should differ.</p> </dd>
</dl><dl> 
<dt><b>ServerEventState.requeued</b></dt> 
<dd>Number of connections that were requeued due to the server state change. <p>For a server going DOWN: it is the number of pending server connections that are requeued to the backend (such connections will be redispatched to any server that is suitable according to the configured load balancing algorithm).</p> <p>For a server doing UP: it is the number of pending connections on the backend that may be redispatched to the server according to the load balancing algorithm that is in use.</p> </dd>
</dl><dl> 
<dt><b>class ServerEventAdmin()</b></dt> 

</dl><p>This class contains additional info related to <b>SERVER_ADMIN</b> event.</p> <dl> 
<dt><b>ServerEventAdmin.cause</b></dt> 
<dd>Printable admin state change cause. Might be empty.</dd>
</dl><dl> 
<dt><b>ServerEventAdmin.new_admin</b></dt> 
<dd>New server admin state due to the admin change.</dd>
</dl> <dl> 
<dt><b>It is an array of string containing a composition of following values:</b></dt> 

</dl> <ul> <li>&quot;<b>MAINT</b>&quot;: server is in maintenance mode</li> <li>&quot;FMAINT&quot;: server is in forced maintenance mode (MAINT is also set)</li> <li>&quot;IMAINT&quot;: server is in inherited maintenance mode (MAINT is also set)</li> <li>&quot;RMAINT&quot;: server is in resolve maintenance mode (MAINT is also set)</li> <li>&quot;CMAINT&quot;: server is in config maintenance mode (MAINT is also set)</li> <li>&quot;<b>DRAIN</b>&quot;: server is in drain mode</li> <li>&quot;FDRAIN&quot;: server is in forced drain mode (DRAIN is also set)</li> <li>&quot;IDRAIN&quot;: server is in inherited drain mode (DRAIN is also set)</li>
</ul>
<dl> 
<dt><b>ServerEventAdmin.old_admin</b></dt> 
<dd>Previous server admin state prior to the admin change. <p>Values are presented as in <b>new_admin</b>, but they should differ. (Comparing old and new helps to find out the change(s))</p> </dd>
</dl><dl> 
<dt><b>ServerEventAdmin.requeued</b></dt> 
<dd>Same as <b>ServerEventState.requeued</b> but when the requeue is due to the server administrative state change.</dd>
</dl><dl> 
<dt><b>class Queue()</b></dt> 
<dd>This class provides a generic FIFO storage mechanism that may be shared between multiple lua contexts to easily pass data between them, as stock Lua doesn't provide easy methods for passing data between multiple coroutines. <p>inter-task example:</p> </dd>
</dl>
<pre>-- script wide shared queue
local queue = core.queue()
-- master task
core.register_task(function()
  -- send the date every second
  while true do
    queue:push(os.date(&quot;%c&quot;, core.now().sec))
    core.sleep(1)
  end
end)
-- worker task
core.register_task(function()
  while true do
    -- print the date sent by master
    print(queue:pop_wait())
  end
end)
</pre>
<p>Of course, queue may also be used as a local storage mechanism.</p><p>Use <b>core.queue()</b> to get a new Queue object.</p>
<dl> 
<dt><b>Queue.alarm()</b></dt> 
<dd><b>context</b>: task, action, service <p>Sets a wakeup alarm on the current Lua context so that when new data becomes available on the Queue, the current Lua context is woken up automatically. It can be combined with <b>core.wait()</b> to wait for Queue events.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>queue</b> (<b>class_queue</b>) -- A Queue class to the current queue</dd>
</dl>
<dl> 
<dt><b>Queue.size(queue)</b></dt> 
<dd>This function returns the number of items within the Queue.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>queue</b> (<b>class_queue</b>) -- A Queue class to the current queue</dd>
</dl>
<dl> 
<dt><b>Queue.push(queue, item)</b></dt> 
<dd>This function pushes the item (may be of any type) to the queue. Pushed item cannot be nil or invalid, or an error will be thrown.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>queue</b> (<b>class_queue</b>) -- A Queue class to the current queue</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>boolean true for success and false for error</dd>
</dl>
<dl> 
<dt><b>Queue.pop(queue)</b></dt> 
<dd>This function immediately tries to pop an item from the queue. It returns nil of no item is available at the time of the call.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>queue</b> (<b>class_queue</b>) -- A Queue class to the current queue</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the item at the top of the stack (any type) or nil if no items</dd>
</dl>
<dl> 
<dt><b>Queue.pop_wait(queue)</b></dt> 
<dd><b>context</b>: task <p>This is an alternative to pop() that may be used within task contexts.</p> <p>The call waits for data if no item is currently available. This may be useful when used in a while loop to prevent cpu waste.</p> <p>Note that this requires yielding, thus it is only available within contexts that support yielding (mainly task context).</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>queue</b> (<b>class_queue</b>) -- A Queue class to the current queue</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the item at the top of the stack (any type) or nil in case of error</dd>
</dl>
<dl> 
<dt><b>class Concat()</b></dt> 
<dd>This class provides a fast way for string concatenation. The way using native Lua concatenation like the code below is slow for some reasons.</dd>
</dl>
<pre>str = &quot;string1&quot;
str = str .. &quot;, string2&quot;
str = str .. &quot;, string3&quot;
</pre>
<p>For each concatenation, Lua: - allocates memory for the result, - catenates the two string copying the strings in the new memory block, - frees the old memory block containing the string which is no longer used.</p><p>This process does many memory move, allocation and free. In addition, the memory is not really freed, it is just marked as unused and waits for the garbage collector.</p>
<p>The Concat class provides an alternative way to concatenate strings. It uses the internal Lua mechanism (it does not allocate memory), but it doesn't copy the data more than once.</p>
<p>On my computer, the following loops spends 0.2s for the Concat method and 18.5s for the pure Lua implementation. So, the Concat class is about 1000x faster than the embedded solution.</p>

<pre>for j = 1, 100 do
  c = core.concat()
  for i = 1, 20000 do
    c:add(&quot;#####&quot;)
  end
end
</pre>

<pre>for j = 1, 100 do
  c = &quot;&quot;
  for i = 1, 20000 do
    c = c .. &quot;#####&quot;
  end
end
</pre>
<dl> 
<dt><b>Concat.add(concat, string)</b></dt> 
<dd>This function adds a string to the current concatenated string.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>concat</b> (<b>class_concat</b>) -- A Concat class which contains the currently built string.</li> <li><b>string</b> (<b>string</b>) -- A new string to concatenate to the current built string.</li>
</ul>
<dl> 
<dt><b>Concat.dump(concat)</b></dt> 
<dd>This function returns the concatenated string.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>concat</b> (<b>class_concat</b>) -- A Concat class which contains the currently built string.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the concatenated string</dd>
</dl>
<dl> 
<dt><b>class Fetches()</b></dt> 
<dd>This class contains a lot of internal HAProxy sample fetches. See the HAProxy &quot;configuration.txt&quot; documentation for more information. (chapters 7.3.2 to 7.3.6) <p><b>Warning:</b></p> </dd>
</dl> <p>some sample fetches are not available in some context. These limitations are specified in this documentation when they're useful.</p>
<dl> 
<dt><b>See</b></dt> 
<dd><b>TXN.f</b></dd> 
<dt><b>See</b></dt> 
<dd><b>TXN.sf</b></dd>
</dl>
<p>Fetches are useful to:</p> <ul> <li>get system time,</li> <li>get environment variable,</li> <li>get random numbers,</li> <li>know backend status like the number of users in queue or the number of connections established,</li> <li>get client information like ip source or destination,</li> <li>deal with stick tables,</li> <li>fetch established SSL information,</li> <li>fetch HTTP information like headers or method.</li>
</ul>

<pre>function action(txn)
  -- Get source IP
  local clientip = txn.f:src()
end
</pre>
<dl> 
<dt><b>class Converters()</b></dt> 
<dd>This class contains a lot of internal HAProxy sample converters. See the HAProxy documentation &quot;configuration.txt&quot; for more information about her usage. Its the chapter 7.3.1.</dd>
</dl> <dl> 
<dt><b>See</b></dt> 
<dd><b>TXN.c</b></dd> 
<dt><b>See</b></dt> 
<dd><b>TXN.sc</b></dd>
</dl>
<p>Converters provides stateful transformation. They are useful to:</p> <ul> <li>convert input to base64,</li> <li>apply hash on input string (djb2, crc32, sdbm, wt6),</li> <li>format date,</li> <li>json escape,</li> <li>extract preferred language comparing two lists,</li> <li>turn to lower or upper chars,</li> <li>deal with stick tables.</li>
</ul>
<dl> 
<dt><b>class Channel()</b></dt> 
<dd><b>context</b>: action, sample-fetch, convert, filter <p>HAProxy uses two buffers for the processing of the requests. The first one is used with the request data (from the client to the server) and the second is used for the response data (from the server to the client).</p> <p>Each buffer contains two types of data. The first type is the incoming data waiting for a processing. The second part is the outgoing data already processed. Usually, the incoming data is processed, after it is tagged as outgoing data, and finally it is sent. The following functions provides tools for manipulating these data in a buffer.</p> <p>The following diagram shows where the channel class function are applied. [image]</p> <p><b>Warning:</b></p> </dd>
</dl> <p>It is not possible to read from the response in request action, and it is not possible to read from the request channel in response action.</p><p><b>Warning:</b></p> <p>It is forbidden to alter the Channels buffer from HTTP contexts. So only <b>Channel.input()</b>, <b>Channel.output()</b>, <b>Channel.may_recv()</b>, <b>Channel.is_full()</b> and <b>Channel.is_resp()</b> can be called from a HTTP context.</p><p>All the functions provided by this class are available in the <b>sample-fetches</b>, <b>actions</b> and <b>filters</b> contexts. For <b>filters</b>, incoming data (offset and length) are relative to the filter. Some functions may yield, but only for <b>actions</b>. Yield is not possible for <b>sample-fetches</b>, <b>converters</b> and <b>filters</b>.</p><dl> 
<dt><b>Channel.append(channel, string)</b></dt> 
<dd>This function copies the string <b>string</b> at the end of incoming data of the channel buffer. The function returns the copied length on success or -1 if data cannot be copied. <p>Same that <b>Channel.insert(channel, string, channel:input())()</b>.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</li> <li><b>string</b> (<b>string</b>) -- The data to copy at the end of incoming data.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes copied or -1.</dd>
</dl>
<dl> 
<dt><b>Channel.data(channel[, offset[, length]])</b></dt> 
<dd>This function returns <b>length</b> bytes of incoming data from the channel buffer, starting at the offset <b>offset</b>. The data are not removed from the buffer. <p>By default, if no length is provided, all incoming data found, starting at the given offset, are returned. If <b>length</b> is set to -1, the function tries to retrieve a maximum of data and, if called by an action, it yields if necessary. It also waits for more data if the requested length exceeds the available amount of incoming data. Not providing an offset is the same as setting it to 0. A positive offset is relative to the beginning of incoming data of the channel buffer while negative offset is relative to the end.</p> <p>If there is no incoming data and the channel can't receive more data, a 'nil' value is returned.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</li> <li><b>offset</b> (<b>integer</b>) -- <i>optional</i> The offset in incoming data to start to get data. 0 by default. May be negative to be relative to the end of incoming data.</li> <li><b>length</b> (<b>integer</b>) -- <i>optional</i> The expected length of data to retrieve. All incoming data by default. May be set to -1 to get a maximum of data.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string containing the data found or nil.</dd>
</dl>
<dl> 
<dt><b>Channel.forward(channel, length)</b></dt> 
<dd>This function forwards <b>length</b> bytes of data from the channel buffer. If the requested length exceeds the available amount of incoming data, and if called by an action, the function yields, waiting for more data to forward. It returns the amount of data forwarded.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</li> <li><b>int</b> (<b>integer</b>) -- The amount of data to forward.</li>
</ul>
<dl> 
<dt><b>Channel.input(channel)</b></dt> 
<dd>This function returns the length of incoming data in the channel buffer. When called by a filter, this value is relative to the filter.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of available bytes.</dd>
</dl>
<dl> 
<dt><b>Channel.insert(channel, string[, offset])</b></dt> 
<dd>This function copies the string <b>string</b> at the offset <b>offset</b> in incoming data of the channel buffer. The function returns the copied length on success or -1 if data cannot be copied. <p>By default, if no offset is provided, the string is copied in front of incoming data. A positive offset is relative to the beginning of incoming data of the channel buffer while negative offset is relative to their end.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</li> <li><b>string</b> (<b>string</b>) -- The data to copy into incoming data.</li> <li><b>offset</b> (<b>integer</b>) -- <i>optional</i> The offset in incoming data where to copy data. 0 by default. May be negative to be relative to the end of incoming data.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes copied or -1.</dd>
</dl>
<dl> 
<dt><b>Channel.is_full(channel)</b></dt> 
<dd>This function returns true if the channel buffer is full.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a boolean</dd>
</dl>
<dl> 
<dt><b>Channel.is_resp(channel)</b></dt> 
<dd>This function returns true if the channel is the response one.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a boolean</dd>
</dl>
<dl> 
<dt><b>Channel.line(channel[, offset[, length]])</b></dt> 
<dd>This function parses <b>length</b> bytes of incoming data of the channel buffer, starting at offset <b>offset</b>, and returns the first line found, including the '\n'. The data are not removed from the buffer. If no line is found, all data are returned. <p>By default, if no length is provided, all incoming data, starting at the given offset, are evaluated. If <b>length</b> is set to -1, the function tries to retrieve a maximum of data and, if called by an action, yields if necessary. It also waits for more data if the requested length exceeds the available amount of incoming data. Not providing an offset is the same as setting it to 0. A positive offset is relative to the beginning of incoming data of the channel buffer while negative offset is relative to the end.</p> <p>If there is no incoming data and the channel can't receive more data, a 'nil' value is returned.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</li> <li><b>offset</b> (<b>integer</b>) -- <i>optional</i> The offset in incoming data to start to parse data. 0 by default. May be negative to be relative to the end of incoming data.</li> <li><b>length</b> (<b>integer</b>) -- <i>optional</i> The length of data to parse. All incoming data by default. May be set to -1 to get a maximum of data.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string containing the line found or nil.</dd>
</dl>
<dl> 
<dt><b>Channel.may_recv(channel)</b></dt> 
<dd>This function returns true if the channel may still receive data.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a boolean</dd>
</dl>
<dl> 
<dt><b>Channel.output(channel)</b></dt> 
<dd>This function returns the length of outgoing data of the channel buffer. When called by a filter, this value is relative to the filter.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of available bytes.</dd>
</dl>
<dl> 
<dt><b>Channel.prepend(channel, string)</b></dt> 
<dd>This function copies the string <b>string</b> in front of incoming data of the channel buffer. The function returns the copied length on success or -1 if data cannot be copied. <p>Same that <b>Channel.insert(channel, string, 0)()</b>.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</li> <li><b>string</b> (<b>string</b>) -- The data to copy in front of incoming data.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes copied or -1.</dd>
</dl>
<dl> 
<dt><b>Channel.remove(channel[, offset[, length]])</b></dt> 
<dd>This function removes <b>length</b> bytes of incoming data of the channel buffer, starting at offset <b>offset</b>. This function returns number of bytes removed on success. <p>By default, if no length is provided, all incoming data, starting at the given offset, are removed. Not providing an offset is the same as setting it to 0. A positive offset is relative to the beginning of incoming data of the channel buffer while negative offset is relative to the end.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</li> <li><b>offset</b> (<b>integer</b>) -- <i>optional</i> The offset in incoming data where to start to remove data. 0 by default. May be negative to be relative to the end of incoming data.</li> <li><b>length</b> (<b>integer</b>) -- <i>optional</i> The length of data to remove. All incoming data by default.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes removed.</dd>
</dl>
<dl> 
<dt><b>Channel.send(channel, string)</b></dt> 
<dd>This function requires immediate send of the string <b>string</b>. It means the string is copied at the beginning of incoming data of the channel buffer and immediately forwarded. Unless if the connection is close, and if called by an action, this function yields to copy and forward all the string.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</li> <li><b>string</b> (<b>string</b>) -- The data to send.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes copied or -1.</dd>
</dl>
<dl> 
<dt><b>Channel.set(channel, string[, offset[, length]])</b></dt> 
<dd>This function replaces <b>length</b> bytes of incoming data of the channel buffer, starting at offset <b>offset</b>, by the string <b>string</b>. The function returns the copied length on success or -1 if data cannot be copied. <p>By default, if no length is provided, all incoming data, starting at the given offset, are replaced. Not providing an offset is the same as setting it to 0. A positive offset is relative to the beginning of incoming data of the channel buffer while negative offset is relative to the end.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</li> <li><b>string</b> (<b>string</b>) -- The data to copy into incoming data.</li> <li><b>offset</b> (<b>integer</b>) -- <i>optional</i> The offset in incoming data where to start the data replacement. 0 by default. May be negative to be relative to the end of incoming data.</li> <li><b>length</b> (<b>integer</b>) -- <i>optional</i> The length of data to replace. All incoming data by default.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes copied or -1.</dd>
</dl>
<dl> 
<dt><b>Channel.dup(channel)</b></dt> 
<dd><b>DEPRECATED</b> <p>This function returns all incoming data found in the channel buffer. The data are not removed from the buffer and can be reprocessed later.</p> <p>If there is no incoming data and the channel can't receive more data, a 'nil' value is returned.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string containing all data found or nil.</dd>
</dl>
<p><b>Warning:</b></p> <p>This function is deprecated. <b>Channel.data()</b> must be used instead.</p><dl> 
<dt><b>Channel.get(channel)</b></dt> 
<dd><b>DEPRECATED</b> <p>This function returns all incoming data found in the channel buffer and remove them from the buffer.</p> <p>If there is no incoming data and the channel can't receive more data, a 'nil' value is returned.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string containing all the data found or nil.</dd>
</dl>
<p><b>Warning:</b></p> <p>This function is deprecated. <b>Channel.data()</b> must be used to retrieve data followed by a call to <b>Channel:remove()</b> to remove data.</p> 
<pre>local data = chn:data()
chn:remove(0, data:len())
</pre>
<dl> 
<dt><b>Channel.getline(channel)</b></dt> 
<dd><b>DEPRECATED</b> <p>This function returns the first line found in incoming data of the channel buffer, including the '\n'. The returned data are removed from the buffer. If no line is found, and if called by an action, this function yields to wait for more data, except if the channel can't receive more data. In this case all data are returned.</p> <p>If there is no incoming data and the channel can't receive more data, a 'nil' value is returned.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string containing the line found or nil.</dd>
</dl>
<p><b>Warning:</b></p> <p>This function is deprecated. <b>Channel.line()</b> must be used to retrieve a line followed by a call to <b>Channel:remove()</b> to remove data.</p> 
<pre>local line = chn:line(0, -1)
chn:remove(0, line:len())
</pre>
<dl> 
<dt><b>Channel.get_in_len(channel)</b></dt> 
<dd><b>DEPRECATED</b> <p>This function returns the length of the input part of the buffer. When called by a filter, this value is relative to the filter.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of available bytes.</dd>
</dl>
<p><b>Warning:</b></p> <p>This function is deprecated. <b>Channel.input()</b> must be used instead.</p><dl> 
<dt><b>Channel.get_out_len(channel)</b></dt> 
<dd><b>DEPRECATED</b> <p>This function returns the length of the output part of the buffer. When called by a filter, this value is relative to the filter.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>channel</b> (<b>class_channel</b>) -- The manipulated Channel.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of available bytes.</dd>
</dl>
<p><b>Warning:</b></p> <p>This function is deprecated. <b>Channel.output()</b> must be used instead.</p><dl> 
<dt><b>class HTTP()</b></dt> 
<dd>This class contain all the HTTP manipulation functions.</dd>
</dl><dl> 
<dt><b>HTTP.req_get_headers(http)</b></dt> 
<dd>Returns a table containing all the request headers.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http</b> (<b>class_http</b>) -- The related http object.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>table of headers.</dd> 
<dt><b>See</b></dt> 
<dd><b>HTTP.res_get_headers()</b></dd>
</dl>
<p>This is the form of the returned table:</p>
<pre>HTTP:req_get_headers()['&lt;header-name&gt;'][&lt;header-index&gt;] = &quot;&lt;header-value&gt;&quot;
local hdr = HTTP:req_get_headers()
hdr[&quot;host&quot;][0] = &quot;www.test.com&quot;
hdr[&quot;accept&quot;][0] = &quot;audio/basic q=1&quot;
hdr[&quot;accept&quot;][1] = &quot;audio/*, q=0.2&quot;
hdr[&quot;accept&quot;][2] = &quot;*/*, q=0.1&quot;
</pre>
<dl> 
<dt><b>HTTP.res_get_headers(http)</b></dt> 
<dd>Returns a table containing all the response headers.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http</b> (<b>class_http</b>) -- The related http object.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>table of headers.</dd> 
<dt><b>See</b></dt> 
<dd><b>HTTP.req_get_headers()</b></dd>
</dl>
<p>This is the form of the returned table:</p>
<pre>HTTP:res_get_headers()['&lt;header-name&gt;'][&lt;header-index&gt;] = &quot;&lt;header-value&gt;&quot;
local hdr = HTTP:req_get_headers()
hdr[&quot;host&quot;][0] = &quot;www.test.com&quot;
hdr[&quot;accept&quot;][0] = &quot;audio/basic q=1&quot;
hdr[&quot;accept&quot;][1] = &quot;audio/*, q=0.2&quot;
hdr[&quot;accept&quot;][2] = &quot;*.*, q=0.1&quot;
</pre>
<dl> 
<dt><b>HTTP.req_add_header(http, name, value)</b></dt> 
<dd>Appends a HTTP header field in the request whose name is specified in &quot;name&quot; and whose value is defined in &quot;value&quot;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li> <li><b>value</b> (<b>string</b>) -- The header value.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>HTTP.res_add_header()</b></dd>
</dl>
<dl> 
<dt><b>HTTP.res_add_header(http, name, value)</b></dt> 
<dd>Appends a HTTP header field in the response whose name is specified in &quot;name&quot; and whose value is defined in &quot;value&quot;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li> <li><b>value</b> (<b>string</b>) -- The header value.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>HTTP.req_add_header()</b></dd>
</dl>
<dl> 
<dt><b>HTTP.req_del_header(http, name)</b></dt> 
<dd>Removes all HTTP header fields in the request whose name is specified in &quot;name&quot;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>HTTP.res_del_header()</b></dd>
</dl>
<dl> 
<dt><b>HTTP.res_del_header(http, name)</b></dt> 
<dd>Removes all HTTP header fields in the response whose name is specified in &quot;name&quot;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>HTTP.req_del_header()</b></dd>
</dl>
<dl> 
<dt><b>HTTP.req_set_header(http, name, value)</b></dt> 
<dd>This variable replace all occurrence of all header &quot;name&quot;, by only one containing the &quot;value&quot;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li> <li><b>value</b> (<b>string</b>) -- The header value.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>HTTP.res_set_header()</b></dd>
</dl>
<p>This function does the same work as the following code:</p>
<pre>function fcn(txn)
   TXN.http:req_del_header(&quot;header&quot;)
   TXN.http:req_add_header(&quot;header&quot;, &quot;value&quot;)
end
</pre>
<dl> 
<dt><b>HTTP.res_set_header(http, name, value)</b></dt> 
<dd>This function replaces all occurrence of all header &quot;name&quot;, by only one containing the &quot;value&quot;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li> <li><b>value</b> (<b>string</b>) -- The header value.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>HTTP.req_rep_header()</b></dd>
</dl>
<dl> 
<dt><b>HTTP.req_rep_header(http, name, regex, replace)</b></dt> 
<dd>Matches the regular expression in all occurrences of header field &quot;name&quot; according to &quot;regex&quot;, and replaces them with the &quot;replace&quot; argument. The replacement value can contain back references like 1, 2, ... This function works with the request.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li> <li><b>regex</b> (<b>string</b>) -- The match regular expression.</li> <li><b>replace</b> (<b>string</b>) -- The replacement value.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>HTTP.res_rep_header()</b></dd>
</dl>
<dl> 
<dt><b>HTTP.res_rep_header(http, name, regex, string)</b></dt> 
<dd>Matches the regular expression in all occurrences of header field &quot;name&quot; according to &quot;regex&quot;, and replaces them with the &quot;replace&quot; argument. The replacement value can contain back references like 1, 2, ... This function works with the request.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li> <li><b>regex</b> (<b>string</b>) -- The match regular expression.</li> <li><b>replace</b> (<b>string</b>) -- The replacement value.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>HTTP.req_rep_header()</b></dd>
</dl>
<dl> 
<dt><b>HTTP.req_set_method(http, method)</b></dt> 
<dd>Rewrites the request method with the parameter &quot;method&quot;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>method</b> (<b>string</b>) -- The new method.</li>
</ul>
<dl> 
<dt><b>HTTP.req_set_path(http, path)</b></dt> 
<dd>Rewrites the request path with the &quot;path&quot; parameter.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>path</b> (<b>string</b>) -- The new path.</li>
</ul>
<dl> 
<dt><b>HTTP.req_set_query(http, query)</b></dt> 
<dd>Rewrites the request's query string which appears after the first question mark (&quot;?&quot;) with the parameter &quot;query&quot;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>query</b> (<b>string</b>) -- The new query.</li>
</ul>
<dl> 
<dt><b>HTTP.req_set_uri(http, uri)</b></dt> 
<dd>Rewrites the request URI with the parameter &quot;uri&quot;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>uri</b> (<b>string</b>) -- The new uri.</li>
</ul>
<dl> 
<dt><b>HTTP.res_set_status(http, status[, reason])</b></dt> 
<dd>Rewrites the response status code with the parameter &quot;code&quot;. <p>If no custom reason is provided, it will be generated from the status.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http</b> (<b>class_http</b>) -- The related http object.</li> <li><b>status</b> (<b>integer</b>) -- The new response status code.</li> <li><b>reason</b> (<b>string</b>) -- The new response reason (optional).</li>
</ul>
<dl> 
<dt><b>class HTTPClient()</b></dt> 
<dd>The httpclient class allows issue of outbound HTTP requests through a simple API without the knowledge of HAProxy internals. Any instance must be used to process one and only one request. It must never be reused to process several requests.</dd>
</dl><dl> 
<dt><b>HTTPClient.get(httpclient, request)</b></dt> 

</dl><dl> 
<dt><b>HTTPClient.head(httpclient, request)</b></dt> 

</dl><dl> 
<dt><b>HTTPClient.put(httpclient, request)</b></dt> 

</dl><dl> 
<dt><b>HTTPClient.post(httpclient, request)</b></dt> 

</dl><dl> 
<dt><b>HTTPClient.delete(httpclient, request)</b></dt> 
<dd>Send a HTTP request and wait for a response. GET, HEAD PUT, POST and DELETE methods can be used. The HTTPClient will send asynchronously the data and is able to send and receive more than HAProxy bufsize. <p>The HTTPClient interface is not able to decompress responses, it is not recommended to send an Accept-Encoding in the request so the response is received uncompressed.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>httpclient</b> (<b>class</b>) -- Is the manipulated HTTPClient.</li> <li><b>request</b> (<b>table</b>) -- Is a table containing the parameters of the request that will be send.</li> <li><b>request.url</b> (<b>string</b>) -- Is a mandatory parameter for the request that contains the URL.</li> <li><b>request.body</b> (<b>string</b>) -- Is an optional parameter for the request that contains the body to send.</li> <li><b>request.headers</b> (<b>table</b>) -- Is an optional parameter for the request that contains the headers to send.</li> <li><b>request.dst</b> (<b>string</b>) -- Is an optional parameter for the destination in haproxy address format.</li> <li><b>request.timeout</b> (<b>integer</b>) -- Optional timeout parameter, set a &quot;timeout server&quot; on the connections.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Lua table containing the response</dd>
</dl>

<pre>local httpclient = core.httpclient()
local response = httpclient:post{url=&quot;http://127.0.0.1&quot;, body=body, dst=&quot;unix@/var/run/http.sock&quot;}
</pre>

<pre>response = {
   status  = 400,
   reason  = &quot;Bad request&quot;,
   headers = {
       [&quot;content-type&quot;]  = { &quot;text/html&quot; },
       [&quot;cache-control&quot;] = { &quot;no-cache&quot;, &quot;no-store&quot; },
   },
   body = &quot;&lt;html&gt;&lt;body&gt;&lt;h1&gt;invalid request&lt;h1&gt;&lt;/body&gt;&lt;/html&gt;&quot;,
 }
</pre>
<dl> 
<dt><b>class TXN()</b></dt> 
<dd>The txn class contain all the functions relative to the http or tcp transaction (Note than a tcp stream is the same than a tcp transaction, but a HTTP transaction is not the same than a tcp stream). <p>The usage of this class permits to retrieve data from the requests, alter it and forward it.</p> <p>All the functions provided by this class are available in the context <b>sample-fetches</b>, <b>actions</b> and <b>filters</b>.</p> </dd>
</dl><dl> 
<dt><b>TXN.c</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>An Converters class.</dd>
</dl>
<p>This attribute contains a Converters class object.</p><dl> 
<dt><b>TXN.sc</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>An Converters class.</dd>
</dl>
<p>This attribute contains a Converters class object. The functions of this object returns always a string.</p><dl> 
<dt><b>TXN.f</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>An Fetches class.</dd>
</dl>
<p>This attribute contains a Fetches class object.</p><dl> 
<dt><b>TXN.sf</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>An Fetches class.</dd>
</dl>
<p>This attribute contains a Fetches class object. The functions of this object returns always a string.</p><dl> 
<dt><b>TXN.req</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>An Channel class.</dd>
</dl>
<p>This attribute contains a channel class object for the request buffer.</p><dl> 
<dt><b>TXN.res</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>An Channel class.</dd>
</dl>
<p>This attribute contains a channel class object for the response buffer.</p><dl> 
<dt><b>TXN.http</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>An HTTP class.</dd>
</dl>
<p>This attribute contains a HTTP class object. It is available only if the proxy has the &quot;mode http&quot; enabled.</p><dl> 
<dt><b>TXN.http_req</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>An HTTPMessage class.</dd>
</dl>
<p>This attribute contains the request HTTPMessage class object. It is available only if the proxy has the &quot;mode http&quot; enabled and only in the <b>filters</b> context.</p><dl> 
<dt><b>TXN.http_res</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>An HTTPMessage class.</dd>
</dl>
<p>This attribute contains the response HTTPMessage class object. It is available only if the proxy has the &quot;mode http&quot; enabled and only in the <b>filters</b> context.</p><dl> 
<dt><b>TXN.log(TXN, loglevel, msg)</b></dt> 
<dd>This function sends a log. The log is sent, according with the HAProxy configuration file, to the loggers relevant to the current context and/or to stderr if it is allowed. <p>The exact behaviour depends on tune.lua.log.loggers and tune.lua.log.stderr.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>loglevel</b> (<b>integer</b>) -- Is the log level associated with the message. It is a number between 0 and 7.</li> <li><b>msg</b> (<b>string</b>) -- The log content.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>core.emerg</b>, <b>core.alert</b>, <b>core.crit</b>, <b>core.err</b>, <b>core.warning</b>, <b>core.notice</b>, <b>core.info</b>, <b>core.debug</b> (log level definitions)</dd> 
<dt><b>See</b></dt> 
<dd><b>TXN.deflog()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>TXN.Debug()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>TXN.Info()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>TXN.Warning()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>TXN.Alert()</b></dd>
</dl>
<dl> 
<dt><b>TXN.deflog(TXN, msg)</b></dt> 
<dd>Sends a log line with the default loglevel for the proxy associated with the transaction.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>msg</b> (<b>string</b>) -- The log content.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>TXN.log()</b></dd>
</dl>
<dl> 
<dt><b>TXN.Debug(txn, msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>msg</b> (<b>string</b>) -- The log content.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>TXN.log()</b></dd>
</dl>
<p>Does the same job as:</p>
<pre>function Debug(txn, msg)
  TXN.log(txn, core.debug, msg)
end
</pre>
<dl> 
<dt><b>TXN.Info(txn, msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>msg</b> (<b>string</b>) -- The log content.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>TXN.log()</b></dd>
</dl>
<p>Does the same job as:</p>
<pre>function Info(txn, msg)
  TXN.log(txn, core.info, msg)
end
</pre>
<dl> 
<dt><b>TXN.Warning(txn, msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>msg</b> (<b>string</b>) -- The log content.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>TXN.log()</b></dd>
</dl>
<p>Does the same job as:</p>
<pre>function Warning(txn, msg)
  TXN.log(txn, core.warning, msg)
end
</pre>
<dl> 
<dt><b>TXN.Alert(txn, msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>msg</b> (<b>string</b>) -- The log content.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>TXN.log()</b></dd>
</dl>
<p>Does the same job as:</p>
<pre>function Alert(txn, msg)
  TXN.log(txn, core.alert, msg)
end
</pre>
<dl> 
<dt><b>TXN.get_priv(txn)</b></dt> 
<dd>Return Lua data stored in the current transaction (with the <i>TXN.set_priv()</i>) function. If no data are stored, it returns a nil value.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the opaque data previously stored, or nil if nothing is available.</dd>
</dl>
<dl> 
<dt><b>TXN.set_priv(txn, data)</b></dt> 
<dd>Store any data in the current HAProxy transaction. This action replaces the old stored data.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>data</b> (<b>opaque</b>) -- The data which is stored in the transaction.</li>
</ul>
<dl> 
<dt><b>TXN.set_var(TXN, var, value[, ifexist])</b></dt> 
<dd>Converts a Lua type in a HAProxy type and store it in a variable &lt;var&gt;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>var</b> (<b>string</b>) -- The variable name according with the HAProxy variable syntax.</li> <li><b>value</b> (<b>type</b>) -- The value associated to the variable. The type can be string or integer.</li> <li><b>ifexist</b> (<b>boolean</b>) -- If this parameter is set to true the variable will only be set if it was defined elsewhere (i.e. used within the configuration). For global variables (using the &quot;proc&quot; scope), they will only be updated and never created. It is highly recommended to always set this to true.</li>
</ul>
<dl> 
<dt><b>TXN.unset_var(TXN, var)</b></dt> 
<dd>Unset the variable &lt;var&gt;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>var</b> (<b>string</b>) -- The variable name according with the HAProxy variable syntax.</li>
</ul>
<dl> 
<dt><b>TXN.get_var(TXN, var)</b></dt> 
<dd>Returns data stored in the variable &lt;var&gt; converter in Lua type.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>var</b> (<b>string</b>) -- The variable name according with the HAProxy variable syntax.</li>
</ul>
<dl> 
<dt><b>TXN.reply([reply])</b></dt> 
<dd>Return a new reply object</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>reply</b> (<b>table</b>) -- A table containing info to initialize the reply fields.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A Reply class object.</dd>
</dl>
<p>The table used to initialized the reply object may contain following entries :</p> <ul> <li>status : The reply status code. the code 200 is used by default.</li> <li>reason : The reply reason. The reason corresponding to the status code is used by default.</li> <li>headers : A list of headers, indexed by header name. Empty by default. For a given name, multiple values are possible, stored in an ordered list.</li> <li>body : The reply body, empty by default.</li>
</ul>

<pre>local reply = txn:reply{
    status  = 400,
    reason  = &quot;Bad request&quot;,
    headers = {
        [&quot;content-type&quot;]  = { &quot;text/html&quot; },
        [&quot;cache-control&quot;] = {&quot;no-cache&quot;, &quot;no-store&quot; }
    },
    body = &quot;&lt;html&gt;&lt;body&gt;&lt;h1&gt;invalid request&lt;h1&gt;&lt;/body&gt;&lt;/html&gt;&quot;
}
</pre>
<dl> 
<dt><b>TXN.done(txn[, reply])</b></dt> 
<dd>This function terminates processing of the transaction and the associated session and optionally reply to the client for HTTP sessions.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>reply</b> (<b>class_reply</b>) -- The class reply object to return to the client.</li>
</ul>
<p>This functions can be used when a critical error is detected or to terminate processing after some data have been returned to the client (eg: a redirect). To do so, a reply may be provided. This object is optional and may contain a status code, a reason, a header list and a body. All these fields are optional. When not provided, the default values are used. By default, with an empty reply object, an empty HTTP 200 response is returned to the client. If no reply object is provided, the transaction is terminated without any reply. If a reply object is provided, it must not exceed the buffer size once converted into the internal HTTP representation. Because for now there is no easy way to be sure it fits, it is probably better to keep it reasonably small.</p>
<p>The reply object may be fully created in lua or the class Reply may be used to create it.</p>
<pre>local reply = txn:reply()
reply:set_status(400, &quot;Bad request&quot;)
reply:add_header(&quot;content-type&quot;, &quot;text/html&quot;)
reply:add_header(&quot;cache-control&quot;, &quot;no-cache&quot;)
reply:add_header(&quot;cache-control&quot;, &quot;no-store&quot;)
reply:set_body(&quot;&lt;html&gt;&lt;body&gt;&lt;h1&gt;invalid request&lt;h1&gt;&lt;/body&gt;&lt;/html&gt;&quot;)
txn:done(reply)
</pre>

<pre>txn:done{
    status  = 400,
    reason  = &quot;Bad request&quot;,
    headers = {
        [&quot;content-type&quot;]  = { &quot;text/html&quot; },
        [&quot;cache-control&quot;] = { &quot;no-cache&quot;, &quot;no-store&quot; },
    },
    body = &quot;&lt;html&gt;&lt;body&gt;&lt;h1&gt;invalid request&lt;h1&gt;&lt;/body&gt;&lt;/html&gt;&quot;
}
</pre>
<p><b>Warning:</b></p> <p>It does not make sense to call this function from sample-fetches. In this case the behavior is the same than core.done(): it finishes the Lua execution. The transaction is really aborted only from an action registered function.</p>
<dl> 
<dt><b>see</b></dt> 
<dd><b>TXN.reply()</b>, <b>Reply</b></dd>
</dl>
<dl> 
<dt><b>TXN.set_fc_tos(txn, tos)</b></dt> 
<dd>Is used to set the TOS or DSCP field value of packets sent to the client to the value passed in &quot;tos&quot; on platforms which support this.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>tos</b> (<b>integer</b>) -- The new TOS os DSCP.</li>
</ul>
<dl> 
<dt><b>TXN.set_fc_mark(txn, mark)</b></dt> 
<dd>Is used to set the Netfilter MARK on all packets sent to the client to the value passed in &quot;mark&quot; on platforms which support it.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>mark</b> (<b>integer</b>) -- The mark value.</li>
</ul>
<dl> 
<dt><b>TXN.set_loglevel(txn, loglevel)</b></dt> 
<dd>Is used to change the log level of the current request. The &quot;loglevel&quot; must be an integer between 0 and 7 or the special value -1 to disable logging.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>txn</b> (<b>class_txn</b>) -- The class txn object containing the data.</li> <li><b>loglevel</b> (<b>integer</b>) -- The required log level. This variable can be one of</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>core.silent</b>, <b>core.emerg</b>, <b>core.alert</b>, <b>core.crit</b>, <b>core.err</b>, <b>core.warning</b>, <b>core.notice</b>, <b>core.info</b>, <b>core.debug</b> (log level definitions)</dd>
</dl>
<dl> 
<dt><b>TXN.set_mark(txn, mark)</b></dt> 
<dd>Alias for <b>TXN.set_fc_mark()</b>. <p><b>Warning:</b></p> </dd>
</dl> <p>This function is deprecated. <b>TXN.set_fc_mark()</b> must be used instead.</p><dl> 
<dt><b>TXN.set_tos(txn, tos)</b></dt> 
<dd>Alias for <b>TXN.set_fc_tos()</b>. <p><b>Warning:</b></p> </dd>
</dl> <p>This function is deprecated. <b>TXN.set_fc_tos()</b> must be used instead.</p><dl> 
<dt><b>TXN.set_priority_class(txn, prio)</b></dt> 
<dd>This function adjusts the priority class of the transaction. The value should be within the range -2047..2047. Values outside this range will be truncated. <p>See the HAProxy configuration.txt file keyword &quot;http-request&quot; action &quot;set-priority-class&quot; for details.</p> </dd>
</dl><dl> 
<dt><b>TXN.set_priority_offset(txn, prio)</b></dt> 
<dd>This function adjusts the priority offset of the transaction. The value should be within the range -524287..524287. Values outside this range will be truncated. <p>See the HAProxy configuration.txt file keyword &quot;http-request&quot; action &quot;set-priority-offset&quot; for details.</p> </dd>
</dl><dl> 
<dt><b>class Reply()</b></dt> 
<dd><b>context</b>: action <p>This class represents a HTTP response message. It provides some methods to enrich it. Once converted into the internal HTTP representation, the response message must not exceed the buffer size. Because for now there is no easy way to be sure it fits, it is probably better to keep it reasonably small.</p> <p>See tune.bufsize in the configuration manual for details.</p> </dd>
</dl>
<pre>local reply = txn:reply({status = 400}) -- default HTTP 400 reason-phase used
reply:add_header(&quot;content-type&quot;, &quot;text/html&quot;)
reply:add_header(&quot;cache-control&quot;, &quot;no-cache&quot;)
reply:add_header(&quot;cache-control&quot;, &quot;no-store&quot;)
reply:set_body(&quot;&lt;html&gt;&lt;body&gt;&lt;h1&gt;invalid request&lt;h1&gt;&lt;/body&gt;&lt;/html&gt;&quot;)
</pre>
<dl> 
<dt><b>see</b></dt> 
<dd><b>TXN.reply()</b></dd>
</dl>
<dl> 
<dt><b>Reply.status</b></dt> 
<dd>The reply status code. By default, the status code is set to 200.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<dl> 
<dt><b>Reply.reason</b></dt> 
<dd>The reason string describing the status code.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>string</dd>
</dl>
<dl> 
<dt><b>Reply.headers</b></dt> 
<dd>A table indexing all reply headers by name. To each name is associated an ordered list of values.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>Lua table</dd>
</dl>

<pre>{
  [&quot;content-type&quot;]  = { &quot;text/html&quot; },
  [&quot;cache-control&quot;] = {&quot;no-cache&quot;, &quot;no-store&quot; },
  x_header_name     = { &quot;value1&quot;, &quot;value2&quot;, ... }
  ...
}
</pre>
<dl> 
<dt><b>Reply.body</b></dt> 
<dd>The reply payload.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>string</dd>
</dl>
<dl> 
<dt><b>Reply.set_status(REPLY, status[, reason])</b></dt> 
<dd>Set the reply status code and optionally the reason-phrase. If the reason is not provided, the default reason corresponding to the status code is used.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>reply</b> (<b>class_reply</b>) -- The related Reply object.</li> <li><b>status</b> (<b>integer</b>) -- The reply status code.</li> <li><b>reason</b> (<b>string</b>) -- The reply status reason (optional).</li>
</ul>
<dl> 
<dt><b>Reply.add_header(REPLY, name, value)</b></dt> 
<dd>Add a header to the reply object. If the header does not already exist, a new entry is created with its name as index and a one-element list containing its value as value. Otherwise, the header value is appended to the ordered list of values associated to the header name.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>reply</b> (<b>class_reply</b>) -- The related Reply object.</li> <li><b>name</b> (<b>string</b>) -- The header field name.</li> <li><b>value</b> (<b>string</b>) -- The header field value.</li>
</ul>
<dl> 
<dt><b>Reply.del_header(REPLY, name)</b></dt> 
<dd>Remove all occurrences of a header name from the reply object.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>reply</b> (<b>class_reply</b>) -- The related Reply object.</li> <li><b>name</b> (<b>string</b>) -- The header field name.</li>
</ul>
<dl> 
<dt><b>Reply.set_body(REPLY, body)</b></dt> 
<dd>Set the reply payload.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>reply</b> (<b>class_reply</b>) -- The related Reply object.</li> <li><b>body</b> (<b>string</b>) -- The reply payload.</li>
</ul>
<dl> 
<dt><b>class Socket()</b></dt> 
<dd>This class must be compatible with the Lua Socket class. Only the 'client' functions are available. See the Lua Socket documentation: <p>&lt;http://w3.impa.br/~diego/software/luasocket/tcp.html&gt;</p> </dd>
</dl><dl> 
<dt><b>Socket.close(socket)</b></dt> 
<dd>Closes a TCP object. The internal socket used by the object is closed and the local address to which the object was bound is made available to other applications. No further operations (except for further calls to the close method) are allowed on a closed Socket.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>socket</b> (<b>class_socket</b>) -- Is the manipulated Socket.</dd>
</dl>
<p>Note: It is important to close all used sockets once they are not needed, since, in many systems, each socket uses a file descriptor, which are limited system resources. Garbage-collected objects are automatically closed before destruction, though.</p><dl> 
<dt><b>Socket.connect(socket, address[, port])</b></dt> 
<dd>Attempts to connect a socket object to a remote host. <p>In case of error, the method returns nil followed by a string describing the error. In case of success, the method returns 1.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>socket</b> (<b>class_socket</b>) -- Is the manipulated Socket.</li> <li><b>address</b> (<b>string</b>) -- can be an IP address or a host name. See below for more information.</li> <li><b>port</b> (<b>integer</b>) -- must be an integer number in the range [1..64K].</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>1 or nil.</dd>
</dl>
<p>An address field extension permits to use the connect() function to connect to other stream than TCP. The syntax containing a simpleipv4 or ipv6 address is the basically expected format. This format requires the port.</p>
<p>Other format accepted are a socket path like &quot;/socket/path&quot;, it permits to connect to a socket. Abstract namespaces are supported with the prefix &quot;abns@&quot;, and finally a file descriptor can be passed with the prefix &quot;fd@&quot;. The prefix &quot;ipv4@&quot;, &quot;ipv6@&quot; and &quot;unix@&quot; are also supported. The port can be passed int the string. The syntax &quot;127.0.0.1:1234&quot; is valid. In this case, the parameter <i>port</i> must not be set.</p><dl> 
<dt><b>Socket.connect_ssl(socket, address, port)</b></dt> 
<dd>Same behavior than the function socket:connect, but uses SSL.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>socket</b> (<b>class_socket</b>) -- Is the manipulated Socket.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>1 or nil.</dd>
</dl>
<dl> 
<dt><b>Socket.getpeername(socket)</b></dt> 
<dd>Returns information about the remote side of a connected client object. <p>Returns a string with the IP address of the peer, followed by the port number that peer is using for the connection. In case of error, the method returns nil.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>socket</b> (<b>class_socket</b>) -- Is the manipulated Socket.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string containing the server information.</dd>
</dl>
<dl> 
<dt><b>Socket.getsockname(socket)</b></dt> 
<dd>Returns the local address information associated to the object. <p>The method returns a string with local IP address and a number with the port. In case of error, the method returns nil.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>socket</b> (<b>class_socket</b>) -- Is the manipulated Socket.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string containing the client information.</dd>
</dl>
<dl> 
<dt><b>Socket.receive(socket[, pattern[, prefix]])</b></dt> 
<dd>Reads data from a client object, according to the specified read pattern. Patterns follow the Lua file I/O format, and the difference in performance between all patterns is negligible.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>socket</b> (<b>class_socket</b>) -- Is the manipulated Socket.</li> <li><b>pattern</b> (<b>string|integer</b>) -- Describe what is required (see below).</li> <li><b>prefix</b> (<b>string</b>) -- A string which will be prefix the returned data.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string containing the required data or nil.</dd>
</dl>
<p>Pattern can be any of the following:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>`*a`</b>: reads from the socket until the connection is closed. No</dt> 
<dd>end-of-line translation is performed;</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>`*l`</b>: reads a line of text from the Socket. The line is terminated by a</dt> 
<dd>LF character (ASCII 10), optionally preceded by a CR character (ASCII 13). The CR and LF characters are not included in the returned line. In fact, all CR characters are ignored by the pattern. This is the default pattern.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>number</b>: causes the method to read a specified number of bytes from the</dt> 
<dd>Socket. Prefix is an optional string to be concatenated to the beginning of any received data before return.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>empty</b>: If the pattern is left empty, the default option is <i>*l</i>.</dd>
</dl>
<p>If successful, the method returns the received pattern. In case of error, the method returns nil followed by an error message which can be the string 'closed' in case the connection was closed before the transmission was completed or the string 'timeout' in case there was a timeout during the operation. Also, after the error message, the function returns the partial result of the transmission.</p>
<p>Important note: This function was changed severely. It used to support multiple patterns (but I have never seen this feature used) and now it doesn't anymore. Partial results used to be returned in the same way as successful results. This last feature violated the idea that all functions should return nil on error. Thus it was changed too.</p><dl> 
<dt><b>Socket.send(socket, data[, start[, end]])</b></dt> 
<dd>Sends data through client object.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>socket</b> (<b>class_socket</b>) -- Is the manipulated Socket.</li> <li><b>data</b> (<b>string</b>) -- The data that will be sent.</li> <li><b>start</b> (<b>integer</b>) -- The start position in the buffer of the data which will be sent.</li> <li><b>end</b> (<b>integer</b>) -- The end position in the buffer of the data which will be sent.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>see below.</dd>
</dl>
<p>Data is the string to be sent. The optional arguments i and j work exactly like the standard string.sub Lua function to allow the selection of a substring to be sent.</p>
<p>If successful, the method returns the index of the last byte within [start, end] that has been sent. Notice that, if start is 1 or absent, this is effectively the total number of bytes sent. In case of error, the method returns nil, followed by an error message, followed by the index of the last byte within [start, end] that has been sent. You might want to try again from the byte following that. The error message can be 'closed' in case the connection was closed before the transmission was completed or the string 'timeout' in case there was a timeout during the operation.</p>
<p>Note: Output is not buffered. For small strings, it is always better to concatenate them in Lua (with the '..' operator) and send the result in one call instead of calling the method several times.</p><dl> 
<dt><b>Socket.setoption(socket, option[, value])</b></dt> 
<dd>Just implemented for compatibility, this cal does nothing.</dd>
</dl><dl> 
<dt><b>Socket.settimeout(socket, value[, mode])</b></dt> 
<dd>Changes the timeout values for the object. All I/O operations are blocking. That is, any call to the methods send, receive, and accept will block indefinitely, until the operation completes. The settimeout method defines a limit on the amount of time the I/O methods can block. When a timeout time has elapsed, the affected methods give up and fail with an error code. <p>The amount of time to wait is specified as the value parameter, in seconds.</p> <p>The timeout modes are not implemented, the only settable timeout is the inactivity time waiting for complete the internal buffer send or waiting for receive data.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>socket</b> (<b>class_socket</b>) -- Is the manipulated Socket.</li> <li><b>value</b> (<b>float</b>) -- The timeout value. Use floating point to specify milliseconds.</li>
</ul>
<dl> 
<dt><b>class Regex()</b></dt> 
<dd>This class allows the usage of HAProxy regexes because classic lua doesn't provides regexes. This class inherits the HAProxy compilation options, so the regexes can be libc regex, pcre regex or pcre JIT regex. <p>The expression matching number is limited to 20 per regex. The only available option is case sensitive.</p> <p>Because regexes compilation is a heavy process, it is better to define all your regexes in the <b>body context</b> and use it during the runtime.</p> </dd>
</dl>
<pre>-- Create the regex
st, regex = Regex.new(&quot;needle (..) (...)&quot;, true);
-- Check compilation errors
if st == false then
  print &quot;error: &quot; .. regex
end
-- Match the regexes
print(regex:exec(&quot;Looking for a needle in the haystack&quot;)) -- true
print(regex:exec(&quot;Lokking for a cat in the haystack&quot;))    -- false
-- Extract words
st, list = regex:match(&quot;Looking for a needle in the haystack&quot;)
print(st)      -- true
print(list[1]) -- needle in the
print(list[2]) -- in
print(list[3]) -- the
</pre>
<dl> 
<dt><b>Regex.new(regex, case_sensitive)</b></dt> 
<dd>Create and compile a regex.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>regex</b> (<b>string</b>) -- The regular expression according with the libc or pcre standard</li> <li><b>case_sensitive</b> (<b>boolean</b>) -- Match is case sensitive or not.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>boolean status and Regex class or string containing fail reason.</dd>
</dl>
<dl> 
<dt><b>Regex.exec(regex, str)</b></dt> 
<dd>Execute the regex.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>regex</b> (<b>class_regex</b>) -- A Regex class object.</li> <li><b>str</b> (<b>string</b>) -- The input string will be compared with the compiled regex.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a boolean status according with the match result.</dd>
</dl>
<dl> 
<dt><b>Regex.match(regex, str)</b></dt> 
<dd>Execute the regex and return matched expressions.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>map</b> (<b>class_map</b>) -- A Regex class object.</li> <li><b>str</b> (<b>string</b>) -- The input string will be compared with the compiled regex.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a boolean status according with the match result, and a table containing all the string matched in order of declaration.</dd>
</dl>
<dl> 
<dt><b>class Map()</b></dt> 
<dd>This class permits to do some lookups in HAProxy maps. The declared maps can be modified during the runtime through the HAProxy management socket.</dd>
</dl>
<pre>default = &quot;usa&quot;
-- Create and load map
geo = Map.new(&quot;geo.map&quot;, Map._ip);
-- Create new fetch that returns the user country
core.register_fetches(&quot;country&quot;, function(txn)
  local src;
  local loc;
  src = txn.f:fhdr(&quot;x-forwarded-for&quot;);
  if (src == nil) then
    src = txn.f:src()
    if (src == nil) then
      return default;
    end
  end
  -- Perform lookup
  loc = geo:lookup(src);
  if (loc == nil) then
    return default;
  end
  return loc;
end);
</pre>
<dl> 
<dt><b>Map._int</b></dt> 
<dd>See the HAProxy configuration.txt file, chapter &quot;Using ACLs and fetching samples&quot; and subchapter &quot;ACL basics&quot; to understand this pattern matching method. <p>Note that <b>Map.int</b> is also available for compatibility.</p> </dd>
</dl><dl> 
<dt><b>Map._ip</b></dt> 
<dd>See the HAProxy configuration.txt file, chapter &quot;Using ACLs and fetching samples&quot; and subchapter &quot;ACL basics&quot; to understand this pattern matching method. <p>Note that <b>Map.ip</b> is also available for compatibility.</p> </dd>
</dl><dl> 
<dt><b>Map._str</b></dt> 
<dd>See the HAProxy configuration.txt file, chapter &quot;Using ACLs and fetching samples&quot; and subchapter &quot;ACL basics&quot; to understand this pattern matching method. <p>Note that <b>Map.str</b> is also available for compatibility.</p> </dd>
</dl><dl> 
<dt><b>Map._beg</b></dt> 
<dd>See the HAProxy configuration.txt file, chapter &quot;Using ACLs and fetching samples&quot; and subchapter &quot;ACL basics&quot; to understand this pattern matching method. <p>Note that <b>Map.beg</b> is also available for compatibility.</p> </dd>
</dl><dl> 
<dt><b>Map._sub</b></dt> 
<dd>See the HAProxy configuration.txt file, chapter &quot;Using ACLs and fetching samples&quot; and subchapter &quot;ACL basics&quot; to understand this pattern matching method. <p>Note that <b>Map.sub</b> is also available for compatibility.</p> </dd>
</dl><dl> 
<dt><b>Map._dir</b></dt> 
<dd>See the HAProxy configuration.txt file, chapter &quot;Using ACLs and fetching samples&quot; and subchapter &quot;ACL basics&quot; to understand this pattern matching method. <p>Note that <b>Map.dir</b> is also available for compatibility.</p> </dd>
</dl><dl> 
<dt><b>Map._dom</b></dt> 
<dd>See the HAProxy configuration.txt file, chapter &quot;Using ACLs and fetching samples&quot; and subchapter &quot;ACL basics&quot; to understand this pattern matching method. <p>Note that <b>Map.dom</b> is also available for compatibility.</p> </dd>
</dl><dl> 
<dt><b>Map._end</b></dt> 
<dd>See the HAProxy configuration.txt file, chapter &quot;Using ACLs and fetching samples&quot; and subchapter &quot;ACL basics&quot; to understand this pattern matching method.</dd>
</dl><dl> 
<dt><b>Map._reg</b></dt> 
<dd>See the HAProxy configuration.txt file, chapter &quot;Using ACLs and fetching samples&quot; and subchapter &quot;ACL basics&quot; to understand this pattern matching method. <p>Note that <b>Map.reg</b> is also available for compatibility.</p> </dd>
</dl><dl> 
<dt><b>Map.new(name, method)</b></dt> 
<dd>Creates and load a map.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- Is the name referencing the map.</li> <li><b>method</b> (<b>integer</b>) -- Is the map pattern matching method. See the attributes of the Map class.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a class Map object.</dd> 
<dt><b>See</b></dt> 
<dd>The Map attributes: <b>Map._int</b>, <b>Map._ip</b>, <b>Map._str</b>, <b>Map._beg</b>, <b>Map._sub</b>, <b>Map._dir</b>, <b>Map._dom</b>, <b>Map._end</b> and <b>Map._reg</b>.</dd>
</dl>
<dl> 
<dt><b>Map.lookup(map, str)</b></dt> 
<dd>Perform a lookup in a map.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>map</b> (<b>class_map</b>) -- Is the class Map object.</li> <li><b>str</b> (<b>string</b>) -- Is the string used as key.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string containing the result or nil if no match.</dd>
</dl>
<dl> 
<dt><b>Map.slookup(map, str)</b></dt> 
<dd>Perform a lookup in a map.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>map</b> (<b>class_map</b>) -- Is the class Map object.</li> <li><b>str</b> (<b>string</b>) -- Is the string used as key.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string containing the result or empty string if no match.</dd>
</dl>
<dl> 
<dt><b>class Patref()</b></dt> 
<dd>Patref object corresponds to the internal HAProxy pat_ref element which is used to store ACL and MAP elements. It is identified by its name (reference) which often is a filename, unless it is prefixed by 'virt@' for virtual references or 'opt@' for references that don't necessarily point to real file. From Lua, Patref class object may be used to directly manipulate existing pattern reference storage. For convenience, Patref objects may be directly accessed and listed as a table thanks to index and pairs metamethods. Note however that for the index metamethod, in case of duplicated entries, only the first matching entry is returned. <p><b>Warning:</b></p> </dd>
</dl> <p>Not meant to be shared between multiple contexts. If multiple contexts need to work on the same pattern reference, each context should have its own patref object.</p><p>Patref object is obtained using the <b>core.get_patref()</b> function</p><dl> 
<dt><b>Patref.get_name(ref)</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>the name of the pattern reference object.</dd>
</dl>
<dl> 
<dt><b>Patref.is_map(ref)</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>true if the pattern reference is used to handle maps instead of acl, false otherwise.</dd>
</dl>
<dl> 
<dt><b>Patref.purge(ref)</b></dt> 
<dd>Completely prune all pattern reference entries pointed to by Patref object. This special operation doesn't require committing.</dd>
</dl><dl> 
<dt><b>Patref.prepare(ref)</b></dt> 
<dd>Create a new empty version for Patref Object. It can be used to manipulate the Patref object with update methods without applying the updates until the commit() method is called.</dd>
</dl><dl> 
<dt><b>Patref.commit(ref)</b></dt> 
<dd>Tries to commit pending Patref object updates, that is updates made to the local object will be committed to the underlying pattern reference storage in an atomic manner upon success. Upon failure, local pending updates are lost. Upon success, all other pending updates on the pattern reference (e.g.: &quot;prepare&quot; from the cli or from other Patref Lua objects) started before the new one will be pruned.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>true on success and nil on failure (followed by an error message).</dd>
</dl>
<p>See <b>Patref.prepare()</b> and <b>Patref.giveup()</b></p><dl> 
<dt><b>Patref.giveup(ref)</b></dt> 
<dd>Drop the pending patref version created using Patref:prepare(): get back to live dataset.</dd>
</dl><dl> 
<dt><b>Patref.add(ref, key[, value])</b></dt> 
<dd>Add a new key to the pattern reference, with associated value for maps.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>key</b> (<b>string</b>) -- the string used as a key</li> <li><b>value</b> (<b>string</b>) -- the string used as value to be associated with the key (only relevant for maps)</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>true on success and nil on failure (followed by an error message).</dd>
</dl>
<p><b>Note:</b></p> <p>Affects the live pattern reference version, unless <b>Patref.prepare()</b> was called and is still ongoing (waiting for commit or giveup)</p><dl> 
<dt><b>patref.add_bulk(ref, table)</b></dt> 
<dd>Adds multiple entries at once to the Pattern reference. It is recommended to use this one over <b>Patref.prepare()</b> to add a lot of entries at once because this one is more efficient.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>table</b> (<b>table</b>) -- <p>For ACL, a table of keys strings: t[0] = &quot;key1&quot;, t[1] = &quot;key2&quot;...</p> <p>For Maps, a table of key:value string pairs: t[&quot;key&quot;] = &quot;value&quot;</p>  </dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>true on success and nil on failure (followed by an error message).</dd>
</dl>
<p><b>Note:</b></p> <p>Affects the live pattern reference version, unless <b>Patref.prepare()</b> was called and is still pending (waiting for commit or giveup)</p><dl> 
<dt><b>Patref.del(ref, key)</b></dt> 
<dd>Delete all entries matching the input key in the pattern reference. In case of duplicate keys, all keys are removed.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>key</b> (<b>string</b>) -- the string used as a key</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>true on success and false on failure.</dd>
</dl>
<p><b>Note:</b></p> <p>Affects the live pattern reference version, unless <b>Patref.prepare()</b> was called and is still ongoing (waiting for commit or giveup)</p><dl> 
<dt><b>Patref.set(ref, key, value[, force])</b></dt> 
<dd>Only relevant for maps. Set existing entries matching key to the provided value. In case of duplicate keys, all matching keys will be set to the new value.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>key</b> (<b>string</b>) -- the string used as a key</li> <li><b>value</b> (<b>string</b>) -- the string used as value</li> <li><b>force</b> (<b>boolean</b>) -- create the entry if it doesn't exist (optional, defaults to false)</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>true on success and nil on failure (followed by an error message)</dd>
</dl>
<p><b>Note:</b></p> <p>Affects the live pattern reference version, unless <b>Patref.prepare()</b> was called and is still ongoing (waiting for commit or giveup)</p><dl> 
<dt><b>Patref.event_sub(ref, event_types, func)</b></dt> 
<dd>Register a function that will be called on specific PAT_REF events. See <b>core.event_sub()</b> for generalities. Please note however that for performance reasons pattern reference events can only be subscribed per pattern reference (not globally). What this means is that the provided callback function will only be called for events affecting the pattern reference pointed by the Patref object (ref) passed as parameter. <p>If you want to be notified for events on a given set of pattern references, it is still possible to perform as many per-patref subscriptions as needed.</p> <p>Also, for PAT_REF events, no event data is provided (known as &quot;event_data&quot; in callback function's prototype from <b>core.event_sub()</b>)</p> <p>The list of the available event types for the PAT_REF family are:</p> </dd>
</dl> <ul> <li><b>PAT_REF_ADD</b>: element was added to the current version of the pattern reference</li> <li><b>PAT_REF_DEL</b>: element was deleted from the current version of the pattern reference</li> <li><b>PAT_REF_SET</b>: element was modified in the current version of the pattern reference</li> <li><b>PAT_REF_CLEAR</b>: all elements were cleared from the current version of the pattern reference</li> <li><b>PAT_REF_COMMIT</b>: pending element(s) was/were committed in the current version of the pattern reference</li>
</ul>
<p><b>Note:</b></p> <p>Use <b>PAT_REF</b> in <b>event_types</b> to subscribe to all pattern reference events types at once.</p><p>Here is a working example showing how to trigger a callback function for the pattern reference associated to file &quot;test.map&quot;:</p>
<pre>core.register_init(function()
  -- We assume that &quot;test.map&quot; is a map file referenced in haproxy config
  -- file, thus it is loaded during config parsing and is expected to be
  -- available at init Lua stage. Indeed, the below code wouldn't work if
  -- used directly within body context, as at that time the config is not
  -- fully parsed.
  local map_patref = core.get_patref(&quot;test.map&quot;)
  map_patref:event_sub({&quot;PAT_REF_ADD&quot;}, function(event, data, sub)
    -- in the patref event handler
    print(&quot;entry added!&quot;)
  end)
end)
</pre>
<dl> 
<dt><b>class AppletHTTP()</b></dt> 
<dd>This class is used with applets that requires the 'http' mode. The http applet can be registered with the <i>core.register_service()</i> function. They are used for processing an http request like a server in back of HAProxy. <p>This is an hello world sample code:</p> </dd>
</dl>
<pre>core.register_service(&quot;hello-world&quot;, &quot;http&quot;, function(applet)
   local response = &quot;Hello World !&quot;
   applet:set_status(200)
   applet:add_header(&quot;content-length&quot;, string.len(response))
   applet:add_header(&quot;content-type&quot;, &quot;text/plain&quot;)
   applet:start_response()
   applet:send(response)
end)
</pre>
<dl> 
<dt><b>AppletHTTP.c</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A Converters class</dd>
</dl>
<p>This attribute contains a Converters class object.</p><dl> 
<dt><b>AppletHTTP.sc</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A Converters class</dd>
</dl>
<p>This attribute contains a Converters class object. The functions of this object always return a string.</p><dl> 
<dt><b>AppletHTTP.f</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A Fetches class</dd>
</dl>
<p>This attribute contains a Fetches class object. Note that the applet execution place cannot access to a valid HAProxy core HTTP transaction, so some sample fetches related to the HTTP dependent values (hdr, path, ...) are not available.</p><dl> 
<dt><b>AppletHTTP.sf</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A Fetches class</dd>
</dl>
<p>This attribute contains a Fetches class object. The functions of this object always return a string. Note that the applet execution place cannot access to a valid HAProxy core HTTP transaction, so some sample fetches related to the HTTP dependent values (hdr, path, ...) are not available.</p><dl> 
<dt><b>AppletHTTP.method</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>string</dd>
</dl>
<p>The attribute method returns a string containing the HTTP method.</p><dl> 
<dt><b>AppletHTTP.version</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>string</dd>
</dl>
<p>The attribute version, returns a string containing the HTTP request version.</p><dl> 
<dt><b>AppletHTTP.path</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>string</dd>
</dl>
<p>The attribute path returns a string containing the HTTP request path.</p><dl> 
<dt><b>AppletHTTP.qs</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>string</dd>
</dl>
<p>The attribute qs returns a string containing the HTTP request query string.</p><dl> 
<dt><b>AppletHTTP.length</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<p>The attribute length returns an integer containing the HTTP body length.</p><dl> 
<dt><b>AppletHTTP.headers</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>table</dd>
</dl>
<p>The attribute headers returns a table containing the HTTP headers. The header names are always in lower case. As the header name can be encountered more than once in each request, the value is indexed with 0 as first index value. The table has this form:</p>
<pre>AppletHTTP.headers['&lt;header-name&gt;'][&lt;header-index&gt;] = &quot;&lt;header-value&gt;&quot;
AppletHTTP.headers[&quot;host&quot;][0] = &quot;www.test.com&quot;
AppletHTTP.headers[&quot;accept&quot;][0] = &quot;audio/basic q=1&quot;
AppletHTTP.headers[&quot;accept&quot;][1] = &quot;audio/*, q=0.2&quot;
AppletHTTP.headers[&quot;accept&quot;][2] = &quot;*/*, q=0.1&quot;
</pre>
<dl> 
<dt><b>AppletHTTP.set_status(applet, code[, reason])</b></dt> 
<dd>This function sets the HTTP status code for the response. The allowed code are from 100 to 599.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletHTTP</b>) -- An AppletHTTP class</li> <li><b>code</b> (<b>integer</b>) -- the status code returned to the client.</li> <li><b>reason</b> (<b>string</b>) -- the status reason returned to the client (optional).</li>
</ul>
<dl> 
<dt><b>AppletHTTP.add_header(applet, name, value)</b></dt> 
<dd>This function adds a header in the response. Duplicated headers are not collapsed. The special header <i>content-length</i> is used to determinate the response length. If it does not exist, a <i>transfer-encoding: chunked</i> is set, and all the write from the function <i>AppletHTTP:send()</i> become a chunk.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletHTTP</b>) -- An AppletHTTP class</li> <li><b>name</b> (<b>string</b>) -- the header name</li> <li><b>value</b> (<b>string</b>) -- the header value</li>
</ul>
<dl> 
<dt><b>AppletHTTP.start_response(applet)</b></dt> 
<dd>This function indicates to the HTTP engine that it can process and send the response headers. After this called we cannot add headers to the response; We cannot use the <i>AppletHTTP:send()</i> function if the <i>AppletHTTP:start_response()</i> is not called.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>applet</b> (<b>class_AppletHTTP</b>) -- An AppletHTTP class</dd>
</dl>
<dl> 
<dt><b>AppletHTTP.getline(applet)</b></dt> 
<dd>This function returns a string containing one line from the http body. If the data returned doesn't contains a final '\n' its assumed than its the last available data before the end of stream.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>applet</b> (<b>class_AppletHTTP</b>) -- An AppletHTTP class</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string. The string can be empty if we reach the end of the stream.</dd>
</dl>
<dl> 
<dt><b>AppletHTTP.receive(applet[, size])</b></dt> 
<dd>Reads data from the HTTP body, according to the specified read <i>size</i>. If the <i>size</i> is missing, the function tries to read all the content of the stream until the end. If the <i>size</i> is bigger than the http body, it returns the amount of data available.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletHTTP</b>) -- An AppletHTTP class</li> <li><b>size</b> (<b>integer</b>) -- the required read size.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>always return a string,the string can be empty is the connection is closed.</dd>
</dl>
<dl> 
<dt><b>AppletHTTP.send(applet, msg)</b></dt> 
<dd>Send the message <i>msg</i> on the http request body.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletHTTP</b>) -- An AppletHTTP class</li> <li><b>msg</b> (<b>string</b>) -- the message to send.</li>
</ul>
<dl> 
<dt><b>AppletHTTP.get_priv(applet)</b></dt> 
<dd>Return Lua data stored in the current transaction. If no data are stored, it returns a nil value.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>applet</b> (<b>class_AppletHTTP</b>) -- An AppletHTTP class</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the opaque data previously stored, or nil if nothing is available.</dd> 
<dt><b>See</b></dt> 
<dd><b>AppletHTTP.set_priv()</b></dd>
</dl>
<dl> 
<dt><b>AppletHTTP.set_priv(applet, data)</b></dt> 
<dd>Store any data in the current HAProxy transaction. This action replaces the old stored data.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletHTTP</b>) -- An AppletHTTP class</li> <li><b>data</b> (<b>opaque</b>) -- The data which is stored in the transaction.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>AppletHTTP.get_priv()</b></dd>
</dl>
<dl> 
<dt><b>AppletHTTP.set_var(applet, var, value[, ifexist])</b></dt> 
<dd>Converts a Lua type in a HAProxy type and store it in a variable &lt;var&gt;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletHTTP</b>) -- An AppletHTTP class</li> <li><b>var</b> (<b>string</b>) -- The variable name according with the HAProxy variable syntax.</li> <li><b>value</b> (<b>type</b>) -- The value associated to the variable. The type ca be string or integer.</li> <li><b>ifexist</b> (<b>boolean</b>) -- If this parameter is set to true the variable will only be set if it was defined elsewhere (i.e. used within the configuration). For global variables (using the &quot;proc&quot; scope), they will only be updated and never created. It is highly recommended to always set this to true.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>AppletHTTP.unset_var()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>AppletHTTP.get_var()</b></dd>
</dl>
<dl> 
<dt><b>AppletHTTP.unset_var(applet, var)</b></dt> 
<dd>Unset the variable &lt;var&gt;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletHTTP</b>) -- An AppletHTTP class</li> <li><b>var</b> (<b>string</b>) -- The variable name according with the HAProxy variable syntax.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>AppletHTTP.set_var()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>AppletHTTP.get_var()</b></dd>
</dl>
<dl> 
<dt><b>AppletHTTP.get_var(applet, var)</b></dt> 
<dd>Returns data stored in the variable &lt;var&gt; converter in Lua type.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletHTTP</b>) -- An AppletHTTP class</li> <li><b>var</b> (<b>string</b>) -- The variable name according with the HAProxy variable syntax.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>AppletHTTP.set_var()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>AppletHTTP.unset_var()</b></dd>
</dl>
<dl> 
<dt><b>class AppletTCP()</b></dt> 
<dd>This class is used with applets that requires the 'tcp' mode. The tcp applet can be registered with the <i>core.register_service()</i> function. They are used for processing a tcp stream like a server in back of HAProxy.</dd>
</dl><dl> 
<dt><b>AppletTCP.c</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A Converters class</dd>
</dl>
<p>This attribute contains a Converters class object.</p><dl> 
<dt><b>AppletTCP.sc</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A Converters class</dd>
</dl>
<p>This attribute contains a Converters class object. The functions of this object always return a string.</p><dl> 
<dt><b>AppletTCP.f</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A Fetches class</dd>
</dl>
<p>This attribute contains a Fetches class object.</p><dl> 
<dt><b>AppletTCP.sf</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A Fetches class</dd>
</dl>
<p>This attribute contains a Fetches class object.</p><dl> 
<dt><b>AppletTCP.getline(applet)</b></dt> 
<dd>This function returns a string containing one line from the stream. If the data returned doesn't contains a final '\n' its assumed than its the last available data before the end of stream.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>applet</b> (<b>class_AppletTCP</b>) -- An AppletTCP class</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string. The string can be empty if we reach the end of the stream.</dd>
</dl>
<dl> 
<dt><b>AppletTCP.receive(applet[, size[, timeout]])</b></dt> 
<dd>Reads data from the TCP stream, according to the specified read <i>size</i>. If the <i>size</i> is missing, the function tries to read all the content of the stream until the end. An optional timeout may be specified in milliseconds. In this case the function will return no longer than this delay, with the amount of available data, or nil if there is no data. An empty string is returned if the connection is closed.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletTCP</b>) -- An AppletTCP class</li> <li><b>size</b> (<b>integer</b>) -- the required read size.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>return nil if the timeout has expired and no data was available but can still be received. Otherwise, a string is returned, possibly an empty string if the connection is closed.</dd>
</dl>
<dl> 
<dt><b>AppletTCP.try_receive(applet)</b></dt> 
<dd>Reads available data from the TCP stream and returns immediately. Returns a string containing read bytes or nil if no bytes are available at that time. An empty string is returned if the connection is closed.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>applet</b> (<b>class_AppletTCP</b>) -- An AppletTCP class</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>return nil if no data was available but can still be received. Otherwise, a string is returned, possibly an empty string if the connection is closed.</dd>
</dl>
<dl> 
<dt><b>AppletTCP.send(appletmsg)</b></dt> 
<dd>Send the message on the stream.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletTCP</b>) -- An AppletTCP class</li> <li><b>msg</b> (<b>string</b>) -- the message to send.</li>
</ul>
<dl> 
<dt><b>AppletTCP.get_priv(applet)</b></dt> 
<dd>Return Lua data stored in the current transaction. If no data are stored, it returns a nil value.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>applet</b> (<b>class_AppletTCP</b>) -- An AppletTCP class</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the opaque data previously stored, or nil if nothing is available.</dd> 
<dt><b>See</b></dt> 
<dd><b>AppletTCP.set_priv()</b></dd>
</dl>
<dl> 
<dt><b>AppletTCP.set_priv(applet, data)</b></dt> 
<dd>Store any data in the current HAProxy transaction. This action replaces the old stored data.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletTCP</b>) -- An AppletTCP class</li> <li><b>data</b> (<b>opaque</b>) -- The data which is stored in the transaction.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>AppletTCP.get_priv()</b></dd>
</dl>
<dl> 
<dt><b>AppletTCP.set_var(applet, var, value[, ifexist])</b></dt> 
<dd>Converts a Lua type in a HAProxy type and stores it in a variable &lt;var&gt;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletTCP</b>) -- An AppletTCP class</li> <li><b>var</b> (<b>string</b>) -- The variable name according with the HAProxy variable syntax.</li> <li><b>value</b> (<b>type</b>) -- The value associated to the variable. The type can be string or integer.</li> <li><b>ifexist</b> (<b>boolean</b>) -- If this parameter is set to true the variable will only be set if it was defined elsewhere (i.e. used within the configuration). For global variables (using the &quot;proc&quot; scope), they will only be updated and never created. It is highly recommended to always set this to true.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>AppletTCP.unset_var()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>AppletTCP.get_var()</b></dd>
</dl>
<dl> 
<dt><b>AppletTCP.unset_var(applet, var)</b></dt> 
<dd>Unsets the variable &lt;var&gt;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletTCP</b>) -- An AppletTCP class</li> <li><b>var</b> (<b>string</b>) -- The variable name according with the HAProxy variable syntax.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>AppletTCP.unset_var()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>AppletTCP.set_var()</b></dd>
</dl>
<dl> 
<dt><b>AppletTCP.get_var(applet, var)</b></dt> 
<dd>Returns data stored in the variable &lt;var&gt; converter in Lua type.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>applet</b> (<b>class_AppletTCP</b>) -- An AppletTCP class</li> <li><b>var</b> (<b>string</b>) -- The variable name according with the HAProxy variable syntax.</li>
</ul>
<dl> 
<dt><b>See</b></dt> 
<dd><b>AppletTCP.unset_var()</b></dd> 
<dt><b>See</b></dt> 
<dd><b>AppletTCP.set_var()</b></dd>
</dl>
<dl> 
<dt><b>class StickTable()</b></dt> 
<dd><b>context</b>: task, action, sample-fetch <p>This class can be used to access the HAProxy stick tables from Lua.</p> </dd>
</dl><dl> 
<dt><b>StickTable.info()</b></dt> 
<dd>Returns stick table attributes as a Lua table. See HAProxy documentation for &quot;stick-table&quot; for canonical info, or check out example below.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>Lua table</dd>
</dl>
<p>Assume our table has IPv4 key and gpc0 and conn_rate &quot;columns&quot;:</p>
<pre>{
  expire=&lt;int&gt;,  # Value in ms
  size=&lt;int&gt;,    # Maximum table size
  used=&lt;int&gt;,    # Actual number of entries in table
  data={         # Data columns, with types as key, and periods as values
                   (-1 if type is not rate counter)
    conn_rate=&lt;int&gt;,
    gpc0=-1
  },
  length=&lt;int&gt;,  # max string length for string table keys, key length
                 # otherwise
  nopurge=&lt;boolean&gt;, # purge oldest entries when table is full
  type=&quot;ip&quot;      # can be &quot;ip&quot;, &quot;ipv6&quot;, &quot;integer&quot;, &quot;string&quot;, &quot;binary&quot;
}
</pre>
<dl> 
<dt><b>StickTable.lookup(key)</b></dt> 
<dd>Returns stick table entry for given &lt;key&gt;</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>key</b> (<b>string</b>) -- Stick table key (IP addresses and strings are supported)</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Lua table</dd>
</dl>
<dl> 
<dt><b>StickTable.dump([filter])</b></dt> 
<dd>Returns all entries in stick table. An optional filter can be used to extract entries with specific data values. Filter is a table with valid comparison operators as keys followed by data type name and value pairs. Check out the HAProxy docs for &quot;show table&quot; for more details. For the reference, the supported operators are:</dd>
</dl> <p>&quot;eq&quot;, &quot;ne&quot;, &quot;le&quot;, &quot;lt&quot;, &quot;ge&quot;, &quot;gt&quot;</p><p>For large tables, execution of this function can take a long time (for HAProxy standards). That's also true when filter is used, so take care and measure the impact.</p> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>filter</b> (<b>table</b>) -- Stick table filter</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Stick table entries (table)</dd>
</dl>
<p>See below for example filter, which contains 4 entries (or comparisons). (Maximum number of filter entries is 4, defined in the source code)</p>
<pre>local filter = {
  {&quot;gpc0&quot;, &quot;gt&quot;, 30}, {&quot;gpc1&quot;, &quot;gt&quot;, 20}}, {&quot;conn_rate&quot;, &quot;le&quot;, 10}
}
</pre>
<dl> 
<dt><b>class Act()</b></dt> 
<dd><b>context</b>: action <p>This class contains all return codes an action may return. It is the lua equivalent to HAProxy &quot;ACT_RET_*&quot; code.</p> </dd>
</dl>
<pre>core.register_action(&quot;deny&quot;, { &quot;http-req&quot; }, function (txn)
    return act.DENY
 end)
</pre>
<dl> 
<dt><b>act.CONTINUE</b></dt> 
<dd>This attribute is an integer (0). It instructs HAProxy to continue the current ruleset processing on the message. It is the default return code for a lua action.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<dl> 
<dt><b>act.STOP</b></dt> 
<dd>This attribute is an integer (1). It instructs HAProxy to stop the current ruleset processing on the message.</dd>
</dl><dl> 
<dt><b>act.YIELD</b></dt> 
<dd>This attribute is an integer (2). It instructs HAProxy to temporarily pause the message processing. It will be resumed later on the same rule. The corresponding lua script is re-executed for the start.</dd>
</dl><dl> 
<dt><b>act.ERROR</b></dt> 
<dd>This attribute is an integer (3). It triggers an internal errors The message processing is stopped and the transaction is terminated. For HTTP streams, an HTTP 500 error is returned to the client.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<dl> 
<dt><b>act.DONE</b></dt> 
<dd>This attribute is an integer (4). It instructs HAProxy to stop the message processing.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<dl> 
<dt><b>act.DENY</b></dt> 
<dd>This attribute is an integer (5). It denies the current message. The message processing is stopped and the transaction is terminated. For HTTP streams, an HTTP 403 error is returned to the client if the deny is returned during the request analysis. During the response analysis, a HTTP 502 error is returned and the server response is discarded.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<dl> 
<dt><b>act.ABORT</b></dt> 
<dd>This attribute is an integer (6). It aborts the current message. The message processing is stopped and the transaction is terminated. For HTTP streams, HAProxy assumes a response was already sent to the client. From the Lua actions point of view, when this code is used, the transaction is terminated with no reply.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<dl> 
<dt><b>act.INVALID</b></dt> 
<dd>This attribute is an integer (7). It triggers an internal errors. The message processing is stopped and the transaction is terminated. For HTTP streams, an HTTP 400 error is returned to the client if the error is returned during the request analysis. During the response analysis, a HTTP 502 error is returned and the server response is discarded.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>integer</dd>
</dl>
<dl> 
<dt><b>act:wake_time(milliseconds)</b></dt> 
<dd><b>context</b>: action <p>Set the script pause timeout to the specified time, defined in milliseconds.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>milliseconds</b> (<b>integer</b>) -- the required milliseconds.</dd>
</dl>
<p>This function may be used when a lua action returns <i>act.YIELD</i>, to force its wake-up at most after the specified number of milliseconds.</p><dl> 
<dt><b>class filter()</b></dt> 
<dd><b>context</b>: filter <p>This class contains return codes some filter callback functions may return. It also contains configuration flags and some helper functions. To understand how the filter API works, see <i>doc/internals/api/filters.txt</i> documentation.</p> </dd>
</dl><dl> 
<dt><b>filter.CONTINUE</b></dt> 
<dd>This attribute is an integer (1). It may be returned by some filter callback functions to instruct this filtering step is finished for this filter.</dd>
</dl><dl> 
<dt><b>filter.WAIT</b></dt> 
<dd>This attribute is an integer (0). It may be returned by some filter callback functions to instruct the filtering must be paused, waiting for more data or for an external event depending on this filter.</dd>
</dl><dl> 
<dt><b>filter.ERROR</b></dt> 
<dd>This attribute is an integer (-1). It may be returned by some filter callback functions to trigger an error.</dd>
</dl><dl> 
<dt><b>filter.FLT_CFG_FL_HTX</b></dt> 
<dd>This attribute is a flag corresponding to the filter flag FLT_CFG_FL_HTX. When it is set for a filter, it means the filter is able to filter HTTP streams.</dd>
</dl><dl> 
<dt><b>filter.register_data_filter(chn)</b></dt> 
<dd><b>context</b>: filter <p>Enable the data filtering on the channel <b>chn</b> for the current filter. It may be called at any time from any callback functions proceeding the data analysis.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>chn</b> (<b>class_Channel</b>) -- A Channel class.</dd>
</dl>
<dl> 
<dt><b>filter.unregister_data_filter(chn)</b></dt> 
<dd><b>context</b>: filter <p>Disable the data filtering on the channel <b>chn</b> for the current filter. It may be called at any time from any callback functions.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>chn</b> (<b>class_Channel</b>) -- A Channel class.</dd>
</dl>
<dl> 
<dt><b>filter.wake_time(milliseconds)</b></dt> 
<dd><b>context</b>: filter <p>Set the script pause timeout to the specified time, defined in milliseconds.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>milliseconds</b> (<b>integer</b>) -- the required milliseconds.</dd>
</dl>
<p>This function may be used from any lua filter callback function to force its wake-up at most after the specified number of milliseconds. Especially, when <i>filter.CONTINUE</i> is returned.</p><p>A filters is declared using <b>core.register_filter()</b> function. The provided class will be used to instantiate filters. It may define following attributes:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>id: The filter identifier. It is a string that identifies the filter and is</b></dt> 
<dd>optional.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>flags: The filter flags. Only <b>filter.FLT_CFG_FL_HTX</b> may be set</b></dt> 
<dd>for now.</dd>
</dl>
<p>Such filter class must also define all required callback functions in the following list. Note that <b>Filter.new()</b> must be defined otherwise the filter is ignored. Others are optional.</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>FILTER.new()</b></dt> 

</dl>
<p>Called to instantiate a new filter. This function must be defined.</p> <dl> 
<dt><b>returns</b></dt> 
<dd>a Lua object that will be used as filter instance for the current stream.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>FILTER.start_analyze(flt, txn, chn)</b></dt> 

</dl>
<p>Called when the analysis starts on the channel <b>chn</b>.</p>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>FILTER.end_analyze(flt, txn, chn)</b></dt> 

</dl>
<p>Called when the analysis ends on the channel <b>chn</b>.</p>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>FILTER.http_headers(flt, txn, http_msg)</b></dt> 

</dl>
<p>Called just before the HTTP payload analysis and after any processing on the HTTP message <b>http_msg</b>. This callback functions is only called for HTTP streams.</p>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>FILTER.http_payload(flt, txn, http_msg)</b></dt> 

</dl>
<p>Called during the HTTP payload analysis on the HTTP message <b>http_msg</b>. This callback functions is only called for HTTP streams.</p>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>FILTER.http_end(flt, txn, http_msg)</b></dt> 

</dl>
<p>Called after the HTTP payload analysis on the HTTP message <b>http_msg</b>. This callback functions is only called for HTTP streams.</p>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>FILTER.tcp_payload(flt, txn, chn)</b></dt> 

</dl>
<p>Called during the TCP payload analysis on the channel <b>chn</b>.</p><p>Here is a full example:</p> 
<pre>Trace = {}
Trace.id = &quot;Lua trace filter&quot;
Trace.flags = filter.FLT_CFG_FL_HTX;
Trace.__index = Trace
function Trace:new()
    local trace = {}
    setmetatable(trace, Trace)
    trace.req_len = 0
    trace.res_len = 0
    return trace
end
function Trace:start_analyze(txn, chn)
    if chn:is_resp() then
        print(&quot;Start response analysis&quot;)
    else
        print(&quot;Start request analysis&quot;)
    end
    filter.register_data_filter(self, chn)
end
function Trace:end_analyze(txn, chn)
    if chn:is_resp() then
        print(&quot;End response analysis: &quot;..self.res_len..&quot; bytes filtered&quot;)
    else
        print(&quot;End request analysis: &quot;..self.req_len..&quot; bytes filtered&quot;)
    end
end
function Trace:http_headers(txn, http_msg)
    stline  = http_msg:get_stline()
    if http_msg.channel:is_resp() then
        print(&quot;response:&quot;)
        print(stline.version..&quot; &quot;..stline.code..&quot; &quot;..stline.reason)
    else
        print(&quot;request:&quot;)
        print(stline.method..&quot; &quot;..stline.uri..&quot; &quot;..stline.version)
    end
    for n, hdrs in pairs(http_msg:get_headers()) do
        for i,v in pairs(hdrs) do
            print(n..&quot;: &quot;..v)
        end
    end
    return filter.CONTINUE
end
function Trace:http_payload(txn, http_msg)
    body = http_msg:body(-20000)
    if http_msg.channel:is_resp() then
        self.res_len = self.res_len + body:len()
    else
        self.req_len = self.req_len + body:len()
    end
end
core.register_filter(&quot;trace&quot;, Trace, function(trace, args)
    return trace
end)
</pre>
<dl> 
<dt><b>class HTTPMessage()</b></dt> 
<dd><b>context</b>: filter <p>This class contains all functions to manipulate a HTTP message. For now, this class is only available from a filter context.</p> </dd>
</dl><dl> 
<dt><b>HTTPMessage.add_header(http_msg, name, value)</b></dt> 
<dd>Appends a HTTP header field in the HTTP message <b>http_msg</b> whose name is specified in <b>name</b> and whose value is defined in <b>value</b>.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li> <li><b>value</b> (<b>string</b>) -- The header value.</li>
</ul>
<dl> 
<dt><b>HTTPMessage.append(http_msg, string)</b></dt> 
<dd>This function copies the string <b>string</b> at the end of incoming data of the HTTP message <b>http_msg</b>. The function returns the copied length on success or -1 if data cannot be copied. <p>Same that <b>HTTPMessage.insert(http_msg, string, http_msg:input())()</b>.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>string</b> (<b>string</b>) -- The data to copy at the end of incoming data.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes copied or -1.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.body(http_msgl[, offset[, length]])</b></dt> 
<dd>This function returns <b>length</b> bytes of incoming data from the HTTP message <b>http_msg</b>, starting at the offset <b>offset</b>. The data are not removed from the buffer. <p>By default, if no length is provided, all incoming data found, starting at the given offset, are returned. If <b>length</b> is set to -1, the function tries to retrieve a maximum of data. Because it is called in the filter context, it never yield. Not providing an offset is the same as setting it to 0. A positive offset is relative to the beginning of incoming data of the http_message buffer while negative offset is relative to their end.</p> <p>If there is no incoming data and the HTTP message can't receive more data, a 'nil' value is returned.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>offset</b> (<b>integer</b>) -- <i>optional</i> The offset in incoming data to start to get data. 0 by default. May be negative to be relative to the end of incoming data.</li> <li><b>length</b> (<b>integer</b>) -- <i>optional</i> The expected length of data to retrieve. All incoming data by default. May be set to -1 to get a maximum of data.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string containing the data found or nil.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.eom(http_msg)</b></dt> 
<dd>This function returns true if the end of message is reached for the HTTP message <b>http_msg</b>.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of available bytes.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.del_header(http_msg, name)</b></dt> 
<dd>Removes all HTTP header fields in the HTTP message <b>http_msg</b> whose name is specified in <b>name</b>.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated http message.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li>
</ul>
<dl> 
<dt><b>HTTPMessage.get_headers(http_msg)</b></dt> 
<dd>Returns a table containing all the headers of the HTTP message <b>http_msg</b>.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated http message.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>table of headers.</dd>
</dl>
<p>This is the form of the returned table:</p>
<pre>http_msg:get_headers()['&lt;header-name&gt;'][&lt;header-index&gt;] = &quot;&lt;header-value&gt;&quot;
local hdr = http_msg:get_headers()
hdr[&quot;host&quot;][0] = &quot;www.test.com&quot;
hdr[&quot;accept&quot;][0] = &quot;audio/basic q=1&quot;
hdr[&quot;accept&quot;][1] = &quot;audio/*, q=0.2&quot;
hdr[&quot;accept&quot;][2] = &quot;*.*, q=0.1&quot;
</pre>
<dl> 
<dt><b>HTTPMessage.get_stline(http_msg)</b></dt> 
<dd>Returns a table containing the start-line of the HTTP message <b>http_msg</b>.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated http message.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the start-line.</dd>
</dl>
<p>This is the form of the returned table:</p>
<pre>-- for the request :
{&quot;method&quot; = string, &quot;uri&quot; = string, &quot;version&quot; = string}
-- for the response:
{&quot;version&quot; = string, &quot;code&quot; = string, &quot;reason&quot; = string}
</pre>
<dl> 
<dt><b>HTTPMessage.forward(http_msg, length)</b></dt> 
<dd>This function forwards <b>length</b> bytes of data from the HTTP message <b>http_msg</b>. Because it is called in the filter context, it never yields. Only available incoming data may be forwarded, event if the requested length exceeds the available amount of incoming data. It returns the amount of data forwarded.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>int</b> (<b>integer</b>) -- The amount of data to forward.</li>
</ul>
<dl> 
<dt><b>HTTPMessage.input(http_msg)</b></dt> 
<dd>This function returns the length of incoming data in the HTTP message <b>http_msg</b> from the filter point of view.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of available bytes.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.insert(http_msg, string[, offset])</b></dt> 
<dd>This function copies the string <b>string</b> at the offset <b>offset</b> in incoming data of the HTTP message <b>http_msg</b>. The function returns the copied length on success or -1 if data cannot be copied. <p>By default, if no offset is provided, the string is copied in front of incoming data. A positive offset is relative to the beginning of incoming data of the HTTP message while negative offset is relative to their end.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>string</b> (<b>string</b>) -- The data to copy into incoming data.</li> <li><b>offset</b> (<b>integer</b>) -- <i>optional</i> The offset in incoming data where to copy data. 0 by default. May be negative to be relative to the end of incoming data.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes copied or -1.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.is_full(http_msg)</b></dt> 
<dd>This function returns true if the HTTP message <b>http_msg</b> is full.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a boolean</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.is_resp(http_msg)</b></dt> 
<dd>This function returns true if the HTTP message <b>http_msg</b> is the response one.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a boolean</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.may_recv(http_msg)</b></dt> 
<dd>This function returns true if the HTTP message <b>http_msg</b> may still receive data.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a boolean</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.output(http_msg)</b></dt> 
<dd>This function returns the length of outgoing data of the HTTP message <b>http_msg</b>.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of available bytes.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.prepend(http_msg, string)</b></dt> 
<dd>This function copies the string <b>string</b> in front of incoming data of the HTTP message <b>http_msg</b>. The function returns the copied length on success or -1 if data cannot be copied. <p>Same that <b>HTTPMessage.insert(http_msg, string, 0)()</b>.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>string</b> (<b>string</b>) -- The data to copy in front of incoming data.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes copied or -1.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.remove(http_msg[, offset[, length]])</b></dt> 
<dd>This function removes <b>length</b> bytes of incoming data of the HTTP message <b>http_msg</b>, starting at offset <b>offset</b>. This function returns number of bytes removed on success. <p>By default, if no length is provided, all incoming data, starting at the given offset, are removed. Not providing an offset is the same that setting it to 0. A positive offset is relative to the beginning of incoming data of the HTTP message while negative offset is relative to the end.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>offset</b> (<b>integer</b>) -- <i>optional</i> The offset in incoming data where to start to remove data. 0 by default. May be negative to be relative to the end of incoming data.</li> <li><b>length</b> (<b>integer</b>) -- <i>optional</i> The length of data to remove. All incoming data by default.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes removed.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.rep_header(http_msg, name, regex, replace)</b></dt> 
<dd>Matches the regular expression in all occurrences of header field <b>name</b> according to regex <b>regex</b>, and replaces them with the string <b>replace</b>. The replacement value can contain back references like 1, 2, ... This function acts on whole header lines, regardless of the number of values they may contain.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li> <li><b>regex</b> (<b>string</b>) -- The match regular expression.</li> <li><b>replace</b> (<b>string</b>) -- The replacement value.</li>
</ul>
<dl> 
<dt><b>HTTPMessage.rep_value(http_msg, name, regex, replace)</b></dt> 
<dd>Matches the regular expression on every comma-delimited value of header field <b>name</b> according to regex <b>regex</b>, and replaces them with the string <b>replace</b>. The replacement value can contain back references like 1, 2, ...</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li> <li><b>regex</b> (<b>string</b>) -- The match regular expression.</li> <li><b>replace</b> (<b>string</b>) -- The replacement value.</li>
</ul>
<dl> 
<dt><b>HTTPMessage.send(http_msg, string)</b></dt> 
<dd>This function requires immediate send of the string <b>string</b>. It means the string is copied at the beginning of incoming data of the HTTP message <b>http_msg</b> and immediately forwarded. Because it is called in the filter context, it never yields.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>string</b> (<b>string</b>) -- The data to send.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes copied or -1.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.set(http_msg, string[, offset[, length]])</b></dt> 
<dd>This function replaces <b>length</b> bytes of incoming data of the HTTP message <b>http_msg</b>, starting at offset <b>offset</b>, by the string <b>string</b>. The function returns the copied length on success or -1 if data cannot be copied. <p>By default, if no length is provided, all incoming data, starting at the given offset, are replaced. Not providing an offset is the same as setting it to 0. A positive offset is relative to the beginning of incoming data of the HTTP message while negative offset is relative to the end.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>string</b> (<b>string</b>) -- The data to copy into incoming data.</li> <li><b>offset</b> (<b>integer</b>) -- <i>optional</i> The offset in incoming data where to start the data replacement. 0 by default. May be negative to be relative to the end of incoming data.</li> <li><b>length</b> (<b>integer</b>) -- <i>optional</i> The length of data to replace. All incoming data by default.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an integer containing the amount of bytes copied or -1.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.set_body_len(http_msg, length)</b></dt> 
<dd>This function changes the expected payload length of the HTTP message <b>http_msg</b>. <b>length</b> can be an integer value. In that case, a &quot;Content-Length&quot; header is added with the given value. It is also possible to pass the <b>&quot;chunked&quot;</b> string instead of an integer value to force the HTTP message to be chunk-encoded. In that case, a &quot;Transfer-Encoding&quot; header is added with the &quot;chunked&quot; value. In both cases, all existing &quot;Content-Length&quot; and &quot;Transfer-Encoding&quot; headers are removed. <p>This function should be used in the filter context to be able to alter the payload of the HTTP message. The internal state of the HTTP message is updated accordingly. <b>HTTPMessage.add_header()</b> or <b>HTTPMessage.set_header()</b> functions must be used in that case.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>length</b> (<b>type</b>) -- The new payload length to set. It can be an integer or the string &quot;chunked&quot;.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>true if the payload length was successfully updated, false otherwise.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.set_eom(http_msg)</b></dt> 
<dd>This function set the end of message for the HTTP message <b>http_msg</b>.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</dd>
</dl>
<dl> 
<dt><b>HTTPMessage.set_header(http_msg, name, value)</b></dt> 
<dd>This variable replace all occurrence of all header matching the name <b>name</b>, by only one containing the value <b>value</b>.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>name</b> (<b>string</b>) -- The header name.</li> <li><b>value</b> (<b>string</b>) -- The header value.</li>
</ul>
<p>This function does the same work as the following code:</p>
<pre>http_msg:del_header(&quot;header&quot;)
http_msg:add_header(&quot;header&quot;, &quot;value&quot;)
</pre>
<dl> 
<dt><b>HTTPMessage.set_method(http_msg, method)</b></dt> 
<dd>Rewrites the request method with the string <b>method</b>. The HTTP message <b>http_msg</b> must be the request.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>method</b> (<b>string</b>) -- The new method.</li>
</ul>
<dl> 
<dt><b>HTTPMessage.set_path(http_msg, path)</b></dt> 
<dd>Rewrites the request path with the string <b>path</b>. The HTTP message <b>http_msg</b> must be the request.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>method</b> (<b>string</b>) -- The new method.</li>
</ul>
<dl> 
<dt><b>HTTPMessage.set_query(http_msg, query)</b></dt> 
<dd>Rewrites the request's query string which appears after the first question mark (&quot;?&quot;) with the string <b>query</b>. The HTTP message <b>http_msg</b> must be the request.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>query</b> (<b>string</b>) -- The new query.</li>
</ul>
<dl> 
<dt><b>HTTPMessage.set_status(http_msg, status[, reason])</b></dt> 
<dd>Rewrites the response status code with the integer <b>code</b> and optional the reason <b>reason</b>. If no custom reason is provided, it will be generated from the status. The HTTP message <b>http_msg</b> must be the response.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>status</b> (<b>integer</b>) -- The new response status code.</li> <li><b>reason</b> (<b>string</b>) -- The new response reason (optional).</li>
</ul>
<dl> 
<dt><b>HTTPMessage.set_uri(http_msg, uri)</b></dt> 
<dd>Rewrites the request URI with the string <b>uri</b>. The HTTP message <b>http_msg</b> must be the request.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</li> <li><b>uri</b> (<b>string</b>) -- The new uri.</li>
</ul>
<dl> 
<dt><b>HTTPMessage.unset_eom(http_msg)</b></dt> 
<dd>This function remove the end of message for the HTTP message <b>http_msg</b>.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>http_msg</b> (<b>class_httpmessage</b>) -- The manipulated HTTP message.</dd>
</dl>
<dl> 
<dt><b>class CertCache()</b></dt> 
<dd>This class allows to update an SSL certificate file in the memory of the current HAProxy process. It will do the same as &quot;set ssl cert&quot; + &quot;commit ssl cert&quot; over the HAProxy CLI.</dd>
</dl><dl> 
<dt><b>CertCache.set(certificate)</b></dt> 
<dd>This function updates a certificate in memory.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>certificate</b> (<b>table</b>) -- A table containing the fields to update.</li> <li><b>certificate.filename</b> (<b>string</b>) -- The mandatory filename of the certificate to update, it must already exist in memory.</li> <li><b>certificate.crt</b> (<b>string</b>) -- A certificate in the PEM format. It can also contain a private key.</li> <li><b>certificate.key</b> (<b>string</b>) -- A private key in the PEM format.</li> <li><b>certificate.ocsp</b> (<b>string</b>) -- An OCSP response in base64. (cf management.txt)</li> <li><b>certificate.issuer</b> (<b>string</b>) -- The certificate of the OCSP issuer.</li> <li><b>certificate.sctl</b> (<b>string</b>) -- An SCTL file.</li>
</ul>
<p><b>Note:</b></p> <p>This function may be slow. As such, it may only be used during startup (main or init context) or from a yield-capable runtime context.</p>
<pre>CertCache.set{filename=&quot;certs/localhost9994.pem.rsa&quot;, crt=crt}
</pre>
<p>A lot of useful lua libraries can be found here:</p> <dl> 
<dt>•</dt> 
<dd>Lua toolbox has been superseded by &lt;https://luarocks.org/&gt; <p>The old lua toolbox source code is still available here &lt;https://github.com/catwell/lua-toolbox&gt; (DEPRECATED)</p> </dd>
</dl><p>Redis client library:</p> <dl> 
<dt>•</dt> 
<dd>&lt;https://github.com/nrk/redis-lua&gt;</dd>
</dl><p>This is an example about the usage of the Redis library within HAProxy. Note that each call to any function of this library can throw an error if the socket connection fails.</p> 
<pre>-- load the redis library
local redis = require(&quot;redis&quot;);
function do_something(txn)
   -- create and connect new tcp socket
   local tcp = core.tcp();
   tcp:settimeout(1);
   tcp:connect(&quot;127.0.0.1&quot;, 6379);
   -- use the redis library with this new socket
   local client = redis.connect({socket=tcp});
   client:ping();
end
</pre>
<p>OpenSSL:</p> <ul> <li>&lt;http://mkottman.github.io/luacrypto/index.html&gt;</li> <li>&lt;https://github.com/brunoos/luasec/wiki&gt;</li>
</ul><h2>Author</h2>
<p>Thierry FOURNIER</p> <h2>Copyright</h2>
<p>2015, Thierry FOURNIER</p>
