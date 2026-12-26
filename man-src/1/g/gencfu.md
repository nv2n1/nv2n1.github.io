---

title: "gencfu(1)"
name: "gencfu"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gencfu/"
description: "gencfu – Generates Unicode Confusable data files"
---

<p><b>gencfu</b> - Generates Unicode Confusable data files</p> <h2>SYNOPSIS</h2>
<pre><code>gencfu [ -h, -?, --help ] [ -V, --version ] [ -c, --copyright ] [ -v, --verbose ] [ -d, --destdir destination ] [ -i, --icudatadir directory ] -r, --rules rule-file -w, --wsrules whole-script-rule-file -o, --out output-file</code></pre><h2>DESCRIPTION</h2>
<p><b>gencfu</b> reads confusable character definitions in the input file, which are plain text files containing confusable character definitions in the input format defined by Unicode UAX39 for the files <i>confusables.txt</i> and <i>confusablesWholeScript.txt.</i> This source (.txt) format is also accepted by ICU spoof detectors. The files must be encoded in utf-8 format, with or without a BOM. Normally the output data file has the <b>.cfu</b> extension.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-V<b>, </b><b>--version</b></b></dt> 
<dd>Print the version of <b>gencfu</b> and exit.</dd> 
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
<dt><b>-w<b>, </b><b>--wsrules</b></b><i><b> whole-script-rule-file</b></i></dt> 
<dd>The whole script source file to read.</dd> 
<dt><b>-o<b>, </b><b>--out</b></b><i><b> output-file</b></i></dt> 
<dd>The output data file to write.</dd>
</dl> <h2>VERSION</h2>
<p>1.0</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009 International Business Machines Corporation and others</p>
