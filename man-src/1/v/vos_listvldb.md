---
title: "vos_listvldb(1)"
name: "vos_listvldb"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_listvldb/"
description: "vos_listvldb – Displays a volume's VLDB entry"
---

<p>vos_listvldb – Displays a volume's VLDB entry</p> <h2>SYNOPSIS</h2>
<p>vos listvldb [-name &lt;volume name or ID&gt;] [-server &lt;machine name&gt;] [-partition &lt;partition name&gt;] [-locked] [-quiet] [-nosort] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos listvl [-na &lt;volume name or ID&gt;] [-s &lt;machine name&gt;] [-p &lt;partition name&gt;] [-lock] [-q] [-nos] [-c &lt;cell name&gt;] [-noa] [-loca] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos listvldb</b> command formats and displays information from the Volume Location Database (VLDB) entry for each volume specified. The output depends on the combination of options supplied on the command line. Combine options as indicated to display the desired type of VLDB entries:</p>
<ul> <li>Every entry in the VLDB: provide no options.</li> <li>Every VLDB entry that mentions a certain file server machine as the site for a volume: specify the machine's name as the <b>-server</b> argument.</li> <li>Every VLDB entry that mentions a certain partition on any file server machine as the site for a volume: specify the partition name as the <b>-partition</b> argument.</li> <li>Every VLDB entry that mentions a certain partition on a certain file server machine as the site for a volume: combine the <b>-server</b> and <b>-partition</b> arguments.</li> <li>A single VLDB entry: specify a volume name or ID number with the <b>-name</b> argument.</li> <li>The VLDB entry only for the volumes with locked VLDB entries found at a certain site: combine the <b>-locked</b> flag with any of arguments that define sites.</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-name</b> &lt;<i>volume name or ID</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of a volume of any of the three types.</dd> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine listed as a site in each VLDB entry to display. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1). <p>This argument can be combined with the <b>-partition</b> argument, the <b>-locked</b> flag, or both.</p> </dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition (on the file server machine specified by the <b>-server</b> argument) listed as a site in each VLDB entry to display. Provide the partition's complete name with preceding slash (for example, &quot;/vicepa&quot;) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1). <p>This argument can be combined with the <b>-server</b> argument, the <b>-locked</b> flag, or both.</p> </dd> 
<dt><b>-locked</b></dt> 
<dd>Displays only locked VLDB entries. This flag can be combined with the <b>-server</b> argument, the <b>-partition</b> argument, or both.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Suppresses the lines that summarize the number of volumes listed and their status, which otherwise appear at the beginning and end of the output when the output includes more than one volume.</dd> 
<dt><b>-nosort</b></dt> 
<dd>Suppresses the default sorting of volume entries alphabetically by volume name.</dd> 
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
<p>If the output includes more than one VLDB entry, by default the first line reports which file server machine, partition, or both, houses the volumes. The final line of output reports the total number of entries displayed. Including the <b>-quiet</b> flag suppresses these lines.</p>
<p>By default, volumes are sorted alphabetically by volume name. Including the <b>-nosort</b> flag skips the sorting step, which can speed up the production of output if there are a large number of entries.</p>
<p>The VLDB entry for each volume includes the following information:</p>
<ul> <li>The base (read/write) volume name. The read-only and backup versions have the same name with a &quot;.readonly&quot; and &quot;.backup&quot; extension, respectively.</li> <li>The volume ID numbers allocated to the versions of the volume that actually exist, in fields labeled &quot;RWrite&quot; for the read/write, &quot;ROnly&quot; for the read-only, &quot;Backup&quot; for the backup, and &quot;RClone&quot; for the ReleaseClone. (If a field does not appear, the corresponding version of the volume does not exist.) The appearance of the &quot;RClone&quot; field normally indicates that a release operation did not complete successfully; the &quot;Old release&quot; and &quot;New release&quot; flags often also appear on one or more of the site definition lines described just following.</li> <li>The number of sites that house a read/write or read-only copy of the volume, following the string &quot;number of sites -&gt;&quot;.</li> <li>A line for each site that houses a read/write or read-only copy of the volume, specifying the file server machine, partition, and type of volume (&quot;RW&quot; for read/write or &quot;RO&quot; for read-only). If a backup version exists, it is understood to share the read/write site. Several flags can appear with a site definition:</li>
</ul> <dl> 
<dt>Not released</dt> 
<dd>Indicates that the vos release command has not been issued since the <b>vos</b> <b>addsite</b> command was used to define the read-only site.</dd> 
<dt>Old release</dt> 
<dd>Indicates that a vos release command did not complete successfully, leaving the previous, obsolete version of the volume at this site.</dd> 
<dt>New release</dt> 
<dd>Indicates that a vos release command did not complete successfully, but that this site did receive the correct new version of the volume.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>If the VLDB entry is locked, the string &quot;Volume is currently LOCKED&quot;, as well as (in OpenAFS 1.5.75 and later) one or more of the following strings:</dd>
</dl> <dl> 
<dt>Volume is locked for a move operation</dt> 
<dd>Indicates that the volume was locked due to a <b>vos move</b> or a <b>vos</b> <b>convertROtoRW</b> command.</dd> 
<dt>Volume is locked for a release operation</dt> 
<dd>Indicates that the volume was locked due to a <b>vos release</b> command.</dd> 
<dt>Volume is locked for a backup operation</dt> 
<dd>Indicates that the volume was locked due to a <b>vos backup</b> command.</dd> 
<dt>Volume is locked for a delete/misc operation</dt> 
<dd>Indicates that the volume was locked due to a <b>vos delentry</b>, <b>vos</b> <b>addsite</b>, <b>vos remsite</b>, <b>vos changeloc</b>, <b>vos syncvldb</b>, <b>vos</b> <b>syncserv</b>, <b>vos rename</b>, or <b>vos lock</b> command.</dd> 
<dt>Volume is locked for a dump/restore operation</dt> 
<dd>Indicates that the volume was locked due to a <b>vos dump</b> or <b>vos restore</b> command.</dd>
</dl> 
<p>For further discussion of the &quot;New release&quot; and &quot;Old release&quot; flags, see <b>vos_release</b>(1).</p> <h2>EXAMPLES</h2>
<p>The following command displays VLDB information for the Example Corporation volume called &quot;usr&quot;, which has two read-only replication sites:</p>

<pre>   % vos listvldb -name usr
   usr
    RWrite: 5360870981   ROnly: 536870982   Backup: 536870983
    number of sites -&gt; 3
       server fs1.example.com partition /vicepa RO Site
       server fs3.example.com partition /vicepa RO Site
       server fs2.example.com partition /vicepb RW Site
</pre>
<p>The following example shows entries for two of the volumes that reside on the file server machine &quot;fs4.example.com&quot;. The first VLDB entry is currently locked. There are 508 entries that mention the machine as a volume site.</p>

<pre>   % vos listvldb -server fs4.example.com
   VLDB entries for server fs4.example.com
       .       .           .        .
       .       .           .        .
   user.smith
    RWrite: 278541326   ROnly: 278541327   Backup: 278542328
    number of sites -&gt; 1
      server fs4.example.com partition /vicepg RW Site
    Volume is currently LOCKED
      user.terry
    RWrite 354287190   ROnly 354287191   Backup 354287192
    number of sites -&gt; 1
      server fs4.example.com partition /vicepc RW Site
      .       .           .        .
      .       .           .        .
   Total entries: 508
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_examine</b>(1), <b>vos_listvol</b>(1), <b>vos_lock</b>(1), <b>vos_unlock</b>(1), <b>vos_unlockvldb</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
