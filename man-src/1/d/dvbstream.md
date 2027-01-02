---
title: "dvbstream(1)"
name: "dvbstream"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvbstream/"
description: "dvbstream – Transmit a DVB transport stream via RTP"
---

<p>dvbstream – Transmit a DVB transport stream via RTP</p> <h2>SYNOPSIS</h2>
<pre><code>dvbstream [ -f freq] [ -p vh] [ -s symbolrate] [ -c cardnum] [ -o ] [ -ps ] [ -i ipaddr ] [ -r port] [-a apid] [ -v vpid] p -t ttpid] [-n secs ] [ pid1 ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>dvbstream</b> takes a TS (transport stream) from A DVB (Digital Video Broadcast, either DVB-S for satellite cards, DVB-C for cable, or DVB-T for terrestrial) and broadcasts (a subset of) it over a LAN using the RTP protocol.</p>
<dl> 
<dt>Some options are not available on Budget DVB cards.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>The Frequency to tune into, in MHz.</dd> 
<dt><b>-p</b>, <i> v|h</i></dt> 
<dd>The polarisation; either <i>h</i> (horizontal) or <i>v</i> (vertical).</dd> 
<dt><b>-s</b> <i>symbolrate</i></dt> 
<dd>The symbol rate of the DVB stream, typically 27500.</dd> 
<dt><b>-c</b> <i>cardnum</i></dt> 
<dd>Select which DVB card to use. The <i>cardnum</i> must be between 0 and 3.</dd> 
<dt><b>-a</b> <i>apid</i></dt> 
<dd>Select which audio PID to output on the TV-OUT of the DVB card (Full cards only).</dd> 
<dt><b>-v</b> <i>vpid</i></dt> 
<dd>Select which video PID to output on the TV-OUT of the DVB card (Full cards only).</dd> 
<dt><b>-t</b> <i>ttpid</i></dt> 
<dd>Select which Teletext PID to output on the TV-OUT of the DVB card (Full cards only). <b>-n</b> <i>secs</i> Timeout and shut down after <i>secs</i> seconds.</dd> 
<dt><b>-ps</b></dt> 
<dd>Output a PS rather than a (default) PES stream.</dd> 
<dt><b>-o</b></dt> 
<dd>Output to stdout rather than broadcast.</dd> 
<dt><b>-i ipaddr</b></dt> 
<dd>IP Multicast port to output to (default is 224.0.1.2)</dd> 
<dt><b>-r port</b></dt> 
<dd>IP multicast port to outpu to (default is 5004).  </dd>
</dl> <h2>SERVER USAGE</h2>
<p>If you wanted to broadcast TVC International from Astra 19E, you would type the following command:</p>
<p>dvbstream -f 12441 -p v -s 27500 512 660</p>
<p>You can specify up to 8 PIDs on the command-line to include in the multicasted transport stream. A 10MBit/s network should be able to handle one video and one audio stream, or eight audio streams.</p>
<p>If you also want to view the TV channel on the TV-OUT of your DVB-S card (or using xawtv or similar), then you can use the &quot;-v&quot; and &quot;-a&quot; flags before the video and audio PIDs respectively:</p>
<p>dvbstream -f 12441 -p v -s 27500 -v 512 -a 660</p>
<p>dvbstream also has the ability to map PIDS to different values before you stream it. For example, if you type</p>
<p>dvbstream -f 12441 -p v -s 27500 -v 512:1 -a 660:2</p>
<p>then the video stream will become &quot;PID 1&quot; and the audio stream will become &quot;PID 2&quot;.</p>
<p>Also, with driver versions from October 2001 onwards, you can broadcast the entire transport stream (if you are using a budget card) with the command:</p>
<p>dvbstream 8192</p>
<p>8192 is a &quot;dummy PID&quot; (legal PIDS are in the range 0-8191) and the driver interprets this to mean the entire TS. Obviously, it would make no sense to use the map feature on this &quot;pid&quot;.</p>
 <h2>CLIENT USAGE</h2>
<p>To receive the stream on any other machine on your LAN, use the dumprtp utility (from ts-rtp). An slightly improved version is included in this archive. e.g.</p>
<p>dumprtp &gt; received.ts</p>
<p>If you have a DVB card on the second machine, you can use the rtpfeed command to decode the stream. Type &quot;rtpfeed -h&quot; for usage information. rtpfeed was written by Guenter Wildmann &lt;a8909020@unet.univie.ac.at&gt; - please address any bugs or comments to Guenter.</p>
<p>If you don't have a DVB card on the client machine, You can use mpg123 and the mpegtools provided with the DVB driver for live audio decoding:</p>
<p>dumprtp | ts2es apid | mpg123 -</p>
<p>This command line is included with dvbstream as the &quot;rtpradio.sh&quot; script.</p>
<p>If you only want audio, you can run dvbstream with eight audio PIDs, and then your clients can choose which PID to play.</p>
<p>For live TV channel playing, the best solution I have found is mplayer (http://www.mplayerhq.hu). Please install the latest CVS version - mplayer is being rapidly improved.</p>
<p>You can then view TV being streamed over the network using the following command:</p>
<p>dumprtp | ts2ps vpid apid | mplayer -cache 2048 -</p>
<p>This command line is included with dvbstream as the &quot;rtptv.sh&quot; script.</p>
 <h2>MPLAYER RTP-PS SUPPORT</h2>
<p>The file &quot;mplayer-libmpdemux-network.c.patch&quot; contains a patch for the current (31 Jan 2001) CVS version of mplayer to &quot;enable&quot; the experimental RTP support. To apply it, check out a fresh copy of mplayer using and change into the &quot;main/libmpdemux&quot; directory.</p>
<p>Then apply the command:</p>
<p>patch &lt; /path_to/dvbstream-0.4pre2/mplayer-libmpdemux-network.c.patch</p>
<p>You can then build mplayer as normal. To receive a RTP stream broadcast with dvbstream's &quot;-ps&quot; option, you just need to type the following command on the client machine:</p>
<p>mplayer rtp://224.0.1.2:5004/ -cache 2048</p>

 <h2>TELNET INTERFACE</h2>
<p>From v0.4 onwards, DVBstream incorporates a &quot;telnet&quot; interface to allow you to remotely start and stop the streaming, and tune the card to a different channel.</p>
<p>The following commands are supported:</p>
<p>TUNE freq pol srate STOP ADDV pid[:map] ADDA pid[:map] ADDT pid[:map] ADD pid[:map] QUIT</p>

<p><i>STOP</i> closes down all PIDs and stops the streaming. The other commands should be self-explanatory. See the scripts in the TELNET directory for example usage. x</p> <h2>HISTORY</h2>
<p><b>dvbstream</b> fixes a number of bugs that were present in the original <b>ts-rtp</b> application.</p>
 <h2>SEE ALSO</h2>
<p><b>rtpfeed</b>(1), <b>dumprtp</b>(1), and <b>ts2es</b>(1)</p>
 <h2>AUTHORS</h2>
<p><b>dvbstream</b> was written by Dave Chapman &lt;dave@dchapman.com&gt; 2001, 2002. and is made available under the GNU General Public License.</p>
<p>This man page was written by Alastair McKinstry, &lt;mckinstry@computer.org&gt;.</p>
