---
title: "py7zr(1)"
name: "py7zr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-py7zr/"
description: "py7zr – Pure python 7zr implementation"
---

<p>py7zr – Pure python 7zr implementation</p> <h2>SYNNOPSIS</h2>
<table> <tr> <td><code>py7zr</code></td> <td>[-h] [--version] {<b>l</b>,<b>x</b>,<b>c</b>,<b>a</b>,<b>i</b>,<b>t</b>} ...</td> </tr>
</table> <h2>DESCRIPTION</h2>
<p><b>py7zr</b> is a library and utility to support 7zip archive compression, decompression, encryption and decryption written by Python programming language.</p>
<p>The <b>py7zr</b> module provides a simple command-line interface to interact with 7z archives.</p> <h3>Command-Line options:</h3>
<dl> 
<dt><b>l</b> <i>7z_file.7z</i></dt> 
<dd>List files in a 7z file.</dd> 
<dt><b>x</b> <i>7z_file.7z</i> [<i>output_dir</i>]</dt> 
<dd>Extract 7z file into <i>output_dir</i>.</dd> 
<dt><b>c</b> <i>7z_file.7z</i> <i>base_dir</i></dt> 
<dd>Create 7zip archive from <i>base_dir</i></dd> 
<dt><b>a</b> <i>7z_file.7z</i> <i>base_dir</i></dt> 
<dd>Append files from <i>base_dir</i> to existent 7zip archive.</dd> 
<dt><b>i</b> <i>7z_file.7z</i></dt> 
<dd>Show archive information of specified 7zip archive.</dd> 
<dt><b>t</b> <i>7z_file.7z</i></dt> 
<dd>Test whether the 7z file is valid or not.</dd>
</dl> <h3>Common command options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Show version</dd> 
<dt><b>-P</b>, <b>--password</b></dt> 
<dd>Extract, list or create password protected archive. <b>py7zr</b> will prompt user input.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Show verbose debug log.</dd>
</dl> <h3>Create command options:</h3>
<dl> 
<dt><b>-v</b>, <b>--volume</b> {<i>Size</i>}[b|k|m|g]</dt> 
<dd>Create multi-volume archive with <i>Size</i>. Usable with &quot;<b>c</b>&quot; sub-command.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>User Guide</dt> 
<dd><a href="https://py7zr.readthedocs.io/en/latest/user_guide.html">https://py7zr.readthedocs.io/en/latest/user_guide.html</a></dd>
</dl>
