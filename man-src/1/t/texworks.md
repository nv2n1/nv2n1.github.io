---

title: "texworks(1)"
name: "texworks"
section: "1"
letter: "t"
url: "/docs/linux/man/1-texworks/"
description: "texworks – a simple TeX front-end program"
---

<p><b>texworks</b> - a simple TeX front-end program</p>
 <h2>SYNOPSIS</h2>
<pre><code>texworks [OPTIONS] [FILES]</code></pre><h2>DESCRIPTION</h2>
<p><b>TeXworks</b> is an environment for authoring TeX (LaTeX, ConTeXt, etc) documents, with a Unicode-based, TeX-aware editor, integrated PDF viewer, and a clean, simple interface accessible to casual and non-technical users.</p>
<p>It is inspired by Dick Koch's award-winning TeXShop program for Mac OS X, which has made quality typesetting through TeX accessible to a wider community of users, without a technical or intimidating face. The goal of <b>TeXworks</b> is to deliver a similarly integrated, easy-to-use environment for users on other platforms, especially GNU/Linux and Windows.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help, -?</b></dt> 
<dd>Display a short overview over all command line options</dd> 
<dt><b>--position=, -p</b></dt> 
<dd>Open the next specified file at the given position (line or page)</dd> 
<dt><b>--version, -v</b></dt> 
<dd>Display version information  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>TW_INIPATH</dt> 
<dd>Overrides the location of the preferences file.</dd> 
<dt>TW_LIBPATH</dt> 
<dd>Overrides the location of the additional configuration and library files.</dd> 
<dt>TW_DICPATH</dt> 
<dd>Overrides the location of dictionary files.</dd> 
<dt>TW_HELPPATH</dt> 
<dd>Overrides the location of help files.</dd> 
<dt>TW_PLUGINPATH</dt> 
<dd>Overrides the location of plugins.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.config/TUG/TeXworks.conf</i></dt> 
<dd>Text file to store the preferences.</dd> 
<dt><i>~/.TeXworks/*</i></dt> 
<dd>Additional configuration and library files (e.g. for auto completion, templates, etc.).</dd> 
<dt><i>/usr/local/bin/texworks-setup.ini</i></dt> 
<dd>Setup file to override the location of the files mentioned above (e.g. for enabling portable operation).  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>TeXworks</b> homepage: https://tug.org/texworks/</p>
<p><b>TeXworks</b> development: https://github.com/TeXworks/texworks</p>
 <h2>BUGS</h2>
<p>If you find a bug, please report it at https://github.com/TeXworks/texworks/issues</p>
 <h2>AUTHORS</h2>
<p>Stefan Löffler, Jonathan Kew, Charlie Sharpsteen, and others</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2026 Stefan Löffler, Jonathan Kew, Charlie Sharpsteen</p>
<p>License GPLv2+: GNU GPL (version 2 or later) &lt;https://www.gnu.org/licenses/gpl.html&gt;</p>
<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
