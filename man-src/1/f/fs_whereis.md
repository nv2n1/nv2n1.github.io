---
title: "fs_whereis(1)"
name: "fs_whereis"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_whereis/"
description: "fs_whereis – Reports each file server housing a file or directory"
---

<p>fs_whereis – Reports each file server housing a file or directory</p> <h2>SYNOPSIS</h2>
<p>fs whereis [-path &lt;dir/file path&gt;+] [-help]</p><p>fs whe [-p &lt;dir/file path&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs whereis</b> command returns the name of each file server machine that houses the volume containing each directory or file named by the <b>-path</b> argument.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;+</dt> 
<dd>Names each AFS file or directory for which to return the host file server machine. Partial pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output includes a line for each specified directory or file. It names the file server machine on which the volume that houses the specified directory or file resides. A list of multiple machines indicates that the directory or file is in a replicated volume.</p>
<p>Machine names usually have a suffix indicating their cell membership. If the cell is not clear, use the <b>fs whichcell</b> command to display the cell in which the directory or file resides. To display the cell membership of the local machine, use the <b>fs wscell</b> command.</p> <h2>EXAMPLES</h2>
<p>The following example indicates that volume housing the directory <i>/afs/example.com</i> resides is replicated on both &quot;fs1.example.com&quot; and &quot;fs3.example.com&quot;:</p>

<pre>   % fs whereis -path /afs/example.com
   File /afs/example.com is on hosts fs1.example.com fs3.example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>fs_whichcell</b>(1), <b>fs_wscell</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
