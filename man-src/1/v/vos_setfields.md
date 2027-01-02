---
title: "vos_setfields(1)"
name: "vos_setfields"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_setfields/"
description: "vos_setfields – Sets the quota or clear the access counter on a volume."
---

<p>vos_setfields – Sets the quota or clear the access counter on a volume.</p> <h2>SYNOPSIS</h2>
<p>vos setfields -id &lt;volume name or ID&gt; -maxquota &lt;quota (KB)&gt; [-clearuse] [-clearVolUpCounter] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos se -id &lt;volume name or ID&gt; -m &lt;quota (KB)&gt; [-cl] [-ce &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos setfields</b> command can set the quota on a volume, and it can clear the access counter on a volume. This command differs from <b>fs setquota</b> because only the volume name is needed to set the quota, whereas the path to the volume is needed with <b>fs setquota</b>.</p>
<p>If the <b>-maxquota</b> and <b>-clearuse</b> flags are missing, then no action is taken.</p> <h2>CAUTIONS</h2>
<p>This command is not effective on read-only or backup volumes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-id</b> &lt;<i>volume name or id</i>&gt;</dt> 
<dd>Identifies the volume on which to operate, either by its complete name or volume ID number.</dd> 
<dt><b>-maxquota</b> &lt;<i>quota</i>&gt;</dt> 
<dd>Sets the maximum amount of file server disk space the volume can occupy. The quota should be a positive integer followed by an optional suffix: &quot;K&quot; for kibibytes (1024 bytes, the default), &quot;M&quot; for mebibytes (1024 kibibytes), &quot;G&quot; for gibibytes (1024 mebibytes), and &quot;T&quot; for tebibytes (1024 gibibytes). A value of 0 sets an unlimited quota, but the size of the disk partition that houses the volume places an absolute limit on the volume's size.</dd> 
<dt><b>-clearuse</b></dt> 
<dd>Clears the access counter on a volume, which is shown as &quot;X accesses in the past day (i.e., vnode references)&quot; in the <b>vos examine</b> output.</dd> 
<dt><b>-clearVolUpCounter</b></dt> 
<dd>Clears the modification counter on a volume. The modification counter will increment with time and stop updating when it reaches the maximum value. This option will reset it to 0. This option is available in OpenAFS version 1.5.0 or later.</dd> 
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
<p>This command produces no output other than error messages.</p> <h2>EXAMPLES</h2>
<p>To set a 123KB quota on the root.cell volume, the following command may be used:</p>

<pre>   % vos setfields -id root.cell -maxquota 123
</pre>
<p>To clear the access counter on the root.cell volume, use the following command:</p>

<pre>   % vos setfields -id root.cell -clearuse
</pre>
<p>The above commands may be combined as follows:</p>

<pre>   % vos setfields -id root.cell -maxquota 123 -clearuse
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>fs_setquota</b>(1), <b>vos</b>(1), <b>vos_examine</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
