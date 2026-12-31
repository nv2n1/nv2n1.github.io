---

title: "voikkospell(1)"
name: "voikkospell"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voikkospell/"
description: "voikkospell – test program for Voikko spell checker"
---

<p>voikkospell – test program for Voikko spell checker</p> <h2>SYNOPSIS</h2>
<pre><code>voikkospell [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>voikkospell</b> is a test program for spell checking functionality in libvoikko, library of language tools. It reads words from stdin (one word on a line) and print them to stdout, adding &quot;C: &quot; in front of correct words and &quot;W: &quot; in front of incorrect words.</p>
<p>Common options of different Voikko test programs are listed in COMMON OPTIONS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b></dt> 
<dd>In addition to spelling result, prints morphological analysis info (A:) for recognized words.</dd> 
<dt><b>-M</b></dt> 
<dd>Prints morphological analysis info (A:) for recognized words without displaying spelling result.</dd> 
<dt><b>-t</b></dt> 
<dd>Prints only &quot;C&quot; or &quot;W&quot; instead of typical full output.</dd> 
<dt><b>-tt</b></dt> 
<dd>Prints only misspelled words.</dd> 
<dt><b>-s</b></dt> 
<dd>Prints suggestions (S:) for incorrectly spelled words.</dd> 
<dt><b>-c</b><i>n</i></dt> 
<dd>Set cache size parameter to <i>n</i>. -1 disables the cache and 0 is the default. For checking large amounts of unsorted text you may want to set <i>n</i> to 5 to get better performance.</dd> 
<dt><b>-j</b><i> n</i></dt> 
<dd>Use <i>n</i> threads for spell checking. When more than one thread is used checking is performed using large internal buffers which is why this mode should only be used for batch processing.</dd> 
<dt><b>-x</b><i>c</i></dt> 
<dd>Like <b>voikkospell -s</b> but output is printed on one line separated by character <i>c</i> without &quot;C&quot;, &quot;W&quot; or &quot;S&quot; in front of the words. If <i>c</i> is not defined words are separated by space and suggestions that have spaces in them are not printed.</dd> 
<dt><b>-l</b></dt> 
<dd>Prints a list of available dictionary variants and exits. The first variant is the default to be used when no specific variant has been requested.</dd> 
<dt><b>-L</b></dt> 
<dd>Prints a list of capabilities and languages for which these capabilities are supported.</dd> 
<dt><b>ignore_nonwords=</b><i>n</i></dt> 
 
<dt><b>accept_first_uppercase=</b><i>n</i></dt> 
 
<dt><b>accept_all_uppercase=</b><i>n</i></dt> 
 
<dt><b>accept_extra_hyphens=</b><i>n</i></dt> 
 
<dt><b>accept_missing_hyphens=</b><i>n</i></dt> 
 
<dt><b>ocr_suggestions=</b><i>n</i></dt> 
<dd>Set the value of the specified boolean option. <i>n</i> can be either 0 (false) or 1 (true).</dd>
</dl> <h2>COMMON OPTIONS</h2>
<dl> 
<dt><b>-p</b><i> directory</i></dt> 
<dd>(voikkospell, voikkohyphenate, voikkogc) Look from <i>directory</i> before the standard locations when searching for dictionary files.</dd> 
<dt><b>-d</b><i> variant</i></dt> 
<dd>(voikkospell, voikkohyphenate, voikkogc) Use dictionary variant <i>variant</i> instead of the default dictionary variant. The variant must be represented as a BCP 47 language tag.</dd> 
<dt><b>ignore_dot=</b><i>n</i></dt> 
<dd>(voikkospell, voikkohyphenate)</dd> 
<dt><b>ignore_numbers=</b><i>n</i></dt> 
<dd>(voikkospell, voikkohyphenate) <br/> Set the value of the specified boolean option. <i>n</i> can be either 0 (false) or 1 (true).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version numbers for libvoikko and the test tool.</dd>
</dl> <h2>AUTHOR</h2>
<p>voikkospell and this manual page were written by Harri Pitkänen (hatapitk@iki.fi).</p>
