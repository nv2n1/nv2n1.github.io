---

title: "utf8trans(1)"
name: "utf8trans"
section: "1"
letter: "u"
url: "/docs/linux/man/1-utf8trans/"
description: "utf8trans – Transliterate UTF-8 characters according to a table"
---

<p>utf8trans – Transliterate UTF-8 characters according to a table</p> <h2>SYNOPSIS</h2>
<pre><code>utf8trans
charmap [file]...</code></pre><h2>DESCRIPTION</h2>
<p><b>utf8trans</b> transliterates characters in the specified files (or standard input, if they are not specified) and writes the output to standard output. All input and output is in the UTF-8 encoding.</p>
<p>This program is usually used to render characters in Unicode text files as some markup escapes or ASCII transliterations. (It is not intended for general charset conversions.) It provides functionality similar to the character maps in XSLT 2.0 (XML Stylesheet Language – Transformations, version 2.0).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b>, <b>--modify</b></dt> 
<dd>Modifies the given files in-place with their transliterated output, instead of sending it to standard output. <p>This option is useful for efficient transliteration of many files at once.</p> </dd> 
<dt><b>--help</b></dt> 
<dd>Show brief usage information and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version and exit.</dd>
</dl> <h2>USAGE</h2>
<p>The translation is done according to the rules in the ‘character map’, named in the file <i>charmap</i>. It has the following format:</p>
<dl> 
<dt>1.</dt> 
<dd>Each line represents a translation entry, except for blank lines and comment lines, which are ignored.</dd> 
<dt>2.</dt> 
<dd>Any amount of whitespace (space or tab) may precede the start of an entry.</dd> 
<dt>3.</dt> 
<dd>Comment lines begin with #. Everything on the same line is ignored.</dd> 
<dt>4.</dt> 
<dd>Each entry consists of the Unicode codepoint of the character to translate, in hexadecimal, followed <i>one</i> space or tab, followed by the translation string, up to the end of the line.</dd> 
<dt>5.</dt> 
<dd>The translation string is taken literally, including any leading and trailing spaces (except the delimeter between the codepoint and the translation string), and all types of characters. The newline at the end is not included.</dd>
</dl>
<p>The above format is intended to be restrictive, to keep <b>utf8trans</b> simple. But if a XML-based format is desired, there is a <i>xmlcharmap2utf8trans</i> script that comes with the docbook2X distribution, that converts character maps in XSLT 2.0 format to the <b>utf8trans</b> format.</p> <h2>LIMITATIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>utf8trans</b> does not work with binary files, because malformed UTF-8 sequences in the input are substituted with U+FFFD characters. However, null characters in the input are handled correctly. This limitation may be removed in the future.</dd> 
<dt>•</dt> 
<dd>There is no way to include a newline or null in the substitution string.</dd>
</dl> <h2>AUTHOR</h2>
<p>Steve Cheng &lt;stevecheng@users.sourceforge.net&gt;.</p>
