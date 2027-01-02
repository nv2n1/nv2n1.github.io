---
title: "vos_convertROtoRW(1)"
name: "vos_convertrotorw"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_convertrotorw/"
description: "vos_convertROtoRW – Converts a Read-Only volume into a Read/Write volume"
---

<p>vos_convertROtoRW – Converts a Read-Only volume into a Read/Write volume</p> <h2>SYNOPSIS</h2>
<p>vos convertROtoRW [-server] &lt;machine name&gt; [-partition] &lt;partition name&gt; [-id] &lt;volume name or ID&gt; [-force] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos con [-s] &lt;machine name&gt; [-p] &lt;partition name&gt; [-i] &lt;volume name or ID&gt; [-f] [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p><b>vos convertROtoRW</b> converts a Read-Only volume into a Read/Write volume when the original Read/Write volume is no longer available. It's normal use is to recover the Read/Write volume from a replica after a failed disk, failed server, or accidental deletion.</p> <h2>CAUTIONS</h2>
<p>The command name is case-sensitive. It must be issued with the capital &quot;RO&quot; and &quot;RW&quot;.</p>
<p>After running vos convertROtoRW, the old file server will still contain the old Read/Write copy of the volume, even if the VLDB no longer references it. You can view the old volume with <b>vos listvol</b>, and you should remove the old copy (for example, with <b>vos zap</b>) so that the original file server will match the VLDB.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine that houses the Read-Only volume which will be converted. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Identifies the partition on the file server machine that houses the Read-Only volume which will be converted. Provide the full partition name (for, example, <b>/vicepa</b>) or one of the abbreviated forms described in <b>vos</b>(1).</dd> 
<dt><b>-id</b> &lt;<i>volume ID</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of a Read/Write volume.</dd> 
<dt><b>-force</b></dt> 
<dd>Don't ask for confirmation.</dd> 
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
<p>The following example converts the read-only volume test3.readonly in partition vicepb on server1 to a read-write volume:</p>

<pre>   % vos convertROtoRW server1 b test3.readonly
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
