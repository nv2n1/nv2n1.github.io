---
title: "vos_backupsys(1)"
name: "vos_backupsys"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_backupsys/"
description: "vos_backupsys – Creates a backup volume for several read/write volumes"
---

<p>vos_backupsys – Creates a backup volume for several read/write volumes</p> <h2>SYNOPSIS</h2>
<p>vos backupsys [-prefix &lt;common prefix on volume(s)&gt;+] [-server &lt;machine name&gt;] [-partition &lt;partition name&gt;] [-exclude] [-xprefix &lt;negative prefix on volume(s)&gt;+] [-dryrun] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos backups [-pr &lt;common prefix on volume(s)&gt;+] [-s &lt;machine name&gt;] [-pa &lt;partition name&gt;] [-ex] [-x &lt;negative prefix on volume(s)&gt;+] [-d] [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-en] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos backupsys</b> command clones each indicated read/write volume to create a backup version, placing each clone at the same site as its read/write source version. It assigns each clone the same name as the read/write source, adding a &quot;.backup&quot; extension. It assigns the volume ID number already allocated for the backup version in the Volume Location Database (VLDB). If a backup version already exists for a given volume, the new clone replaces it.</p>
<p>To clone every read/write volume listed in the VLDB, omit all of the command's options. Otherwise, combine the command's options to clone various groups of volumes. The options use one of two basic criteria to select volumes: location (the <b>-server</b> and <b>-partition</b> arguments) or presence in the volume name of one of a set of specified character strings (the <b>-prefix</b>, <b>-exclude</b>, and <b>-xprefix</b> options).</p>
<p>To clone only volumes that reside on one file server machine, include the <b>-server</b> argument. To clone only volumes that reside on one partition, combine the <b>-server</b> and <b>-partition</b> arguments. The <b>-partition</b> argument can also be used alone to clone volumes that reside on the indicated partition on every file server machine. These arguments can be combined with those that select volumes based on their names.</p>
<p>Combine the <b>-prefix</b>, -exclude, and <b>-xprefix</b> options (with or without the <b>-server</b> and <b>-partition</b> arguments) in the indicated ways to select volumes based on character strings contained in their names:</p>
<ul> <li>To clone every read/write volume at the specified location whose name includes one of a set of specified character strings (for example, begins with &quot;user.&quot; or includes the string &quot;afs&quot;), use the <b>-prefix</b> argument or combine the <b>-xprefix</b> and <b>-exclude</b> options.</li> <li>To clone every read/write volume at the specified location except those whose name includes one of a set of specified character strings, use the <b>-xprefix</b> argument or combine the <b>-prefix</b> and <b>-exclude</b> options.</li> <li>To clone every read/write volume at the specified location whose name includes one of one of a set of specified character strings, except those whose names include one of a different set of specified character strings, combine the <b>-prefix</b> and <b>-xprefix</b> arguments. The command creates a list of all volumes that match the <b>-prefix</b> argument and then removes from the list the volumes that match the <b>-xprefix</b> argument. For effective results, the strings specified by the <b>-xprefix</b> argument must designate a subset of the volumes specified by the <b>-prefix</b> argument. <p>If the <b>-exclude</b> flag is combined with the <b>-prefix</b> and <b>-xprefix</b> arguments, the command creates a list of all volumes that do not match the <b>-prefix</b> argument and then adds to the list any volumes that match the <b>-xprefix</b> argument. As when the <b>-exclude</b> flag is not used, the result is effective only if the strings specified by the <b>-xprefix</b> argument designate a subset of the volumes specified by the <b>-prefix</b> argument.</p> </li>
</ul>
<p>The <b>-prefix</b> and <b>-xprefix</b> arguments both accept multiple values, which can be used to define disjoint groups of volumes. Each value can be one of two types:</p>
<ul> <li>A simple character string, which matches volumes whose name begin with the string. All characters are interpreted literally (that is, characters that potentially have special meaning to the command shell, such as the period, have only their literal meaning).</li> <li>A regular expression, which matches volumes whose names contain the expressions. Place a caret (&quot;^&quot;) at the beginning of the expression, and enclose the entire string in single quotes (''). Explaining regular expressions is outside the scope of this reference page; see the UNIX manual page for <b>regexp</b>(5) or (for a brief introduction) <b>backup_addvolentry</b>(8). As an example, the following expression matches volumes that have the string &quot;aix&quot; anywhere in their names:  <pre>   -prefix  '^.*aix'
    </pre> </li>
