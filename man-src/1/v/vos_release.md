---
title: "vos_release(1)"
name: "vos_release"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_release/"
description: "vos_release – Updates read-only volumes to match the read/write source volume"
---

<p>vos_release – Updates read-only volumes to match the read/write source volume</p> <h2>SYNOPSIS</h2>
<p>vos release -id &lt;volume name or ID&gt; [-force] [-force-reclone] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos rel -i &lt;volume name or ID&gt; [-force] [-force-r] [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos release</b> command copies the contents of the indicated read/write source volume to each read-only site defined in the source volume's Volume Location Database (VLDB) entry. (Use the <b>vos addsite</b> command to define sites as necessary before issuing this command). Each read-only copy has the same name as read/write source with the addition of a &quot;.readonly&quot; extension.</p>
<p>For users to have a consistent view of the file system, the release of the new volume version must be atomic: either all read-only sites receive the new version, or all sites keep the version they currently have. The <b>vos</b> <b>release</b> command is designed to ensure that all copies of the volume's read-only version match both the read/write source and each other. In cases where problems such as machine or server process outages prevent successful completion of the release operation, AFS uses two mechanisms to alert the administrator.</p>
<p>First, the command interpreter generates an error message on the standard error stream naming each read-only site that did not receive the new volume version. Second, during the release operation the Volume Location (VL) Server marks site definitions in the VLDB entry with flags (&quot;New release&quot; and &quot;Old release&quot;) that indicate whether or not the site has the new volume version. If any flags remain after the operation completes, it was not successful. The Cache Manager refuses to access a read-only site marked with the &quot;Old release&quot; flag, which potentially imposes a greater load on the sites marked with the &quot;New release&quot; flag. It is important to investigate and eliminate the cause of the failure and then to issue the <b>vos release</b> command as many times as necessary to complete the release without errors.</p>
<p>The pattern of site flags remaining in the volume's VLDB entry after a failed release operation can help determine the point at which the operation failed. Use the <b>vos examine</b> or <b>vos listvldb</b> command to display the VLDB entry. The VL Server sets the flags in concert with the Volume Server's operations, as follows:</p>
<ul> <li>Before the operation begins, the VL Server sets the &quot;New release&quot; flag on the read/write site definition in the VLDB entry and the &quot;Old release&quot; flag on read-only site definitions (unless the read-only site has been defined since the last release operation and has no actual volume, in which case its site flag remains &quot;Not released&quot;).</li> <li>If necessary, the Volume Server creates a temporary copy (a <i>clone</i>) of the read/write source called the ReleaseClone (see the following discussion of when the Volume Server does or does not create a new ReleaseClone.) It assigns the ReleaseClone its own volume ID number, which the VL Server records in the &quot;RClone&quot; field of the source volume's VLDB entry.</li> <li>The Volume Server distributes a copy of the ReleaseClone to each read-only site defined in the VLDB entry. As the site successfully receives the new clone, the VL Server sets the site's flag in the VLDB entry to &quot;New release&quot;.</li> <li>When all the read-only copies are successfully released, the VL Server clears all the &quot;New release&quot; site flags. The ReleaseClone is no longer needed, so the Volume Server deletes it and the VL Server erases its ID from the VLDB entry.</li>
</ul>
<p>By default, the Volume Server determines automatically whether or not it needs to create a new ReleaseClone:</p>
<ul> <li>If there are no flags (&quot;New release&quot;, &quot;Old release&quot;, or &quot;Not released&quot;) on site definitions in the VLDB entry, the previous <b>vos release</b> command completed successfully and all read-only sites currently have the same volume. The Volume Server infers that the current <b>vos release</b> command was issued because the read/write volume has changed. The Volume Server creates a new ReleaseClone volume and distributes a copy of the clone volume to all the read-only sites. In order to reduce the amount of data transferred during a release, the Volume Server sends incremental changes to remote sites during the release. The Volume Server only sends files and directories which have been changed in the read/write volume since the previous release.</li> <li>If any site definition in the VLDB entry is marked with a flag, either the previous release operation did not complete successfully or a new read-only site was defined since the last release. The Volume Server does not create a new ReleaseClone, instead distributing the entire existing ReleaseClone to sites marked with the &quot;Old release&quot; or &quot;Not released&quot; flag. As previously noted, the VL Server marks each VLDB site definition with the &quot;New release&quot; flag as the site receives the ReleaseClone, and clears all flags after all sites successfully receive it.</li>
</ul>
<p>To override the default behavior, forcing the Volume Server to create and release a new ReleaseClone to the read-only sites, include the <b>-force</b> flag. This is appropriate if, for example, the data at the read/write site has changed since the existing ReleaseClone was created during the previous release operation.</p>
<p>The <b>-force-reclone</b> will force the creation of a new release clone volume, but will not force a full volume dump to be distributed to the remote sites. Instead, incremental changes will be distributed when possible.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-id</b> &lt;<i>volume name or id</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of a read/write volume.</dd> 
<dt><b>-force</b></dt> 
<dd>Creates a new ReleaseClone and distributes the entire clone volume to all read-only sites, regardless of the &quot;New release&quot;, &quot;Old release&quot;, or &quot;Not released&quot; site flags.</dd> 
<dt><b>-force-reclone</b></dt> 
<dd>Creates a new ReleaseClone and incrementally distributes the clone volume to all read-only sites, regardless of the &quot;New release&quot;, &quot;Old release&quot;, or &quot;Not released&quot; site flags.</dd> 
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
<p>The following command clones the read/write volume usr and releases it to the read-only sites defined in its VLDB entry.</p>

<pre>   % vos release usr
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_addsite</b>(1), <b>vos_examine</b>(1), <b>vos_listvldb</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
