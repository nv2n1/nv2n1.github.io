---
title: "vos_dump(1)"
name: "vos_dump"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_dump/"
description: "vos_dump – Converts a volume into ASCII format and writes it to a file"
---

<p>vos_dump – Converts a volume into ASCII format and writes it to a file</p> <h2>SYNOPSIS</h2>
<p>vos dump -id &lt;volume name or ID&gt; [-time &lt;dump from time&gt;] [-file &lt;dump file&gt;] [-server &lt;server&gt;] [-partition &lt;partition&gt;] [-clone] [-omitdirs] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos du -i &lt;volume name or ID&gt; [-t &lt;dump from time&gt;] [-f &lt;dump file&gt;] [-s &lt;server&gt;] [-p &lt;partition&gt;] [-cl] [-o] [-ce &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos dump</b> command converts the contents of the indicated volume, which can be read/write, read-only or backup, into ASCII format. The Volume Server writes the converted contents to the file named by the <b>-file</b> argument, or to the standard output stream. In the latter case, the output can be directed to a named pipe, which enables interoperation with third-party backup utilities.</p>
<p>To dump the complete contents of a volume (create a <i>full dump</i>), omit the <b>-time</b> argument or specify the value 0 (zero) for it. To create an <i>incremental dump</i>, which includes only the files and directories in the volume that have modification timestamps later than a certain time, specify a date and time as the value for the <b>-time</b> argument.</p>
<p>By default, the vos command interpreter consults the Volume Location Database (VLDB) to learn the volume's location, so the <b>-server</b> and <b>-partition</b> arguments are not required. If the <b>-id</b> argument identifies a read-only volume that resides at multiple sites, the command dumps the version from just one of them (normally, the one listed first in the volume's VLDB entry as reported by the <b>vos examine</b> or <b>vos</b> <b>listvldb</b> command). To dump the read-only volume from a particular site, use the <b>-server</b> and <b>-partition</b> arguments to specify the site. To bypass the VLDB lookup entirely, provide a volume ID number (rather than a volume name) as the value for the <b>-id</b> argument, together with the <b>-server</b> and <b>-partition</b> arguments. This makes it possible to dump a volume for which there is no VLDB entry.</p>
<p>During the dump operation, the volume is inaccessible both to Cache Managers and to other volume operations. Dumping a volume does not otherwise affect its status on the partition or its VLDB entry.</p>
<p>To restore a dumped volume back into AFS, use the <b>vos restore</b> command.</p> <h2>CAUTIONS</h2>
<p>Support for incremental dumps is provided to facilitate interoperation with third-party backup utilities. The <b>vos dump</b> command does not provide any of the administrative facilities of an actual backup system, so the administrator must keep manual records of dump times and the relationship between full and incremental dumps of a volume. For a volume's contents to be consistent after restoration of incremental dumps, there must be no gap between the time at which a prior dump of the volume was created and the value of the <b>-time</b> argument to the <b>vos dump</b> command that creates the incremental dump. More specifically, for a read/write volume, the <b>-time</b> argument must specify the time that the prior dump was performed, and for a read-only or backup volume it must specify the time that the volume was last released (using the <b>vos</b> <b>release</b> command) or cloned (using the <b>vos backup</b> or <b>vos backupsys</b> command) prior to dumping it. The parent dump can be either a full dump or another incremental dump.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-id</b> &lt;<i>volume name or ID</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of the read/write, read-only, or backup volume to dump.</dd> 
<dt><b>-time</b> &lt;<i>dump from time</i>&gt;</dt> 
<dd>Specifies whether the dump is full or incremental. Omit this argument to create a full dump, or provide one of three acceptable values:</dd>
</dl> <ul> <li>The value 0 (zero) to create a full dump.</li> <li>A date in the format <i>mm</i><b>/</b><i>dd</i><b>/</b><i>yyyy</i> (month, day and year) to create an incremental dump that includes only files and directories with modification timestamps later than midnight (12:00 a.m.) on the indicated date. Valid values for the year range from 1970 to 2037; higher values are not valid because the latest possible date in the standard UNIX representation is in 2038. The command interpreter automatically reduces later dates to the maximum value. An example is &quot;01/13/1999&quot;.</li> <li>A date and time in the format <b>&quot;</b><i>mm</i><b>/</b><i>dd</i><b>/</b><i>yyyy</i> <i>hh</i><b>:</b><i>MM</i><b>&quot;</b> to create an incremental dump that includes only files and directories with modification timestamps later than the specified date and time. The date format is the same as for a date alone. Express the time as hours and minutes (<i>hh</i>:<i>MM</i>) in 24-hour format (for example, <b>20:30</b> is 8:30 p.m.). Surround the entire expression with double quotes (&quot;&quot;) because it contains a space. An example is &quot;01/13/1999 22:30&quot;.</li>
</ul> 
<dl> 
<dt><b>-file</b> &lt;<i>dump file</i>&gt;</dt> 
<dd>Specifies the pathname of the file to which to write the dump. The file can be in AFS, but not in the volume being dumped. A partial pathname is interpreted relative to the current working directory. If this argument is omitted, the dump is directed to the standard output stream.</dd> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Specifies the file server machine on which the volume resides. Provide the <b>-partition</b> argument along with this one.</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Specifies the partition on which the volume resides. Provide the <b>-server</b> argument along with this one.</dd> 
<dt><b>-clone</b></dt> 
<dd>Normally, <b>vos dump</b> locks the volume and dumps it, which blocks writes to the volume while the dump is in progress. If this flag is given, <b>vos</b> <b>dump</b> will instead clone the volume first (similar to what <b>vos move</b> would do) and then dumps the clone. This can significantly decrease the amount of time the volume is kept locked for dumps of large volumes.</dd> 
<dt><b>-omitdirs</b></dt> 
<dd>By default, <b>vos dump</b> includes all directory objects in an incremental dump whether they've been changed or not. If this option is given, unchanged directories will be omitted. This will reduce the size of the dump and not cause problems if the incremental is restored, as expected, on top of a volume containing the correct directory structure (such as one created by restoring previous full and incremental dumps).</dd> 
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
<p>The following command writes a full dump of the volume &quot;user.terry&quot; to the file <i>/afs/example.com/common/dumps/terry.dump</i>.</p>

<pre>   % vos dump -id user.terry -time 0 -file /afs/example.com/common/dumps/terry.dump
</pre>
<p>The following command writes an incremental dump of the volume &quot;user.smith&quot; to the file &quot;smith.990131.dump&quot; in the current working directory. Only those files in the volume with modification time stamps later than 6:00 p.m. on 31 January 1999 are included in the dump.</p>

<pre>   % vos dump -id user.smith -time &quot;01/31/1999 18:00&quot; -file smith.990131.dump
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p>
<p>If the <b>-file</b> argument is included, the issuer must also have permission to insert and write in the directory that houses the file.</p> <h2>SEE ALSO</h2>
<p><b>restorevol</b>(1), <b>vos</b>(1), <b>vos_examine</b>(1), <b>vos_listvldb</b>(1), <b>vos_restore</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
