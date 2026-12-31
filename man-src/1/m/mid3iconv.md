---

title: "mid3iconv(1)"
name: "mid3iconv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mid3iconv/"
description: "mid3iconv – convert ID3 tag encodings"
---

<p>mid3iconv - convert ID3 tag encodings</p> <h2>SYNOPSIS</h2>
<pre><code>mid3iconv [options] filename ...</code></pre><h2>DESCRIPTION</h2>
<p><b>mid3iconv</b> converts ID3 tags from legacy encodings to Unicode and stores them using the ID3v2 format.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--debug<b>,</b><b> -d</b></b></dt> 
<dd>Print updated tags</dd> 
<dt><b>--dry-run<b>,</b><b> -p</b></b></dt> 
<dd>Do not actually modify files</dd> 
<dt><b>--encoding<b>,</b><b> -e</b></b></dt> 
<dd>Convert from this encoding. By default, your locale's default encoding is used.</dd> 
<dt><b>--force-v1</b></dt> 
<dd>Use an ID3v1 tag even if an ID3v2 tag is present</dd> 
<dt><b>--quiet<b>,</b><b> -q</b></b></dt> 
<dd>Only output errors</dd> 
<dt><b>--remove-v1</b></dt> 
<dd>Remove any ID3v1 tag after processing the files</dd>
</dl><h2>AUTHOR</h2>
<p>Emfox Zhou.</p>
<p>Based on id3iconv (&lt;http://www.cs.berkeley.edu/~zf/id3iconv/&gt;) by Feng Zhou.</p>
