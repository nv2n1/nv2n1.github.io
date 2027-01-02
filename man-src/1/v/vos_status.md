---
title: "vos_status(1)"
name: "vos_status"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_status/"
description: "vos_status – Reports a Volume Server's status"
---

<p>vos_status – Reports a Volume Server's status</p> <h2>SYNOPSIS</h2>
<p>vos status -server &lt;machine name&gt; [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos st -s &lt;machine name&gt; [-c &lt;cell name&gt;] [-noa] [-l] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos status</b> command reports on what the Volume Server on a certain file server machine is doing at the moment the command is issued. If there is no activity, the following message appears:</p>

<pre>   No active transactions on &lt;machine_name&gt;
</pre>
<p>This command is useful mainly if there is concern that the Volume Server is not performing requested actions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-server</b> &lt;<i>server name</i>&gt;</dt> 
<dd>Identifies the file server machine running the Volume Server for which to display status information. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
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
<p>There are two possible types of output.</p>
<p>The following message indicates that the Volume Server is not currently performing any actions.</p>

<pre>   No active transactions on I&lt;machine name&gt;
</pre>
<p>The other possible output is a set of information which is probably more useful to programmers than to system administrators. A full understanding of all the fields requires familiarity with the code for the Volume Server, as many of the fields report ID numbers and flag values that the Volume Server sets for internal use.</p>
<p>Among the fields of possible interest to an administrator are:</p>
<ul> <li>&quot;created&quot; on the first line, which indicates the time at which this transaction started</li> <li>In OpenAFS 1.5.75 and later, &quot;lastActiveTime&quot; on the second line, which indicates the last time an RPC interacted with this transaction</li> <li>&quot;attachFlags&quot; on the third line, where a value of &quot;offline&quot; indicates that the volume is not available for other read or write operations during this transaction</li> <li>&quot;volume&quot; on the fourth line, which specifies the affected volume's ID number</li> <li>&quot;partition&quot; on the fourth line, which indicates where the affected volume resides (at the beginning of the transaction if this is a move)</li> <li>&quot;procedure&quot; on the fourth line, which indicates the internal subprocedure being executed</li>
</ul>
<p>A fifth line can appear during certain transactions, and includes the following fields:</p>
<ul> <li>&quot;packetRead&quot; tracks whether information is being read into the volume. Its absolute value is not informative, but the way it changes shows whether the <b>vos restore</b> command is executing properly. As the <b>vos status</b> command is issued repeatedly during a restore, &quot;readNext&quot; increases monotonically to indicate that information is being read into the volume.</li> <li>&quot;packetSend&quot; tracks whether information is being sent out of the volume. Its absolute value is not informative, but the way it changes shows whether the <b>vos dump</b> command is executing properly. As the <b>vos</b> <b>status</b> command is issued repeatedly during a dump, &quot;transmitNext&quot; increases monotonically to indicate that information is being transferred from the volume into the dump file.</li>
</ul>
<p>The &quot;lastReceiveTime&quot; and &quot;lastSendTime&quot; are for internal use.</p> <h2>EXAMPLES</h2>
<p>The following example illustrates the kind of output that sometimes appears when the Volume Server on &quot;fs1.example.com&quot; is executing a dump at the time this command is issued.</p>

<pre>   % vos status fs1.example.com
   --------------------------------------------
   transaction: 575  created: Tue Jan 2 8:34:56 1990
   attachFlags: offline
   volume: 536871080 partition: /vicepb procedure: Dump
   packetRead: 2 lastReceiveTime: 113313 packetSend: 24588
       lastSendTime: 113317
   --------------------------------------------
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
