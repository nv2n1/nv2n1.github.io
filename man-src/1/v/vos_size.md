---
title: "vos_size(1)"
name: "vos_size"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_size/"
description: "vos_size – Computes the size of a volume dump"
---

<p>vos_size – Computes the size of a volume dump</p> <h2>SYNOPSIS</h2>
<p>vos size [-id] &lt;volume name or id&gt; [-partition &lt;partition name&gt;] [-server &lt;machine name&gt;] [-dump] [-time &lt;dump from time&gt;] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos si [-i] &lt;volume name or id&gt; [-p &lt;partition name&gt;] [-s &lt;machine name&gt;] [-d] [-t &lt;dump from time&gt;] [-c &lt;cell name&gt;] [-no] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos size</b> command shows the size of a volume's dump for backup purposes. The size of the dump may differ from the volume size as reported by <b>vos examine</b> or <b>fs listquota</b>. The size is shown in bytes.</p>
<p>This command is intended for use with backup systems that want to size volume dumps before performing them (to optimize use of tape resources, for example).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-id</b> &lt;<i>volume name or id</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of the read/write, read-only, or backup volume to size.</dd> 
<dt><b>-partition</b> &lt;<i>partition name</i>&gt;</dt> 
<dd>Specifies the partition on which the volume resides. Provide the <b>-server</b> argument along with this one.</dd> 
<dt><b>-server</b> &lt;<i>machine name</i>&gt;</dt> 
<dd>Specifies the file server machine on which the volume resides. Provide the <b>-partition</b> argument along with this one.</dd> 
<dt><b>-dump</b></dt> 
<dd>Show the size of the volume dump for the specified volume. Currently, this flag should always be given for <b>vos size</b> to give useful information. It is present to allow this command to provide other size estimates in the future.</dd> 
<dt><b>-time</b> &lt;<i>dump from time</i>&gt;</dt> 
<dd>Specifies whether the dump is full or incremental. Omit this argument to size a full dump. See <b>vos_dump</b>(1) for the valid values for this option.</dd> 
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
<p>When run without <b>-verbose</b>, the output will be:</p>

<pre>   Volume: &lt;volume&gt;
   dump_size: &lt;size&gt;
</pre>
<p>where &lt;volume&gt; is the name of the volume and &lt;size&gt; is the size of the dump in bytes. With <b>-verbose</b>, additional status messages will be printed between those two lines.</p> <h2>EXAMPLES</h2>
<p>Sizing a single user volume:</p>

<pre>   % vos size user.thoron -dump
   Volume: user.thoron
   dump_size: 36430
</pre>
<p>or, more verbosely:</p>

<pre>   % vos size user.thoron -dump -verbose
   Volume: user.thoron
   Starting transaction on volume 2003434023... done
   Getting size of volume on volume 2003434023... done
   Ending transaction on volume 2003434023... done
   dump_size: 36430
</pre>
<p>Sizing an incremental dump for the same volume:</p>

<pre>   % vos size -id user.thoron -time '05/04/2007 00:00:00' -dump 
   Volume: user.thoron
   dump_size: 21095
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument or the machine on which the volume is located if <b>-server</b> was not given. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>fs_listquota</b>(1), <b>vos_dump</b>(1), <b>vos_examine</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
