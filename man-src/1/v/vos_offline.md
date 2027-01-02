---
title: "vos_offline(1)"
name: "vos_offline"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_offline/"
description: "vos_offline – Takes a volume offline"
---

<p>vos_offline – Takes a volume offline</p> <h2>SYNOPSIS</h2>
<p>vos offline -server &lt;machine name&gt; -partition &lt;partition name&gt; -id &lt;volume name or ID&gt; [-sleep &lt;seconds to sleep&gt;] [-busy] [-cell &lt;cell name&gt;] [-noauth] -localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos of -se &lt;machine name&gt; -p &lt;partition name&gt; -i &lt;volume name or ID&gt; [-sl &lt;seconds to sleep&gt;] [-b] [-c &lt;cell name&gt;] [-noa] -l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos offline</b> command takes a volume offline on the <b>fileserver</b>.</p> <h2>CAUTIONS</h2>
<p>Taking a volume offline that has existing callbacks will result in those callbacks being broken and clients not being able to access the volume.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Identifies the file server machine where the volume resides. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition where the volume resides, on the file server machine named by the <b>-server</b> argument. Provide the partition's complete name with preceding slash (for example, &quot;/vicepa&quot;) or use one of the three acceptable abbreviated forms. For details, see <b>vos</b>(1).</dd> 
<dt><b>-id</b> &lt;<i>volume name or ID</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of the volume.</dd> 
<dt><b>-sleep</b> &lt;<i>seconds to sleep</i>&gt;</dt> 
<dd>Specifies to sleep for a certain number of seconds after taking the volume offline before bringing it online again. If this option is specified, the volume will be online when <b>vos offline</b> successfully completes. If this option is not specified, <b>vos online</b> must be run to bring the volume online.</dd> 
<dt><b>-busy</b></dt> 
<dd>Specifies to mark the volume as `busy' instead of `offline'. This means that a program trying to access this volume will receive a VBUSY error instead of a VOFFLINE error (until the volume is brought back online). <p>Different programs may react differently when they see these two different states, but in general a `busy' volume is only unavailable for a short period of time and will become online soon. An `offline' volume, on the other hand, is typically unavailable for longer periods and may not come back online until an administrator intervenes.</p> <p>As an example of when these states occur normally, a volume can be `busy' when it is being cloned (perhaps as the result of a <b>vos backup</b> or <b>vos release</b> operation). A volume can be `offline' if a non-DAFS fileserver has detected a problem in the volume, and an administrator must manually schedule a salvage for that volume before it becomes available again.</p> <p>If <b>-busy</b> is specified, the <b>-sleep</b> option must also be specified, to indicate for how long to keep the volume busy.</p> </dd> 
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
<p>The following example takes an online volume offline:</p>

<pre>   % vos offline -server sv7.example.org -partition /vicepb -id root.afs
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_online</b>(1), <b>bos_salvage</b>(8),</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This man page was created by Steven Jenkins.</p>
