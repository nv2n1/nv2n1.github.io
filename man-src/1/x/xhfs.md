---
title: "xhfs(1)"
name: "xhfs"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xhfs/"
description: "xhfs – graphical interface for manipulating HFS volumes"
---

<p>xhfs – graphical interface for manipulating HFS volumes</p> <h2>SYNOPSIS</h2>
<pre><code>xhfs [left-path [right-path]]</code></pre><h2>DESCRIPTION</h2>
<p><b>xhfs</b> presents a graphical front-end for browsing and copying files on HFS-formatted volumes.</p>
<p>The display is divided into two parts, left and right, which can each independently view a directory on either an HFS volume or the host (UNIX) filesystem. Double-clicking the name of a directory in either view will open that directory. A pop-up menu at the top of each directory view can be used to navigate to any directory between the current and the beginning of the hierarchy.</p>
<p>Text files can be viewed by double-clicking them. Any file or set of files can be copied to the directory shown in the other view by selecting them and clicking the &quot;Copy&quot; button. Copying is performed according to the selected copy mode:</p>
<dl> 
<dt><b>MacBinary II</b></dt> 
<dd>The file(s) will be copied using the MacBinary II format. This is the recommended mode for transferring arbitrary Macintosh files.</dd> 
<dt><b>BinHex</b></dt> 
<dd>The file(s) will be copied using the BinHex format. This mode should be used to encode Macintosh files into strict ASCII format.</dd> 
<dt><b>Text</b></dt> 
<dd>In this mode, only the data fork(s) of the selected file(s) are copied. Furthermore, translation is performed on the data's end-of-line characters to conform to the standard for text files on the destination.</dd> 
<dt><b>Raw Data</b></dt> 
<dd>In this mode, only the data fork(s) of the selected file(s) are copied. However, no translation is performed whatsoever on the data.</dd> 
<dt><b>Automatic</b></dt> 
<dd>A copy mode will be selected automatically according to a set of heuristics.</dd>
</dl> <h2>SEE ALSO</h2>
<p>hfsutils(1), hfs(1)</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
