---

title: "h5ls(1)"
name: "h5ls"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h5ls/"
description: "h5ls – Prints information about a file or dataset."
---

<p>h5ls – Prints information about a file or dataset.</p> <h2>SYNOPSIS</h2>
<pre><code>h5ls [OPTIONS] file [OBJECTS...]</code></pre><h2>DESCRIPTION</h2>
<p>h5ls prints selected information about file objects in the specified format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>or <b>-?</b> or <b>--help</b> Print a usage message and exit.</dd> 
<dt><b>-a</b></dt> 
<dd>or <b>--address</b> Print addresses for raw data.</dd> 
<dt><b>-d</b></dt> 
<dd>or <b>--data</b> Print the values of datasets.</dd> 
<dt><b>-e</b></dt> 
<dd>or <b>--errors</b> Show all HDF5 error reporting.</dd> 
<dt><b>-f</b></dt> 
<dd>or <b>--full</b> Print full path names instead of base names.</dd> 
<dt><b>-g</b></dt> 
<dd>or <b>--group</b> Show information about a group, not its contents.</dd> 
<dt><b>-l</b></dt> 
<dd>or <b>--label</b> Label members of compound datasets.</dd> 
<dt><b>-r</b></dt> 
<dd>or <b>--recursive</b> List all groups recursively, avoiding cycles.</dd> 
<dt><b>-s</b></dt> 
<dd>or <b>--string</b> Print 1-bytes integer datasets as ASCII.</dd> 
<dt><b>-S</b></dt> 
<dd>or <b>--simple</b> Use a machine-readable output format.</dd> 
<dt><b>-wN</b></dt> 
<dd>or <b>--width=N</b> Set the number of columns of output.</dd> 
<dt><b>-v</b></dt> 
<dd>or <b>--verbose</b> Generate more verbose output.</dd> 
<dt><b>-V</b></dt> 
<dd>or <b>--version</b> Print version number and exit.</dd> 
<dt><b>-x</b></dt> 
<dd>or <b>--hexdump</b> Show raw data in hexadecimal format.</dd> 
<dt><b>file</b></dt> 
<dd>The file name may include a printf(3C) integer format such as %%05d to open a file family.</dd> 
<dt><b>objects</b></dt> 
<dd>Each object consists of an HDF5 file name optionally followed by a slash and an object name within the file (if no object is specified within the file then the contents of the root group are displayed). The file name may include a printf(3C) integer format such as &quot;%05d&quot; to open a file family.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-h5dump/">h5dump</a></i>(1), <i><a href="/docs/linux/man/1-h5diff/">h5diff</a></i>(1), <i><a href="/docs/linux/man/1-h5repart/">h5repart</a></i>(1), <i><a href="/docs/linux/man/1-h5import/">h5import</a></i>(1), <i><a href="/docs/linux/man/1-gif2h5/">gif2h5</a></i>(1), <i><a href="/docs/linux/man/1-h52gif/">h52gif</a></i>(1), <i>h5perf</i>(1)</p>
