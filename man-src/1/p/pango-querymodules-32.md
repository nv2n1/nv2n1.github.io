---

title: "pango-querymodules-32(1)"
name: "pango-querymodules-32"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pango-querymodules-32/"
description: "pango-querymodules – Module registration utility"
---

<p> pango-querymodules &#8211; Module registration utility </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>pango-querymodules</code> [OPTION&#8230;] [MODULE&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>pango-querymodules</code></p>
<dd>collects information about loadable modules for Pango and writes it to stdout. </dd>
<p> If called without MODULE arguments, it looks for modules in the Pango module path, which is specified by the key Pango/ModulesPath in the Pango configuration database. </p>
<p> If called with MODULE arguments, it looks for the specified modules. The arguments may be absolute or relative paths. </p>
<p> At runtime, Pango looks for the loadable module information (i.e. the output of pango-querymodules) in <i>libdir</i>/pango/1.8.0/modules.cache.</p>
<h2>OPTIONS</h2>
<p> <code>-?</code>, <code>--help</code></p>
<dl>
<dd> Prints a short help text and exits.</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> Prints version information.</dd></dl>
<p> <code>--system</code></p>
<dl>
<dd> Do not load user-specific configuration.</dd></dl>
<p> <code>--update-cache</code></p>
<dl>
<dd> Update the Pango module cache file directly, instead of writing the information to stdout.</dd></dl>
<h2>ENVIRONMENT</h2>
<p> <code>PANGO_RC_FILE</code></p>
<dl>
<dd> Specifies an additional rc file for the Pango configuration database, in addition to the system-wide and per-user files.</dd></dl>
<h2>FILES</h2>
<p> <i>sysconfdir</i>/pango/pangorc</p>
<dl>
<dd> System-wide Pango configuration file.</dd></dl>
<p> <code>$XDG_CONFIG_HOME</code>/pango/pangorc</p>
<dl>
<dd> User-specific Pango configuration file.</dd></dl>
<p> <i>libdir</i>/pango/1.8.0/modules.cache</p>
<dl>
<dd> Location of the module cache file read by Pango.</dd></dl>
<h2>BUGS</h2>
<p> None known yet.</p>
<h2>AUTHORS</h2>
<p> <code>Owen Taylor</code></p>
<dl>
<dd> Developer</dd></dl>
<p> <code>Behdad Esfahbod</code></p>
<dl>
<dd> Developer</dd></dl>
