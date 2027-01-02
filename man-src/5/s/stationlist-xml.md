---
title: "stationlist.xml(5)"
name: "stationlist-xml"
section: "5"
letter: "s"
url: "/docs/linux/man/5-stationlist-xml/"
description: "stationlist.xml – tvtime station configuration file"
---

<p>stationlist.xml – tvtime station configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>~/.tvtime/stationlist.xml</code></pre><h2>DESCRIPTION</h2>
<p>The <i>stationlist.xml</i> file contains the configuration of channel information for capture cards with tuners. It contains a list of active channels along with their frequencies, renumbering information, and channel name. The <i>stationlist.xml</i> file is updated by <b>tvtime</b> at runtime to store settings across sessions. For this reason, you should not edit this file while <b>tvtime</b> is running, as your changes may be overwritten.</p>
<p>This file is created or updated whenever channel information is changed in <b>tvtime</b>. This is done when renumbering a channel, using the channel scanner, or manually activating or deactivating a specific channel from the list.</p>
<p>Channel settings are saved specific to norm and frequency table.</p>
<p> <br/> &lt;?xml version=&quot;1.0&quot;?&gt; <br/> &lt;!DOCTYPE stationlist PUBLIC &quot;-//tvtime//DTD stationlist 1.0//EN&quot; <br/> &quot;http://tvtime.sourceforge.net/DTD/stationlist.dtd&quot;&gt; <br/> &lt;stationlist xmlns=&quot;http://tvtime.sourceforge.net/DTD/&quot;&gt; <br/> &lt;list norm=&quot;NTSC&quot; frequencies=&quot;US-Cable&quot;&gt; <br/> &lt;station ... /&gt; <br/> ... station list <br/> &lt;/list&gt; <br/> &lt;/stationlist&gt;</p>
<p>That is, each norm/frequency combination will get its own section in the configuration file. The frequencies name is not special, you can have frequencies=&quot;foobar&quot; and running <br/> tvtime -f foobar <br/> will do the right thing. The norm, however, must match the norm being used.</p>
<p>Entries in a list are in the following form:</p>
<p> <br/> &lt;station name=&quot;CNN&quot; active=&quot;1&quot; position=&quot;18&quot; <br/> band=&quot;US Cable&quot; channel=&quot;18&quot;/&gt; <br/> &lt;station name=&quot;DSF&quot; active=&quot;1&quot; position=&quot;12&quot; <br/> band=&quot;VHF E2-E12&quot; channel=&quot;E12&quot;/&gt;</p>

 <h2>STATIONS</h2>
<p>Each station has its own properties that should be set.</p>

<dl> 
<dt><b>name</b></dt> 
<dd>The human-readable name of the current station.  </dd> 
<dt><b>active</b></dt> 
<dd>When set to <i>1</i>, the channel is active. To deactivate the channel, set this value to <i>0</i>.  </dd> 
<dt><b>position</b></dt> 
<dd>This setting specifies the position the channel occupies on the dial. This allows users to arbitrarily map any particular channel to a particular position on the dial.  </dd> 
<dt><b>band</b></dt> 
 
<dt><b>channel</b></dt> 
<dd> <p>The possible bands and channels available in <b>tvtime</b> are:</p>  <table> <tr> <td><b>Band name</b></td> <td><b>Channels provided</b></td> </tr> <tr> <td>US Cable</td> <td>1–99</td> </tr> <tr> <td>US Cable 100</td> <td>100–125</td> </tr> <tr> <td>US Two-Way</td> <td>T7, T8, T9, T10, T11, T12 T13, T14</td> </tr> <tr> <td>US Broadcast</td> <td>2–83</td> </tr> <tr> <td>China Broadcast</td> <td>1–68, A1–A7, B1–B31, C1–C5</td> </tr> <tr> <td>Japan Broadcast</td> <td>1–62</td> </tr> <tr> <td>Japan Cable</td> <td>13–63</td> </tr> <tr> <td>VHF E2-E12</td> <td>E1–E12</td> </tr> <tr> <td>VHF S1-S41</td> <td>S1–S41</td> </tr> <tr> <td>VHF Misc</td> <td>X, Y, Z, Z+1, Z+2</td> </tr> <tr> <td>VHF France</td> <td>K01–K10, KB–KQ, H01–H19</td> </tr> <tr> <td>VHF Russia</td> <td>R1–R12, SR1–SR19</td> </tr> <tr> <td>VHF Australia</td> <td>AS1–AS12, AS5A, AS9A</td> </tr> <tr> <td>VHF Italy</td> <td>A–H, H1, H2</td> </tr> <tr> <td>VHF Ireland</td> <td>I1–I9</td> </tr> <tr> <td>VHF South Africa</td> <td>1–13</td> </tr> <tr> <td>UHF</td> <td>U21–U69</td> </tr> <tr> <td>UHF Australia</td> <td>AU28–AU69</td> </tr> <tr> <td>Australia Optus</td> <td>01–058</td> </tr> </table> <p>Custom channels can be included manually by specifying the frequency in megahertz:</p> <p> <br/> &lt;station name=&quot;2&quot; active=&quot;1&quot; position=&quot;0&quot; <br/> band=&quot;Custom&quot; channel=&quot;55.69MHz&quot;/&gt;</p>  </dd> 
<dt><b>norm</b></dt> 
<dd>A per-channel norm can be specified in the stationlist. This is for stations which receive both PAL and SECAM stations, such that they can choose the colour encoding format per-channel. The only valid values here are either PAL or SECAM.  </dd> 
<dt><b>network</b></dt> 
<dd>Sets the name of the network for the OSD display. In NTSC regions, this is set from the XDS information in the VBI if VBI decoding is enabled.  </dd> 
<dt><b>call</b></dt> 
<dd>Sets the call letters of the network for the OSD display. In NTSC regions, this is set from the XDS information in the VBI if VBI decoding is enabled.  </dd> 
<dt><b>xmltvid</b></dt> 
<dd>Sets the XMLTV channel identifier to associate this channel with if tvtime cannot automatically make the association. For following channel definition in an XMLTV file: <p> <br/> &lt;channel id=&quot;I10119.labs.zap2it.com&quot;&gt; <br/> &lt;display-name&gt;CICA&lt;/display-name&gt; <br/> &lt;display-name&gt;TV Ontario (CICA)&lt;/display-name&gt; <br/> &lt;display-name&gt;Canadian Independent&lt;/display-name&gt; <br/> &lt;/channel&gt;</p> <p>An associated stationlist entry would be:</p> <p> <br/> &lt;station name=&quot;2&quot; active=&quot;1&quot; position=&quot;0&quot; <br/> band=&quot;Custom&quot; channel=&quot;55.69MHz&quot; <br/> xmltvid=&quot;I10119.labs.zap2it.com&quot;/&gt;</p>  </dd>
</dl> <h2>AUTHORS</h2>
<p>Achim Schneider, Billy Biggs.</p>
 <h2>SEE ALSO</h2>
<p><b>tvtime</b>(1), <b>tvtime-command</b>(1), <b>tvtime-scanner</b>(1), <i>tvtime.xml</i>(5).</p>
