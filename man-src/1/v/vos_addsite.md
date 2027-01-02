---
title: "vos_addsite(1)"
name: "vos_addsite"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_addsite/"
description: "vos_addsite – Adds a read-only site definition to a volume's VLDB entry"
---

<p>vos_addsite – Adds a read-only site definition to a volume's VLDB entry</p> <h2>SYNOPSIS</h2>
<p>vos addsite -server &lt;machine name for new site&gt; -partition &lt;partition name for new site&gt; -id &lt;volume name or ID&gt; [-roid &lt;readonly volume name or ID&gt;] [-valid] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos ad -s &lt;machine name for new site&gt; -p &lt;partition name for new site&gt; -i &lt;volume name or ID&gt; [-r &lt;readonly volume name or ID&gt;] [-va] [-c &lt;cell name&gt;] &gt;&gt;&gt; [-noa] [-l] [-ve] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos addsite</b> command defines a new read-only site (partition on a file server machine, specified by the <b>-server</b> and <b>-partition</b> arguments) in the Volume Location Database (VLDB) entry of the read/write volume named by the <b>-id</b> argument. When the <b>vos release</b> command is next issued against the read/write volume, a read-only copy of it is distributed to all of the read-only sites, including the newly defined one.</p> <h2>CAUTIONS</h2>
<p>A volume's VLDB entry accommodates a maximum number of 16 site definitions. The site housing the read/write and backup versions of the volume counts as one site, the backup snapshot counts as one site, and one site should be reserved for a transient clone for volume moves and similar operations. Each read-only site counts as an additional site (even the read-only site defined on the same file server machine and partition as the read/write site counts as a separate site). The limit in the VLDB entry effectively determines the maximum number of copies of the volume that are available to AFS clients.</p>
<p>Attempts to create additional sites by using this command fail with an error.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Identifies the file server machine where the read-only volume is to reside. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition where the read-only volume is to reside, on the file server machine named by the <b>-server</b> argument. Provide the partition's complete name with preceding slash (for example, &quot;/vicepa&quot;) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1).</dd> 
<dt><b>-id</b> &lt;<i>volume name or ID</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of the read/write source volume.</dd> 
<dt><b>-roid</b> &lt;<i>readonly volume name or ID</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of the readonly volume. This will only be honored if the source read/write volume does not already have a readonly volume ID associated with it. If the source read/write volume already has a readonly volume ID, the specified ID will be ignored, and a warning will be printed. <p>If this is not specified and the source read/write volume does not already have a readonly volume ID, a volume ID for the readonly volume will be allocated for it when the <b>vos release</b> command is run.</p> <p>The automatically allocated readonly volume IDs should be fine for almost all cases, so you should almost never need to specify them explicitly. This option is available in OpenAFS versions 1.5.61 or later.</p> </dd> 
<dt><b>-valid</b></dt> 
<dd>Marks the site as up-to-date in the VLDB. You should only do this if the new site already has a current readonly replica of the volume, but for some reason it is not in the VLDB as a replica site. This is useful when an existing read-only volume is dumped and restored with the <b>-readonly</b> flag at the new site. This option is available in OpenAFS clients 1.4.7 or later and 1.5.31 or later. This option can be used with OpenAFS server versions later than 1.4.1 or 1.5.0.</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>vos</b>(1).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity &quot;anonymous&quot; to the issuer. Do not combine this flag with the <b>-localauth</b> flag. For more details, see <b>vos</b>(1).</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>vos</b> command interpreter presents it to the Volume Server and Volume Location Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument or <b>-noauth</b> flag. For more details, see <b>vos</b>(1).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Produces on the standard output stream a detailed trace of the command's execution. If this argument is omitted, only warnings and error messages appear.</dd> 
<dt><b>-encrypt</b></dt> 
<dd>Encrypts the command so that the operation's results are not transmitted across the network in clear text. This option is available in OpenAFS versions 1.4.11 or later and 1.5.60 or later.</dd> 
<dt><b>-noresolve</b></dt> 
<dd>Shows all servers as IP addresses instead of the DNS name. This is very useful when the server address is registered as 127.0.0.1 or when dealing with multi-homed servers. This option is available in OpenAFS versions 1.4.8 or later and 1.5.35 or later.</dd> 
<dt><b>-config</b> &lt;<i>configuration directory</i>&gt;</dt> 
<dd>Set the location of the configuration directory to be used. This defaults to <i>/etc/openafs</i>, except if <b>-localauth</b> is specified, in which case the default is <i>/etc/openafs/server</i>. This option allows the use of alternative configuration locations for testing purposes.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example, appropriate in the Example Organization cell, defines a read-only site for the cell's &quot;root.afs&quot; volume.</p>

<pre>   % vos addsite -server sv7.example.org -partition /vicepb -id root.afs
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_examine</b>(1), <b>vos_release</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
