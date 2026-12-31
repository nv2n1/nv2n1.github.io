---
title: "intltool-extract(8)"
name: "intltool-extract"
section: "8"
letter: "i"
url: "/docs/linux/man/8-intltool-extract/"
description: "intltool-extract – generate header files which can be read by gettext"
---

<p>intltool-extract – generate header files which can be read by gettext</p>
 <h2>SYNOPSIS</h2>
<pre><code>intltool-extract [options]... SOURCE_FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>intltool-extract</b> extracts strings in the specified XML/INI type <i>SOURCE_FILE</i> and writes them into a C header file. Then <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1) can merge these strings inside header file into po template.</p>
<p><b>intltool-extract</b> is usually not executed manually, but called from <b><a href="/docs/linux/man/8-intltool-update/">intltool-update</a></b>(8) instead.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
 
<dt><b>--local</b></dt> 
<dd>Creates a subdirectory under current working directory (named &quot;<b>tmp/</b>&quot;) and writes files there. This option can't be used with <b>--update</b> option.</dd> 
<dt><b>--update</b></dt> 
<dd>Writes header file into the same directory the source file is in. New file name is the source file name appending &quot;.h&quot; extension. This option can't be used with <b>-l</b>/<b>--local</b> option. Besides, this option is the default option if neither <b>--local</b> nor <b>--update</b> is specified.</dd> 
<dt><b>--type</b>=<i>TYPE</i></dt> 
<dd>Specify the type of source file. Currently supported types are: <br/> &quot;gettext/glade&quot; (.glade, .glade2) <br/> &quot;gettext/gsettings&quot; (.gschema.xml) <br/> &quot;gettext/ini&quot; (Generic INI file) <br/> &quot;gettext/keys&quot; (.keys) <br/> &quot;gettext/rfc822deb&quot; (RFC 822 format file) <br/> &quot;gettext/quoted&quot; (all strings within &quot;&quot;) <br/> &quot;gettext/schemas&quot; (.schemas) <br/> &quot;gettext/scheme&quot; (.scm) <br/> &quot;gettext/xml&quot; (Generic XML file) <br/> &quot;gettext/qtdesigner&quot; (Qt Designer .ui files)</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Show usage and basic help information.</dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Be quiet while running.  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to http://bugs.launchpad.net/intltool</p>
 <h2>AUTHOR</h2>
<p>Darin Adler &lt;darin@bentspoon.com&gt; <br/> Kenneth Christiansen &lt;kenneth@gnu.org&gt; <br/> Maciej Stachowiak &lt;mjs@eazel.com&gt;</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intltoolize/">intltoolize</a></b>(8), <b><a href="/docs/linux/man/8-intltool-prepare/">intltool-prepare</a></b>(8), <b><a href="/docs/linux/man/8-intltool-merge/">intltool-merge</a></b>(8), <b><a href="/docs/linux/man/8-intltool-update/">intltool-update</a></b>(8), <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1)</p>