</ul>
<p>To display a list of the volumes to be cloned, without actually cloning them, include the <b>-dryrun</b> flag. To display a statement that summarizes the criteria being used to select volume, include the <b>-verbose</b> flag.</p>
<p>This command can be used to clone a single read/write volume; specify its complete name as the <b>-prefix</b> argument. However, it is more efficient to use the <b>vos backup</b> command, which employs a more streamlined technique for finding a single volume.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-prefix</b> &lt;<i>common prefix</i>&gt;</dt> 
<dd>Specifies one or more simple character strings or regular expressions of any length; a volume whose name includes the string is placed on the set of volumes to be cloned. Include field separators (such as periods) if appropriate. This argument can be combined with any combination of the <b>-server</b>, <b>-partition</b>, <b>-exclude</b>, and <b>-xprefix</b> options.</dd> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Identifies the file server machine where each read/write source volume resides. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1). <p>This argument can be combined with any combination of the <b>-prefix</b>, <b>-partition</b>, <b>-exclude</b>, and <b>-xprefix</b> options.</p> </dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition where each read/write source volume resides. Provide the partition's complete name with preceding slash (for example, &quot;/vicepa&quot;) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1). <p>This argument can be combined with any combination of the <b>-prefix</b>, <b>-server</b>, <b>-exclude</b>, and <b>-xprefix</b> options.</p> </dd> 
<dt><b>-exclude</b></dt> 
<dd>Reverses the meaning of the <b>-prefix</b> or <b>-xprefix</b> argument. This flag can be combined with any combination of the <b>-prefix</b>, <b>-server</b>, <b>-partition</b>, and <b>-xprefix</b> options.</dd> 
<dt><b>-xprefix</b> &lt;<i>negative prefix</i>&gt;</dt> 
<dd>Specifies a simple character string or regular expression of any length; a volume whose name includes the string is removed from the set of volumes to be cloned. Include field separators (such as periods) if appropriate. This argument can be combined with any combination of the <b>-prefix</b>, <b>-server</b>, <b>-partition</b>, and <b>-exclude</b> options.</dd> 
<dt><b>-dryrun</b></dt> 
<dd>Displays on the standard output stream a list of the volumes to be cloned, without actually cloning them.</dd> 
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
<p>The command generates the following messages on the standard output stream to confirm that the operation was successful:</p>

<pre>   done
   Total volumes backed up: &lt;number_cloned&gt;; failed to backup: &lt;failures&gt;
</pre>
<p>If the <b>-dryrun</b> flag is included, a list of the volumes to be backed up precedes the standard confirmation messages.</p>
<p>If the <b>-verbose</b> flag is included but not the <b>-dryrun</b> flag, the following messages appear for each volume. The output concludes with the standard confirmation messages.</p>

<pre>   Creating backup volume for &lt;volume_name&gt; on &lt;date/time&gt;
   {Recloning backup volume | Creating a new backup clone} &lt;backup_volumeID&gt; . . .done
</pre>
<p>If both the <b>-dryrun</b> and <b>-verbose</b> flags are included, the output begins with a statement summarizing the criteria being used to select the volumes, followed by a list of the volumes and the standard confirmation messages. The format of the criteria summary statement depends on which other options are provided:</p>
<ul> <li>If only the <b>-prefix</b> argument is provided, or the <b>-xprefix</b> and <b>-exclude</b> options are combined:  <pre>   Would have backed up volumes which are prefixed with &lt;string&gt; [or &lt;string&gt;] . .
    </pre> </li> <li>If only the <b>-xprefix</b> argument is provided, or the <b>-prefix</b> and <b>-exclude</b> options are combined:  <pre>   Would have backed up volumes which are not prefixed with &lt;string&gt; [nor &lt;string&gt;] . .
    </pre> </li> <li>If the <b>-prefix</b> and <b>-xprefix</b> arguments are combined:  <pre>   Would have backed up volumes which are prefixed with &lt;string&gt; [or &lt;string&gt;] \
      removing those which are prefixed with &lt;x_string&gt; [or &lt;x_string&gt;] . .
    </pre> </li> <li>If the <b>-prefix</b>, <b>-xprefix</b>, and <b>-exclude</b> options are provided:  <pre>   Would have backed up volumes which are not prefixed with &lt;string&gt; [nor &lt;string&gt;] \
      adding those which are prefixed with &lt;x_string&gt; [or &lt;x_string&gt;] . .
    </pre> </li>
</ul> <h2>EXAMPLES</h2>
<p>The following example creates a backup version of every read/write volume listed in the cell's VLDB whose name begins with the string <b>user</b>.</p>

<pre>   % vos backupsys -prefix user
</pre>
<p>The following example, appropriate in the Example Corporation cell, creates a backup version of every read/write volume on the file server machine &quot;fs3.example.com&quot;.</p>

<pre>   % vos backupsys -server fs3.example.com
</pre>
<p>The following example, appropriate in the Example Organization cell, creates a backup version of every read/write volume on the file server machine &quot;db1.example.org&quot; except those whose name includes the string &quot;temp&quot;.</p>

<pre>   % vos backupsys  -server db1.example.org -prefix '^.*temp'
</pre>
<p>The following example creates a backup version of every volume listed in the cell's VLDB, excluding those whose names contain the string &quot;source&quot;, but including those whose names contain the string &quot;source.current&quot;.</p>

<pre>   % vos backupsys  -prefix '^.*source' -exclude -xprefix '^.*source\.current'
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>backup_addvolentry</b>(8), <b>vos</b>(1), <b>vos_backup</b>(1)</p>
<p>UNIX manual page for <b>regexp</b>(5)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
