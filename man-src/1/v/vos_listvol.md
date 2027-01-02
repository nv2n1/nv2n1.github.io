---
title: "vos_listvol(1)"
name: "vos_listvol"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_listvol/"
description: "vos_listvol – Displays information from a volume header"
---

<p>vos_listvol – Displays information from a volume header</p> <h2>SYNOPSIS</h2>
<p>vos listvol -server &lt;machine name&gt; [-partition &lt;partition name&gt;] [-fast] [-long] [-quiet] [-extended] [-format] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos listvo -s &lt;machine name&gt; [-p &lt;partition name&gt;] [-fa] [-lon] [-q] [-ex] [-fo] [-c &lt;cell name&gt;] [-noa] [-loc] [-v] [-en] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos listvol</b> command formats and displays the following information from the volume header of each specified volume: volume name, volume ID, volume type, size, and status at the server. The actual information displayed depends on the combination of arguments supplied when the command is issued. To display volume header information for various numbers of volumes, combine the command's arguments as indicated:</p>
<ul> <li>For every volume on a file server machine, specify the machine's name with the <b>-server</b> argument.</li> <li>For every volume at a particular site, combine the <b>-server</b> argument with the <b>-partition</b> argument.</li>
</ul>
<p>To display the Volume Location Database (VLDB) entry for one or more volumes, use the <b>vos listvldb</b> command. To display both the VLDB entry and the volume header for a single volume, use the <b>vos examine</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine that houses volumes for which to display the header. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1). <p>This argument can be combined with the <b>-partition</b> argument, as well as the <b>-fast</b>, <b>-long</b>, or <b>-extended</b> flag.</p> </dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition (on the file server machine specified by the <b>-server</b> argument) that houses volumes for which to display the header. Provide the partition's complete name with preceding slash (for example, <i>/vicepa</i>) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1).</dd> 
<dt><b>-fast</b></dt> 
<dd>Displays only the volume ID numbers of volumes stored at the site specified by the <b>-server</b>, and optionally <b>-partition</b>, argument. Do not combine this flag with the <b>-extended</b> flag.</dd> 
<dt><b>-long</b></dt> 
<dd>Displays more detailed information about each volume stored at the site specified by the <b>-server</b>, and optionally <b>-partition</b>, argument. The information includes the volume IDs of all three volume types associated with the volume, and the read/write volume's quota, creation date and update date.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Suppresses the lines that summarize the number of volumes listed and their status, which otherwise appear at the beginning and end of the output when the output includes more than one volume.</dd> 
<dt><b>-extended</b></dt> 
<dd>Displays extensive statistics about access patterns for each volume stored at the site specified by the <b>-server</b>, and optionally <b>-partition</b>, argument. The statistics include the number of reads and writes to files in the volume, and how recently files and directories have been updated by their owners or other users. Do not combine this flag with the <b>-fast</b> flag.</dd> 
<dt><b>-format</b></dt> 
<dd>Show information in a format suitable for machine parsing.</dd> 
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
<p>The output is ordered alphabetically by volume name and by default provides the following information on a single line for each volume:</p>
<ul> <li>Name</li> <li>Volume ID number</li> <li>Type (the flag is &quot;RW&quot; for read/write, &quot;RO&quot; for read-only, &quot;BK&quot; for backup)</li> <li>Size in kilobytes (1024 equals a megabyte)</li> <li>Number of files in the volume, if the <b>-extended</b> flag is provided</li> <li>Status on the file server machine, which is one of the following:</li>
</ul> <dl> 
<dt>On-line</dt> 
<dd>The volume is completely accessible to Cache Managers.</dd> 
<dt>Off-line</dt> 
<dd>The volume is not accessible to Cache Managers, but does not seem to be corrupted. This status appears while a volume is being dumped, for example.</dd> 
<dt>Off-line**needs salvage**</dt> 
<dd>The volume is not accessible to Cache Managers, because it seems to be corrupted. Use the <b>bos salvage</b> or <b>salvager</b> command to repair the corruption.</dd>
</dl> 
<p>If the following message appears instead of the previously listed information, it indicates that a volume is not accessible to Cache Managers or the <b>vos</b> command interpreter, for example because a clone is being created.</p>

<pre>   **** Volume &lt;volume_ID&gt; is busy ****
</pre>
<p>If the following message appears instead of the previously listed information, it indicates that the File Server is unable to attach the volume, perhaps because it is seriously corrupted. The <i>FileLog</i> and <i>VolserLog</i> log files in the <i>/var/log/openafs</i> directory on the file server machine possibly provide additional information; use the <b>bos</b> <b>getlog</b> command to display them.</p>

