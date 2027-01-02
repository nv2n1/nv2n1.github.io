---
title: "vos_copy(1)"
name: "vos_copy"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vos_copy/"
description: "vos_copy – Make a copy of a volume"
---

<p>vos_copy – Make a copy of a volume</p> <h2>SYNOPSIS</h2>
<p>vos copy [-id] &lt;volume name or ID of source&gt; [-fromserver] &lt;machine name for source&gt; [-frompartition] &lt;partition name for source&gt; [-toname] &lt;volume name for new copy&gt; [-toserver] &lt;machine name for destination&gt; [-topartition] &lt;partition name for destination&gt; [-offline] [-readonly] [-live] [-cell &lt;cell name&gt;] [-noauth] [-localauth] [-verbose] [-encrypt] [-noresolve] [-config &lt;config directory&gt;] [-help]</p><p>vos cop [-i] &lt;volume name or ID of source&gt; [-froms] &lt;machine name for source&gt; [-fromp] &lt;partition name for source&gt; [-ton] &lt;volume name for new copy&gt; [-tos] &lt;machine name for destination&gt; [-top] &lt;partition name for destination&gt; [-o] [-r] [-li] [-c &lt;cell name&gt;] [-noa] [-lo] [-v] [-e] [-nor] [-co &lt;config directory&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>vos copy</b> command makes a copy of a volume with a new name. It is equivalent to <b>vos dump</b> followed by <b>vos restore</b>, but doesn't require the volume be stored locally by the client.</p> <h2>CAUTIONS</h2>
<p>Currently, the maximum quota for a volume is 2 terabytes (2^41 bytes). Note that this only affects the volume's quota; a volume may grow much larger if the volume quota is disabled. However, volumes over 2 terabytes in size may be impractical to move, and may have their size incorrectly reported by some tools, such as <b>fs_listquota</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-id</b> &lt;<i>volume name or ID</i>&gt;</dt> 
<dd>Specifies either the complete name or volume ID number of a read/write volume.</dd> 
<dt><b>-fromserver</b> &lt;<i>machine name for source</i>&gt;</dt> 
<dd>Identifies the file server machine where the source volume resides. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-frompartition</b> &lt;<i>partition name for source</i>&gt;</dt> 
<dd>Names the partition where the source volume resides. Provide the full partition name (for, example, <b>/vicepa</b>) or one of the abbreviated forms described in <b>vos</b>(1).</dd> 
<dt><b>-toname</b> &lt;<i>volume name for new copy</i>&gt;</dt> 
<dd>The complete name of the new volume to create.</dd> 
<dt><b>-toserver</b> &lt;<i>machine name for destination</i>&gt;</dt> 
<dd>Identifies the file server machine to which to copy the volume. Provide the machine's IP address or its host name (either fully qualified or using an unambiguous abbreviation). For details, see <b>vos</b>(1).</dd> 
<dt><b>-topartition</b> &lt;<i>partition name for destination</i>&gt;</dt> 
<dd>Names the partition to which to copy the volume. Provide the full partition name (for, example, <b>/vicepa</b>) or one of the abbreviated forms described in <b>vos</b>(1).</dd> 
<dt><b>-offline</b></dt> 
<dd>Leaves the new volume flagged as off-line in the volume database.</dd> 
<dt><b>-readonly</b></dt> 
<dd>Flags the new volume as read-only in the volume database.</dd> 
<dt><b>-live</b></dt> 
<dd>Copies the live volume without cloning. This is normally not necessary and causes the volume to be kept locked for longer than the normal copy mechanism.</dd> 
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
<p>This command has no output unless &quot;-verbose&quot; is specified or there is an error.</p> <h2>EXAMPLES</h2>
<p>The following example makes a verbose copy of the &quot;test&quot; volume named &quot;test2&quot; in the cell &quot;localcell&quot;. The volume and copy both reside on &quot;/vicepa&quot; of &quot;server1&quot;.</p>

<pre>   % vos copy test server1  a test2 server1 a -cell localcell -verbose
   Starting transaction on source volume 536870921 ... done
   Allocating new volume id for clone of volume 536870921 ... done
   Allocating new volume id for copy of volume 536870921 ... done
   Cloning source volume 536870921 ... done
   Ending the transaction on the source volume 536870921 ... done
   Starting transaction on the cloned volume 536870926 ... done
   Setting flags on cloned volume 536870926 ... done
   Getting status of cloned volume 536870926 ... done
   Creating the destination volume 536870927 ... done
   Setting volume flags on destination volume 536870927 ... done
   Dumping from clone 536870926 on source to volume 536870927 on destination ... done
   Ending transaction on cloned volume 536870926 ... done
   Starting transaction on source volume 536870921 ... done
   Doing the incremental dump from source to destination for volume 536870921 ...  done
   Setting volume flags on destination volume 536870927 ... done
   Ending transaction on destination volume 536870927 ... done
   Ending transaction on source volume 536870921 ... done
   Starting transaction on the cloned volume 536870926 ... done
   Deleting the cloned volume 536870926 ... done
   Ending transaction on cloned volume 536870926 ... done
   Created the VLDB entry for the volume test2 536870927
   Volume 536870921 copied from server1 /vicepa to test2 on server1 /vicepa
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on the machine specified with the <b>-server</b> argument and on each database server machine. If the <b>-localauth</b> flag is included, the issuer must instead be logged on to a server machine as the local superuser &quot;root&quot;.</p> <h2>SEE ALSO</h2>
<p><b>vos</b>(1), <b>vos_clone</b>(1), <b>vos_move</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
