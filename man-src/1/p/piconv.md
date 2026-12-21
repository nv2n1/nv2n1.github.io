---

title: "piconv(1)"
name: "piconv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-piconv/"
description: "piconv – - iconv(1), reinvented in perl"
---

<p>piconv -- <a href="/docs/linux/man/1-iconv/">iconv</a>(1), reinvented in perl</p> <h2>SYNOPSIS</h2>
<pre><code>  piconv [-f from_encoding] [-t to_encoding]
         [-p|--perlqq|--htmlcref|--xmlcref] [-C N|-c] [-D] [-S scheme]
         [-s string|file...]
  piconv -l
  piconv -r encoding_alias
  piconv -h</code></pre><h2>DESCRIPTION</h2>
<p><b>piconv</b> is perl version of <b>iconv</b>, a character encoding converter widely available for various Unixen today. This script was primarily a technology demonstrator for Perl 5.8.0, but you can use piconv in the place of iconv for virtually any case.</p>
<p>piconv converts the character encoding of either STDIN or files specified in the argument and prints out to STDOUT.</p>
<p>Here is the list of options. Some options can be in short format (-f) or long (--from) one.</p>
<dl> 
<dt>-f,--from <i>from_encoding</i></dt> 
<dd>Specifies the encoding you are converting from. Unlike <b>iconv</b>, this option can be omitted. In such cases, the current locale is used.</dd> 
<dt>-t,--to <i>to_encoding</i></dt> 
<dd>Specifies the encoding you are converting to. Unlike <b>iconv</b>, this option can be omitted. In such cases, the current locale is used. <p>Therefore, when both -f and -t are omitted, <b>piconv</b> just acts like <b>cat</b>.</p> </dd> 
<dt>-s,--string <i>string</i></dt> 
<dd>uses <i>string</i> instead of file for the source of text.</dd> 
<dt>-l,--list</dt> 
<dd>Lists all available encodings, one per line, in case-insensitive order. Note that only the canonical names are listed; many aliases exist. For example, the names are case-insensitive, and many standard and common aliases work, such as &quot;latin1&quot; for &quot;ISO-8859-1&quot;, or &quot;ibm850&quot; instead of &quot;cp850&quot;, or &quot;winlatin1&quot; for &quot;cp1252&quot;. See Encode::Supported for a full discussion.</dd> 
<dt>-r,--resolve <i>encoding_alias</i></dt> 
<dd>Resolve <i>encoding_alias</i> to Encode canonical encoding name.</dd> 
<dt>-C,--check <i>N</i></dt> 
<dd>Check the validity of the stream if <i>N</i> = 1. When <i>N</i> = -1, something interesting happens when it encounters an invalid character.</dd> 
<dt>-c</dt> 
<dd>Same as &quot;-C 1&quot;.</dd> 
<dt>-p,--perlqq</dt> 
<dd>Transliterate characters missing in encoding to \x{HHHH} where HHHH is the hexadecimal Unicode code point.</dd> 
<dt>--htmlcref</dt> 
<dd>Transliterate characters missing in encoding to &amp;#NNN; where NNN is the decimal Unicode code point.</dd> 
<dt>--xmlcref</dt> 
<dd>Transliterate characters missing in encoding to &amp;#xHHHH; where HHHH is the hexadecimal Unicode code point.</dd> 
<dt>-h,--help</dt> 
<dd>Show usage.</dd> 
<dt>-D,--debug</dt> 
<dd>Invokes debugging mode. Primarily for Encode hackers.</dd> 
<dt>-S,--scheme <i>scheme</i></dt> 
<dd>Selects which scheme is to be used for conversion. Available schemes are as follows:</dd>
</dl> <dl> 
<dt>from_to</dt> 
<dd>Uses Encode::from_to for conversion. This is the default.</dd> 
<dt>decode_encode</dt> 
<dd>Input strings are <b>decode()</b>d then <b>encode()</b>d. A straight two-step implementation.</dd> 
<dt>perlio</dt> 
<dd>The new perlIO layer is used. NI-S' favorite. <p>You should use this option if you are using UTF-16 and others which linefeed is not $/.</p> </dd>
</dl> <p>Like the <i>-D</i> option, this is also for Encode hackers.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1) <b>locale</b>(3) Encode Encode::Supported Encode::Alias PerlIO</p>
