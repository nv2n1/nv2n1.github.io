---
title: "lrz(1)"
name: "lrz"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lrz/"
description: "lrz – gzip compatible command line variant of lrzip"
---

<p>lrz – gzip compatible command line variant of lrzip</p> <h2>SYNOPSIS</h2>
<pre><code>lrz [options] file</code></pre><h2>DESCRIPTION</h2>
<p><b>lrz</b> is identical to the <b>lrzip</b> application, however, its command line options and behaviour are made to be as compatible with <b>gzip</b> as possible.</p> <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>--stdout</b></dt> 
 
<dt><b>-c</b></dt> 
<dd>Output to STDOUT.</dd> 
<dt><b>--check</b></dt> 
 
<dt><b>-C</b></dt> 
<dd>Check integrity of file written on decompression.</dd> 
<dt><b>--decompress</b></dt> 
 
<dt><b>-d</b></dt> 
<dd>Decompress.</dd> 
<dt><b>--encrypt</b>[=<i>password</i>]</dt> 
 
<dt><b>-e</b></dt> 
<dd>Password protect sha512/aes128 encryption on compression.</dd> 
<dt><b>--help</b></dt> 
 
<dt><b>-h</b></dt> 
 
<dt><b>-?</b></dt> 
<dd>Show help.</dd> 
<dt><b>--hash</b></dt> 
 
<dt><b>-H</b></dt> 
<dd>Display md5 hash integrity information.</dd> 
<dt><b>--info</b></dt> 
 
<dt><b>-i</b></dt> 
<dd>Show compressed file information.</dd> 
<dt><b>--license</b></dt> 
 
<dt><b>-L</b></dt> 
<dd>Display software version and license.</dd> 
<dt><b>--progress</b></dt> 
 
<dt><b>-P</b></dt> 
<dd>Show compression progress.</dd> 
<dt><b>--recursive</b></dt> 
 
<dt><b>-r</b></dt> 
<dd>Operate recursively on directories.</dd> 
<dt><b>--test</b></dt> 
 
<dt><b>-t</b></dt> 
<dd>Test compressed file integrity.</dd> 
<dt><b>--verbose</b></dt> 
 
<dt><b>-v[vv]</b></dt> 
<dd>Increase verbosity.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>Show version.</dd>
</dl> <h3>Options affecting output</h3>
<dl> 
<dt><b>--force</b></dt> 
 
<dt><b>-f</b></dt> 
<dd>Force overwrite of any existing files.</dd> 
<dt><b>--keep</b></dt> 
 
<dt><b>-k</b></dt> 
<dd>Don't delete source files on de/compression.</dd> 
<dt><b>--keep-broken</b></dt> 
 
<dt><b>-K</b></dt> 
<dd>Keep broken or damaged output files.</dd> 
<dt><b>--outfile</b> <i>name</i></dt> 
 
<dt><b>-o</b> <i>name</i></dt> 
<dd>Specify the output file name and/or path.</dd> 
<dt><b>--outdir</b> <i>dir</i></dt> 
 
<dt><b>-O</b> <i>dir</i></dt> 
<dd>Specify the output directory when <b>-o</b> is not used.</dd> 
<dt><b>--suffix</b> <i>suffix</i></dt> 
 
<dt><b>-S</b> <i>suffix</i></dt> 
<dd>Specify compressed suffix (default '.lrz').</dd>
</dl> <h3>Options affecting compression</h3>
<dl> 
<dt><b>--bzip2</b></dt> 
 
<dt><b>-b</b></dt> 
<dd>Bzip2 compression.</dd> 
<dt><b>--gzip</b></dt> 
 
<dt><b>-g</b></dt> 
<dd>Gzip compression using zlib.</dd> 
<dt><b>--lzo</b></dt> 
 
<dt><b>-l</b></dt> 
<dd>Lzo compression (ultra fast).</dd> 
<dt><b>--lzma</b></dt> 
<dd>Lzma compression (default).</dd> 
<dt><b>--no-compress</b></dt> 
 
<dt><b>-n</b></dt> 
<dd>No backend compression - prepare for other compressor.</dd> 
<dt><b>--zpaq</b></dt> 
 
<dt><b>-z</b></dt> 
<dd>Zpaq compression (best, extreme compression, extremely slow).</dd>
</dl> <h3>Low level options</h3>
<dl> 
<dt><b>-1</b> .. <b>-9</b></dt> 
 
<dt><b>--level</b> <i>level</i></dt> 
 
<dt><b>-L</b> <i>level</i></dt> 
<dd>Set lzma/bzip2/gzip compression level (1-9, default 7).</dd> 
<dt><b>--fast</b></dt> 
<dd>Alias for <b>-1</b>.</dd> 
<dt><b>--best</b></dt> 
<dd>Alias for <b>-9</b>.</dd> 
<dt><b>--nice-level</b> <i>value</i></dt> 
 
<dt><b>-N</b> <i>value</i></dt> 
<dd>Set nice value to <i>value</i> (default 0).</dd> 
<dt><b>--threads</b> <i>value</i></dt> 
 
<dt><b>-P</b> <i>value</i></dt> 
<dd>Set processor count to override number of threads.</dd> 
<dt><b>--maxram</b> <i>size</i></dt> 
 
<dt><b>-m</b> <i>size</i></dt> 
<dd>Set maximum available ram as <i>size</i> * 100 MB. Overrides detected amount of available ram.</dd> 
<dt><b>--threshold</b></dt> 
 
<dt><b>-T</b></dt> 
<dd>Disable LZ4 compressibility testing.</dd> 
<dt><b>--unlimited</b></dt> 
 
<dt><b>-U</b></dt> 
<dd>Use unlimited window size beyond ramsize (potentially much slower).</dd> 
<dt><b>--window</b> <i>size</i></dt> 
 
<dt><b>-w</b> <i>size</i></dt> 
<dd>Set maximum compression window as <i>size</i> * 100 MB. Default chosen by heuristic dependent on ram and chosen compression.</dd>
</dl>
<p>See also <b><a href="/docs/linux/man/1-lrzip/">lrzip</a></b>(1)</p> <h2>ENVIRONMENT</h2>
<p>lrz uses the same environment and configuration files as <b><a href="/docs/linux/man/1-lrzip/">lrzip</a></b>(1)</p> <h2>FILES</h2>
<p>See <b><a href="/docs/linux/man/1-lrzip/">lrzip</a></b>(1)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-lrzip-conf/">lrzip.conf</a></b>(5), <b><a href="/docs/linux/man/1-lrzip/">lrzip</a></b>(1), <b><a href="/docs/linux/man/1-lrunzip/">lrunzip</a></b>(1), <b><a href="/docs/linux/man/1-lrztar/">lrztar</a></b>(1), <b><a href="/docs/linux/man/1-lrzuntar/">lrzuntar</a></b>(1), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-lzop/">lzop</a></b>(1), <b>rzip</b>(1), <b><a href="/docs/linux/man/1-zip/">zip</a></b>(1)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Con Kolivas &lt;kernel@kolivas.org&gt; (but may be used by others). Released under license GNU GPL version 2 or (at your option) any later version. For more information about license, visit &lt;http://www.gnu.org/copyleft/gpl.html&gt;.</p>
