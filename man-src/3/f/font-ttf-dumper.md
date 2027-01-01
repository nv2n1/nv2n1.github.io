---
title: "Font::TTF::Dumper(3)"
name: "font-ttf-dumper"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-dumper/"
description: "Font::TTF::Dumper – Debug dump of a font datastructure, avoiding recursion on ' PARENT'"
---

<p>Font::TTF::Dumper – Debug dump of a font datastructure, avoiding recursion on ' PARENT'</p> <h2>SYNOPSIS</h2>
<pre><code>    use Font::TTF::Dumper;
    
    # Print a table from the font structure:
    print ttfdump($font-&gt;{$tag});
    
    # Print font table with name
    print ttfdump($font-&gt;{'head'}, 'head');
    
    # Print font table with name and other options
    print ttfdump($font-&gt;{'head'}, 'head', %opts);
    # Print one glyph's data:
    print ttfdump($font-&gt;{'loca'}-&gt;read-&gt;{'glyphs'}[$gid], "glyph_$gid");</code></pre><h2>DESCRIPTION</h2>
<p>Font::TTF data structures are trees created from hashes and arrays. When trying to figure out how the structures work, sometimes it is helpful to use Data::Dumper on them. However, many of the object structures have ' PARENT' links that refer back to the object's parent, which means that Data::Dumper ends up dumping the whole font no matter what.</p>
<p>The main purpose of this module is to invoke Data::Dumper with a filter that skips over the ' PARENT' element of any hash.</p>
<p>To reduce output further, this module also skips over ' CACHE' elements and any hash element whose value is a Font::TTF::Glyph or Font::TTF::Font object. (Really should make this configurable.)</p>
<p>If $opts{'d'}, then set Deepcopy mode to minimize use of crossreferencing.</p> <h2>AUTHOR</h2>
<p>Bob Hallissy &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
