---
title: "mpathpersist(8)"
name: "mpathpersist"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mpathpersist/"
description: "mpathpersist – Manages SCSI persistent reservations on dm multipath devices."
---

<p>mpathpersist – Manages SCSI persistent reservations on dm multipath devices.</p> <h2>SYNOPSIS</h2>
<pre><code>mpathpersist [OPTIONS] device</code></pre><h2>DESCRIPTION</h2>
<p>This utility is used to manage SCSI persistent reservations on Device Mapper Multipath devices. To be able to use this functionality, the <i>reservation_key</i> attribute must be defined in the <i>/etc/multipath.conf</i> file. Otherwise the <b>multipathd</b> daemon will not check for persistent reservation for newly discovered paths or reinstated paths.</p>
<p><b>mpathpersist</b> supports the same command-line options as the <b>sg_persist</b> utility. Consult the <b>sg_persist (8)</b> manual page for an in-depth discussion of the various options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-verbose|-v</b><i> level</i></dt> 
<dd>Verbosity:</dd>
</dl> <dl> 
<dt><i>0</i></dt> 
<dd>Critical messages.</dd> 
<dt><i>1</i></dt> 
<dd>Error messages.</dd> 
<dt><i>2</i></dt> 
<dd>Warning messages.</dd> 
<dt><i>3</i></dt> 
<dd>Informational messages.</dd> 
<dt><i>4</i></dt> 
<dd>Informational messages with trace enabled.</dd>
</dl> <dl> 
<dt><b>--device=<i>DEVICE</i><b>|-d</b></b><i><b> DEVICE</b></i></dt> 
<dd>Query or change DEVICE.</dd> 
<dt><b>--batch-file=<i>DEVICE</i><b>|-f</b></b><i><b> FILE</b></i></dt> 
<dd>Read commands from <i>FILE</i>. See section &quot;BATCH FILES&quot; below. This option can be given at most once.</dd> 
<dt><b>--help|-h</b></dt> 
<dd>Output this usage message.</dd> 
<dt><b>--hex|-H</b></dt> 
<dd>Output response in hex.</dd> 
<dt><b>--in|-i</b></dt> 
<dd>Request PR In command.</dd> 
<dt><b>--out|-o</b></dt> 
<dd>Request PR Out command.</dd> 
<dt><b>--param-alltgpt|-Y</b></dt> 
<dd>PR Out parameter 'ALL_TG_PT'.</dd> 
<dt><b>--param-aptpl|-Z</b></dt> 
<dd>PR Out parameter 'APTPL'.</dd> 
<dt><b>--read-keys|-k</b></dt> 
<dd>PR In: Read Keys.</dd> 
<dt><b>--param-rk=<i>RK</i><b>|-K</b></b><i><b> RK</b></i></dt> 
<dd>PR Out parameter reservation key (RK is in hex, up to 8 bytes).</dd> 
<dt><b>--param-sark=<i>SARK</i><b>|-S</b></b><i><b> SARK</b></i></dt> 
<dd>PR Out parameter service action reservation key (SARK is in hex).</dd> 
<dt><b>--preempt|-P</b></dt> 
<dd>PR Out: Preempt.</dd> 
<dt><b>--clear|-C</b></dt> 
<dd>PR Out: Clear registrations.</dd> 
<dt><b>--preempt-abort|-A</b></dt> 
<dd>PR Out: Preempt and Abort.</dd> 
<dt><b>--prout-type=<i>TYPE</i><b>|-T</b></b><i><b> TYPE</b></i></dt> 
<dd>PR Out command type.</dd> 
<dt><b>--read-full-status|-s</b></dt> 
<dd>PR In: Read Full Status.</dd> 
<dt><b>--read-keys|-k</b></dt> 
<dd>PR In: Read Keys.</dd> 
<dt><b>--read-reservation|-r</b></dt> 
<dd>PR In: Read Reservation.</dd> 
<dt><b>--register|-G</b></dt> 
<dd>PR Out: Register.</dd> 
<dt><b>--register-ignore|-I</b></dt> 
<dd>PR Out: Register and Ignore.</dd> 
<dt><b>--release|-L</b></dt> 
<dd>PR Out: Release.</dd> 
<dt><b>--report-capabilities|-c</b></dt> 
<dd>PR In: Report Capabilities.</dd> 
<dt><b>--reserve|-R</b></dt> 
<dd>PR Out: Reserve.</dd> 
<dt><b>--transport-id=<i>TIDS</i><b>|-X</b></b><i><b> TIDS</b></i></dt> 
<dd>TransportIDs can be mentioned in several forms.</dd> 
<dt><b>--alloc-length=<i>LEN</i><b>|-l</b></b><i><b> LEN</b></i></dt> 
<dd>PR In: maximum allocation length. LEN is a decimal number between 0 and 8192.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Register the key &quot;123abc&quot; for the /dev/mapper/mpath9 device:</p>
<p><b>mpathpersist --out --register --param-sark=</b><i>123abc /dev/mapper/mpath9</i></p>
<p>Read registered reservation keys for the /dev/mapper/mpath9 device:</p>
<p><b>mpathpersist -i -k </b><i>/dev/mapper/mpath9</i></p>
<p>Create a reservation for the /dev/mapper/mpath9 device with the given reservation key:</p>
<p><b>mpathpersist --out --reserve --param-rk=</b><i>123abc </i><b>--prout-type=</b><i>8 </i><b>-d </b><i>/dev/mapper/mpath9</i></p>
<p>Read the reservation status of the /dev/mapper/mpath9 device:</p>
<p><b>mpathpersist -i -s -d </b><i>/dev/mapper/mpath9</i></p>
<p>Release the previously created reservation (note that the prout-type needs to be the same as above):</p>
<p><b>mpathpersist --out --release --param-rk=</b><i>123abc </i><b>--prout-type=</b><i>8 </i><b>-d </b><i>/dev/mapper/mpath9</i></p>
<p>Remove the current key registered for this host (i.e. reset it to 0):</p>
<p><b>mpathpersist --out --register-ignore -K </b><i>123abc</i><b> -S </b><i>0</i><b> </b><i>/dev/mapper/mpath9</i></p>
<p>Remove current reservation, and unregister all registered keys from all I_T nexuses:</p>
<p><b>mpathpersist -oCK </b><i>123abc </i><i>/dev/mapper/mpath9</i></p> <h2>BATCH FILES</h2>
<p>The option <i>--batch-file</i> (<i>-f</i>) sets an input file to be processed by <b>mpathpersist</b>. Grouping commands in batch files can provide a speed improvement in particular on large installments, because <b>mpathpersist</b> needs to scan existing paths and maps only once during startup.</p>
<p>The input file is a text file that is parsed line by line. Every line of the file is interpreted as a command line (i.e. list of options and parameters) for <b>mpathpersist</b>. Options and parameters are separated by one or more whitespace characters (space or TAB). Lines can, but do not have to, begin with the word &quot;mpathpersist&quot;. The &quot;#&quot; character, either at the beginning of the line or following some whitespace, denotes the start of a comment that lasts until the end of the line. Empty lines are allowed. Continuation of mpathpersist commands over multiple lines is not supported.</p>
<p>All options listed in this man page, except <i>-f</i> and <i>-v</i>, are allowed in batch files. Both short and long option formats may be used. Using the <i>-f</i> option inside the batch file is an error. The <i>-v</i> option is ignored in batch files.</p>
<p>The multipath map on which to act must be specified on every input line, e.g. using the <i>-d</i> option. Commands acting on different multipath maps may be combined in a batch file, and multiple commands may act on the same multipath map. Commands are executed one by one, so that commands further down in the file see status changes caused by previous commands. If <b>mpathpersist</b> encounters an error while processing a line in the batch file, batch file processing is <b>not</b> aborted; subsequent commands are executed nonetheless. The exit status of <b>mpathpersist</b> is the status of the first failed command, or 0 if all commands succeeded.</p>
<p>If other options and parameters are used along with <i>-f</i> on the <b>mpathpersist</b> command line, the command line will be executed first, followed by the commands from the batch file.</p>
<p>Below is an example of a valid batch input file.</p>
 <pre># This is an mpathpersist input file.
# Short and long forms of the same command
-i -k /dev/dm-1 # short form, this comment is ignored
mpathpersist --in --read-keys --device=/dev/dm-1
# Mixing of long and short options, variable white space
  --out  --register    -S  abcde     /dev/dm-1
# Mixing of commands for different maps
-ir /dev/dm-0
-ir /dev/dm-1
mpathpersist --out --param-rk abcde --reserve --prout-type 5 /dev/dm-1
# This should now show a reservation
-ir /dev/dm-1
-oCK abcde /dev/dm-1
--in --read-reservation /dev/dm-1
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-multipath/">multipath</a></b>(8), <b><a href="/docs/linux/man/8-multipathd/">multipathd</a></b>(8), <b><a href="/docs/linux/man/8-sg_persist/">sg_persist</a></b>(8).</p> <h2>AUTHORS</h2>
<p><i>multipath-tools</i> was developed by Christophe Varoqui &lt;christophe.varoqui@opensvc.com&gt; and others.</p>
