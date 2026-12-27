---
title: "lighty-enable-mod(1)"
name: "lighty-enable-mod"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lighty-enable-mod/"
description: "lighty-enable-mod, lighty-disable-mod – enable or disable configuration in lighttpd server"
---

<p>lighty-enable-mod, lighty-disable-mod – enable or disable configuration in lighttpd server</p> <h2>SYNOPSIS</h2>
<pre><code>lighty-enable-mod [module]
lighty-disable-mod [module]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the lighty-enable-mod and lighty-disable-mod commands.</p>
<p>lighty-enable-mod and lighty-disable-mod are programs that enable (and respectively disable) the specified configuration file within lighttpd configuration.</p>
<p>Both programs can be run interactively or from command line. If either program is called without any arguments, an input prompt is displayed to the user, where he might choose among available <i>lighttpd</i> modules. Immediate action is taken, if a module name was given on the command line.</p>
 <h3>EXIT STATUS</h3>
<p>Both programs indicate failure in their exit status. lighty-enable-mod or lighty-disable-mod respectively may leave execution with one of the following exit codes: <br/>
</p>
<dl> 
<dt><b>0</b></dt> 
<dd>denotes success</dd> 
<dt><b>1</b></dt> 
<dd>denotes a fatal error (e.g., a module could not be enabled, or a dependency was not found)</dd> 
<dt><b>2</b></dt> 
<dd>denotes a minor flaw (e.g., a module was not enabled because it was already loaded before)  </dd> 
<dt><b>Note</b></dt> 
<dd>You can (un-) load several modules at time. The exit status will only reflect the most serious issue (where a minor flaw beats no error, but a fatal error beats a minor flaw). This means, if a minor flaw was encountered as well as a fatal error, the program will leave with exit status 1 and stop immediately.  </dd>
</dl> <h2>DEPENDENCIES</h2>
<p>Debian allows <i>lighttpd</i> modules to formulate dependencies to other modules they depend on. Configuration files are scanned for dependencies upon load or unload of modules, not at runtime of the web server. Such a magic line has the following format:</p>
<pre>  # -*- depends: module[, module] -*-
</pre>
<p>and may appear anywhere in the file. If such a line is found, the extracted name is interpreted as dependency to another <i>lighttpd</i> module. lighty-enable-mod will seek available configurations to satisfy this dependency and will recursively enable all dependencies found on its way. lighty-disable-mod will disable reverse dependencies recursively.</p>
 <h2>SEE ALSO</h2>
<p>lighttpd(1)</p> <h2>AUTHOR</h2>
<p>Program and man pages were originally written by Krzysztof Krzyżaniak &lt;eloy@debian.org&gt; and later modified by Arno Töll &lt;debian@toell.net&gt;</p>
