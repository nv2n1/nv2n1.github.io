---

title: "shtool(1)"
name: "shtool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool/"
description: "shtool – The GNU Portable Shell Tool"
---

<p>shtool – The GNU Portable Shell Tool</p> <h2>VERSION</h2>
<p>GNU shtool 2.0.8 (18-Jul-2008)</p> <h2>SYNOPSIS</h2>
<pre><code>shtool [ global_options ] command [ command_options ] [ command_args ]</code></pre><h2>DESCRIPTION</h2>
<p><b>GNU shtool</b> is a compilation of small but very stable and portable shell scripts into a single shell tool. All ingredients were in successful use over many years in various free software projects. The compiled <b>shtool</b> script is intended to be used inside the source tree of those free software packages. There it can take over various (usually non-portable) tasks related to the building and installation of such packages.</p> <h2>GLOBAL OPTIONS</h2>
<p>The following <i>global options</i> are available for <b>shtool</b>. Any <i>command</i>s are ignored if one of them is present on the <b>shtool</b> command line.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays a short help page describing the usage of <b>shtool</b> and it's ingredient <i>command</i>s in a compact way.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays the version number of <b>shtool</b>.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Displays shell trace messages for debugging purposes.</dd> 
<dt><b>-r</b>, <b>--recreate</b></dt> 
<dd>Recreate the <b>shtool</b> script with its own individual <b><a href="/docs/linux/man/1-shtoolize/">shtoolize</a></b>(1) call.</dd>
</dl> <h2>COMMANDS</h2>
<p>The following <i>command</i>s are provided by <b>shtool</b>. They are all called via &quot;&quot;shtool&quot; <i>command</i>&quot;. Any command options <i>command_opts</i> and arguments <i>command_args</i> are specific to the particular <i>command</i> and are described in the corresponding manual page <b>shtool_</b><i><a href="/docs/linux/man/1-command/">command</a></i>(1). The commands are listed here sorted by topic, i.e., related commands are listed side-by-side.</p>
<dl> 
<dt><b>echo</b></dt> 
<dd><b><a href="/docs/linux/man/1-echo/">echo</a></b>(1) style print command providing special expansion constructs (terminal bold mode, environment details, date) and newline control.</dd> 
<dt><b>mdate</b></dt> 
<dd>Pretty-printing of the last modification time of a file or directory.</dd> 
<dt><b>table</b></dt> 
<dd>Pretty-printing a field-separated list as a two-dimensional table.</dd> 
<dt><b>prop</b></dt> 
<dd>Displaying of a processing indication though a running terminal character propeller.</dd> 
<dt><b>move</b></dt> 
<dd><b><a href="/docs/linux/man/1-mv/">mv</a></b>(1) style command for renaming/moving multiple files at once and allowing source files just to be deleted if contents did not change.</dd> 
<dt><b>install</b></dt> 
<dd><b><a href="/docs/linux/man/1-install/">install</a></b>(1) style command for installing a program, script or data file in a portable way.</dd> 
<dt><b>mkdir</b></dt> 
<dd><b><a href="/docs/linux/man/1-mkdir/">mkdir</a></b>(1) style command providing support for automatical parent directory creation, directory permission control and smart skipping if directory already exists.</dd> 
<dt><b>mkln</b></dt> 
<dd><b><a href="/docs/linux/man/1-ln/">ln</a></b>(1) style command providing automatic calculation and usage of relative links if possible.</dd> 
<dt><b>mkshadow</b></dt> 
<dd>Creation of a shadow filesystem tree by the help of symbolic links.</dd> 
<dt><b>fixperm</b></dt> 
<dd>Fixing of file permissions in a source tree by cleaning up the permission bits.</dd> 
<dt><b>rotate</b></dt> 
<dd>Rotate a logfile.</dd> 
<dt><b>tarball</b></dt> 
<dd>Roll standardized distribution tarballs.</dd> 
<dt><b>subst</b></dt> 
<dd>Apply <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1) substitution operations.</dd> 
<dt><b>platform</b></dt> 
<dd>Determines platform identification information.</dd> 
<dt><b>arx</b></dt> 
<dd>Extended archive command which can even put existing archives into an archive.</dd> 
<dt><b>slo</b></dt> 
<dd>Separate linker options by library class.</dd> 
<dt><b>scpp</b></dt> 
<dd>An additional C source file pre-processor for sharing <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) code, internal variables and internal functions.</dd> 
<dt><b>version</b></dt> 
<dd>Maintain a version information file in either Text, C/C++, Perl or Python. format.</dd> 
<dt><b>path</b></dt> 
<dd>Deal with shell path variables.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtoolize/">shtoolize</a></b>(1), <b><a href="/docs/linux/man/1-shtool-arx/">shtool-arx</a></b>(1), <b><a href="/docs/linux/man/1-shtool-echo/">shtool-echo</a></b>(1), <b><a href="/docs/linux/man/1-shtool-fixperm/">shtool-fixperm</a></b>(1), <b><a href="/docs/linux/man/1-shtool-install/">shtool-install</a></b>(1), <b><a href="/docs/linux/man/1-shtool-mdate/">shtool-mdate</a></b>(1), <b><a href="/docs/linux/man/1-shtool-mkdir/">shtool-mkdir</a></b>(1), <b><a href="/docs/linux/man/1-shtool-mkln/">shtool-mkln</a></b>(1), <b><a href="/docs/linux/man/1-shtool-mkshadow/">shtool-mkshadow</a></b>(1), <b><a href="/docs/linux/man/1-shtool-move/">shtool-move</a></b>(1), <b><a href="/docs/linux/man/1-shtool-path/">shtool-path</a></b>(1), <b><a href="/docs/linux/man/1-shtool-platform/">shtool-platform</a></b>(1), <b><a href="/docs/linux/man/1-shtool-prop/">shtool-prop</a></b>(1), <b><a href="/docs/linux/man/1-shtool-rotate/">shtool-rotate</a></b>(1), <b><a href="/docs/linux/man/1-shtool-scpp/">shtool-scpp</a></b>(1), <b><a href="/docs/linux/man/1-shtool-slo/">shtool-slo</a></b>(1), <b><a href="/docs/linux/man/1-shtool-subst/">shtool-subst</a></b>(1), <b><a href="/docs/linux/man/1-shtool-table/">shtool-table</a></b>(1), <b><a href="/docs/linux/man/1-shtool-tarball/">shtool-tarball</a></b>(1), <b><a href="/docs/linux/man/1-shtool-version/">shtool-version</a></b>(1).</p> <h2>HISTORY</h2>
<p>Some scripts contained in GNU <b>shtool</b> were already written in 1994 by <i>Ralf S. Engelschall</i> for use inside some private source trees. Then they evolved into more elaborated versions over the years and were used in various free software projects like ePerl, WML, iSelect, gFONT, etc. They were complemented with other scripts from the author which he wrote in March 1998 for the ``Apache Autoconf-style Interface'' (APACI) for Apache 1.3. In April 1999 the <b>shtool</b> package was created out of the accumulated master versions of the scripts and in June 1999 it entered the status of an official GNU program and this way finally joined the group of GNU <b>autoconf</b>, GNU <b>automake</b> and GNU <b>libtool</b>.</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre>
