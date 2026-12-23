---

title: "xlsatoms(1)"
name: "xlsatoms"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xlsatoms/"
description: "xlsatoms – list interned atoms defined on server"
---

<p>xlsatoms – list interned atoms defined on server</p> <h2>SYNOPSIS</h2>
<pre><code>xlsatoms [-options ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>Xlsatoms</i> lists the interned atoms. By default, all atoms starting from 1 (the lowest atom value defined by the protocol) are listed until unknown atom is found. If an explicit range is given, <i>xlsatoms</i> will try all atoms in the range, regardless of whether or not any are undefined.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-display <i>dpy</i></b></dt> 
<dd>This option specifies the X server to which to connect.</dd> 
<dt><b>-format <i>string</i></b></dt> 
<dd>This option specifies a <i>printf</i>-style string used to list each atom <i>&lt;value,name&gt;</i> pair, printed in that order (<i>value</i> is an <i>unsigned</i> <i>long</i> and <i>name</i> is a <i>char *</i>). <i>Xlsatoms</i> will supply a newline at the end of each line. The default is <i>%lu\t%s</i>.</dd> 
<dt><b>-range <i>[low]-[high]</i></b></dt> 
<dd>This option specifies the range of atom values to check. If <i>low</i> is not given, a value of 1 assumed. If <i>high</i> is not given, <i>xlsatoms</i> will stop at the first undefined atom at or above <i>low</i>.</dd> 
<dt><b>-name <i>string</i></b></dt> 
<dd>This option specifies the name of an atom to list. If the atom does not exist, a message will be printed on the standard error.</dd> 
<dt><b>-version</b></dt> 
<dd>Print out the program version and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>X(7), <a href="/docs/linux/man/1-xserver/">Xserver</a>(1), <a href="/docs/linux/man/1-xprop/">xprop</a>(1)</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display to use.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jim Fulton, MIT X Consortium</p>
