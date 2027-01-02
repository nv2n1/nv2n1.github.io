---
title: "vos_rename(1)"
name: "vos_rename"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_rename/"
description: "vos_rename – Renames a volume"
---

<p>vos_rename – Renames a volume</p> <h2>SYNOPSIS</h2>
<p>vos rename -oldname &lt;old volume name&gt; -newname &lt;new volume name&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos ren -o &lt;old volume name&gt; -ne &lt;new volume name&gt; [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos rename</b> command changes the name of the read/write volume specified with the <b>-oldname</b> argument to the name specified with the <b>-newname</b> argument. The names of the read/write's read-only copies and backup copy, if any, change automatically to match.</p>
<p>After issuing this command, remember to correct any mount points that refer to the old volume name, by removing the old mount point with the <b>fs rmmount</b> command and creating a new one with the <b>fs mkmount</b> command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-oldname</b> &lt;<i>old volume name or id</i>&gt;</dt> 
<dd>Is the current name or numeric id of the read/write volume to be renamed.</dd> 
<dt><b>-newname</b> &lt;<i>new volume name</i>&gt;</dt> 
<dd>Is the desired new name for the volume. <p>The new name may be the same as the current volume name in the VLDB in order to complete a previously interrupted volume rename.</p> </dd> 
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
<p>The <b>vos rename</b> command produces no output if the command succeeds.</p>
<p>If the volume named by the <b>-oldname</b> argument does not exist, the following message appears:</p>

<pre>   vos: Could not find entry for volume &lt;old volume name&gt;.
</pre> <h2>EXAMPLES</h2>
<p>The following example changes the mistaken volume name &quot;sun4x_56.afsws&quot; to the correct alternative &quot;sun4x_56.usr.afsws&quot;.</p>

<pre>   % vos rename -oldname sun4x_56.afsws -newname sun4x_56.usr.afsws
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
