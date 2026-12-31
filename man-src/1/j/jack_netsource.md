---

title: "jack_netsource(1)"
name: "jack_netsource"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack_netsource/"
description: "jack_netsource – Netjack Master client for one slave"
---

<p>jack_netsource – Netjack Master client for one slave</p> <h2>SYNOPSIS</h2>
<pre><code>jack_netsource [ -H hostname ] [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>jack_netsource</b> The Master side of a netjack connection. Represents the slave jackd -dnet in the master jack graph. Most connection parameters are configured via the netsource, and the slave will set itself up according to the commandline option given to jack_netsource. <br/> Netjack allows low latency audio connections over general IP networks. When using opus for compression, it is even possible to establish transatlantic links, with latencies not much over the actual ping time. <br/> But the main usecase is of course a LAN, where it can achieve one jack period of latency.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> this help text</dt> 
 
<dt><b>-H</b> <i>slave host</i></dt> 
<dd>Host name of the slave JACK</dd> 
<dt><b>-o</b> <i>num channels</i></dt> 
<dd>Number of audio playback channels</dd> 
<dt><b>-i</b> <i>num channels</i></dt> 
<dd>Number of audio capture channels</dd> 
<dt><b>-O</b> <i>num channels</i></dt> 
<dd>Number of midi playback channels</dd> 
<dt><b>-I</b> <i>num channels</i></dt> 
<dd>Number of midi capture channels</dd> 
<dt><b>-n</b> <i>periods</i></dt> 
<dd>Network latency in JACK periods</dd> 
<dt><b>-p</b> <i>port</i></dt> 
<dd>UDP port that the slave is listening on</dd> 
<dt><b>-r</b> <i>reply port</i></dt> 
<dd>UDP port that we are listening on</dd> 
<dt><b>-B</b> <i>bind port</i></dt> 
<dd>reply port, for use in NAT environments</dd> 
<dt><b>-b</b> <i>bitdepth</i></dt> 
<dd>Set transport to use 16bit or 8bit</dd> 
<dt><b>-P</b> <i>kbits</i></dt> 
<dd>Use Opus encoding with &lt;kbits&gt; per channel</dd> 
<dt><b>-m</b> <i>mtu</i></dt> 
<dd>Assume this mtu for the link</dd> 
<dt><b>-R</b> <i>N</i></dt> 
<dd>Redundancy: send out packets N times.</dd> 
<dt><b>-e</b></dt> 
<dd>skip host-to-network endianness conversion</dd> 
<dt><b>-N</b> <i>jack name</i></dt> 
<dd>Reports a different client name to jack</dd> 
<dt><b>-s</b>, <b>--server</b> <i>servername</i></dt> 
<dd>Connect to the jack server named <i>servername</i></dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help/usage message</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Output version information and exit   </dd>
</dl> <h2>EXAMPLES</h2>
<p>run a 4 audio channel bidirectional link with one period of latency and no midi channels. Audio data is flowing uncompressed over the wire: <br/> On <i>hostA</i>:</p>
<dl> 
 
<dd><b>jackd -d alsa </b> <br/> <b>jack_netsource -H hostB -n1 -i4 -o4 -I0 -O0 </b></dd>
</dl>
<p>On <i>hostB</i>:</p>
<dl> 
 
<dd><b>jackd -d net </b>  </dd>
</dl>
