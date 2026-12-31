---

title: "umap(1)"
name: "umap"
section: "1"
letter: "u"
url: "/docs/linux/man/1-umap/"
description: "umap – map between different character sets"
---

<p>umap – map between different character sets</p> <h2>SYNOPSIS</h2>
<pre><code> umap [options] &lt;before&gt;:&lt;after&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>umap</i> script acts as a filter between different encodings and character sets.</p>
<p>The following options are recognized:</p>
<dl> 
<dt>--list [charset]</dt> 
<dd>Without argument list all character sets recognized. With a specified character set list the mapping between this set and Unicode.</dd> 
<dt>--strict</dt> 
<dd>Do the stict mapping between the character sets. The default is to not translate unmapped character. With <i>--stict</i> we will remove unmapped characters or use the default specified with <i>--def8</i> or <i>--def16</i>.</dd> 
<dt>--def8=&lt;charcode&gt;</dt> 
<dd>Set the default 8-bit code for unmapped chars.</dd> 
<dt>--def16=&lt;charcode&gt;</dt> 
<dd>Set the default 16-bit code for unmapped chars.</dd> 
<dt>--verbose</dt> 
<dd>Generate more verbose output.</dd> 
<dt>--version</dt> 
<dd>Print the version number of this program and quit.</dd> 
<dt>--help</dt> 
<dd>Print the usage message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Unicode::String, Unicode::Map8, <b><a href="/docs/linux/man/1-recode/">recode</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998 Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
