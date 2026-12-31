---

title: "shtoolize(1)"
name: "shtoolize"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtoolize/"
description: "shtoolize – Build individual GNU shtool scripts"
---

<p>shtoolize – Build individual GNU shtool scripts</p> <h2>VERSION</h2>
<p>GNU shtool 2.0.8 (18-Jul-2008)</p> <h2>SYNOPSIS</h2>
<pre><code>shtoolize [-h] [-v] [-q] [-o script] module [ module ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>shtoolize</b> program builds individual GNU <b>shtool</b> scripts (written to the default output file &quot;shtool&quot; or to the specified <i>script</i>) out of one or more <b>shtool</b> ingredient <i>module</i>s. Available <i>module</i>s are:</p>

<pre> echo       Print string with optional construct expansion
 mdate      Pretty-print modification time of a file or dir
 table      Pretty print a field-separated list as a table
 prop       Display progress with a running propeller
 move       Move files with simultan substitution
 install    Install a program, script or datafile
 mkdir      Make one or more directories
 mkln       Make link with calculation of relative paths
 mkshadow   Make a shadow tree
 fixperm    Fix file permissions inside a source tree
 rotate     Rotate a logfile
 tarball    Roll distribution tarballs
 subst      Apply sed(1) substitution operations
 platform   Platform identification utility
 arx        Extended archive command
 slo        Separate linker options by library class
 scpp       Sharing C Pre-Processor
 version    Generate and maintain a version information file
 path       Deal with program paths
</pre>
<p>Additionally there is a pseudo-module ``&quot;all&quot;'' which can be used as a short-hand for ``&quot;echo mdate table prop move install mkdir mkln mkshadow fixperm platform arx slo scpp version path&quot;'', i.e. to build a <b>shtool</b> script with all modules in the standard order. An installed <b>shtool</b> is usually built this way via ``&quot;shtoolize -o shtool all&quot;''.</p>
<p>Use the <b>shtoolize</b> program to build individual <b>shtool</b> scripts in case you want a smaller sized script and you don't need all of the available <b>shtool</b> functionality. For instance for the classical <b>Autoconf</b> based free software package a &quot;shtool&quot; script build via ``&quot;shtoolize -o shtool install mkdir&quot;'' might be sufficient.</p> <h2>OPTIONS</h2>
<p>The following command line options exist:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Displays a short help page describing the usage of <b>shtoolize</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Displays the version number of <b>shtoolize</b>/<b>shtool</b>.</dd> 
<dt><b>-q</b></dt> 
<dd>Displays no processing information.</dd> 
<dt><b>-o</b> <i>script</i></dt> 
<dd>Writes the output to file <i>script</i> instead to file ``&quot;shtool&quot;''.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The typical free software package which is based on GNU <b>libtool</b> and GNU <b>shtool</b> one uses a &quot;Makefile&quot; entry like the following:</p>

<pre> #   Makefile entry for upgrading GNU tools
 upgrade-tools:
     libtoolize -f -c
     shtoolize -q all
</pre>
<p>This upgrades the three files &quot;ltmain.sh&quot;, &quot;ltconfig&quot; and &quot;shtool&quot; in the current source tree to the latest versions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1).</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre>
