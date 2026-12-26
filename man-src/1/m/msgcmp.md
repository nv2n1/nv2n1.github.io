---

title: "msgcmp(1)"
name: "msgcmp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msgcmp/"
description: "msgcmp – compare message catalog and template"
---

<p>msgcmp – compare message catalog and template</p> <h2>SYNOPSIS</h2>
<pre><code>msgcmp [OPTION] def.po ref.pot</code></pre><h2>DESCRIPTION</h2>
<p>Compare two Uniforum style .po files to check that both contain the same set of msgid strings. The def.po file is an existing PO file with the translations. The ref.pot file is the last created PO file, or a PO Template file (generally created by xgettext). This is useful for checking that you have translated each and every message in your program. Where an exact match cannot be found, fuzzy matching is used to produce better diagnostics.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p> <h3>Input file location:</h3>
<dl> 
<dt>def.po</dt> 
<dd>translations</dd> 
<dt>ref.pot</dt> 
<dd>references to the sources</dd> 
<dt><b>-D</b>, <b>--directory</b>=<i>DIRECTORY</i></dt> 
<dd>add DIRECTORY to list for input files search</dd>
</dl> <h3>Operation modifiers:</h3>
<dl> 
<dt><b>-m</b>, <b>--multi-domain</b></dt> 
<dd>apply ref.pot to each of the domains in def.po</dd> 
<dt><b>-N</b>, <b>--no-fuzzy-matching</b></dt> 
<dd>do not use fuzzy matching</dd> 
<dt><b>--use-fuzzy</b></dt> 
<dd>consider fuzzy entries</dd> 
<dt><b>--use-untranslated</b></dt> 
<dd>consider untranslated entries</dd>
</dl> <h3>Input file syntax:</h3>
<dl> 
<dt><b>-P</b>, <b>--properties-input</b></dt> 
<dd>input files are in Java .properties syntax</dd> 
<dt><b>--stringtable-input</b></dt> 
<dd>input files are in NeXTstep/GNUstep .strings syntax</dd>
</dl> <h3>Informative output:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Peter Miller.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs in the bug tracker at &lt;https://savannah.gnu.org/projects/gettext&gt; or by email to &lt;bug-gettext@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1995-2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>msgcmp</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>msgcmp</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info msgcmp</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
