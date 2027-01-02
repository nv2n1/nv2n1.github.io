---
title: "Font::FreeType::NamedInfo(3)"
name: "font-freetype-namedinfo"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-freetype-namedinfo/"
description: "Font::FreeType::NamedInfo – information from 'names table' in font file"
---

<p>Font::FreeType::NamedInfo – information from 'names table' in font file</p> <h2>SYNOPSIS</h2>
<pre><code>    use Font::FreeType;
    my $freetype = Font::FreeType-&gt;new;
    my $face = $freetype-&gt;face('Vera.ttf');
    my $infos = $face-&gt;namedinfos;
    if($infos &amp;&amp; @$infos) {
      say $_-&gt;string for(@$infos);
    }</code></pre><h2>DESCRIPTION</h2>
<p>The TrueType and OpenType specifications allow the inclusion of a special <i>names table</i> in font files. This table contains textual (and internationalized) information regarding the font, like family name, copyright, version, etc.</p>
<p>Possible values for <i>platform_id</i>, <i>encoding_id</i>, <i>language_id</i>, and <i>name_id</i> are given in the file <i>ttnameid.h</i> from FreeType distribution. For details please refer to the TrueType or OpenType specification.</p> <h2>METHODS</h2>
<dl> 
<dt>platform_id</dt> 
 
<dt>encoding_id</dt> 
 
<dt>language_id</dt> 
 
<dt>name_id</dt> 
 
<dt>string</dt> 
<dd>The <i>name</i> string. Note that its format differs depending on the (platform, <br/> encoding) pair. It can be a Pascal String, a UTF-16 one, etc. <p>Generally speaking, the string is not zero-terminated. Please refer to the TrueType specification for details.</p> </dd>
</dl>
