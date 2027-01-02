---
title: "fs_getcellstatus(1)"
name: "fs_getcellstatus"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_getcellstatus/"
description: "fs_getcellstatus – Reports whether setuid programs are honored in a cell"
---

<p>fs_getcellstatus – Reports whether setuid programs are honored in a cell</p> <h2>SYNOPSIS</h2>
<p>fs getcellstatus -cell &lt;cell name&gt;+ [-help]</p><p>fs getce -c &lt;cell name&gt;+ [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs getcellstatus</b> command reports whether the Cache Manager allows programs fetched from each specified cell to run with setuid permission. To set a cell's setuid status, use the <b>fs setcell</b> command; <b>fs_setcell</b>(1) fully describes how AFS treats setuid programs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;+</dt> 
<dd>Names each cell for which to report setuid status. Provide the fully qualified domain name, or a shortened form that disambiguates it from the other cells listed in the local <i>/etc/openafs/CellServDB</i> file.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output reports one of the following two values as appropriate:</p>

<pre>   Cell &lt;cell&gt; status: setuid allowed
   Cell &lt;cell&gt; status: no setuid allowed
</pre> <h2>EXAMPLES</h2>
<p>The following example indicates that programs from the cell &quot;example.com&quot; are not allowed to run with setuid permission.</p>

<pre>   % fs getcellstatus example.com
   Cell example.com status: no setuid allowed
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>CellServDB</b>(5), <b>fs_setcell</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
