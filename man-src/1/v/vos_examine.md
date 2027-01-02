---
title: "vos_examine(1)"
name: "vos_examine"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_examine/"
description: "vos_examine – Shows volume header and VLDB entry information for a volume"
---

<p>vos_examine – Shows volume header and VLDB entry information for a volume</p> <h2>SYNOPSIS</h2>
<p>vos examine -id &lt;volume name or ID&gt; [-extended] [-format] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos e -i &lt;volume name or ID&gt; [-ex] [-f] [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><p>vos volinfo -id &lt;volume name or ID&gt; [-extended] [-format] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos v -i &lt;volume name or ID&gt; [-ex] [-f] [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos examine</b> command formats and displays information from the Volume Location Database (VLDB) entry and the volume header of the volume specified by the <b>-id</b> argument.</p>
<p>To display the volume header only, use the <b>vos listvol</b> command. To display information from the VLDB only, use the <b>vos listvldb</b> command.</p> <h2>CAUTIONS</h2>
<p>Currently, the maximum quota for a volume is 2 terabytes (2^41 bytes). Note that this only affects the volume's quota; a volume may grow much larger if the volume quota is disabled. However, volumes over 2 terabytes in size may be impractical to move, and may have their size incorrectly reported by some tools, such as <b>fs_listquota</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-id</b> &lt;<i>volume name or ID</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of the volume, which can be read/write, read-only, or backup.</dd> 
<dt><b>-extended</b></dt> 
<dd>Displays statistics about read and write operations on files and directories in the volume.</dd> 
<dt><b>-format</b></dt> 
<dd>Shows information in a format suitable for machine parsing.</dd> 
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
<p>The first seven lines of the output show information from the volume header and the remaining lines come from the VLDB. Each item in the following list corresponds to a line of output derived from the volume header.</p>
<dl> 
<dt>•</dt> 
<dd>Basic information about the specified volume (displayed on a single line):</dd>
</dl> <ul> <li>Name</li> <li>Volume ID number</li> <li>Type (the flag is &quot;RW&quot; for read/write, &quot;RO&quot; for read-only, &quot;BK&quot; for backup)</li> <li>Size in kilobytes (1024 equals a megabyte)</li> <li>Number of files in the volume, if the <b>-extended</b> flag is provided</li> <li>Status on the file server machine, which is one of the following:</li>
</ul> <dl> 
<dt>On-line</dt> 
<dd>The volume is completely accessible to Cache Managers.</dd> 
<dt>Off-line</dt> 
<dd>The volume is not accessible to Cache Managers, but does not seem to be corrupted. This status appears while a volume is being dumped, for example.</dd> 
<dt>Off-line**needs salvage**</dt> 
<dd>The volume is not accessible to Cache Managers, because it seems to be corrupted. Use the <b>bos salvage</b> or <b>salvager</b> command to repair the corruption.</dd>
</dl>  
<ul> <li>The file server machine and partition that house the volume, as determined by the command interpreter as the command runs, rather than derived from the VLDB or the volume header.</li> <li>The volume ID numbers associated with the various versions of the volume: read/write (&quot;RWrite&quot;), read-only (&quot;ROnly&quot;), backup (&quot;Backup&quot;), and ReleaseClone (&quot;RClone&quot;). One of them matches the volume ID number that appears on the first line of the volume's output. If the value in the &quot;RWrite&quot;, &quot;ROnly&quot;, or &quot;Backup&quot; field is 0 (zero), there is no volume of that type. If there is currently no ReleaseClone, the &quot;RClone&quot; field does not appear at all.</li> <li>The maximum space quota allotted to the read/write copy of the volume, expressed in kilobyte blocks in the &quot;MaxQuota&quot; field.</li> <li>The date and time the volume was created, in the &quot;Creation&quot; field. If the volume has been restored with the <b>backup diskrestore</b>, <b>backup</b> <b>volrestore</b>, or <b>vos restore</b> command, this is the restore time. For a read-only volume, this is the last release time.</li> <li>The date and time this copy of this volume was created, in the &quot;Copy&quot; field. This is the time when the volume was created on this server and partition. For read-only volumes, it is not updated by a release (unlike the Creation date). The copy date is not stored in volume dumps.</li> <li>The date and time when the contents of the volume last changed, in the &quot;Last Update&quot; field. For read-only and backup volumes, it matches the timestamp in the &quot;Creation&quot; field.</li> <li>The number of times the volume has been accessed for a fetch or store operation since the later of the two following times:</li>
</ul> <ul> <li>12:00 a.m. on the day the command is issued</li> <li>The last time the volume changed location</li>
</ul> 
<p>When the <b>-extended</b> flag is included, two tables appear next:</p>
<ul> <li>The table labeled &quot;Raw Read/Write Stats&quot; contains information on the number of reads (fetches) and writes (stores) made on the specified volume.</li> <li>The table labeled &quot;Writes Affecting Authorship&quot; contains information on writes made to files and directories in the specified volume.</li>
</ul>
<p>If the following message appears instead of the previously listed information, it indicates that a volume is not accessible to Cache Managers or the <b>vos</b> command interpreter, for example because a clone is being created.</p>

<pre>   **** Volume &lt;volume_ID&gt; is busy ****
</pre>
<p>If the following message appears instead of the previously listed information, it indicates that the File Server is unable to attach the volume, perhaps because it is seriously corrupted. The <i>FileLog</i> and <i>VolserLog</i> log files in the <i>/var/log/openafs</i> directory on the file server machine possibly provide additional information; use the <b>bos</b> <b>getlog</b> command to display them.</p>

<pre>   **** Could not attach volume &lt;volume_ID&gt; ****
</pre>
<p>Following a blank line, information from the VLDB entry appears. Each item in this list corresponds to a separate line in the output:</p>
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
<p>The following example shows output for the Example Corporation volume called &quot;usr&quot; with two read-only replication sites (this volume is mounted at the <i>/afs/example.com/usr</i> directory). For the sake of illustration, the output shows the volume as locked.</p>

<pre>   % vos examine usr
   usr                           536870981 RW   3459 K On-line
        fs2.example.com /vicepb
        RWrite 5360870981   ROnly 536870982   Backup 536870983
        MaxQuota      40000 K
        Creation    Mon Jun 12 15:22:06 1989
        Copy        Mon Jun 12 15:22:06 1989
        Last Update Fri Jun 16 09:34:35 1989
        5719 accesses in the past day (i.e., vnode references)
        RWrite: 5360870981   ROnly: 536870982   Backup: 536870983
        number of sites -&gt; 3
           server fs1.example.com partition /vicepa RO Site
           server fs3.example.com partition /vicepa RO Site
           server fs2.example.com partition /vicepb RW Site
        Volume is currently LOCKED
</pre>
<p>The following example shows the output for the volume &quot;user.terry&quot; using the <b>-extended</b> flag. The volume has no read-only replication sites.</p>

<pre>   % vos examine -id user.terry -extended
   user.terry         354287190 RW    2302 K used 119 files On-line
       fs4.example.com /vicepc
       RWrite 354287190 ROnly          0 Backup 354287192
       MaxQuota       5000 K
       Creation    Wed Nov 25 17:38:57 1992
       Copy        Wed Nov 25 17:38:57 1992
       Last Update Tue Dec 15 10:46:20 1992
       598 accesses in the past day (i.e., vnode references)
                         Raw Read/Write Stats
             |-------------------------------------------|
             |    Same Network     |    Diff Network     |
             |----------|----------|----------|----------|
             |  Total   |   Auth   |   Total  |   Auth   |
             |----------|----------|----------|----------|
   Reads     |       55 |       55 |       38 |       38 |
   Writes    |       95 |       95 |        0 |        0 |
             |-------------------------------------------|
                      Writes Affecting Authorship
             |-------------------------------------------|
             |   File Authorship   | Directory Authorship|
             |----------|----------|----------|----------|
             |   Same   |   Diff   |    Same  |   Diff   |
             |----------|----------|----------|----------|
   0-60 sec  |       38 |        0 |       21 |        1 |
   1-10 min  |        2 |        0 |        7 |        0 |
   10min-1hr |        0 |        0 |        1 |        0 |
   1hr-1day  |        1 |        0 |        5 |        1 |
   1day-1wk  |        0 |        0 |        0 |        0 |
   &gt; 1wk     |        0 |        0 |        0 |        0 |
             |-------------------------------------------|
       RWrite: 354287190    Backup: 354287192
       number of sites -&gt; 1
          server fs4.example.com partition /vicepc RW Site
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>backup_diskrestore</b>(8), <b>backup_volrestore</b>(8), <b>bos_getlog</b>(8), <b>bos_salvage</b>(8), <b>salvager</b>(8), <b>vos</b>(1), <b>vos_listvol</b>(1), <b>vos_listvldb</b>(1), <b>vos_release</b>(1), <b>vos_restore</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
