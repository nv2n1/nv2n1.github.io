---
title: "sc_analysis_dump(1)"
name: "sc_analysis_dump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_analysis_dump/"
description: "sc_analysis_dump – dump of traceroute data in a format that is easily parsed."
---

<p><code>sc_analysis_dump</code> – dump of traceroute data in a format that is easily parsed.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_analysis_dump</code></td> <td>[<code>-cCdeghHilMopQrstT</code>] [<code>-D</code> <var>debug-count</var>] [<code>-G</code> <var>geo-server</var>] [<code>-S</code> <var>skip-count</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_analysis_dump</code> utility provides a dump of traceroute data in a format that is easily parsed by scripts. Each line output contains a summary of a single trace, and includes the interfaces visited and the delay of each response. The output format is identical to that of sk_analysis_dump from CAIDA, except that it uses the scamper file API to read both arts++ files produced by skitter and warts files produced by scamper. The <code>sc_analysis_dump</code> utility only outputs traceroute data; for parsing other types of measurement, use sc_warts2json(1) instead. The options are as follows:</p>
<dl> 
<dt><code>-c</code></dt> 
<dd>disables printing the cycle number in each line of output.</dd> 
<dt><code>-C</code></dt> 
<dd>disables printing the comments about the output at the top of the output.</dd> 
<dt><code>-d</code></dt> 
<dd>disables printing the destination address in each line of output.</dd> 
<dt><code>-D</code> <var>debug-count</var></dt> 
<dd>for each input file stop reading after the specified number of traces.</dd> 
<dt><code>-e</code></dt> 
<dd>adds the response from the destination to each line of output. Please read the bugs section below.</dd> 
<dt><code>-g</code></dt> 
<dd>use geographical data from netacuity. Not all builds of <code>sc_analysis_dump</code> support this option.</dd> 
<dt><code>-G</code> <var>geo-server</var></dt> 
<dd>specifies the name of the netacuity server to use.</dd> 
<dt><code>-h</code></dt> 
<dd>prints a help message and then exits.</dd> 
<dt><code>-H</code></dt> 
<dd>disables printing the halt fields: why traceroute halted and data for that reason.</dd> 
<dt><code>-i</code></dt> 
<dd>disables printing the RTT to each hop, and how many tries were required.</dd> 
<dt><code>-l</code></dt> 
<dd>disables printing the list id in each line of output.</dd> 
<dt><code>-M</code></dt> 
<dd>prints any MPLS label stack objects embedded in ICMP responses.</dd> 
<dt><code>-o</code></dt> 
<dd>prints each line of output using the old format from sk_analysis_dump 1.0.</dd> 
<dt><code>-p</code></dt> 
<dd>disables print path data in each line of output.</dd> 
<dt><code>-Q</code></dt> 
<dd>prints the IP-TTL from inside the ICMP quotation.</dd> 
<dt><code>-r</code></dt> 
<dd>disables printing the data associated the response from a destination: the RTT, the TTL of the probe, and the TTL of the response.</dd> 
<dt><code>-s</code></dt> 
<dd>disables printing the source IP address in each line of output.</dd> 
<dt><code>-S</code> <var>skip-count</var></dt> 
<dd>skips the defined number of traces from each input file.</dd> 
<dt><code>-t</code></dt> 
<dd>disables printing the timestamp of when the traceroute began.</dd> 
<dt><code>-T</code></dt> 
<dd>prints the IP-TTL of the response packet.</dd>
</dl> <h2>OUTPUT</h2>
<p>There is one trace per line. Fields are separated by a tab character. The output is structured into header fields (2 to 6), reply fields (7 to 10) corresponding to the response received from the destination, halt fields (11 and 12), and hop fields (beginning at index 13).</p>
<ol> <li>Key <p>Indicates the type of line and determines the meaning of the remaining fields. This will always be 'T' for an IP trace.</p> </li> <li>Source <p>Source IP of skitter/scamper monitor performing the trace.</p> </li> <li>Destination <p>Destination IP being traced.</p> </li> <li>ListId <p>ID of the destination list containing this destination address. This value will be zero if no list ID was provided. A ListId is a 32 bit unsigned integer.</p> </li> <li>CycleId <p>ID of current probing cycle. A cycle is a single run through a given list. A CycleId is a 32 bit unsigned integer. For skitter traces, cycle IDs will be equal to or slightly earlier than the timestamp of the first trace in each cycle. There is no standard interpretation for scamper cycle IDs. This value will be zero if no cycle ID was provided.</p> </li> <li>Timestamp <p>Timestamp when trace began to this destination.</p> </li> <li>DestReplied <p>Whether a response from the destination was received. The character R is printed if a reply was received. The character N is printed if no reply was received. Since skitter sends a packet with a TTL of 255 when it halts probing, it is still possible for the final destination to send a reply and for the HaltReasonData (see below) to not equal no_halt. Note: scamper does not perform this last-ditch probing at TTL 255 by default.</p> </li> <li>DestRTT <p>The RTT (ms) of first response packet from destination. This value is zero if DestReplied is N.</p> </li> <li>RequestTTL <p>TTL set in request packet which elicited a response (echo reply) from the destination. This value is zero if DestReplied is N.</p> </li> <li>ReplyTTL <p>TTL found in reply packet from destination. This value is zero if DestReplied is N.</p> </li> <li>HaltReason <p>A single character corresponding to the reason, if any, why incremental probing stopped. S is printed if the destination was reached or there is no halt data. U is printed if an ICMP unreachable message was received. L is printed if a loop was detected. G is printed if the gaplimit was reached.</p> </li> <li>HaltReasonData <p>Extra data about why probing halted. If HaltReason is S, the zero is output. If HaltReason is U, the ICMP code of the unreachable message is printed. If HaltReason is L, the length of the loop is printed. If HaltReason is G, the length of the gap is printed.</p> </li> <li>PathComplete <p>Whether all hops to destination were found. C is printed if the trace is complete, all hops are found. I is printed if the trace is incomplete, at least one hop is missing (i.e., did not respond).</p> </li> <li>PerHopData <p>Response data for each hop. If multiple IP addresses respond at the same hop, response data for each IP address are separated by semicolons:</p> <p>IP,RTT,numTries (for only one responding IP) IP,RTT,numTries;IP,RTT,numTries;... (for multiple responding IPs)</p> <p>where IP is the IP address which sent a TTL expired packet, RTT is the RTT of the TTL expired packet, and numTries is the number of tries before a response was received from the TTL.</p> <p>This field has the value 'q' if there was no response at a hop.</p> <p>If the <code>-M</code> option is specified, any MPLS label stack objects embedded in the ICMP response will be included in the following format, and the four fields correspond to each of the fields in a MPLS header.</p> <p>M|ttl|label|exp|s</p> <p>If the ICMP response embeds more than one MPLS header, they are given one at a time, each starting with an M.</p> <p>If the <code>-Q</code> option is specified, the TTL value found in a quoted IP packet is included with the following format:</p> <p>Q|ttl</p> <p>If the <code>-T</code> option is specified, the TTL value of the response packet is included with the following format:</p> <p>T|ttl</p> </li>
</ol> <h2>EXAMPLES</h2>
<p>The command:</p>
<p>sc_analysis_dump file1.warts file2.warts</p>
<p>will decode and print the traceroute objects in file1.warts, followed by the traceroute objects in file2.warts.</p>
<p>The command:</p>
<p>gzcat file1.warts.gz | sc_analysis_dump</p>
<p>will decode and print the traceroute objects in the uncompressed file supplied on stdin.</p> <h2>BUGS</h2>
<p>When the <code>-e</code> option is used, any unresponsive hops between the last responding router and the destination are not printed, which could imply an IP link where none exists. Use sc_warts2json(1) instead.</p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_wartsdump(1), sc_warts2json(1)</p> <h2>AUTHORS</h2>
<p><code>sc_analysis_dump</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;. It was derived from CAIDA's sk_analysis_dump program and should behave in an identical manner.</p>
