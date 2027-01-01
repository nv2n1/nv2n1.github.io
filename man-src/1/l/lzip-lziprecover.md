---
title: "lzip.lziprecover(1)"
name: "lzip-lziprecover"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lzip-lziprecover/"
description: "lziprecover – recovers data from damaged files"
---

<p>lziprecover – recovers data from damaged files</p> <h2>SYNOPSIS</h2>
<pre><code>lziprecover [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>Lziprecover is a data recovery tool and decompressor for files in the lzip compressed data format (.lz). Lziprecover also provides Forward Error Correction files (.fec) that can be used to repair any kind of file, not only lzip files. A fec file can be used as recovery record for a tar.lz archive.</p>
<p>Lziprecover can remove the damaged members from multimember files, for example multimember tar.lz archives.</p>
<p>Lziprecover provides random access to the data in multimember files; it only decompresses the members containing the desired data.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-a</b>, <b>--trailing-error</b></dt> 
<dd>exit with error status if trailing data</dd> 
<dt><b>-A</b>, <b>--alone-to-lz</b></dt> 
<dd>convert lzma-alone files to lzip format</dd> 
<dt><b>-b</b>, <b>--block-size=</b>&lt;bytes&gt;</dt> 
<dd>make FEC block size a multiple of &lt;bytes&gt;</dd> 
<dt><b>-B</b>, <b>--byte-repair</b></dt> 
<dd>try to repair a corrupt byte in file</dd> 
<dt><b>-c</b>, <b>--stdout</b></dt> 
<dd>write to standard output, keep input files</dd> 
<dt><b>-d</b>, <b>--decompress</b></dt> 
<dd>decompress, test compressed file integrity</dd> 
<dt><b>-D</b>, <b>--range-decompress=</b>&lt;n-m&gt;</dt> 
<dd>decompress a range of bytes to stdout</dd> 
<dt><b>-e</b>, <b>--reproduce</b></dt> 
<dd>try to reproduce a zeroed sector in file</dd> 
<dt><b>--lzip-level</b>=<i>N</i>|a|m[N]</dt> 
<dd>reproduce one level, all, or match length</dd> 
<dt><b>--lzip-name=</b>&lt;name&gt;</dt> 
<dd>name of lzip executable for <b>--reproduce</b></dd> 
<dt><b>--reference-file=</b>&lt;file&gt;</dt> 
<dd>reference file for <b>--reproduce</b></dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>overwrite existing output files</dd> 
<dt><b>-F</b>, <b>--fec</b>=<i>c[N]</i>|r|t|l</dt> 
<dd>create, repair, test, list (using) fec file</dd> 
<dt><b>-0</b> .. <b>-9</b></dt> 
<dd>set FEC fragmentation level [default 9]</dd> 
<dt><b>--fec-file=</b>&lt;file&gt;[/]</dt> 
<dd>read fec file from &lt;file&gt; or directory</dd> 
<dt><b>-i</b>, <b>--ignore-errors</b></dt> 
<dd>ignore non-fatal errors</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>keep (don't delete) input files</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>print (un)compressed file sizes</dd> 
<dt><b>-m</b>, <b>--merge</b></dt> 
<dd>repair errors in file using several copies</dd> 
<dt><b>-n</b>, <b>--threads=</b>&lt;n&gt;</dt> 
<dd>set number of threads for fec create [2]</dd> 
<dt><b>-o</b>, <b>--output=</b>&lt;file&gt;[/]</dt> 
<dd>place the output into &lt;file&gt; or directory</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress all messages</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>(fec) operate recursively on directories</dd> 
<dt><b>-R</b>, <b>--dereference-recursive</b></dt> 
<dd>(fec) recursively follow symbolic links</dd> 
<dt><b>-s</b>, <b>--split</b></dt> 
<dd>split multimember file in single-member files</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>test compressed file integrity</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose (a 2nd <b>-v</b> gives more)</dd> 
<dt><b>--append=</b>&lt;file&gt;</dt> 
<dd>append &lt;file&gt; as trailing data</dd> 
<dt><b>--dump=</b>&lt;list&gt;:d:e:t</dt> 
<dd>dump members, damaged, empty, tdata to stdout</dd> 
<dt><b>--remove=</b>&lt;list&gt;:d:e:t</dt> 
<dd>remove members, tdata from files in place</dd> 
<dt><b>--strip=</b>&lt;list&gt;:d:e:t</dt> 
<dd>copy files to stdout stripping members given</dd> 
<dt><b>--loose-trailing</b></dt> 
<dd>allow trailing data seeming corrupt header</dd> 
<dt><b>--nonzero-repair</b></dt> 
<dd>repair in place a nonzero first LZMA byte</dd>
</dl>
<p>If no file names are given, or if a file is '-', lziprecover decompresses from standard input to standard output. Numbers may contain underscore separators between groups of digits and may be followed by a SI or binary multiplier: 1_234_567kB, 4KiB. The argument to <b>--fec</b>=<i>create</i> may be a number of blocks (<b>-Fc20</b>), a percentage (<b>-Fc5</b>%), or a size in bytes (<b>-Fc10KiB</b>).</p>
<p>To extract all the files from archive 'foo.tar.lz', use the commands 'tar <b>-xf</b> foo.tar.lz' or 'lziprecover <b>-cd</b> foo.tar.lz | tar <b>-xf</b> -'.</p> <h2>EXIT STATUS</h2>
<p>0 for a normal exit, 1 for environmental problems(file not found, invalid command-line options, I/O errors, etc), 2 to indicate a corrupt or invalid input file, 3 for an internal consistency error (e.g., bug) which caused lziprecover to panic.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to lzip-bug@nongnu.org <br/> Lziprecover home page: http://www.nongnu.org/lzip/lziprecover.html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Antonio Diaz Diaz. License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>lziprecover</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lziprecover</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lziprecover</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
