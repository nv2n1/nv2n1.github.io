---
title: "cobcrun(1)"
name: "cobcrun"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cobcrun/"
description: "cobcrun – GnuCOBOL module loader"
---

<p>cobcrun – GnuCOBOL module loader</p> <h2>SYNOPSIS</h2>
<pre><code>cobcrun [options] PROGRAM [parameter ...]
cobcrun options</code></pre><h2>DESCRIPTION</h2>
<p>GnuCOBOL module loader</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>-help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>-version</b></dt> 
<dd>display cobcrun and runtime version and exit</dd> 
<dt><b>-i</b>, <b>-info</b></dt> 
<dd>display runtime information (build/environment)</dd> 
<dt><b>-c</b> &lt;file&gt;, <b>-config=</b>&lt;file&gt;</dt> 
<dd>set runtime configuration from &lt;file&gt;</dd> 
<dt><b>-r</b>, <b>-runtime-config</b></dt> 
<dd>display current runtime configuration (value and origin for all settings)</dd> 
<dt><b>-M</b> &lt;module&gt;, <b>-module=</b>&lt;module&gt;</dt> 
<dd>set entry point module name and/or load path where <b>-M</b> module prepends any directory to the dynamic link loader library search path and any basename to the module preload list (COB_LIBRARY_PATH and/or COB_PRELOAD)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Roger While, Simon Sobisch, Brian Tiffin Built Feb 06 2026 20:18:44 Packaged Jun 06 2020 20:56:36 UTC</p>
<p>libcob (GnuCOBOL) 4.0-early-dev.0 Copyright © 2020 Free Software Foundation, Inc. License LGPLv3+: GNU LGPL version 3 or later &lt;http://gnu.org/licenses/lgpl.html&gt; This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>Written by Keisuke Nishida, Roger While, Ron Norman, Simon Sobisch, Edward Hart Built Feb 06 2026 20:18:44 Packaged Jun 06 2020 20:56:36 UTC</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-gnucobol@gnu.org or (preferably) use the issue tracker via the home page. <br/> GnuCOBOL home page: &lt;https://www.gnu.org/software/gnucobol/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>cobcrun</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>cobcrun</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gnucobol</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
