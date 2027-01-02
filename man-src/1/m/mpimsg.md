---
title: "mpimsg(1)"
name: "mpimsg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpimsg/"
description: "mpimsg – Monitor MPI message buffers under LAM."
---

<p>mpimsg – Monitor MPI message buffers under LAM.</p> <h2>SYNOPSIS</h2>
<pre><code>mpimsg [-gps] [-h] [-O] [-c seq] [-d seq] [-m seq] [-e #] [-B #] [nodes] [processes]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-gps</b></dt> 
<dd>Print process information in GPS format.</dd> 
<dt><b>-h</b></dt> 
<dd>Print useful information on this command.</dd> 
<dt><b>-O</b></dt> 
<dd>Multicomputer is homogeneous. Do no data conversion. See <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1).</dd> 
<dt><b>-c seq</b></dt> 
<dd>Print a description of the communicator used in message seq. See mpitask(1).</dd> 
<dt><b>-d seq</b></dt> 
<dd>Print a description of the datatype used in message seq. See mpitask(1).</dd> 
<dt><b>-e nn</b></dt> 
<dd>Limit printing the contents of a message to # elements.</dd> 
<dt><b>-m seq</b></dt> 
<dd>Print the contents of message seq. See &quot;Message Contents&quot;.</dd> 
<dt><b>-B nn</b></dt> 
<dd>Change the limit on the number of messages reported.</dd>
</dl>
<p>The -c, -d and -m options are mutually exclusive.</p> <h2>DESCRIPTION</h2>
<p>The <i>mpimsg</i> command displays information on buffered messages which were sent using the MPI library and are currently buffered on the specified nodes and destined to the specified processes. <i>mpimsg</i> typically only works when the &quot;daemon&quot; mode of communication is used; it cannot be used to monitor &quot;client to client&quot; (C2C) communications.</p>
<p>With no processes or nodes explicitly specified on the command line, all MPI messages on all nodes are reported.</p>
<p>% mpimsg</p>
<table> <tr> <td>SRC (G/L)</td> <td>DEST (G/L)</td> <td>TAG</td> <td>COMM</td> <td>COUNT</td> <td>DATATYPE</td> <td>MSG</td> </tr> <tr> <td>0/0</td> <td>1/1</td> <td>123</td> <td>WORLD</td> <td>64</td> <td>INT</td> <td>n1,#0</td> </tr>
</table>
<p>For each message <i>mpimsg</i> outputs the following information:</p>
<dl> 
<dt>SRC</dt> 
<dd>an identification of the source process - A `/' followed by the process's rank within the message's communicator is also displayed. See mpitask(1) for a discussion of process identification.</dd> 
<dt>DEST</dt> 
<dd>an identification of the destination process</dd> 
<dt>TAG</dt> 
<dd>the tag from the message envelope</dd> 
<dt>COMM</dt> 
<dd>the communicator identifier</dd> 
<dt>COUNT</dt> 
<dd>the number of data elements in the message</dd> 
<dt>DATATYPE</dt> 
<dd>the element datatype</dd> 
<dt>MSG</dt> 
<dd>the message identifier - It is expressed in the form nnodeid,#seqnum, where nodeid is the physical location of the buffered message and seqnum is a sequence number assigned to the message by LAM. These values are used to get further information on the communicator, datatype or message contents.</dd>
</dl>
<p>More detailed information on the message's communicator or datatype can be obtained with the -c or -d options. The information is the same as obtained by mpitask(1) regarding processes. Unlike mpitask(1), these options in <i>mpimsg</i> require a message identifier to isolate a single message. Keep in mind that <i>mpimsg</i> invocations are snapshots of system status. It is possible that a buffered message shown in a call of <i>mpimsg</i> may be received prior to a subsequent call to <i>mpimsg</i> made in order to display further information. In this case nothing is printed.</p> <h3>Message Contents</h3>
<p>If the -m option is given then the contents of the specified message are displayed.</p>
<p>First the destination process identification and the message identification is printed and then the message contents are printed in a format somewhat similar to that produced by the UNIX utility <a href="/docs/linux/man/1-od/">od</a>(1). On the left hand side of each line the offset from the beginning of the data buffer is printed in hexadecimal. After that individual elements are printed according to their type as deduced from the type signature. Holes in the datatype and changes in basic type force newlines in the output so in effect all elements on the same line of output are actually contiguous in the buffer and of the same basic type.</p>
<p>The amount of a message that is to be printed can be limited with the -e option. The limit is specified in terms of a maximum number of elements of a basic datatype that are to be printed. For example if a message consists of 100 structures with each structure containing three integers, then a limit of 20 would result in the display of the first 20 integers in the message, as opposed to the first 20 structures (or 60 integers).</p>
<p>Buffered message data is by default stored in LAM representation and will be converted to local representation for display. In the case of a homogeneous LAM and MPI processes run with the -O switch to <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1) message data will be stored in the common local representation of the machines in the LAM. In this case when using the -m option the -O switch can be given in order to prevent the data conversion for display.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>mpimsg</dt> 
<dd>Report all MPI messages.</dd> 
<dt>mpimsg n1 -m 8 -e 20</dt> 
<dd>Print the first 20 elements of message #8 on node 1.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If no buffered messages are found, only the title line is displayed. If the message specified by -c, -d or -m is no longer buffered, nothing is printed.</p> <h2>SEE ALSO</h2>
<p>bfctl(1), bfstate(1), libmpi(3), mpitask(1), sweep(1)</p>
