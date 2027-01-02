---
title: "wpexec(1)"
name: "wpexec"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wpexec/"
description: "wpexec – WirePlumber Script Interpreter"
---

<p>wpexec – WirePlumber Script Interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>wpexec SCRIPT [ARGUMENTS]</code></pre><h2>DESCRIPTION</h2>
<p><b>wpexec</b> is the WirePlumber script interpreter. It runs a single Lua script against a running PipeWire daemon, without starting a full session manager.</p>
<p>This makes it the tool of choice for developing and testing scripts, for one-off queries and for small standalone policy scripts that run alongside the main WirePlumber instance.</p>
<p>When invoked, <b>wpexec</b> connects to PipeWire, activates the plugins that the script requires through <b>Core.require_api()</b>, and then runs the script. It keeps running until the script calls <b>Core.quit()</b>, the connection to PipeWire is lost, or it is interrupted with SIGINT, SIGTERM or SIGHUP.</p>
<p>Scripts run under <b>wpexec</b> have access to the same Lua API as scripts loaded by the daemon, with the exception of a few functions that only make sense inside the daemon.</p> <h2>ARGUMENTS</h2> <dl> 
<dt><b><i>SCRIPT</i></b></dt> 
<dd>The path to the Lua script to execute.</dd> 
<dt><b><i>ARGUMENTS</i></b></dt> 
<dd>An optional SPA-JSON <b>object</b> that is passed to the script as its argument (<b>...</b>). Passing anything that is not a JSON object is an error.</dd>
</dl><h2>EXAMPLES</h2>
<p>Run a script:</p> 
<pre>$ wpexec ./get-default-sink-volume.lua
</pre>
<p>Run a script with arguments:</p> 
<pre>$ wpexec ./interactive.lua '{ option1 = &quot;value1&quot;, option2 = &quot;value2&quot; }'
</pre>
<p>Run a script from a build tree, without installing:</p> 
<pre>$ ./wp-uninstalled.sh wpexec tests/examples/interactive.lua
</pre>
<p>A script may also be made directly executable by giving it the appropriate shebang line, as the examples in <b>tests/examples</b> do:</p> 
<pre>#!/usr/bin/wpexec
</pre>
<h2>ENVIRONMENT</h2>
<p><b>wpexec</b> honours the same environment variables as <b>wireplumber</b>(1), most usefully <b>WIREPLUMBER_DEBUG</b>; see Debug Logging.</p> <h2>EXIT STATUS</h2>
<p>Exit codes follow the conventions of <b><a href="/docs/linux/man/3-sysexits-h/">sysexits.h</a></b>(3head):</p> <dl> 
<dt><b>0</b> (<i>EX_OK</i>)</dt> 
<dd>Success.</dd> 
<dt><b>64</b> (<i>EX_USAGE</i>)</dt> 
<dd>Command line usage error, including a malformed <i>ARGUMENTS</i> object.</dd> 
<dt><b>69</b> (<i>EX_UNAVAILABLE</i>)</dt> 
<dd>Could not connect to PipeWire.</dd> 
<dt><b>70</b> (<i>EX_SOFTWARE</i>)</dt> 
<dd>Internal software error, including an error raised by the script.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>wireplumber</b>(1), <b>wpctl</b>(1), <b><a href="/docs/linux/man/1-pipewire/">pipewire</a></b>(1), <b><a href="/docs/linux/man/3-sysexits-h/">sysexits.h</a></b>(3head)</p>
<p>WirePlumber Documentation: &lt;https://pipewire.pages.freedesktop.org/wireplumber/&gt;</p> <h2>Author</h2>
<p>The WirePlumber Developers</p> <h2>Copyright</h2>
<p>2020-2025, Collabora &amp; contributors</p>
