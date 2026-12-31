---

title: "bibzbladd(1)"
name: "bibzbladd"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibzbladd/"
description: "bibzbladd.pl – add Zbl numbers to papers in a given bib file"
---

<p>bibzbladd.pl – add Zbl numbers to papers in a given bib file</p> <h2>SYNOPSIS</h2>
<pre><code>bibzbladd [-d] [-f] [-e 1|0] [-o output] bib_file</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Debug mode</dd> 
<dt><b>-e</b></dt> 
<dd>If 1 (default), add an empty zblnumber if a zbl cannot be found. This prevents repeated searches for the same entries if you add new entries to the file. Calling &quot;-e 0&quot; suppresses this behavior.</dd> 
<dt><b>-f</b></dt> 
<dd>Force searching for Zbl numbers even if the entry already has one.</dd> 
<dt><b>-o</b> <i>output</i></dt> 
<dd>Output file. If this option is not used, the name for the output file is formed by adding &quot;_zbl&quot; to the input file</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The script reads a BibTeX file. It checks whether the entries have Zbls. If not, it tries to find the numbers from Internet sites. The result is a BibTeX file with &quot;zblnumber=...&quot; fields added.</p>
<p>The name of the output file is either set by the <b>-o</b> option or is derived by adding the suffix &quot;_zbl&quot; to the output file.</p>
<p>See the &quot;bibdoiadd&quot; script for more details on the processing.</p> <h2>AUTHOR</h2>
<p>Boris Veytsman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014-2026 Boris Veytsman</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
