---
title: "ub_codept2utf8(3)"
name: "ub_codept2utf8"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ub_codept2utf8/"
description: "libunibetacode – Library for Beta Code to Unicode conversion"
---

<p>libunibetacode – Library for Beta Code to Unicode conversion</p> <h2>SYNOPSIS</h2>
<pre><code>int
ub_beta2greek (char *beta_string, int max_beta_string, char *utf8_string, int max_utf8_string);
int
ub_beta2coptic (char *beta_string, int max_beta_string, char *utf8_string, int max_utf8_string);
int
ub_beta2hebrew (char *beta_string, int max_beta_string, char *utf8_string, int max_utf8_string);
int
ub_greek2beta (char *utf8_string, int max_utf8_string, char *beta_string, int max_beta_string);
int
ub_coptic2beta (char *utf8_string, int max_utf8_string, char *beta_string, int max_beta_string);
int
ub_hebrew2beta (char *utf8_string, int max_utf8_string, char *beta_string, int max_beta_string);
int
ub_codept2utf8 (unsigned codept, char *utf8_bytes);
int
ub_utf82codept (char *utf8_bytes, unsigned codept);</code></pre><h2>DESCRIPTION</h2>
<p><b>libunibetacode</b> is a self-contained C library with functions to convert between UTF-8 Unicode and Beta Code, as adopted by the University of California, Irvine Thesaurus Linguae Graecae (TLG) Program and the Tufts University Perseus Project, among others. Beta Code provides a way of encoding polytonic Greek characters using plain ASCII characters. Beta Code also provides some support for encoding Coptic and Hebrew.</p>
<p>The <b>libunibetacode</b> package contains three top-level functions to convert from Beta Code to UTF-8 Unicode, and three top-level functions to convert from UTF-8 Unicode to Beta Code.</p>
<p>The top-level functions to convert Beta Code to UTF-8 Unicode are:</p>

<p><b>ub_beta2greek</b>(3) converts a Greek Beta Code input string to a UTF-8 output string.</p><p><b>ub_beta2coptic</b>(3) converts a Coptic Beta Code input string to a UTF-8 output string.</p>
<p><b>ub_beta2hebrew</b>(3) converts a Hebrew Beta Code input string to a UTF-8 output string.</p> <p>The top-level functions to convert UTF-8 Unicode to Beta code are:</p>

