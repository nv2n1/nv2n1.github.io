---
title: "Unicode::Map8(3)"
name: "unicode-map8"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-map8/"
description: "Unicode::Map8 – Mapping table between 8-bit chars and Unicode"
---

<p>Unicode::Map8 – Mapping table between 8-bit chars and Unicode</p> <h2>SYNOPSIS</h2>
<pre><code> require Unicode::Map8;
 my $no_map = Unicode::Map8-&gt;new("ISO646-NO") || die;
 my $l1_map = Unicode::Map8-&gt;new("latin1")    || die;
 my $ustr = $no_map-&gt;to16("V}re norske tegn b|r {res\n");
 my $lstr = $l1_map-&gt;to8($ustr);
 print $lstr;
 print $no_map-&gt;tou("V}re norske tegn b|r {res\n")-&gt;utf8</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Unicode::Map8</i> class implement efficient mapping tables between 8-bit character sets and 16 bit character sets like Unicode. The tables are efficient both in terms of space allocated and translation speed. The 16-bit strings is assumed to use network byte order.</p>
<p>The following methods are available:</p>
<dl> 
<dt>$m = Unicode::Map8-&gt;new( [$charset] )</dt> 
<dd>The object constructor creates new instances of the Unicode::Map8 class. I takes an optional argument that specify then name of a 8-bit character set to initialize mappings from. The argument can also be a the name of a mapping file. If the charset/file can not be located, then the constructor returns <i>undef</i>. <p>If you omit the argument, then an empty mapping table is constructed. You must then add mapping pairs to it using the <b>addpair()</b> method described below.</p> </dd> 
<dt>$m-&gt;addpair( $u8, $u16 );</dt> 
<dd>Adds a new mapping pair to the mapping object. It takes two arguments. The first is the code value in the 8-bit character set and the second is the corresponding code value in the 16-bit character set. The same codes can be used multiple times (but using the same pair has no effect). The first definition for a code is the one that is used. <p>Consider the following example:</p>  <pre>  $m-&gt;addpair(0x20, 0x0020);
  $m-&gt;addpair(0x20, 0x00A0);
  $m-&gt;addpair(0xA0, 0x00A0);
    </pre> <p>It means that the character 0x20 and 0xA0 in the 8-bit charset maps to themselves in the 16-bit set, but in the 16-bit character set 0x0A0 maps to 0x20.</p> </dd> 
<dt>$m-&gt;default_to8( $u8 )</dt> 
<dd>Set the code of the default character to use when mapping from 16-bit to 8-bit strings. If there is no mapping pair defined for a character then this default is substituted by <b>to8()</b> and <b>recode8()</b>.</dd> 
<dt>$m-&gt;default_to16( $u16 )</dt> 
<dd>Set the code of the default character to use when mapping from 8-bit to 16-bit strings. If there is no mapping pair defined for a character then this default is used by <b>to16()</b>, <b>tou()</b> and <b>recode8()</b>.</dd> 
<dt>$m-&gt;nostrict;</dt> 
<dd>All undefined mappings are replaced with the identity mapping. Undefined character are normally just removed (or replaced with the default if defined) when converting between character sets.</dd> 
<dt>$m-&gt;to8( $ustr );</dt> 
<dd>Converts a 16-bit character string to the corresponding string in the 8-bit character set.</dd> 
<dt>$m-&gt;to16( $str );</dt> 
<dd>Converts a 8-bit character string to the corresponding string in the 16-bit character set.</dd> 
<dt>$m-&gt;tou( $str );</dt> 
<dd>Same an <b>to16()</b> but return a Unicode::String object instead of a plain UCS2 string.</dd> 
<dt>$m-&gt;recode8($m2, $str);</dt> 
<dd>Map the string $str from one 8-bit character set ($m) to another one ($m2). Since we assume we know the mappings towards the common 16-bit encoding we can use this to convert between any of the 8-bit character sets.</dd> 
<dt>$m-&gt;to_char16( $u8 )</dt> 
<dd>Maps a single 8-bit character code to an 16-bit code. If the 8-bit character is unmapped then the constant NOCHAR is returned. The default is not used and the callback method is not invoked.</dd> 
<dt>$m-&gt;to_char8( $u16 )</dt> 
<dd>Maps a single 16-bit character code to an 8-bit code. If the 16-bit character is unmapped then the constant NOCHAR is returned. The default is not used and the callback method is not invoked.</dd>
</dl>
<p>The following callback methods are available. You can override these methods by creating a subclass of Unicode::Map8.</p>
<dl> 
<dt>$m-&gt;unmapped_to8</dt> 
<dd>When mapping to 8-bit character string and there is no mapping defined (and no default either), then this method is called as the last resort. It is called with a single integer argument which is the code of the unmapped 16-bit character. It is expected to return a string that will be incorporated in the 8-bit string. The default version of this method always returns an empty string. <p>Example:</p>  <pre> package MyMapper;
 @ISA=qw(Unicode::Map8);
 
 sub unmapped_to8
 {
    my($self, $code) = @_;
    require Unicode::CharName;
    &quot;&lt;&quot; . Unicode::CharName::uname($code) . &quot;&gt;&quot;;
 }
    </pre> </dd> 
<dt>$m-&gt;unmapped_to16</dt> 
<dd>Likewise when mapping to 16-bit character string and no mapping is defined then this method is called. It should return a 16-bit string with the bytes in network byte order. The default version of this method always returns an empty string.</dd>
</dl> <h2>FILES</h2>
<p>The <i>Unicode::Map8</i> constructor can parse two different file formats; a binary format and a textual format.</p>
<p>The binary format is simple. It consist of a sequence of 16-bit integer pairs in network byte order. The first pair should contain the magic value 0xFFFE, 0x0001. Of each pair, the first value is the code of an 8-bit character and the second is the code of the 16-bit character. If follows from this that the first value should be less than 256.</p>
<p>The textual format consist of lines that is either a comment (first non-blank character is '#'), a completely blank line or a line with two hexadecimal numbers. The hexadecimal numbers must be preceded by &quot;0x&quot; as in C and Perl. This is the same format used by the Unicode mapping files available from &lt;URL:ftp://ftp.unicode.org/Public&gt;.</p>
<p>The mapping table files are installed in the <i>Unicode/Map8/maps</i> directory somewhere in the Perl @INC path. The variable $Unicode::Map8::MAPS_DIR is the complete path name to this directory. Binary mapping files are stored within this directory with the suffix <i>.bin</i>. Textual mapping files are stored with the suffix <i>.txt</i>.</p>
<p>The scripts <i>map8_bin2txt</i> and <i>map8_txt2bin</i> can translate between these mapping file formats.</p>
<p>A special file called <i>aliases</i> within $MAPS_DIR specify all the alias names that can be used to denote the various character sets. The first name of each line is the real file name and the rest is alias names separated by space.</p>
<p>The `&quot;umap --list&quot;' command be used to list the character sets supported.</p> <h2>BUGS</h2>
<p>Does not handle Unicode surrogate pairs as a single character.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-umap/">umap</a></b>(1), Unicode::String</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
