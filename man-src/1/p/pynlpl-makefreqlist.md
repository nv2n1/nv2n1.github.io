---
title: "pynlpl-makefreqlist(1)"
name: "pynlpl-makefreqlist"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pynlpl-makefreqlist/"
description: "makefreqlist – manual page for pynlpl-makefreqlist 0.7.7"
---

<p>makefreqlist – manual page for pynlpl-makefreqlist 0.7.7</p> <h2>DESCRIPTION</h2>
<p>usage: pynlpl-makefreqlist [-h] [-n NGRAMSIZE] [-i] [-e ENCODING]</p>
<dl> 
 
<dd>files [files ...]</dd>
</dl>
<p>Generate an n-gram frequency list</p> <h3>positional arguments:</h3>
<dl> 
<dt>files</dt> 
<dd>The data sets to sample from, must be of equal size (i.e., same number of lines)</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-n</b> NGRAMSIZE, <b>--ngramsize</b> NGRAMSIZE</dt> 
<dd>N-gram size (default: 1)</dd> 
<dt><b>-i</b>, <b>--caseinsensitive</b></dt> 
<dd>Case insensitive (default: False)</dd> 
<dt><b>-e</b> ENCODING, <b>--encoding</b> ENCODING</dt> 
<dd>Character encoding (default: utf-8)</dd>
</dl>
