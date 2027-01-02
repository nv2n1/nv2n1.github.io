---
title: "bos_listhosts(8)"
name: "bos_listhosts"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bos_listhosts/"
description: "bos_listhosts – Displays the contents of the CellServDB file"
---

<p>bos_listhosts – Displays the contents of the CellServDB file</p> <h2>SYNOPSIS</h2>
<p>bos listhosts -server &lt;machine name&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos listh -s &lt;machine name&gt; [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><p>bos getcell -server &lt;machine name&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-help]</p><p>bos getc -s &lt;machine name&gt; [-c &lt;cell name&gt;] [-n] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>bos listhosts</b> command formats and displays the list of a cell's database server machines from the <i>/etc/openafs/server/CellServDB</i> file on the server machine named by the <b>-server</b> argument.</p>
<p>To alter the list of machines, use the <b>bos addhost</b> and <b>bos</b> <b>removehost</b> commands.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Indicates the server machine from which to display the <i>/etc/openafs/server/CellServDB</i> file. Identify the machine by IP address or its host name (either fully-qualified or abbreviated unambiguously). For details, see <b>bos</b>(8). <p>For consistent performance in the cell, the output must be the same on every server machine. The <b>bos addhost</b> reference page explains how to keep the machines synchronized.</p> </dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> or <i>/etc/openafs/server/KeyFileExt</i> file. The <b>bos</b> command interpreter presents the ticket to the BOS Server during mutual authentication. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>bos</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The first line of the output names the cell to which the server machine belongs. Each of the following lines names a database server machine for that cell.</p>
<p>The &quot;Host&quot; number assigned to each database server machine is for server-internal use only and is not the same as, nor necessarily related to, the machine's IP address. The BOS Server assigned it as part of performing the <b>bos addhost</b> command.</p> <h2>EXAMPLES</h2>
<p>The following command displays the database server machines listed in the <i>/etc/openafs/server/CellServDB</i> file on the machine &quot;fs7.example.com&quot;.</p>

<pre>   % bos listhosts fs7.example.com
   Cell name is example.com
       Host 1 is db1.example.com
       Host 2 is db2.example.com
       Host 3 is db3.example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>CellServDB</b>(5), <b>KeyFile</b>(5), <b>KeyFileExt</b>(5), <b>bos</b>(8), <b>bos_addhost</b>(8), <b>bos_removehost</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
