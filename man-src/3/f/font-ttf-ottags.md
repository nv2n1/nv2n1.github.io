---
title: "Font::TTF::OTTags(3)"
name: "font-ttf-ottags"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-ottags/"
description: "Font::TTF::OTTags – Utilities for TrueType/OpenType tags"
---

<p>Font::TTF::OTTags – Utilities for TrueType/OpenType tags</p> <h2>SYNOPSIS</h2>
<pre><code>  use Font::TTF::OTTags qw( %tttags %ttnames %iso639 readtagsfile );
  
  # Look at built-in stuff:
  $script_tag = $tttags{'SCRIPT'}{'Cypriot Syllabary'};  # returns 'cprt'
  $lang_name = $ttnames{'LANGUAGE'}{'ALT '};             # returns 'Altai'
  
  # Map iso639-2 tag to/from OT lang tag
  @isotags = $iso639{'ALT '};    # returns [ 'atv', 'alt' ]
  $lang_tag = $iso639{'atv'};    # returns 'ALT '
    
  # Read latest tags file to add to built-in definitions
  readtagsfile ("C:\\Program Files\\Microsoft VOLT\\TAGS.txt");</code></pre><p>First-level keys to %tttags and %ttnames are:</p><dl> 
<dt>SCRIPT</dt> 
<dd>retrieve script tag or name</dd> 
<dt>LANGUAGE</dt> 
<dd>retrieve language tag or name</dd> 
<dt>FEATURE</dt> 
<dd>retrieve feature tag or name</dd>
</dl><p>Built-in data has been derived from the 2014-07-11 draft of the 3rd edition of ISO/IEC 14496-22 (Information technology - Coding of audio-visual objects - Part 22: Open Font Format) which, when finalized and approved, will replace the second edition (ISO/IEC 14496-22:2009).</p><h2>METHODS</h2> <h3>readtagsfile ( filename )</h3>
<p>Read a file in the syntax of Tags.txt (included with Microsoft VOLT) to obtain additional/replacement tag definitions.</p>
<p>Returns 0 if cannot open the file; else 1.</p> <h2>AUTHOR</h2>
<p>Bob Hallissy. &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