<p><b>ub_greek2beta</b>(3) converts a Greek UTF-8 input string to a Greek Beta Code output string.</p><p><b>ub_coptic2beta</b>(3) converts a Coptic UTF-8 input string to a Coptic Beta Code output string.</p>
<p><b>ub_hebrew2beta</b>(3) converts a Hebrew UTF-8 input string to a Hebrew Beta Code output string.</p> <p>In addition:</p> <p><b>ub_codept2utf8</b>(3) converts a Unicode <i>code point</i> to a UTF-8 output string.</p>
<p><b>ub_utf82codept</b>(3) converts a Unicode UTF-8 string to to a Unicode code point.</p> <p>A Unicode code point is an assignment to a specific numeric value for glyphs and other entities in Unicode fonts. By convention, Unicode code points are given by their Unicode numeric values in the form U+xxxx, where &quot;xxxx&quot; is a string of four hexadecimal digits representing a glyph in the Unicode Basic Multilingual Plane.</p>
<p>All of these functions are non-destructive: they will not alter the input strings that are passed to them.</p>
<p>State is not preserved between calls to any of these functions.</p>
<p>The Beta Code conversion functions (<b>ub_beta2greek</b>, <b>ub_beta2coptic</b>, and <b>ub_beta2hebrew</b>) expect the input string to contain only Beta Code sequences for Greek, Coptic, or Hebrew, respectively. Likewise, the language-specific UTF-8 to Beta Code conversion functions (<b>ub_greek2beta</b>, <b>ub_coptic2beta</b>, and <b>ub_hebrew2beta</b>) expect the input string to contain only UTF-8 code points that map to valid Beta Code sequences in the respective language.</p>
<p>The functions <b>ub_codept2utf8</b> and <b>ub_utf82codept</b> support the entire Unicode space of U+0000 through U+10FFF. Thus they are not tied to one Beta Code language (Greek, Coptic, or Hebrew), and so can complement the other functions.</p>
<p><b>libunibetacode</b> supports the language-specific Beta Code letter and punctutation symbol mappings described in <b>unibetacode</b>(5).</p>
<p>The additional capabilities described in <b>unibetacode</b>(5) section &quot;EXTENSIONS FOR ASCII AND UNICODE&quot; are not implemented. There is also no function to perform the equivalent of the standalone program <b>unibetaprep</b>(1). As a consequence, <b>ub_beta2greek</b> does not support the full Beta Code numeric sequence range beginning with '#' and followed by a decimal number. For example, the Unicode Byzantine Music Symbols having TLG Beta Code encodings of '#2000' through '#2245' (corresponding to Unicode code points U+1D000 through U+1D0F5) are not supported.</p>
<p>The three Beta Code to UTF-8 Unicode functions also do not support the Unicode code point description format of the form &quot;\uxxxx&quot; that <b>beta2uni</b>(1) supports. That limits the usefulness of <b>ub_beta2hebrew</b>, because the TLG Beta Code specification only contains encodings for Hebrew consonants, not for vowels or cantillation marks. A user program could use <b>ub_codept2utf8</b> along with <b>ub_beta2hebrew</b> to fill this gap.</p>
<p>Balanced double quotes are supported in <b>ub_beta2greek</b> and <b>ub_beta2coptic</b>, but the opening and closing quotation marks must appear in the same input string because state is not preserved between calls to those functions. (An input string can contain embedded newlines.) Quotation marks in <b>ub_beta2hebrew</b> are output as the ASCII double quote mark (&quot;).</p>
<p>The <b>ub_greek2beta</b> function will determine whether a Greek letter follows a lower-case sigma in the input UTF-8 string, and based upon that convert Greek medial and final small sigma to &quot;s&quot; if context will make the conversion back from Beta Code to UTF-8 unambiguous. If this is not the case, small sigma will be converted to &quot;s1&quot; for small medial sigma or &quot;s2&quot; for small final sigma. For example, if a final sigma is followed by a letter, then the final sigma will be converted to Beta Code as &quot;s2&quot; to ensure proper conversion back from Beta Code into UTF-8.</p>
<p>Note: Thesaurus Linguae Graecae and TLG are registered trademarks of the University of California.</p> <h2>PARAMETERS</h2>
<p>The top-level functions described in this document take the following parameters:</p> <dl> 
<dt><i>beta_string</i></dt> 
<dd>A null-terminated string with Beta Code sequences for the corresponding script (Greek, Coptic, or Hebrew). This string is an input for functions that convert from Beta Code to UTF-8, and an output for functions that convert from UTF-8 to Beta Code.</dd> 
<dt><i>max_beta_string</i></dt> 
<dd>The maximum size of <i>beta_string</i>, in bytes, to prevent accesses past the end of the array.</dd> 
<dt><i>utf8_string</i></dt> 
<dd>A null-terminated string with UTF-8 Unicode sequences for the corresponding script (Greek, Coptic, or Hebrew). This string is an output for functions that convert from Beta Code to UTF-8, and an input for functions that convert from UTF-8 to Beta Code.</dd> 
<dt><i>max_utf8_string</i></dt> 
<dd>The maximum size of <i>utf8_string</i>, in bytes, to prevent accesses past the end of the array.</dd> 
<dt><i>codept</i></dt> 
<dd>An unsigned 32-bit Unicode code point. This is an input to <b>ub_codept2utf8</b>, and an output from <b>ub_utf82codept</b>.</dd> 
<dt><i>utf8_bytes</i></dt> 
<dd>The null-terminated UTF-8 byte string corresponding to the Unicode code point stored in <i>codept</i>. This is an output from <b>ub_codept2utf8</b>, and an input to <b>ub_utf82codept</b>.</dd>
</dl> <h3>UNICODE GREEK</h3>
<p>The Greek Extended range of The Unicode Standard (U+1F00 - U+1FFF) contains 16 small and capital vowels that have identical representation in the Greek and Coptic range (U+0370 - U+03FF). These are vowels with an <i>oxia</i> (acute) accent in the Greek Extended range; they have equivalent glyphs with a <i>tonos</i> (acute) accent in the Greek and Coptic range. Because of this duplication, the use of these 16 Greek Extended glyphs is deprecated.</p>
<p>However, unlike the <b>beta2uni</b> program, by default the function <b>ub_beta2greek</b> maps to those 16 deprecated code points. This was done after observing that many fonts contain consistent looking glyphs in the Unicode Greek Extended block that do not have a consistent appearance with the Greek and Coptic block.</p>
<p>The choice between these two options is compiled in with a #define statement near the beginning of &quot;ub_beta2greek.c<b>&quot;,</b> <b>which is in the &quot;src/libsrc&quot; directory in the source distribution.</b> <b>To avoid conversion to these 16 deprecated code points, change</b> <b>the following two lines:</b></p>

<p>// #define GREEK_COMBINING beta2combining<b></b>
<br/>
#define GREEK_COMBINING beta2combining_alt<b></b></p>
<p>to this:</p>

<p>#define GREEK_COMBINING beta2combining<b></b>
<br/>
// #define GREEK_COMBINING beta2combining_alt<b></b></p>
<p>and then recompile the package by running &quot;make<b>&quot;</b> <b>in the top-level package source directory.</b></p> <h2>RETURN VALUES</h2>
<p>Each of the four library functions returns the number of bytes in the UTF-8 output string, not including the final null character that terminates the string.</p> <h2>SAMPLES</h2>
<p>The directory &quot;examples&quot; in the source distribution contains samples with mappings from Beta Code to UTF-8 and vice versa. The &quot;genesis-1-1.beta&quot; and &quot;genesis-1-1.utf8&quot; files show the Bible verse Genesis 1:1 in Koine Greek (from the Septuagint), Hebrew, and Bohairic Coptic in Beta Code and UTF-8, respectively.</p>
<p>The program &quot;test/ublibcheck.c&quot; in the source distribution is a sample program that calls <b>ub_beta2greek</b>, <b>ub_beta2coptic</b>, and <b>ub_beta2hebrew</b> to convert the above-mentioned Genesis 1:1 passage. Each of those three functions calls <b>ub_codept2utf8</b> to produce its UTF-8 output. Hence this program tests all four of the top-level library functions. Once the &quot;make install<b>&quot;</b> <b>command above has completed, the test program can be</b> <b>copied to another directory and compiled separately as a</b> <b>starting point for new software as follows:</b></p>

<p>cc ublibcheck.c -o ublibcheck -lunibetacode<b></b></p> <h2>SEE ALSO</h2>
<p><b>unibetaprep</b>(1), <b>beta2uni</b>(1), <b>uni2beta</b>(1), <b>unibetacode</b>(5)</p> <h2>AUTHOR</h2>
<p>The <b>unibetacode</b> package was created by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>libunibetacode</b> is Copyright © 2020 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist. However, all corner cases have not been tested.</p>
