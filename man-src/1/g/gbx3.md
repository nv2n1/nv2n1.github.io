---
title: "gbx3(1)"
name: "gbx3"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbx3/"
description: "gbx3 – GAMBAS Interpreter"
---

<p>gbx3 – GAMBAS Interpreter</p>
 <h2>SYNOPSIS</h2>
<pre><code>gbx3 [options] [&lt;project directory&gt;] [-- &lt;arguments&gt;]
gbx3 -e &lt;expression&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Gambas is a free development environment based on a Basic interpreter with object extensions, a mix of Java(tm) and Visual Basic(tm). With Gambas, you can quickly design your program GUI with Qt or GTK+, access database systems like MySQL, PostgreSQL, SQlite or ODBC databases, pilot applications with DBus, translate your program into many languages, create GStreamer, OpenGL or SDL applications, and so on...</p>
<p><b>gbx3</b> is the interpreter that allows you to execute a Gambas project or evaluate a Gambas expression (-e option).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a &lt;path&gt;</b></dt> 
<dd>override application path</dd> 
<dt><b>-e</b></dt> 
<dd>evaluate an expression</dd> 
<dt><b>-g</b></dt> 
<dd>enter debugging mode</dd> 
<dt><b>-h, --help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>-H, --httpd</b></dt> 
<dd>run through an embedded http server</dd> 
<dt><b>-j</b></dt> 
<dd>disable just-in-time compiler</dd> 
<dt><b>-k</b></dt> 
<dd>do not unload shared libraries</dd> 
<dt><b>-L, --license</b></dt> 
<dd>display license</dd> 
<dt><b>-p &lt;path&gt;</b></dt> 
<dd>activate profiling and debugging mode</dd> 
<dt><b>-r &lt;path&gt;</b></dt> 
<dd>redirect standard error output</dd> 
<dt><b>-s &lt;class&gt;</b></dt> 
<dd>override startup class</dd> 
<dt><b>-t, --trace</b></dt> 
<dd>dump the position of each executed line of code</dd> 
<dt><b>-T</b></dt> 
<dd>list all test modules</dd> 
<dt><b>-T &lt;tests&gt;</b></dt> 
<dd>run the specified test modules</dd> 
<dt><b>-V, --version</b></dt> 
<dd>display version  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>GB_DB_DEBUG</b></dt> 
<dd>Set to &quot;1&quot; to enable database component debugging.</dd> 
<dt><b>GB_GUI</b></dt> 
<dd>Define the GUI component that will be loaded by the 'gb.gui*' component family.</dd> 
<dt><b>GB_GUI_DARK_THEME</b></dt> 
<dd>Set to &quot;1&quot; to force dark theme behaviour.</dd> 
<dt><b>GB_GUI_PLATFORM</b></dt> 
<dd>Define the graphic platform used by the GUI components. It can be &quot;x11&quot; or &quot;wayland&quot;.</dd> 
<dt><b>GB_HTTPD_DEBUG</b></dt> 
<dd>Set to &quot;1&quot; to enable embedded web server debugging mode.</dd> 
<dt><b>GB_HTTPD_HOST</b></dt> 
<dd>Define the host name used by the embedded web server.</dd> 
<dt><b>GB_HTTPD_PORT</b></dt> 
<dd>Define the port used by the embedded web server.</dd> 
<dt><b>GB_HTTPD_TIMEOUT</b></dt> 
<dd>Define the request timeout of the embedded web server.</dd> 
<dt><b>GB_JIT_CACHE</b></dt> 
<dd>Set to &quot;0&quot; to use the old compilation process that does not use any caching.</dd> 
<dt><b>GB_JIT_CC</b></dt> 
<dd>Define the compiler used by the just-in-time component. &quot;gcc&quot; or &quot;clang&quot; are supported at the moment.</dd> 
<dt><b>GB_JIT_CFLAGS</b></dt> 
<dd>Define the compilation flags used for generating just-in-time code.</dd> 
<dt><b>GB_JIT_DEBUG</b></dt> 
<dd>Set to &quot;1&quot; to enable just-in-time compiler debugging.</dd> 
<dt><b>GB_JIT_ENABLED</b></dt> 
<dd>Set to &quot;0&quot; to disable the just-in-time compiler.</dd> 
<dt><b>GB_JIT_FORCE</b></dt> 
<dd>Set to &quot;1&quot; to ignore the cache and force a new compilation of just-in-time code.</dd> 
<dt><b>GB_JIT_TRACE</b></dt> 
<dd>Set to &quot;1&quot; to display each line executed by the just-in-time compiled code.</dd> 
<dt><b>GB_MEDIA_DEBUG</b></dt> 
<dd>Set to &quot;1&quot; to enable 'gb.media' component debugging.</dd> 
<dt><b>GB_NO_JIT</b></dt> 
<dd>Set to &quot;1&quot; to disable the just-in-time compiler.</dd> 
<dt><b>GB_REVERSE</b></dt> 
<dd>Set to &quot;1&quot; to reverse language direction.</dd> 
<dt><b>GB_STOCK_DEBUG</b></dt> 
<dd>Set to &quot;1&quot; to enable icon theme debugging.</dd> 
<dt><b>GB_WEB_GUI_DEBUG</b></dt> 
<dd>Set to &quot;1&quot; to enable 'gb.web.gui' component debugging.  </dd>
</dl> <h2>AVAILABILITY</h2>
<p>The Gambas website is at: <b>https://gambaswiki.org/website/</b></p>
<p>The Gambas source code is available at: <b>https://gitlab.com/gambas/gambas/</b></p>
<p>The documentation about the language is at: <b>https://gambaswiki.org/wiki</b></p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to <b>http://gambaswiki.org/bugtracker</b></p>
 <h2>COPYRIGHT</h2>
<p>Copyright© Benoît Minisini &lt;benoit.minisini@gambas-basic.org&gt;;</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
