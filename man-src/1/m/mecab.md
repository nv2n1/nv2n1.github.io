---

title: "mecab(1)"
name: "mecab"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mecab/"
description: "mecab – Yet Another Part-of-Speech and Morphological Analyzer"
---

<p>mecab – Yet Another Part-of-Speech and Morphological Analyzer</p> <h2>SYNOPSIS</h2>
<pre><code>mecab [options] files</code></pre><h2>DESCRIPTION</h2>
<p>MeCab: Yet Another Part-of-Speech and Morphological Analyzer</p>
<p>Copyright(C) 2001-2008 Taku Kudo Copyright(C) 2004-2008 Nippon Telegraph and Telephone Corporation</p>
<dl> 
<dt><b>-r</b>, <b>--rcfile</b>=<i>FILE</i></dt> 
<dd>use FILE as resource file</dd> 
<dt><b>-d</b>, <b>--dicdir</b>=<i>DIR</i></dt> 
<dd>set DIR as a system dicdir</dd> 
<dt><b>-u</b>, <b>--userdic</b>=<i>FILE</i></dt> 
<dd>use FILE as a user dictionary</dd> 
<dt><b>-l</b>, <b>--lattice-level</b>=<i>INT</i></dt> 
<dd>lattice information level (default 0)</dd> 
<dt><b>-D</b>, <b>--dictionary-info</b></dt> 
<dd>show dictionary information and exit</dd> 
<dt><b>-a</b>, <b>--all-morphs</b></dt> 
<dd>output all morphs(default false)</dd> 
<dt><b>-O</b>, <b>--output-format-type</b>=<i>TYPE</i></dt> 
<dd>set output format type (wakati,none,...)</dd> 
<dt><b>-p</b>, <b>--partial</b></dt> 
<dd>partial parsing mode</dd> 
<dt><b>-F</b>, <b>--node-format</b>=<i>STR</i></dt> 
<dd>use STR as the user-defined node format</dd> 
<dt><b>-U</b>, <b>--unk-format</b>=<i>STR</i></dt> 
<dd>use STR as the user-defined unk format</dd> 
<dt><b>-B</b>, <b>--bos-format</b>=<i>STR</i></dt> 
<dd>use STR as the user-defined bos format</dd> 
<dt><b>-E</b>, <b>--eos-format</b>=<i>STR</i></dt> 
<dd>use STR as the user-defined eos format</dd> 
<dt><b>-x</b>, <b>--unk-feature</b>=<i>STR</i></dt> 
<dd>use STR as the feature for unknown word</dd> 
<dt><b>-b</b>, <b>--input-buffer-size</b>=<i>INT</i></dt> 
<dd>set input buffer size (default 8192)</dd> 
<dt><b>-P</b>, <b>--dump-config</b></dt> 
<dd>dump MeCab parameters</dd> 
<dt><b>-M</b>, <b>--open-mutable-dictionary</b></dt> 
<dd>open dictioanry with mutable mode (experimental)</dd> 
<dt><b>-C</b>, <b>--allocate-sentence</b></dt> 
<dd>allocate new memory for input sentence</dd> 
<dt><b>-N</b>, <b>--nbest</b>=<i>INT</i></dt> 
<dd>output N best results (default 1)</dd> 
<dt><b>-t</b>, <b>--theta</b>=<i>FLOAT</i></dt> 
<dd>set temparature parameter theta (default 0.75)</dd> 
<dt><b>-c</b>, <b>--cost-factor</b>=<i>INT</i></dt> 
<dd>set cost factor (default 700)</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>set the output file name</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show the version and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help and exit.</dd>
</dl>
