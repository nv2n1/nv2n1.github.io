---

title: "sassc(1)"
name: "sassc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sassc/"
description: "sassc: – Sass compiles CSS from SASS or SCSS files"
---

<p>sassc: – Sass compiles CSS from SASS or SCSS files</p> <h2>SYNOPSIS</h2>
<pre><code>sassc [options] [INPUT] [OUTPUT]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--stdin</b></dt> 
<dd>Read input from standard input instead of an input file.</dd> 
<dt><b>-t</b>, <b>--style</b> NAME</dt> 
<dd>Output style. Can be: nested, expanded, compact, compressed.</dd> 
<dt><b>-l</b>, <b>--line-numbers</b></dt> 
<dd>Emit comments showing original line numbers.</dd>
</dl>
<p><b>--line-comments</b></p>
<dl> 
<dt><b>-I</b>, <b>--load-path</b> PATH</dt> 
<dd>Set Sass import path.</dd> 
<dt><b>-P</b>, <b>--plugin-path</b> PATH</dt> 
<dd>Set path to autoload plugins.</dd> 
<dt><b>-m</b>, <b>--sourcemap</b>[=<i>TYPE</i>]</dt> 
<dd>Emit source map (auto or inline).</dd> 
<dt><b>-M</b>, <b>--omit-map-comment</b></dt> 
<dd>Omits the source map url comment.</dd> 
<dt><b>-p</b>, <b>--precision</b></dt> 
<dd>Set the precision for numbers.</dd> 
<dt><b>-a</b>, <b>--sass</b></dt> 
<dd>Treat input as indented syntax.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display compiled versions.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help message.</dd>
</dl>
<p>libsass: 3.6.6 sass2scss: 1.1.1 sass: 3.5</p>
