---

title: "heif-enc(1)"
name: "heif-enc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-heif-enc/"
description: "heif-enc – convert image to HEIC/HEIF"
---

<p>heif-enc – convert image to HEIC/HEIF</p> <h2>SYNOPSIS</h2>
<pre><code>heif-enc [-h|--help] [-q QUALITY|--quality QUALITY] [-L|--lossless] [-t SIZE|--thumb SIZE] [--no-alpha] [--no-thumb-alpha] [-o FILENAME|--output FILENAME] [-v|--verbose] [-P|--params] [-b DEPTH] [-p NAME=VALUE] filename[.jpg|.png|.y4m]</code></pre><h2>DESCRIPTION</h2>
<p><b>heif-enc</b> Convert image to HEIC/HEIF.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q <i>QUALITY</i></b>, <b>--quality <i>QUALITY</i></b></dt> 
<dd>Defines quality level between 0 and 100 for the generated output file.</dd> 
<dt><b>-L</b>, <b>--lossless</b></dt> 
<dd>Generate lossless output (<b>-q</b> has no effect)</dd> 
<dt><b>-t <i>SIZE</i></b>, <b>--thumb <i>SIZE</i></b></dt> 
<dd>Generate thumbnail with maximum size <i>SIZE</i> pixels (default: off).</dd> 
<dt><b>--no-alpha</b></dt> 
<dd>Do not save alpha channel.</dd> 
<dt><b>--no-thumb-alpha</b></dt> 
<dd>Do not save alpha channel in thumbnail image.</dd> 
<dt><b>-o <i>FILENAME</i></b>, <b>--output <i>FILENAME</i></b></dt> 
<dd>Output filename (optional).</dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable logging output (more will increase logging level).</dd> 
<dt><b>-P</b>, <b>--params</b></dt> 
<dd>Show all encoder parameters and exit. Input file is not required or used.</dd> 
<dt><b>-b <i>DEPTH</i></b></dt> 
<dd>Bit-depth of generated HEIF file when using 16-bit PNG input (default: 10 bit).</dd> 
<dt><b>-p <i>NAME</i><b>=</b><i>VALUE</i></b></dt> 
<dd>Set additional encoder parameters. See <b>NOTES</b> below.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; error while loading, converting or writing image).</p> <h2>NOTES</h2>
<p>The available input formats depend on the libraries that were available at compile time. Supported are JPEG, PNG and Y4M, the file type is determined based on the extension of the input file.</p>
<p>When specifying multiple source images, they will all be saved into the same HEIF file.</p>
<p>When using the x265 encoder, you may pass it any of its parameters by prefixing the parameter name with <b>x265:</b>. Hence, to set the <b>ctu</b> parameter, you will have to set <b>x265:ctu</b> in libheif (e.g.: <b>-p x265:ctu=64</b>).</p>
<p>Note that there is no checking for valid parameters when using the prefix.</p> <h2>BUGS</h2>
<p>Please reports bugs or issues at https://github.com/strukturag/libheif</p> <h2>AUTHORS</h2>
<p>Dirk Farin, struktur AG</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 struktur AG</p>
