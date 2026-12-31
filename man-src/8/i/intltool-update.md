---
title: "intltool-update(8)"
name: "intltool-update"
section: "8"
letter: "i"
url: "/docs/linux/man/8-intltool-update/"
description: "intltool-update – updates PO template file and merge translations with it"
---

<p>intltool-update – updates PO template file and merge translations with it</p>
 <h2>SYNOPSIS</h2>
<pre><code>intltool-update [option]...
intltool-update LANGCODE</code></pre><h2>DESCRIPTION</h2>
<p><b>intltool-update</b> generates new po file templates from source code, and merges existing translations with these new po templates.</p>
<p>You must change working directory to the subdirectory containing translations (usually &quot;<i>po/</i>&quot;) before running <b>intltool-update</b>.</p>
 <h2>OPTIONS</h2>
<p>When executing <b>intltool-update</b> , only one mode of operation is allowed each time.</p> <h3>Mode of operation</h3>
<dl> 
<dt><b>-p</b></dt> 
 
<dt><b>--pot</b></dt> 
<dd>Generate po template (.pot) only.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--headers</b></dt> 
<dd>Executes <b><a href="/docs/linux/man/8-intltool-extract/">intltool-extract</a></b>(8) to extract strings inside XML/INI style files listed in <b>POTFILES.in</b>, and writes the extracted strings into header files, so that the strings can be recognised by <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1).</dd> 
<dt><b>-m</b></dt> 
 
<dt><b>--maintain</b></dt> 
<dd>Search for left out files, which should have been listed in <b>POTFILES.in</b> or <b>POTFILES.skip</b>. A list of all these files are written into another file called &quot;<b>missing</b>&quot;.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--report</b></dt> 
<dd>Display a status report for all translations in the software.</dd> 
<dt><b>-d </b><i>LANGCODE</i></dt> 
 
<dt><b>--dist </b><i>LANGCODE</i></dt> 
<dd>Merge <b>LANGCODE</b>.po with existing PO template.</dd>
</dl> <h3>Other options</h3>
<dl> 
<dt><b>-g </b><i>NAME</i></dt> 
 
<dt><b>--gettext-package</b>=<i>NAME</i></dt> 
<dd>Manually specify PO template file name, instead of determining the name automatically from source. Useful with <b>-p</b>/<b>--pot</b> option. This option has an additional effect: the name of current working directory is no more limited to &quot;po&quot; or &quot;po-*&quot;.</dd> 
<dt><b>-o </b><i>FILENAME</i></dt> 
 
<dt><b>--output-file</b>=<i>FILENAME</i></dt> 
<dd>Manually specify output <i>FILENAME</i> after merging old translation with PO template. Useful either with <b>-d</b>/<b>--dist</b> option or without any option.</dd> 
<dt><b>-x</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Display lots of feedback.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>--help</b></dt> 
<dd>Show usage and basic help information.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Creates a new PO template from source code, and name it foo.pot:</p>
 <pre>intltool-update --pot --gettext-package=foo
</pre> <p>Updates translation file xy.po using existing po template called &quot;bar.pot&quot;, and writes output into &quot;xy1.po&quot;:</p>
 <pre>intltool-update --dist --gettext-package=bar --output-file=xy1.po xy
</pre> <p>Creates new PO template and updates translation file xy.po (xy.po is overwritten with new content):</p>
 <pre>intltool-update xy
</pre><p>(same as <b>intltool-update --pot &amp;&amp; intltool-update --dist xy</b>)</p>
 <h2>FILES</h2>
<dl> 
<dt><b>po/POTFILES.in</b></dt> 
<dd>Contains list of source files which contain translatable strings, one file per line.</dd> 
<dt><b>po/POTFILES.skip</b></dt> 
 
<dt><b>po/POTFILES.ignore</b> (obsolete)</dt> 
<dd>Contains list of source files which should be ignored when searching for translatable strings.  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to http://bugs.launchpad.net/intltool</p>
 <h2>AUTHOR</h2>
<p>Darin Adler &lt;darin@bentspoon.com&gt; <br/> Kenneth Christiansen &lt;kenneth@gnu.org&gt; <br/> Maciej Stachowiak &lt;mjs@eazel.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intltoolize/">intltoolize</a></b>(8), <b><a href="/docs/linux/man/8-intltool-prepare/">intltool-prepare</a></b>(8), <b><a href="/docs/linux/man/8-intltool-extract/">intltool-extract</a></b>(8), <b><a href="/docs/linux/man/8-intltool-merge/">intltool-merge</a></b>(8), <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1)</p>
