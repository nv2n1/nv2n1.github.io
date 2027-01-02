---
title: "fs_whichcell(1)"
name: "fs_whichcell"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_whichcell/"
description: "fs_whichcell – Returns the cell to which a file or directory belongs"
---

<p>fs_whichcell – Returns the cell to which a file or directory belongs</p> <h2>SYNOPSIS</h2>
<p>fs whichcell [-path &lt;dir/file path&gt;+] [-help]</p><p>fs whi [-p &lt;dir/file path&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs whichcell</b> command returns the name of the cell in which the volume that houses each indicated directory or file resides.</p>
<p>To display the file server machine on which the volume housing a directory or file resides, use the <b>fs whichcell</b> command. To display the cell membership of the local machine, use the <b>fs wscell</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;+</dt> 
<dd>Names each AFS file or directory for which to return the cell membership. Partial pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output includes a line for each directory or file, naming the cell to which the volume that houses the directory or file resides.</p> <h2>EXAMPLES</h2>
<p>The following example shows that the current working directory resides in a volume in the Example Corporation cell:</p>

<pre>   % fs whichcell
   File . lives in cell 'example.com'
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fs_wscell</b>(1), <b>fs_whereis</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
