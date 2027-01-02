---
title: "fs_listcells(1)"
name: "fs_listcells"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_listcells/"
description: "fs_listcells – Displays the database server machines known to the Cache Manager"
---

<p>fs_listcells – Displays the database server machines known to the Cache Manager</p> <h2>SYNOPSIS</h2>
<p>fs listcells [-numeric] [-help]</p><p>fs listc [-n] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs listcells</b> command formats and displays the list of the database server machines that the Cache Manager stores in kernel memory for its home cell and foreign cells.</p>
<p>At each reboot of the client machine, the Cache Manager copies the contents of <i>/etc/openafs/CellServDB</i> into kernel memory. To modify the list between reboots, use the <b>fs newcell</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-numeric</b></dt> 
<dd>Displays each database server machine's IP address rather than hostname.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output includes a line for each cell included in the Cache Manager's kernel memory list, in the following format:</p>

<pre>   Cell &lt;cell&gt; on hosts &lt;database server machines&gt;
</pre>
<p>The Cache Manager stores IP addresses, but by default has them translated to hostnames before reporting them, by passing them to the cell's name service (such as the Domain Name Service or a local host table). The name service sometimes returns hostnames in uppercase letters, or an IP address if it cannot resolve a name.</p>
<p>Using the <b>-numeric</b> flag bypasses the translation to hostnames, which can result in significantly faster production of output. The output includes IP addresses only.</p> <h2>EXAMPLES</h2>
<p>The following example shows output for several cells as illustrations of the different formats for machine names:</p>

<pre>   % fs listcells
   Cell example.com on hosts fs1.example.com fs2.example.com fs3.example.com
   Cell example.org on hosts DB1.FS.EXAMPLE.ORG
      DB2.FS.EXAMPLE.ORG DB3.FS.EXAMPLE.ORG
   Cell example.net on hosts 138.255.0.2 sv3.example.net
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>CellServDB</b>(5), <b>fs_newcell</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
