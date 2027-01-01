---
title: "Lintian::Tag(3)"
name: "lintian-tag"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-tag/"
description: "Lintian::Tag – Lintian interface to tag metadata"
---

<p>Lintian::Tag – Lintian interface to tag metadata</p> <h2>SYNOPSIS</h2>
<pre><code>    my $tag = Lintian::Tag-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an interface to tag metadata as gleaned from the *.desc files describing the checks. It can be used to retrieve specific metadata elements or to format the tag description.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>name</dt> 
 
<dt>visibility</dt> 
 
<dt>check</dt> 
 
<dt>name_spaced</dt> 
 
<dt>show_always</dt> 
 
<dt>experimental</dt> 
 
<dt>explanation</dt> 
 
<dt>see_also</dt> 
 
<dt>renamed_from</dt> 
 
<dt>profile</dt> 
 
<dt>load(PATH)</dt> 
<dd>Loads a tag description from PATH.</dd> 
<dt><b>code()</b></dt> 
<dd>Returns the one-letter code for the tag. This will be a letter chosen from &quot;E&quot;, &quot;W&quot;, &quot;I&quot;, or &quot;P&quot;, based on the tag visibility, and other attributes (such as whether experimental is set). This code will never be &quot;O&quot; or &quot;X&quot;; overrides and experimental tags are handled separately.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Russ Allbery &lt;rra@debian.org&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
