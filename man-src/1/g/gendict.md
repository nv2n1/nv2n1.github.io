---

title: "gendict(1)"
name: "gendict"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gendict/"
description: "gendict – Compiles word list into ICU string trie dictionary"
---

<p><b>gendict</b> - Compiles word list into ICU string trie dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>gendict [ --uchars | --bytes --transform transform ] [ -h, -?, --help ] [ -V, --version ] [ -c, --copyright ] [ -v, --verbose ] [ -i, --icudatadir directory ] input-file output-file</code></pre><h2>DESCRIPTION</h2>
<p><b>gendict</b> reads the word list from <i>dictionary-file</i> and creates a string trie dictionary file. Normally this data file has the <b>.dict</b> extension.</p>
<p>Words begin at the beginning of a line and are terminated by the first whitespace. Lines that begin with whitespace are ignored.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-V<b>, </b><b>--version</b></b></dt> 
<dd>Print the version of <b>gendict</b> and exit.</dd> 
<dt><b>-c<b>, </b><b>--copyright</b></b></dt> 
<dd>Embeds the standard ICU copyright into the <i>output-file</i>.</dd> 
<dt><b>-v<b>, </b><b>--verbose</b></b></dt> 
<dd>Display extra informative messages during execution.</dd> 
<dt><b>-i<b>, </b><b>--icudatadir</b></b><i><b> directory</b></i></dt> 
<dd>Look for any necessary ICU data files in <i>directory</i>. For example, the file <b>pnames.icu</b> must be located when ICU's data is not built as a shared library. The default ICU data directory is specified by the environment variable <b>ICU_DATA</b>. Most configurations of ICU do not require this argument.</dd> 
<dt><b><b>--uchars</b></b></dt> 
<dd>Set the output trie type to UChar. Mutually exclusive with <b>--bytes.</b></dd> 
<dt><b><b>--bytes</b></b></dt> 
<dd>Set the output trie type to Bytes. Mutually exclusive with <b>--uchars.</b></dd> 
<dt><b><b>--transform</b></b></dt> 
<dd>Set the transform type. Should only be specified with <b>--bytes.</b> Currently supported transforms are: <b>offset-&lt;hex-number&gt;,</b> which specifies an offset to subtract from all input characters. It should be noted that the offset transform also maps U+200D to 0xFF and U+200C to 0xFE, in order to offer compatibility to languages that require these characters. A transform must be specified for a bytes trie, and when applied to the non-value characters in the <i>input-file</i> must produce output between 0x00 and 0xFF.</dd> 
<dt><b> input-file</b></dt> 
<dd>The source file to read.</dd> 
<dt><b> output-file</b></dt> 
<dd>The file to write the output dictionary to.</dd>
</dl> <h2>CAVEATS</h2>
<p>The <i>input-file</i> is assumed to be encoded in UTF-8. The integers in the <i>input-file</i> that are used as values must be made up of ASCII digits. They may be specified either in hex, by using a 0x prefix, or in decimal. Either <b>--bytes</b> or <b>--uchars</b> must be specified.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>ICU_DATA</b></dt> 
<dd>Specifies the directory containing ICU data. Defaults to <b>${prefix}/share/icu/78.3/</b>. Some tools in ICU depend on the presence of the trailing slash. It is thus important to make sure that it is present if <b>ICU_DATA</b> is set.</dd>
</dl> <h2>AUTHORS</h2>
<p>Maxime Serrano</p> <h2>VERSION</h2>
<p>1.0</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 International Business Machines Corporation and others</p> <h2>SEE ALSO</h2>
<p><b>http://www.icu-project.org/userguide/boundaryAnalysis.html</b></p>
