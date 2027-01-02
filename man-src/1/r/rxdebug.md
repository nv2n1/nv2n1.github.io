---
title: "rxdebug(1)"
name: "rxdebug"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rxdebug/"
description: "rxdebug – Provides debugging trace of Rx activity"
---

<p>rxdebug – Provides debugging trace of Rx activity</p> <h2>SYNOPSIS</h2>
<p>rxdebug -servers &lt;server machine&gt; [-port &lt;IP port&gt;] [-nodally] [-allconnections] [-rxstats] [-onlyserver] [-onlyclient] [-onlyport &lt;show only port&gt;] [-onlyhost &lt;show only host&gt;] [-onlyauth &lt;show only auth level&gt;] [-version] [-noconns] [-peers] [-long] [-help]</p><p>rxdebug -s &lt;server machine&gt; [-po &lt;IP port&gt;] [-nod] [-a] [-r] [-onlys] [-onlyc] [-onlyp &lt;show only port&gt;] [-onlyh &lt;show only host&gt;] [-onlya &lt;show only auth level&gt;] [-v] [-noc] [-pe] [-l] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>rxdebug</b> command provides a trace of Rx activity for the server or client machine named by the <b>-servers</b> argument. Rx is AFS's proprietary remote procedure call (RPC) protocol, so this command enables the issuer to check the status of communication between the Cache Manager or an AFS server process (as specified with the <b>-port</b> argument) on the machine and one or more processes on other machines.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-servers</b> &lt;<i>server machine</i>&gt;</dt> 
<dd>Specifies the machine that is running the Cache Manager or server process for which to trace Rx activity. Provide the machine's IP address in dotted decimal format, its fully qualified host name (for example, &quot;fs1.example.com&quot;), or the shortest abbreviated form of its host name that distinguishes it from other machines. Successful use of an abbreviated form depends on the availability of a name resolution service (such as the Domain Name Service or a local host table) at the time the command is issued.</dd> 
<dt><b>-port</b> &lt;<i>IP port</i>&gt;</dt> 
<dd>Specifies the process for which to trace Rx activity. Omit this argument to specify the File Server (<b>fileserver</b> process), or provide one of the following values:</dd>
</dl> <dl> 
<dt>7000 for the File Server (<b>fileserver</b> process)</dt> 
 
<dt>7001 for the Cache Manager (specifically, its callback interface)</dt> 
 
<dt>7002 for the Protection Server (<b>ptserver</b> process)</dt> 
 
<dt>7003 for the Volume Location (VL) Server (<b>vlserver</b> process)</dt> 
 
<dt>7004 for the Authentication Server (<b>kaserver</b> process)</dt> 
 
<dt>7005 for the Volume Server (<b>volserver</b> process)</dt> 
 
<dt>7007 for the BOS Server (<b>bosserver</b> process)</dt> 
 
<dt>7008 for the Update Server (<b>upserver</b> process)</dt> 
 
<dt>7009 for the NFS/AFS Translator's <b>rmtsysd</b> daemon</dt> 
 
<dt>7021 for the Backup Server (<b>buserver</b> process)</dt> 

</dl> <p>Finally, specify 7025 through 65535 for the Backup Tape Coordinator (<b>butc</b> process) that has the port offset number derived by subtracting 7025 from this value.</p> <dl> 
<dt><b>-nodally</b></dt> 
<dd>Produces output only for connections that are not in dally mode.</dd> 
<dt><b>-allconnections</b></dt> 
<dd>Produces output for all connections, even inactive ones. By default, the output includes information only for connections that are active or in dally mode when the <b>rxdebug</b> command is issued.</dd> 
<dt><b>-rxstats</b></dt> 
<dd>Produces detailed statistics about Rx history and performance (for example, counts of the number of packets of various types the process has read and sent, calculations of average and minimum roundtrip time, and so on).</dd> 
<dt><b>-onlyserver</b></dt> 
<dd>Produces output only for connections in which the process designated by the <b>-port</b> argument is acting as the server.</dd> 
<dt><b>-onlyclient</b></dt> 
<dd>Produces output only for connections in which the process designated by the <b>-port</b> argument is acting as the client.</dd> 
<dt><b>-onlyport</b> &lt;<i>port</i>&gt;</dt> 
<dd>Produces output only for connections between the process designated by the <b>-port</b> argument and the specified port on any another machine. Use the same port identifiers as for the <b>-port</b> argument.</dd> 
<dt><b>-onlyhost</b> &lt;<i>host</i>&gt;</dt> 
<dd>Produces output only for connections between the process designated by the <b>-port</b> argument and any process on the specified machine. To identify the machine, use the same notation as for the <b>-servers</b> argument.</dd> 
<dt><b>-onlyauth</b></dt> 
<dd>Produces output only for connections that are using the specified authentication level. Provide one of the following values:</dd>
</dl> <dl> 
<dt>auth</dt> 
<dd>Connections at authentication level rxkad_auth</dd> 
<dt>clear</dt> 
<dd>Connections at authentication level rxkad_clear</dd> 
<dt>crypt</dt> 
<dd>Connections at authentication level rxkad_crypt</dd> 
<dt>none</dt> 
<dd>Unauthenticated connections (equivalents are &quot;null&quot;, &quot;noauth&quot;, and &quot;unauth&quot;)</dd>
</dl> 
<dl> 
<dt><b>-version</b></dt> 
<dd>Reports the AFS build level of the binary file for the process designated by the <b>-port</b> argument (or of the kernel extensions file for port 7001, the Cache Manager's callback interface). Any other options combined with this one are ignored.</dd> 
<dt><b>-noconns</b></dt> 
<dd>Produces only the standard statistics that begin the output produced by every option (other than <b>-version</b>), without reporting on any connections. Any other options combined with this one are ignored.</dd> 
<dt><b>-peers</b></dt> 
<dd>Outputs information from the <i>peer structure</i> maintained for each port on another machine to which the process designated by the <b>-port</b> argument has a connection. There is information about roundtrip time and numbers of packets sent and received, for example.</dd> 
<dt><b>-long</b></dt> 
<dd>When combined with <b>-peers</b>, show more information about each peer. This includes information about the packet skew, congestion window, MTU, and allowable jumbogram size.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If any options other than <b>-version</b> or <b>-help</b> are provided, the output written to the standard output stream begins with basic statistics about packet usage and availability, how many calls are waiting for a thread, how many threads are free, and so on (this is the only information provided by the <b>-noconns</b> flag). Adding other options produces additional information as described in &quot;OPTIONS&quot;. The output is intended for debugging purposes and is meaningful to someone familiar with the implementation of Rx.</p> <h2>EXAMPLES</h2>
<p>The following command shows Rx statistics on the server 192.168.1.100:</p>

<pre>   % rxdebug  192.168.1.100
   Trying 192.168.1.100 (port 7000):
   Free packets: 265, packet reclaims: 0, calls: 0, used FDs: 34
   not waiting for packets.
   0 calls waiting for a thread
   11 threads are idle
   Done.
</pre>
<p>The following command shows the OpenAFS version running on the server 192.168.1.100:</p>

<pre>   % rxdebug  192.168.1.100 -version
   Trying 192.168.1.100 (port 7000):
   AFS version:  OpenAFS 1.4.2fc2 built  2006-08-31
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>afsd</b>(8), <b>bosserver</b>(8), <b>buserver</b>(8), <b>butc</b>(8), <b>fileserver</b>(8), <b>kaserver</b>(8), <b>ptserver</b>(8), <b>upclient</b>(8), <b>upserver</b>(8), <b>vlserver</b>(8), <b>volserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
