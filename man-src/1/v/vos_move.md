---
title: "vos_move(1)"
name: "vos_move"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_move/"
description: "vos_move – Moves a read/write volume to another site"
---

<p>vos_move – Moves a read/write volume to another site</p> <h2>SYNOPSIS</h2>
<p>vos move -id &lt;volume name or ID&gt; -fromserver &lt;machine name on source&gt; -frompartition &lt;partition name on source&gt; -toserver &lt;machine name on destination&gt; -topartition &lt;partition name on destination&gt; [-live] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos m -i &lt;volume name or ID&gt; -froms &lt;machine name on source&gt; -fromp &lt;partition name on source&gt; -tos &lt;machine name on destination&gt; -top &lt;partition name on destination&gt; [-li] [-c &lt;cell name&gt;] [-noa] [-lo] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos move</b> command moves the indicated read/write volume from its current site (specified with the <b>-fromserver</b> and <b>-frompartition</b> arguments) to the destination site (specified with the <b>-toserver</b> and <b>-topartition</b> arguments). This command automatically removes the backup copy from the current site, if it exists. To create a new backup volume at the destination site, use the <b>vos backup</b> command.</p>
<p>This command works on read/write volumes only. To move a read-only volume, use the <b>vos addsite</b> and <b>vos release</b> commands to define a new read-only site and release the volume contents to it, and then use the <b>vos remove</b> command to remove the previous read-only volume's definition from the Volume Location Database (VLDB) and data from the partition. To move a backup volume, use this command to move its read/write source and then issue the <b>vos backup</b> command.</p>
<p>Before executing this command, the <b>vos</b> command interpreter initiates a check that the destination partition contains enough space to house the volume being moved. If there is not enough space, the move operation is not attempted and the following message appears:</p>

<pre>   vos: no space on target partition &lt;dest_part&gt; to move volume &lt;volume&gt;
</pre> <h2>CAUTIONS</h2>
<p>Unless there is a compelling reason, do not interrupt a <b>vos move</b> command in progress. Interrupting a move can result in one or more of the following inconsistent states:</p>
<ul> <li>There are two versions of the volume, one at the source site and one at the destination site. (If this happens, retain the version identified by the VLDB and use the <b>vos zap</b> command to remove the other version.)</li> <li>The backup version of the volume is stranded at the old site. (If this happens, use the <b>vos zap</b> command to remove it.)</li> <li>The volume is off-line. (If this happens, run the <b>bos salvage</b> command to bring it back on line.)</li>
</ul>
<p>If the Ctrl-C interrupt signal is pressed while a vos move operation is executing, the following message warns of the consequences and requests confirmation of the kill signal:</p>

<pre>   SIGINT handler: vos move operation in progress
   WARNING: may leave AFS storage and metadata in indeterminate state
   enter second control-c to exit
</pre>
<p>To confirm termination of the operation, press Ctrl-C a second time; press any other key to continue the operation.</p>
<p>Currently, the maximum quota for a volume is 2 terabytes (2^41 bytes). Note that this only affects the volume's quota; a volume may grow much larger if the volume quota is disabled. However, volumes over 2 terabytes in size may be impractical to move, and may have their size incorrectly reported by some tools, such as <b>fs_listquota</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-id</b> &lt;<i>volume name or ID</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of a read/write volume.</dd> 
<dt><b>-fromserver</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine where the volume currently resides. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-frompartition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Names the partition where the volume currently resides. Provide the full partition name (for, example, <b>/vicepa</b>) or one of the abbreviated forms described in <b>vos</b>(1).</dd> 
<dt><b>-toserver</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine to which to move the volume. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-topartition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Names the partition to which to move the volume. Provide the full partition name (for, example, <b>/vicepa</b>) or one of the abbreviated forms described in <b>vos</b>(1).</dd> 
<dt><b>-live</b></dt> 
<dd>Avoids making a temporary copy of the volume during the move. This is useful if the partition is full, but the administrator needs to move volumes to a another partition or server to free up disk space. The caveat is that the volume is locked during the entire operation instead of the short time that is needed to make the temporary clone.</dd> 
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
<p>The following example moves the volume &quot;user.smith&quot; from the <i>/vicepb</i> partition on the file server machine &quot;fs3.example.com&quot; to the <i>/vicepg</i> partition on the file server machine &quot;fs7.example.com&quot;.</p>

<pre>   % vos move -id user.smith -fromserver fs3.example.com -frompartition b \
       -toserver fs7.example.com -topartition g
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machines specified with the <b>-toserver</b> and <b>-fromserver</b> arguments and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_addsite</b>(1), <b>vos_backup</b>(1), <b>vos_copy</b>(1), <b>vos_release</b>(1), <b>vos_listvol</b>(1), <b>vos_remove</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
