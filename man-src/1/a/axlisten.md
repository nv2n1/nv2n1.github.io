---

title: "axlisten(1)"
name: "axlisten"
section: "1"
letter: "a"
url: "/docs/linux/man/1-axlisten/"
description: "axlisten – monitor AX.25 traffic"
---

<p>axlisten – monitor AX.25 traffic</p> <h2>SYNOPSIS</h2>
<pre><code>axlisten [-8] [-a] [-c] [-h] [-i] [-p port] [-r] [-t..] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>Axlisten</b> uses SOCK_PACKET facilities to provide a network monitor of all AX.25 traffic heard by the system. Since KISS is implicitly promiscuous no special driver configurations are needed.</p>
<p>This version displays standard AX.25, PE1CHL extended AX.25, NET/ROM, Rose, ARP, IP, ICMP, TCP and UDP. It also displays IP, TCP, ICMP, TCP and UDP encapsulated within NET/ROM frames. The program also displays AX.25 and IP encapsulated within an IP frame, but see RFC1326 for reasons not to do so.</p>
<p><b>Axlisten</b> makes an attempt at decoding some of the more common routing protocols. RSPF and RIP (both “normal” and G8BPQs RIP98) are traced. JNOS style NET/ROM node polls are also displayed.</p>
<p><b>Axlisten</b> can use colors to make the output more readable. The ncurses library is used to accomplish this. <b>Color support defaults to being disabled,</b> and the <b>-c</b> parameter is used to enable it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-8</b></dt> 
<dd>Indicates that the terminal is capable of printing 8-bit characters. This parameter is required for the -i parameter to work.</dd> 
<dt><b>-a</b></dt> 
<dd>Allow for the monitoring of outgoing frames as well as incoming ones.</dd> 
<dt><b>-c</b></dt> 
<dd>Enable color support.</dd> 
<dt><b>-h</b></dt> 
<dd>Dump the data portion of the packet in both hexadecimal and ASCII. The default is to display data as ASCII only.</dd> 
<dt><b>-i</b></dt> 
<dd>Map IBM codepage 437 characters 128-158 to their ISO-Latin-1 equivalents. This is a hack for scandinavian users. This parameter is only valid when used with the -8 and -c parameters.</dd> 
<dt><b>-p port</b></dt> 
<dd>Monitor only those frames received on a particular port, by default all AX.25 devices are monitored.</dd> 
<dt><b>-r</b></dt> 
<dd>Dump the data portion in a &quot;readable&quot; fashion, which is more suitable for tracing plaintext AX.25 traffic. CR-LF conversion is done.</dd> 
<dt><b>-t</b></dt> 
<dd>Don't print a timestamp on each dump line.</dd> 
<dt><b>-tt</b></dt> 
<dd>Print an unformatted timestamp on each dump line.</dd> 
<dt><b>-ttt</b></dt> 
<dd>Print a delta (micro-second resolution) between current and previous line on each dump line.</dd> 
<dt><b>-tttt</b></dt> 
<dd>Print a timestamp in default format proceeded by date on each dump line.</dd> 
<dt><b>-ttttt</b></dt> 
<dd>Print a delta (micro-second resolution) between current and first line on each dump line.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/axports</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-axcall/">axcall</a></b>(1), <b><a href="/docs/linux/man/1-mheard/">mheard</a></b>(1), <b>beacon</b>(1), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/4-netrom/">netrom</a></b>(4), <b><a href="/docs/linux/man/4-rose/">rose</a></b>(4), <b><a href="/docs/linux/man/8-kissattach/">kissattach</a></b>(8).</p> <h2>BUGS</h2>
<p><b>Axlisten</b> does not validate the checksums of frames that support them (ie IP), therefore corrupt frames will be displayed with bogus values. The MSS of a TCP frame that contains that option is not displayed.</p> <h2>AUTHORS</h2>
<pre>Alan Cox GW4PTS &lt;alan@cymru.net&gt;
Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;
Phil Karn KA9Q &lt;karn@qualcomm.com&gt;
Heikki Hannikainen OH7LZB &lt;oh7lzb@sral.fi&gt;
Scott Miller N1VG &lt;scott@opentrac.org&gt;</pre>
