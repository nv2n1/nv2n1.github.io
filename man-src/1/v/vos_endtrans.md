---
title: "vos_endtrans(1)"
name: "vos_endtrans"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_endtrans/"
description: "vos_endtrans – Ends a volserver transaction"
---

<p>vos_endtrans – Ends a volserver transaction</p> <h2>SYNOPSIS</h2>
<p>vos endtrans -server &lt;machine name&gt; -transaction &lt;transaction iD&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos st -s &lt;machine name&gt; -t &lt;transaction iD&gt; [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos endtrans</b> command ends a specific transaction on the Volume Server for a specific volume. Under normal operation this command should never need to be used, but it can be useful to reduce the amount of time a volume is offline after an accidental command, or a <b>vos</b> process crash.</p>
<p>Many <b>vos</b> commands, when they interact with a volume, create what is called a transaction in order to perform many different operations on a volume. If the <b>vos</b> process exits uncleanly, transactions may still stay open for the manipulated volumes, and the Volume Server may deny any further operations on those volumes while the transactions are still open. <b>vos endtrans</b> allows you to end these transactions and make the volumes usable again without needing to restart the volserver.</p>
<p>To find out what transactions are running on a Volume Server and what their transaction IDs are, see the <b>vos status</b> command.</p> <h2>CAUTIONS</h2>
<p>This command is not used during normal OpenAFS administration. If used improperly, this can negatively impact currently-running <b>vos</b> operations. Only run this on a transaction if you are certain that the program that created the transaction is no longer running.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine running the Volume Server on which to end the transaction. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-transaction</b> &lt;<i>transaction ID</i>&gt;</dt> 
<dd>Identifies which transaction to end on the Volume Server. You can get a listing of active transactions and their IDs from the output of <b>vos status</b>.</dd> 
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
<p>The following example illustrates the kind of output that can appear when a volume operation was about to be attempted on the Volume Server on &quot;fs1.example.com&quot;, but the process performing the operation never actually did anything with the volume:</p>

<pre>   % vos status fs1.example.com
   --------------------------------------------
   transaction: 575  created: Fri Oct 16 16:55:54 2009
   attachFlags: offline
   volume: 536871080 partition: /vicepb procedure: TransCreate
   --------------------------------------------
   % vos endtrans fs1.example.com 575
   % vos status fs1.example.com
   No active transactions on fs1.example.com
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_status</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 Sine Nomine Associates</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Andrew Deason for OpenAFS.</p>
