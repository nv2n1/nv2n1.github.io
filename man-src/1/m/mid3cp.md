---

title: "mid3cp(1)"
name: "mid3cp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mid3cp/"
description: "mid3cp – copy ID3 tags"
---

<p>mid3cp - copy ID3 tags</p> <h2>SYNOPSIS</h2>
<pre><code>mid3cp [options] source dest</code></pre><h2>DESCRIPTION</h2>
<p><b>mid3cp</b> copies the ID3 tags from a source file to a destination file.</p>
<p>It is designed to provide similar functionality to id3lib's id3cp tool, and can optionally write ID3v1 tags. It can also exclude specific tags from being copied.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--verbose<b>,</b><b> -v</b></b></dt> 
<dd>Be verbose: state all operations performed, and list tags in source file.</dd> 
<dt><b>--write-v1</b></dt> 
<dd>Write ID3v1 tags to the destination file, derived from the ID3v2 tags.</dd> 
<dt><b>--exclude-tag<b>,</b><b> -x</b></b></dt> 
<dd>Exclude a specific tag from being copied. Can be specified multiple times.</dd> 
<dt><b>--merge</b></dt> 
<dd>Copy over frames instead of replacing the whole ID3 tag. The tag version of <i>dest</i> will be used. In case <i>dest</i> has no ID3 tag this option has no effect.</dd>
</dl><h2>AUTHOR</h2>
<p>Marcus Sundman.</p>
<p>Based on id3cp (part of id3lib) by Dirk Mahoney and Scott Thomas Haug.</p>
