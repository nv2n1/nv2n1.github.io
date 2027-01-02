---
title: "sd-engf(1)"
name: "sd-engf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sd-engf/"
description: "sd-eng, sd-engf, sd-c – text watermarking and watermark recovery"
---

<p>sd-eng, sd-engf, sd-c – text watermarking and watermark recovery</p> <h2>SYNOPSIS</h2>
<p>sd-eng [-6] -i origfile newfile "Recipient" ["Comment"]</p><p>sd-eng [-6] -e origfile newfile</p><p>sd-eng [-6] -l</p><h2>DESCRIPTION</h2>
<p>snowdrop is a steganographic text watermarking and watermark recovery system. It is composed of three programs:</p>
<dl> 
<dt><b>sd-eng</b></dt> 
<dd>Watermark normal English text.</dd> 
<dt><b>sd-engf</b></dt> 
<dd>Watermark fine quality English text, yielding higher quality output but encoding less information.</dd> 
<dt><b>sd-c</b></dt> 
<dd>Watermark C code.</dd>
</dl>
<p>The three programs operate similarly, with the same parameters and usage. The watermark is encoded in using a number of techniques, such as whitespace reformatting, typo insertation, word substitutions, punctuation changes, and for C code, logic reordering, variable name mangling, etc.</p>
<p>The watermark is a md5sum, which is retrievable from as little as 5 or 10 lines of the watermarked document. Even large changes to a medium sized document should not obscure the watermark, as it is stored redundantly in multiple independent channels.</p>
<p>The three usage modes are adding a watermark, checking for the presence of a watermark, and listing the contents of your database of watermarks. Note that to later check a watermark, you must retain a copy of the original, un-watermarked file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Inject a watermark into a file. You must pass it the original file, the filename to output the watermarked version to, information about who you intend the watermarked file for, and an optional comment.</dd> 
<dt><b>-e</b></dt> 
<dd>Extract a watermark from a file. Needs the original file and the new file that you suspect bears the watermark.</dd> 
<dt><b>-l</b></dt> 
<dd>Lists the contents of the watermark database. Each of the three programs will have a different list.</dd> 
<dt><b>-6</b></dt> 
<dd>Enable 64 bit watermarking. The default is a weak 32 bit watermark.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SD_SYNONYMS</b></dt> 
<dd>This variable can be used to point snowdrop at a customized synonyms file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.snowdrop/database</b></dt> 
<dd>Database of watermarked files.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b>/usr/share/doc/snowdrop/README.gz</b></dt> 
<dd>Explain snowdrop in more depth, its limitations, and how to write additional watermarking modules for other types of files.</dd>
</dl> <h2>AUTHOR</h2>
<p>Michal Zalewski &lt;lcamtuf@coredump.cx&gt;</p>
