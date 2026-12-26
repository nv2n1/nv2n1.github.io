---

title: "genbrk(1)"
name: "genbrk"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genbrk/"
description: "genbrk – Compiles ICU break iteration rules source files into binary data files"
---

<p><b>genbrk</b> - Compiles ICU break iteration rules source files into binary data files</p> <h2>SYNOPSIS</h2>
<pre><code>genbrk [ -h, -?, --help ] [ -V, --version ] [ -c, --copyright ] [ -v, --verbose ] [ -d, --destdir destination ] [ -i, --icudatadir directory ] -r, --rules rule-file -o, --out output-file</code></pre><h2>DESCRIPTION</h2>
<p><b>genbrk</b> reads the break (boundary) rule source code from <i>rule-file</i> and creates a break iteration data file. Normally this data file has the <b>.brk</b> extension.</p>
<p>The details of the rule syntax can be found in ICU's User Guide.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-V<b>, </b><b>--version</b></b></dt> 
<dd>Print the version of <b>genbrk</b> and exit.</dd> 
<dt><b>-c<b>, </b><b>--copyright</b></b></dt> 
<dd>Embeds the standard ICU copyright into the <i>output-file</i>.</dd> 
<dt><b>-v<b>, </b><b>--verbose</b></b></dt> 
<dd>Display extra informative messages during execution.</dd> 
<dt><b>-d<b>, </b><b>--destdir</b></b><i><b> destination</b></i></dt> 
<dd>Set the destination directory of the <i>output-file</i> to <i>destination</i>.</dd> 
<dt><b>-i<b>, </b><b>--icudatadir</b></b><i><b> directory</b></i></dt> 
<dd>Look for any necessary ICU data files in <i>directory</i>. For example, the file <b>pnames.icu</b> must be located when ICU's data is not built as a shared library. The default ICU data directory is specified by the environment variable <b>ICU_DATA</b>. Most configurations of ICU do not require this argument.</dd> 
<dt><b>-r<b>, </b><b>--rules</b></b><i><b> rule-file</b></i></dt> 
<dd>The source file to read.</dd> 
<dt><b>-o<b>, </b><b>--out</b></b><i><b> output-file</b></i></dt> 
<dd>The output data file to write.</dd>
</dl> <h2>CAVEATS</h2>
<p>When the <i>rule-file</i> contains a byte order mark (BOM) at the beginning of the file, which is the Unicode character <b>U+FEFF,</b> then the <i>rule-file</i> is interpreted as Unicode. Without the BOM, the file is interpreted in the current operating system default codepage. In order to eliminate any ambiguity of the encoding for how the <i>rule-file</i> was written, it is recommended that you write this file in UTF-8 with the BOM.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>ICU_DATA</b></dt> 
<dd>Specifies the directory containing ICU data. Defaults to <b>${prefix}/share/icu/78.3/</b>. Some tools in ICU depend on the presence of the trailing slash. It is thus important to make sure that it is present if <b>ICU_DATA</b> is set.</dd>
</dl> <h2>AUTHORS</h2>
<p>George Rhoten <br/> Andy Heninger</p> <h2>VERSION</h2>
<p>1.0</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 International Business Machines Corporation and others</p> <h2>SEE ALSO</h2>
<p><b>http://www.icu-project.org/userguide/boundaryAnalysis.html</b></p>
