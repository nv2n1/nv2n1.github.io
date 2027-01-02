---
title: "vos_shadow(1)"
name: "vos_shadow"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_shadow/"
description: "vos_shadow – Creates a shadow copy of a volume on a different server/partition"
---

<p>vos_shadow – Creates a shadow copy of a volume on a different server/partition</p> <h2>SYNOPSIS</h2>
<p>vos shadow [-id] &lt;volume name or ID on source&gt; [-fromserver] &lt;machine name on source&gt; [-frompartition] &lt;partition name on source&gt; [-toserver] &lt;machine name on destination&gt; [-topartition] &lt;partition name on destination&gt; [-toname &lt;volume name on destination&gt;] [-toid &lt;volume ID on destination&gt;] [-offline] [-readonly] [-live] [-incremental] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos sh [-id] &lt;volume name or ID on source&gt; [-froms] &lt;machine name on source&gt; [-fromp] &lt;partition name on source&gt; [-tos] &lt;machine name on destination&gt; [-top] &lt;partition name on destination&gt; [-ton &lt;volume name on destination&gt;] [-toi &lt;volume ID on destination&gt;] [-o] [-r] [-l] [-in] [-c &lt;cell name&gt;] [-noa] [-lo] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos shadow</b> command creates a shadow copy of a volume on a different partition or server.</p>
<p>A shadow volume is a copy of a volume that does not normally appear in the volume location database (VLDB). It is a primitive operation that is meant to be used in backup or disaster recovery situations.</p> <h2>CAUTIONS</h2>
<p>This command is not used during normal OpenAFS administration and may have adverse effects on the VLDB if not used properly! This command should only be used by an expert.</p>
<p>Using this command on a volume when the source volume is not the same as parent volume used to create the shadow will leave the destination volume in a unknown state.</p>
<p>Running <b>vos syncserv</b> or <b>vos syncvldb</b> on a fileserver containing shadow volumes will not update the VLDB with the shadowed Read/Write volumes as long as the entries for the source volumes still exist. In a disaster recovery situation the VLDB entries for the corresponding source volumes need hence to be deleted first.</p>
<p>Currently, the maximum quota for a volume is 2 terabytes (2^41 bytes). Note that this only affects the volume's quota; a volume may grow much larger if the volume quota is disabled. However, volumes over 2 terabytes in size may be impractical to move, and may have their size incorrectly reported by some tools, such as <b>fs_listquota</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-id</b> &lt;<i>volume name or ID</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of a read/write volume.</dd> 
<dt><b>-fromserver</b> &lt;<i>machine name for source</i>&gt;</dt> 
<dd>Identifies the file server machine where the source volume resides. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-frompartition</b> &lt;<i>partition name for source</i>&gt;</dt> 
<dd>Names the partition where the source volume resides. Provide the full partition name (for, example, <b>/vicepa</b>) or one of the abbreviated forms described in <b>vos</b>(1).</dd> 
<dt><b>-toserver</b> &lt;<i>machine name for destination</i>&gt;</dt> 
<dd>Identifies the file server machine to which to copy the volume. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-topartition</b> &lt;<i>partition name for destination</i>&gt;</dt> 
<dd>Names the partition to which to copy the volume. Provide the full partition name (for, example, <b>/vicepa</b>) or one of the abbreviated forms described in <b>vos</b>(1).</dd> 
<dt><b>-toname</b> &lt;<i>volume name for new copy</i>&gt;</dt> 
<dd>The complete name of the new volume to create.</dd> 
<dt><b>-toid</b> &lt;<i>volume ID for new copy</i>&gt;</dt> 
<dd>The volume ID number to use for the new volume.</dd> 
<dt><b>-offline</b></dt> 
<dd>Leaves the new volume flagged as off-line in the volume database.</dd> 
<dt><b>-readonly</b></dt> 
<dd>Flags the new volume as read-only in the volume database.</dd> 
<dt><b>-live</b></dt> 
<dd>Copies the live volume without cloning. This is normally not necessary and causes the volume to be kept locked for longer than the normal copy mechanism.</dd> 
<dt><b>-incremental</b></dt> 
<dd>Copy the changes from the source volume to a previously created shadow volume.</dd> 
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
</dl> <h2>OUTPUT</h2>
<p>This command has no output unless &quot;-verbose&quot; is specified or there is an error.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machines specified with the <b>-toserver</b> and <b>-fromserver</b> arguments and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_backup</b>(1), <b>vos_copy</b>(1), <b>vos_move</b>(1)</p>
<p>&lt;http://www.openafs.org/pipermail/openafs-info/2005-July/018469.html&gt; discusses motivation for the creation of this command.</p>
<p>&lt;http://workshop.openafs.org/afsbpw06/talks/drh.scs.html&gt; discusses one possible use for it.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
