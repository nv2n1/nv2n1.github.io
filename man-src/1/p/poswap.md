---

title: "poswap(1)"
name: "poswap"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poswap/"
description: "poswap – Builds a new translation file with the target of the input language as source language."
---

<p>poswap – Builds a new translation file with the target of the input language as source language.</p> <h2>SYNOPSIS</h2>
<pre><code>poswap [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [--reverse] [--intermediate]</code></pre><h2>DESCRIPTION</h2>
<p>Note: Ensure that the two po files correspond 100% to the same pot file before using <br/> this.</p>
<p>To translate Kurdish (ku) through French::</p>
<p> <br/> poswap -i fr/ -t ku -o fr-ku</p>
<p>To convert the fr-ku files back to en-ku::</p>
<p> <br/> poswap --reverse -i fr/ -t fr-ku -o en-ku</p>
<p>To translate Quechua (qu) through Spanish (es) using intermediate mode::</p>
<p> <br/> poswap --intermediate -t en/ es/ es-qu/</p>
<p>Intermediate mode keeps the original source language (English) and adds the intermediate language translation (Spanish) as a translator comment, making it easier to translate through an intermediate language while keeping both languages visible.</p>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/poswap.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>show program's version number and exit</dd> 
<dt>-h/--help</dt> 
<dd>show this help message and exit</dd> 
<dt>--manpage</dt> 
<dd>output a manpage based on the help</dd> 
<dt>--progress</dt> 
<dd>show progress as: dots, none, bar, names, verbose</dd> 
<dt>--errorlevel</dt> 
<dd>show errorlevel as: none, message, exception, traceback</dd> 
<dt>-i/--input</dt> 
<dd>read from INPUT in po, pot formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot formats</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in po, pot, pot formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>--reverse</dt> 
<dd>reverse the process of intermediate language conversion</dd> 
<dt>--intermediate</dt> 
<dd>use intermediate language mode: keep original source and add target as translator comment</dd>
</dl>
