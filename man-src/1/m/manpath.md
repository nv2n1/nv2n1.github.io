---

title: "manpath(1)"
name: "manpath"
section: "1"
letter: "m"
url: "/docs/linux/man/1-manpath/"
description: "manpath – determine search path for manual pages"
---

<p>manpath – determine search path for manual pages</p> <h2>SYNOPSIS</h2>
<pre><code>manpath [-qgdc?V] [-m system[,...]]
    [-C file]</code></pre><h2>DESCRIPTION</h2>
<p>If $<b>MANPATH</b> is set, <b>manpath</b> will simply display its contents and issue a warning. If not, <b>manpath</b> will determine a suitable manual page hierarchy search path and display the results.</p>
<p>The colon-delimited path is determined using information gained from the man-db configuration file – (<i>/etc/manpath.config</i>) and the user's environment.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not issue warnings.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debugging information.</dd> 
<dt><b>-c</b>, <b>--catpath</b></dt> 
<dd>Produce a catpath as opposed to a manpath. Once the manpath is determined, each path element is converted to its relative catpath.</dd> 
<dt><b>-g</b>, <b>--global</b></dt> 
<dd>Produce a manpath consisting of all paths named as &quot;global&quot; within the man-db configuration file.</dd> 
<dt><b>-m</b> <i>system</i>[,...], <b>--systems=</b><i>system</i>[,...]</dt> 
<dd>If this system has access to other operating systems' manual hierarchies, this option can be used to include them in the output of <b>manpath</b>. To include NewOS's manual page hierarchies use the option <b>-m</b> <b>NewOS</b>. <p>The <i>system</i> specified can be a combination of comma delimited operating system names. To include the native operating system's manual page hierarchies, the system name <b>man</b> must be included in the argument string. This option will override the $<b>SYSTEM</b> environment variable.</p> </dd> 
<dt><b>-C </b><i>file</i><b>, <b>--config-file=</b></b><i><b>file</b></i></dt> 
<dd>Use this user configuration file rather than the default of <i>~/.manpath</i>.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MANPATH</b></dt> 
<dd>If $<b>MANPATH</b> is set, <b>manpath</b> displays its value rather than determining it on the fly. <p>See the <b>SEARCH PATH</b> section of <b><a href="/docs/linux/man/5-manpath/">manpath</a></b>(5) for the default behaviour and details of how this environment variable is handled.</p> </dd> 
<dt><b>SYSTEM</b></dt> 
<dd>If $<b>SYSTEM</b> is set, it will have the same effect as if it had been specified as the argument to the <b>-m</b> option.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/manpath.config</i></dt> 
<dd>man-db configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-apropos/">apropos</a></b>(1), <b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b><a href="/docs/linux/man/1-whatis/">whatis</a></b>(1)</p> <h2>AUTHOR</h2>
<pre>Wilf. (G.Wilford@ee.surrey.ac.uk).
Fabrizio Polacco (fpolacco@debian.org).
Colin Watson (cjwatson@debian.org).</pre> <h2>BUGS</h2>
<p>https://gitlab.com/man-db/man-db/-/issues <br/> https://savannah.nongnu.org/bugs/?group=man-db</p>
