---
title: "hcopy(1)"
name: "hcopy"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcopy/"
description: "hcopy – copy files from or to an HFS volume"
---

<p>hcopy – copy files from or to an HFS volume</p> <h2>SYNOPSIS</h2>
<pre><code>hcopy [-m|-b|-t|-r|-a] source-path [...] target-path</code></pre><h2>DESCRIPTION</h2>
<p><b>hcopy</b> transfers files from an HFS volume to UNIX or vice versa. The named source files are copied to the named destination target, which must be a directory if multiple files are to be copied.</p>
<p>Copies are performed using a translation mode, which must be one of:</p>
<dl> 
<dt>-m</dt> 
<dd><b>MacBinary II</b>: A popular format for binary file transfer. Both forks of the Macintosh file are preserved. This is the recommended mode for transferring arbitrary Macintosh files.</dd> 
<dt>-b</dt> 
<dd><b>BinHex</b>: An alternative format for ASCII file transfer. Both forks of the Macintosh file are preserved.</dd> 
<dt>-t</dt> 
<dd><b>Text</b>: Performs end-of-line translation. Only the data fork of the Macintosh file is copied.</dd> 
<dt>-r</dt> 
<dd><b>Raw Data</b>: Performs no translation. Only the data fork of the Macintosh file is copied.</dd> 
<dt>-a</dt> 
<dd><b>Automatic</b>: A mode will be chosen automatically for each file based on a set of predefined heuristics.</dd>
</dl>
<p>If no mode is specified, -a is assumed.</p>
<p>If a UNIX source pathname is specified as a single dash (-), <b>hcopy</b> will copy from standard input to the HFS destination. Likewise, a single dash used as a UNIX destination pathname will cause <b>hcopy</b> to copy the HFS source to standard output.</p> <h2>NOTES</h2>
<p>Copied files may have their filenames altered during translation. For example, an appropriate file extension may be added or removed, and certain other characters may also be transliterated.</p>
<p>The destination target must not be ambiguous; that is, it must be obvious whether the target is on the UNIX filesystem or on an HFS volume. As a rule, HFS targets must contain at least one colon (:), usually as the beginning of a relative pathname or by itself to represent the current working directory. To make a UNIX target unambiguous, either use an absolute pathname or precede a relative pathname with a dot and slash (./).</p> <h2>SEE ALSO</h2>
<p>hfsutils(1), hls(1), hattrib(1)</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
