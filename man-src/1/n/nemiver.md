---

title: "nemiver(1)"
name: "nemiver"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nemiver/"
description: "nemiver – graphical debugger for GNOME"
---

<p> nemiver &#8211; graphical debugger for GNOME</p>
<h2>SYNOPSIS</h2>
<p> <code>nemiver</code> [<i>options</i>]<i> [&lt;prog-to-debug&gt; [prog-args]]</i> </p>
<h2>DESCRIPTION</h2>
<p> This manual page documents briefly the <code>nemiver</code> command. </p>
<p> <code>nemiver</code> is a standalone graphical debugger that integrates well in the GNOME desktop environment. It currently features a backend which uses the well known GNU Debugger gdb to debug C/C++ programs.</p>
<h2>OPTIONS</h2>
<p> These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-&#8216;). A summary of options is included below.</p>
<dl>
<dt><code>-?, --help</code></dt>
<dd> Show help options.</dd>
<dt><code>-v, --version</code></dt>
<dd> Show version of program.</dd>
<dt><code>--env=&nbsp;var0=val0 var1=val1 var2=val2 &#8230;</code><i> </i></dt>
<dd> Display the value of an expression.</dd>
<dt><code>--attach=</code><i>&lt;pid|process_name&gt;</i></dt>
<dd> Attach to a process.</dd>
<dt><code>--listsessions</code></dt>
<dd> List the saved debugging sessions.</dd>
<dt><code>--purgesessions</code></dt>
<dd> Erase the saved debugging sessions.</dd>
<dt><code>--executesession=</code><i>N</i></dt>
<dd> Debug the program that was of session number <i>N</i></dd>
<dt><code>--log-domains=</code><i>DOMAINS</i></dt>
<dd> Enable logging domains <i>DOMAINS</i></dd>
<dt><code>--logdebuggeroutput</code></dt>
<dd> Log the debugger output.</dd></dl>
<h2>BUGS</h2>
<p> If you find a bug, please report it at <a rel="nofollow" href="http://bugzilla.gnome.org/enter_bug.cgi?product=nemiver.">http://bugzilla.gnome.org/enter_bug.cgi?product=nemiver.</a></p>
<h2>AUTHOR</h2>
<p> nemiver was written by Dodji Seketeli &lt;dodji [at] gnome.org&gt; and Jonathon Jongsma &lt;jjongsma [at] gnome.org&gt;. </p>
<p> This manual page was written by Luca Bruno &lt;lucab [at] debian.org&gt;, for the Debian project (but may be used by others). </p>