<pre>   **** Could not attach volume &lt;volume_ID&gt; ****
</pre>
<p>The information about individual volumes is bracketed by summary lines. The first line of output specifies the number of volumes in the listing. The last line of output summarizes the number of volumes that are online, offline, and busy. These lines do not appear if the <b>-quiet</b> flag is used.</p>
<p>If the <b>-fast</b> flag is added, the output displays only the volume ID number of each volume, arranged in increasing numerical order. The final line (which summarizes the number of online, offline, and busy volumes) is omitted.</p>
<p>If the <b>-long</b> flag is included, the output for each volume includes all of the information in the default listing plus the following. Each item in this list corresponds to a separate line of output:</p>
<ul> <li>The file server machine and partition that house the volume, as determined by the command interpreter as the command runs, rather than derived from the VLDB or the volume header.</li> <li>The volume ID numbers associated with the various versions of the volume: read/write (&quot;RWrite&quot;), read-only (&quot;ROnly&quot;), backup (&quot;Backup&quot;), and ReleaseClone (&quot;RClone&quot;). One of them matches the volume ID number that appears on the first line of the volume's output. If the value in the &quot;RWrite&quot;, &quot;ROnly&quot;, or &quot;Backup&quot; field is 0 (zero), there is no volume of that type. If there is currently no ReleaseClone, the &quot;RClone&quot; field does not appear at all.</li> <li>The maximum space quota allotted to the read/write copy of the volume, expressed in kilobyte blocks in the &quot;MaxQuota&quot; field.</li> <li>The date and time the volume was created, in the &quot;Creation&quot; field. If the volume has been restored with the <b>backup diskrestore</b>, <b>backup</b> <b>volrestore</b>, or <b>vos restore</b> command, this is the restore time.</li> <li>The date and time when the contents of the volume last changed, in the &quot;Last Update&quot; field. For read-only and backup volumes, it matches the timestamp in the &quot;Creation&quot; field.</li> <li>The number of times the volume has been accessed for a fetch or store operation since the later of the two following times:</li>
</ul> <ul> <li>12:00 a.m. on the day the command is issued</li> <li>The last time the volume changed location</li>
</ul> 
<p>If the <b>-extended</b> flag is included, the output for each volume includes all of the information reported with the <b>-long</b> flag, plus two tables of statistics:</p>
<ul> <li>The table labeled &quot;Raw Read/Write Stats&quot; table summarizes the number of times the volume has been accessed for reading or writing.</li> <li>The table labeled &quot;Writes Affecting Authorship&quot; table contains information on writes made to files and directories in the specified volume.</li>
</ul> <h2>EXAMPLES</h2>
<p>The following example shows the output for the <i>/vicepb</i> partition on the file server machine &quot;fs2.example.com&quot; when no flags are provided:</p>

<pre>   % vos listvol -server fs2.example.com -partition b
   Total number of volumes on server fs2.example.com partition /vicepb : 66
   sys                  1969534847 RW       1582 K On-line
   sys.backup           1969535105 BK       1582 K On-line
         .                   .     .         .   .    .
         .                   .     .         .   .    .
   user.pat             1969534536 RW      17518 K On-line
   user.pat.backup      1969534538 BK      17537 K On-line
   Total volumes onLine 66 ; Total volumes offLine 0 ;  Total busy 0
</pre>
<p>The following example shows the output when the <b>-fast</b> flag is added:</p>

<pre>   % vos listvol -server fs2.example.com -partition b -fast
   Total number of volumes on server fs2.example.com partition /vicepb : 66
    1969516782
    1969516784
        .
        .
    1969535796
</pre>
<p>The following example shows two volumes from the output that appears when the <b>-long</b> flag is added:</p>

<pre>   % vos listvol -server fs2.example.com -partition b -long
   Total number of volumes on server fs2.example.com partition /vicepb: 66
         .                   .      .         .   .    .
         .                   .      .         .   .    .
   user.pat             1969534536 RW      17518 K On-line
        fs2.example.com /vicepb
        RWrite 1969534536 ROnly 0        Backup 1969534538
        MaxQuota      20000 K
        Creation    Mon Jun 12 09:02:25 1989
        Last Update Thu May 20 17:39:34 1999
        1573 accesses in the past day (i.e., vnode references)
   user.pat.backup      1969534538 BK      17537 K On-line
        fs2.example.com /vicepb
        RWrite 1969534536 ROnly 0        Backup 1969534538
        MaxQuota      20000 K
        Creation    Tue Jun 13 04:37:59 1989
        Last Update Wed May 19 06:37:59 1999
        0 accesses in the past day (i.e., vnode references)
          .                   .      .         .   .    .
          .                   .      .         .   .    .
   Total volumes onLine 66 ; Total volumes offLine 0 ; Total busy 0
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>backup_diskrestore</b>(8), <b>backup_volrestore</b>(8), <b>bos_getlog</b>(8), <b>bos_salvage</b>(8), <b>salvager</b>(8), <b>vos</b>(1), <b>vos_examine</b>(1), <b>vos_listvldb</b>(1), <b>vos_restore</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
