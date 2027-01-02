---
title: "seticons(1)"
name: "seticons"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seticons/"
description: "seticons – sets the icon images used in Window Maker"
---

<p>seticons – sets the icon images used in Window Maker</p> <h2>SYNOPSIS</h2>
<pre><code>seticons iconsfile</code></pre><h2>DESCRIPTION</h2>
<p><b>seticons</b> reads <i>iconsfile</i> and writes its contents to the <i>WMWindowAttributes</i> domain, effectively setting the icons Window Maker uses for a given class (for example, XTerm, &quot;xterm.XTerm&quot;, &quot;rxvt.XTerm&quot;, &quot;pine.XTerm&quot;, etc)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>print a help message with the list of options</dd> 
<dt><b>--version</b></dt> 
<dd>print the version of Window Maker from which the program comes</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>WMAKER_USER_ROOT</dt> 
<dd>specifies the initial path for the Defaults directory. &quot;Defaults/&quot; is appended to this variable to determine the actual location of the databases. If the variable is not set, it defaults to &quot;~/GNUstep&quot;</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>WMAKER_USER_ROOT/Defaults/WMWindowAttributes</dt> 
<dd>This is the actual file that's written.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>geticonset</b>(1), <b>wmaker</b>(1)</p> <h2>AUTHOR</h2>
<p>This man page was written by Marcelo Magallon &lt;mmagallo@debian.org&gt;.</p>
<p>Window Maker was written by Alfredo K. Kojima &lt;kojima@windowmaker.info&gt;.</p>
