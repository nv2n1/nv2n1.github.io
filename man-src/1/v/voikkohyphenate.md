---

title: "voikkohyphenate(1)"
name: "voikkohyphenate"
section: "1"
letter: "v"
url: "/docs/linux/man/1-voikkohyphenate/"
description: "voikkohyphenate – test program for Voikko hyphenator"
---

<p>voikkohyphenate – test program for Voikko hyphenator</p> <h2>SYNOPSIS</h2>
<pre><code>voikkohyphenate [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>voikkohyphenate</b> is a test program for hyphenator functionality in libvoikko, library of language tools. It reads words from stdin (one word on a line) and prints them stdout in fully hyphenated form.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b><i>c</i></dt> 
<dd>Use <i>c</i> to separate syllables. By default - is used. If separator is set to a character other than -, all original characters of the hyphenated word are printed.</dd> 
<dt><b>min_hyphenated_word_length=</b><i>n</i></dt> 
<dd>Set <i>n</i> as the minimun length for words to hyphenate.</dd> 
<dt><b>no_ugly_hyphenation=</b><i>n</i></dt> 
 
<dt><b>hyphenate_unknown_words=</b><i>n</i></dt> 
<dd>Set the value of the specified boolean option. <i>n</i> can be either 0 (false) or 1 (true).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>voikkospell</b> for common options of different Voikko test tools.</p> <h2>AUTHOR</h2>
<p>voikkohyphenate and this manual page were written by Harri Pitkänen (hatapitk@iki.fi).</p>
