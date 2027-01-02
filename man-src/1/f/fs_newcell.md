---
title: "fs_newcell(1)"
name: "fs_newcell"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_newcell/"
description: "fs_newcell – Changes the kernel-resident list of a cell's database servers"
---

<p>fs_newcell – Changes the kernel-resident list of a cell's database servers</p> <h2>SYNOPSIS</h2>
<p>fs newcell -name &lt;cell name&gt; -servers &lt;primary servers&gt;+ [-linkedcell &lt;linked cell name&gt;] [-help]</p><p>fs n -n &lt;cell name&gt; -s &lt;primary servers&gt;+ [-l &lt;linked cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs newcell</b> command removes the Cache Manager's kernel-resident list of database server machines for the cell specified by the <b>-name</b> argument and replaces it with the database server machines named by the <b>-servers</b> argument.</p>
<p>Each time the machine reboots, the Cache Manager constructs the kernel list of cells and database server machines by reading the local <i>/etc/openafs/CellServDB</i> file. This command does not change the <i>CellServDB</i> file, so any changes made with it persist only until the next reboot, unless the issuer also edits the file. The output of the <b>fs</b> <b>listcells</b> command reflects changes made with this command, because that command consults the kernel-resident list rather than the <i>CellServDB</i> file.</p>
<p>This command can introduce a completely new cell into the kernel-resident list, but cannot make a cell inaccessible (it is not possible to remove a cell's entry from the kernel-resident list by providing no values for the <b>-server</b> argument). To make a cell inaccessible, remove its entry from the <i>CellServDB</i> file and reboot the machine.</p>
<p>The <b>-linkedcell</b> argument specifies the name of the AFS cell to link to another AFS cell for the purpose of retrying volume lookups. When two cells are linked, a volume lookup in one cell that fails is retried in the linked cell.</p> <h2>CAUTIONS</h2>
<p>Some commands, such as the <b>aklog</b> or <b>klog.krb5</b> commands, work correctly only when the information is accurate for a cell in both the <i>CellServDB</i> file and the kernel-resident list.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-name</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Specifies the fully-qualified cell name of the AFS or DCE cell.</dd> 
<dt><b>-servers</b> &lt;<i>primary servers</i>&gt;+</dt> 
<dd>Specifies the fully-qualified hostnames of all AFS database server machines for the cell named by the <b>-name</b> argument.</dd> 
<dt><b>-linkedcell</b> &lt;<i>linked cell name</i>&gt;</dt> 
<dd>Specifies the name of the AFS cell to link to another AFS cell for the purpose of retrying volume lookups. When two cells are linked, a volume lookup in one cell that fails is retried in the linked cell.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>WINDOWS</h2>
<p>The <b>fs newcell</b> command on Windows differs from the Unix version in a few ways.</p>
<p><b>fs newcell</b> with no arguments discards the existing cell information. The Windows client will reload a cell's information the next time it needs the server list for a cell.</p>
<p>Secondly, in addition to accepting the Unix options, <b>fs newcell</b> on Windows accepts the following options:</p>
<dl> 
<dt><b>-dns</b></dt> 
<dd>Adds the new cell to the cache manager, and obtains the VLDB server information from DNS.</dd> 
<dt><b>-registry</b></dt> 
<dd>Adds the new cell to the cache manager, and also saves the cell configuration data in the registry for use the next time the service restarts.</dd> 
<dt><b>-vlport</b> &lt;<i>cell VLDB server port</i>&gt;</dt> 
<dd>Specifies an alternate port number at which the cell's volume location database servers are listening.</dd> 
<dt><b>-fsport</b> &lt;<i>cell fileserver port</i>&gt;</dt> 
<dd>Specifies an alternate port number at which the cell's file servers are listening.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example changes the machine's kernel-resident list of database server machines for the Example Corporation cell to include the machines &quot;db1.example.com&quot; and &quot;db2.example.com&quot;:</p>

<pre>   % fs newcell -name example.com -servers db1.example.com db2.example.com
</pre>
<p>The following example links the AFS cell &quot;dce.example.com&quot; to the AFS cell &quot;example.com&quot;. The AFS client contacts the Volume Location (VL) servers &quot;db1.dce.example.com&quot; and &quot;db2.dce.example.com&quot; for volume location information.</p>

<pre>   % fs newcell -name dce.example.com \
       -servers db1.dce.example.com db2.dce.example.com \
       -linkedcell example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>CellServDB</b>(5), <b>fs_listcells</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
