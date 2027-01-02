---
title: "vos_restore(1)"
name: "vos_restore"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_restore/"
description: "vos_restore – Converts an ASCII dump file into an AFS volume"
---

<p>vos_restore – Converts an ASCII dump file into an AFS volume</p> <h2>SYNOPSIS</h2>
<p>vos restore -server &lt;machine name&gt; -partition &lt;partition name&gt; -name &lt;name of volume to be restored&gt; [-file &lt;dump file&gt;] [-id &lt;volume ID&gt;] [-overwrite (abort | full | incremental)] [-offline] [-readonly] [-creation (dump | keep | new)] [-lastupdate (dump | keep | new)] [-nodelete] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos res -s &lt;machine name&gt; -p &lt;partition name&gt; -na &lt;name of volume to be restored&gt; [-f &lt;dump file&gt;] [-i &lt;volume ID&gt;] [-ov (a | f | i)] [-of] [-r] [-cr (d | k | n)] [-la (d | k | n)] [-nod] [-c &lt;cell name&gt;] [-noa] [-lo] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos restore</b> command converts a volume dump file previously created with the <b>vos dump</b> command from ASCII into the volume format appropriate for the machine type indicated by the <b>-server</b> argument, and restores it as a read/write volume to the partition named by the <b>-partition</b> argument on that machine. The Volume Server assigns the volume name indicated with the <b>-name</b> argument, and resets the volume's creation timestamp to the time at which the restore operation begins (the creation timestamp is stored in the volume header and reported in the &quot;Creation&quot; field in the output from the <b>vos examine</b> and <b>vos listvol</b> commands.)</p>
<p>Use the <b>-file</b> argument to name the dump file, or omit the argument to provide the file via the standard input stream, presumably through a pipe. The pipe can be named, which enables interoperation with third-party backup utilities.</p>
<p>As described in the following list, the command can create a completely new volume or overwrite an existing volume. In all cases, the full dump of the volume must be restored before any incremental dumps. If there are multiple incremental dump files, they must be restored in the order they were created.</p>
<ul> <li>To create a new read/write volume, use the <b>-name</b> argument to specify a volume name that does not already exist in the Volume Location Database (VLDB), and the <b>-server</b> and <b>-partition</b> arguments to specify the new volume's site. It is best to omit the <b>-id</b> argument so that the Volume Location (VL) Server allocates a volume ID automatically. Do not include the <b>-overwrite</b> argument, because there is no existing volume to overwrite.</li> <li>To overwrite an existing volume at its current site, specify its name and site with the <b>-name</b>, <b>-server</b>, and <b>-partition</b> arguments. The volume retains its current volume ID number unless the <b>-id</b> argument is provided. Specify the value &quot;f&quot; or &quot;i&quot; for the <b>-overwrite</b> argument to indicate whether the dump file is full or incremental, respectively.</li> <li>To overwrite an existing volume and move it to a new site, specify its name and the new site with the <b>-name</b>, <b>-server</b>, and <b>-partition</b> arguments. The volume retains its current volume ID number unless the <b>-id</b> argument is provided. The volume is removed from its original site. Specify the value &quot;f&quot; for the <b>-overwrite</b> argument to indicate that the dump file is a full dump (it is not possible to restore an incremental dump and move the volume at the same time).</li>
</ul>
<p>If the volume named by the <b>-name</b> argument already exists and the <b>-overwrite</b> argument is omitted, the command interpreter produces the following prompt:</p>

<pre>   Do you want to do a full/incremental restore or abort? [fia](a):
</pre>
<p>Respond by entering one of the following values:</p>
<ul> <li>&quot;f&quot; if restoring a full dump file</li> <li>&quot;i&quot; if restoring an incremental dump file</li> <li>&quot;a&quot; or Return to cancel the restore operation</li>
</ul> <h2>CAUTIONS</h2>
<p>If the <b>-file</b> argument is omitted, the issuer must provide all other necessary arguments, because the standard input stream is unavailable for responding to the command interpreter's prompts for missing information. In particular, the issuer must provide the <b>-overwrite</b> argument if overwriting an existing volume.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine onto which to restore the volume. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition (on the file server machine specified by the <b>-server</b> argument) onto which to restore the volume. Provide the partition's complete name with preceding slash (for example, <i>/vicepa</i>) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1).</dd> 
<dt><b>-name</b> &lt;<i>name of volume</i>&gt;</dt> 
<dd>Specifies the name under which to restore the volume. It can be up to 22 characters long, but cannot end with a &quot;.readonly&quot; or &quot;.backup&quot; extension. If the volume already exists, it is overwritten subject to the value of the <b>-overwrite</b> argument.</dd> 
<dt><b>-file</b> &lt;<i>dump file</i>&gt;</dt> 
<dd>Names the dump file to restore. Incomplete pathnames are interpreted relative to the current working directory. Omit this argument to provide the dump file via the standard input stream.</dd> 
<dt><b>-id</b> &lt;<i>volume ID</i>&gt;</dt> 
<dd>Specifies the volume ID number to assign to the restored volume.</dd> 
<dt><b>-overwrite</b> (a | f | i)</dt> 
<dd>Specifies which type of dump file is being restored when overwriting an existing volume. Provide one of the following values:</dd>
</dl> <ul> <li>&quot;a&quot; to terminate the restore operation.</li> <li>&quot;f&quot; if restoring a full dump file.</li> <li>&quot;i&quot; if restoring an incremental dump file. This value is not acceptable if the <b>-server</b> and <b>-partition</b> arguments do not indicate the volume's current site.</li>
</ul> <p>This argument is mandatory if the <b>-file</b> argument is not provided.</p> <dl> 
<dt><b>-offline</b></dt> 
<dd>Leaves the new volume flagged as off-line in the volume database.</dd> 
<dt><b>-readonly</b></dt> 
<dd>Flags the new volume as read-only in the volume database.</dd> 
<dt><b>-creation</b> &lt;<i>dump | keep | new</i>&gt;</dt> 
<dd>Set the creation date of the new volume to the timestamp from the dumped volume (dump), from the target volume, if there is one (keep), or generate a new one using the current time (new).</dd> 
<dt><b>-lastupdate</b> &lt;<i>dump | keep | new</i>&gt;</dt> 
<dd>Set the last updated date of the new volume to the timestamp from the dumped volume (dump), from the target volume, if there is one (keep), or generate a new one using the current time (new).</dd> 
<dt><b>-nodelete</b></dt> 
<dd>This option is available in OpenAFS clients 1.4.7 or later and 1.5.31 or later. This option can be used with OpenAFS server versions 1.4.1 or later and 1.5.0 or later.</dd> 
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
<p>The following command restores the contents of the dump file <i>/afs/example.com/common/dumps/terry.dump</i> to the <i>/vicepc</i> partition on the file server machine &quot;fs3.example.com&quot;. The restored volume is named &quot;user.terry&quot;.</p>

<pre>   % cd /afs/example.com/common/dumps
   % vos restore -file terry.dump -server fs3.example.com -partition c \
       -name user.terry
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>restorevol</b>(1), <b>vos</b>(1), <b>vos_dump</b>(1), <b>vos_examine</b>(1), <b>vos_listvol</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
