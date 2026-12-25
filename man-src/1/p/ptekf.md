---
title: "ptekf(1)"
name: "ptekf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptekf/"
description: "ptekf – pTeX-enc Kanji Filter"
---

<p>ptekf – pTeX-enc Kanji Filter</p> <h2>SYNOPSIS</h2>
<p>ptekf [options] [--] in_file1 [in_file2 ...]</p><p>ptekf --help | --version</p><h2>DESCRIPTION</h2>
<p><b>ptekf</b> is a simple character encoding converter for input/output files of pTeX-family programs. This utility can be used to check procedures of character encoding conversion and guessing encoding which are impremented in pTeX-family i.e. <b>(e)(u)ptex</b>, <b>(u)pbibtex</b>, <b>mendex</b> and so on.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-j</b></dt> 
<dd>Specify output encoding ISO-2022-JP.</dd> 
<dt><b>-s</b></dt> 
<dd>Specify output encoding Shift_JIS.</dd> 
<dt><b>-e</b></dt> 
<dd>Specify output encoding EUC-JP.</dd> 
<dt><b>-u</b></dt> 
<dd>Specify output encoding UTF-8.</dd> 
<dt><b>-J</b></dt> 
<dd>Specify input encoding ISO-2022-JP.</dd> 
<dt><b>-S</b></dt> 
<dd>Specify input encoding Shift_JIS.</dd> 
<dt><b>-E</b></dt> 
<dd>Specify input encoding EUC-JP.</dd> 
<dt><b>-U</b></dt> 
<dd>Specify input encoding UTF-8.</dd> 
<dt><b>-g</b> <b>--guess</b></dt> 
<dd>Guess the input encoding (no conversion).</dd> 
<dt><b>-G</b></dt> 
<dd>Guess the input encoding and output to stdout or files.</dd> 
<dt><b>-b</b> <b>--buffer</b></dt> 
<dd>Output internal buffer without code conversion.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Print version number.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Print help message.</dd> 
<dt>Default input/output encoding depends on kpathsearch parameters <b>PTEX_KANJI_ENC</b> and <b>guess_input_kanji_encoding</b>.</dt> 

</dl> <h2>SEE ALSO</h2>
<p>eptex(1), <a href="/docs/linux/man/1-euptex/">euptex</a>(1), pbibtex(1), upbibtex(1), <a href="/docs/linux/man/1-mendex/">mendex</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Japanese TeX Development Community &lt;https://texjp.org&gt;. For more information, see GitHub repository &lt;https://github.com/texjporg/tex-jp-build&gt;.</p>
