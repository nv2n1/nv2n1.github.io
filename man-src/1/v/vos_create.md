---
title: "vos_create(1)"
name: "vos_create"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_create/"
description: "vos_create – Creates a read/write volume and associated VLDB entry"
---

<p>vos_create – Creates a read/write volume and associated VLDB entry</p> <h2>SYNOPSIS</h2>
<p>vos create -server &lt;machine name&gt; -partition &lt;partition name&gt; -name &lt;volume name&gt; [-maxquota &lt;initial quota (KB)&gt;] [-id &lt;volume id number&gt;] [-roid &lt;RO volume id number&gt;] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos cr -s &lt;machine name&gt; -p &lt;partition name&gt; -na &lt;volume name&gt; [-m &lt;initial quota&gt;] [-i &lt;volume id number&gt;] [-r &lt;RO volume id number&gt;] [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos create</b> command creates a read/write volume with the name specified by the <b>-name</b> argument at the site specified by the <b>-server</b> and <b>-partition</b> arguments. In addition, the command allocates or sets the following:</p>
<ul> <li>Volume ID numbers for the read/write volume and its associated read-only and backup volumes (this command does not actually create the latter two types of volume). A volume ID number is an identification number guaranteed to be unique within a cell.</li> <li>An access control list (ACL) associated with the volume's root directory, which takes the same name as volume's mount point when the volume is mounted with the <b>fs mkmount</b> command. An entry that grants all seven permissions to the members of the system:administrators group is automatically placed on the ACL. (In addition, the File Server by default always implicitly grants the &quot;l&quot; (lookup) and &quot;a&quot; (administer) permissions on every ACL to members of the system:administrators group, even when the group does not appear on an ACL; use the <b>-implicit</b> argument to the <b>fileserver</b> initialization command to alter the set of rights on a server-by-server basis if desired.)</li> <li>The volume's space quota, set to 5000 kilobyte blocks by default. Use the <b>-maxquota</b> argument to specify a different quota, or use the <b>fs</b> <b>setquota</b> command to change the volume's quota after mounting the volume with the <b>fs mkmount</b> command.</li>
</ul>
<p>The volume is empty when created. To access it via the Cache Manager, mount it in the file space by using the <b>fs mkmount</b> command.</p> <h2>CAUTIONS</h2>
<p>Currently, the maximum quota for a volume is 2 terabytes (2^41 bytes). Note that this only affects the volume's quota; a volume may grow much larger if the volume quota is disabled. However, volumes over 2 terabytes in size may be impractical to move, and may have their size incorrectly reported by some tools, such as <b>fs_listquota</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine on which to create the read/write volume. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition on which to create the read/write volume, on the file server machine specified by the <b>-server</b> argument. Provide the partition's complete name with preceding slash (for example, &quot;/vicepa&quot;) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1).</dd> 
<dt><b>-name</b> &lt;<i>volume name</i>&gt;</dt> 
<dd>Specifies a name for the read/write volume. The maximum length is 22 characters, which can include any alphanumeric or punctuation character. By convention, periods separate the fields in a name. Do not apply the &quot;.backup&quot; or &quot;.readonly&quot; extension to a read/write volume name; they are reserved for the Volume Server to add to the read/write name when creating those backup and read-only volumes respectively.</dd> 
<dt><b>-maxquota</b> &lt;<i>initial quota</i>&gt;</dt> 
<dd>Specifies the maximum amount of disk space the volume can use. The size should be a positive integer followed by an optional suffix: &quot;K&quot; for kibibytes (1024 bytes, the default), &quot;M&quot; for mebibytes (1024 kibibytes), &quot;G&quot; for gibibytes (1024 mebibytes), and &quot;T&quot; for tebibytes (1024 gibibytes). The value 0 (zero) grants an unlimited quota, but the size of the disk partition that houses the volume places an absolute limit on its size. If this argument is omitted, the default value is &quot;5000K&quot;.</dd> 
<dt><b>-id</b> &lt;<i>volume ID</i>&gt;</dt> 
<dd>Specifies the volume ID for the read/write volume. If this options is not specified, or the given volume ID is 0, a volume ID will be allocated for the volume automatically. The volume IDs allocated should be fine for almost all cases, so you should almost never need to specify this option.</dd> 
<dt><b>-roid</b> &lt;<i>readonly volume ID</i>&gt;</dt> 
<dd>Specifies the volume ID for the readonly volume corresponding to the read/write volume that is being created. The readonly volume will not be created; this merely specifies what volume ID the readonly volume will use when it is created. If a volume ID of 0 is specified here, no readonly volume ID will be assigned to the created volume immediately. A readonly volume ID can still be assigned later when <b>vos addsite</b> is run; if a volume does not have a readonly volume ID associated with it by the time <b>vos release</b> is run, a volume ID will be allocated for it. <p>If this option is not specified, the default readonly volume ID is one number higher than the read-write volume ID, whether or not that ID was manually specified.</p> <p>As with the <b>-id</b> option, the default allocated volume IDs should be sufficient for almost all cases, so you should almost never need to specify them explicitly. This option is available in OpenAFS versions 1.5.61 or later.</p> </dd> 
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
<p>The Volume Server produces the following message to confirm that it created the volume:</p>

<pre>   Volume &lt;volume_ID&gt; created on partition &lt;partition_name&gt; of &lt;machine_name&gt;
</pre> <h2>EXAMPLES</h2>
<p>The following command creates the read/write volume &quot;user.pat&quot; on the <i>/vicepf</i> partition of the file server machine &quot;fs4.example.com&quot;.</p>

<pre>   % vos create -server fs4.example.com -partition /vicepf -name user.pat
   Volume user.pat created on partition /vicepf of fs4.example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
