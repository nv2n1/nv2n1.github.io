---

title: "zvbi-atsc-cc(1)"
name: "zvbi-atsc-cc"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zvbi-atsc-cc/"
description: "zvbi-atsc-cc – ATSC Closed Caption decoder"
---

<p>zvbi-atsc-cc – ATSC Closed Caption decoder</p> <h2>SYNOPSIS</h2>
<pre><code>zvbi-atsc-cc [ options ] [-n] station name</code></pre><h2>DESCRIPTION</h2>
<p><b>zvbi-atsc-cc</b> captures ATSC TV transmissions using a Linux DVB device and decodes the enclosed Closed Caption data. It can record both NTSC caption (EIA 608-B) and DTVCC caption (CEA 708-C).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b> <b>-h</b> <b>--help</b> <b>--usage</b></dt> 
<dd>Print a short usage message.</dd> 
<dt><b>-q</b> <b>--quiet</b></dt> 
<dd>Suppress all progress and error messages.</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Increase verbosity.</dd>
</dl> <h3>Device options</h3>
<dl> 
<dt><b>-a</b> number</dt> 
 
<dt><b>--adapter-num</b> number</dt> 
<dd>Select a different DVB device to capture the signal (/dev/dvb/adapterN). The default is adapter 0.</dd> 
<dt><b>-i</b> number</dt> 
 
<dt><b>--frontend-id</b> number</dt> 
<dd>Select a different frontend on the DVB device (/dev/dvb/adapterN/frontendM). Most devices have only one frontend. The default is frontend 0.</dd> 
<dt><b>-d</b> number</dt> 
 
<dt><b>--demux-id</b> number</dt> 
<dd>Select a different demultiplexer on the DVB device (/dev/dvb/adapterN/demuxM). Most devices have only one demultiplexer. The default is demultiplexer 0.</dd> 
<dt><b>-r</b> number</dt> 
 
<dt><b>--dvr-id</b> number</dt> 
<dd>Select a different DVR interface on the DVB device (/dev/dvb/adapterN/dvrM). Most devices have only one DVR interface. The default is DVR interface 0.</dd> 
<dt><b>-T</b></dt> 
 
<dt><b>--ts</b></dt> 
<dd>Decode an MPEG-2 Transport Stream on standard input instead of opening a DVB device. This option is mainly intended for debugging.</dd> 
 
<dd>Since Transport Streams can contain multiple programs you must still specify one or more station names, which <b>zvbi-atsc-cc</b> will look up in a channel configuration file to determine the Program ID of the video elementary stream or streams it should extract. You should also add the <b>--atsc</b> option to clarify that this is an ATSC TS and the program should expect an <b>azap</b> channel configuration file, which is otherwise inferred from the DVB device capabilities.</dd>
</dl> <h3>Tuning options</h3>
<dl> 
<dt><b>-e</b> file name</dt> 
 
<dt><b>--channel-conf</b> file name</dt> 
<dd>To tune in a TV station <b>zvbi-atsc-cc</b> needs a channel configuration file. We use the config file of the <b>azap</b> tuning tool from the linuxtv-dvb-apps package. You can create it with the <b>scan</b> tool from the same package.</dd> 
 
<dd>The azap channel configuration file is a text file which lists one station per line. Each line contains six fields separated by a colon: The station name, the transponder frequency in Hz, the modulation used (8VSB, 16VSB, QAM_64, QAM_256), the video stream PID, the audio stream PID, and the service ID. Empty lines and lines starting with a number sign will be ignored.</dd> 
 
<dd>This option selects a different channel configuration file. The default is <pre><i>$HOME/.azap/channels.conf</i></pre> </dd> 
<dt><b>-L</b> <b>--list</b></dt> 
<dd>List all stations in the channel configuration file and their transponder frequency.</dd> 
<dt><b>-n</b> station name</dt> 
 
<dt><b>--station</b> station name</dt> 
<dd>The station to tune in. Usually the <b>-n</b> can be omitted.</dd> 
 
<dd><b>zvbi-atsc-cc</b> can record caption from multiple stations at once if they share a transponder frequency. Just specify multiple station names on the command line to enable this.</dd>
</dl> <h3>Caption options</h3>
<p>With the caption and XDS options you specify which data <b>zvbi-atsc-cc</b> should extract. If multiple station names are given these options apply to the succeeding station name. You must specify at least one of these options for each station.</p>
<dl> 
<dt><b>-c</b> <b>--cc</b></dt> 
<dd>Print any received caption on standard output.</dd> 
<dt><b>-C</b> file name</dt> 
 
<dt><b>--cc-file</b> file name</dt> 
<dd>Append any received caption to the specified file.</dd> 
<dt><b>-l</b> number</dt> 
 
<dt><b>--channel</b> number</dt> 
<dd>Print NTSC Closed Caption channel 1, 2, 3 or 4 on standard output.</dd> 
<dt><b>-1</b> ... <b>-4</b> file name</dt> 
 
<dt><b>--cc1-file</b> ... <b>--cc4-file</b> file name</dt> 
<dd>Filter out NTSC Closed Caption channel CC1 ... CC4 and append the text to the specified file. CC1 is the primary, CC3 the secondary caption service. If both services are transmitted CC1 usually carries English, CC3 Spanish caption.</dd> 
<dt><b>-5</b> ... <b>-8</b> file name</dt> 
 
<dt><b>--t1-file</b> ... <b>--t4-file</b> file name</dt> 
<dd>Filter out NTSC Text service T1 ... T4 and append the text to the specified file.</dd> 
<dt><b>-9</b> ... <b>-0</b> file name</dt> 
 
<dt><b>--s1-file</b> ... <b>--s2-file</b> file name</dt> 
<dd>Filter out DTVCC service 1 or 2 and append the text to the specified file. Service 1 is the primary, service 2 the secondary caption service. If both services are transmitted service 1 usually carries English, service 2 Spanish caption.</dd> 
 
<dd>Digital TV stations are supposed to transmit language codes and other information about the available caption services but these are not presently evaluated. <b>zvbi-atsc-cc</b> filters out text which does not appear to be caption, such as tickers or vertically printed text.</dd> 
<dt><b>-b</b> <b>--no-webtv</b></dt> 
<dd>Do not print WebTV links.</dd> 
<dt><b>-m</b> <b>--timestamps</b></dt> 
<dd>Prepend timestamps YYYYMMDDHHMMSS to caption lines. This is the system time in the UTC timezone when the text was captured, specifically the Carriage Return or Pop-On code responsible for printing the line.</dd> 
<dt><b>-S</b> <b>--stream-time</b></dt> 
 
<dt><b>-S</b>date <b>--stream-time</b>=date</dt> 
<dd>Prepend timestamps YYYYMMDDHHMMSS to caption lines generated from the timestamps transmitted in the video stream. If date is given, also in the format YYYYMMDDHHMMSS, it will be added to the timestamps, otherwise the counter starts at 0001-01-01 00:00:00.</dd> 
<dt><b>-s</b> <b>--sentences</b></dt> 
<dd>Print caption one sentence at a time.</dd> 
<dt><b>-j</b> type</dt> 
 
<dt><b>--format</b> type</dt> 
<dd>When type is &quot;plain&quot; <b>zvbi-atsc-cc</b> prints caption and XDS text without any markup. When type is &quot;vt100&quot; it faithfully reproduces the caption foreground and background color, italic and underline attributes by inserting VT.100 terminal control codes. With type &quot;ntsc-cc&quot; it mimics the output of the <b>ntsc-cc</b> and <b>zvbi-ntsc-cc</b> tool. The default is &quot;ntsc-cc&quot;.</dd> 
 
<dd><b>zvbi-atsc-cc supports all Closed Caption character sets and</b> converts to the encoding of the current locale, usually UTF-8.</dd> 
<dt><b>-p</b> <b>--plain</b></dt> 
<dd>Same as <b>-j plain</b></dd>
</dl> <h3>XDS options</h3>
<dl> 
<dt><b>-x</b> <b>--xds</b></dt> 
<dd>Print all received XDS data on standard output.</dd> 
<dt><b>-X</b> file name</dt> 
 
<dt><b>--xds-file</b> file name</dt> 
<dd>Filter out eXtended Data Service data (station name, program name, program rating etc.) and append it as text to the specified file.</dd> 
<dt><b>-f</b> type[,type]*</dt> 
 
<dt><b>--filter</b> type[,type]*</dt> 
<dd>Filter out specific XDS information: all, call (station call sign), desc (program synopsis), length, network, rating, time, timecode, timezone, title. Multiple <b>-f</b> options accumulate. The default is &quot;all&quot;.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>zvbi-atsc-cc -c NJN-HD</pre>
<pre>zvbi-atsc-cc --cc1-file wnyw.txt WNYW-DT --cc1-file wwor.txt WWOR-DT</pre>
<pre>(NJN-HD, WNYW-DT and WWOR-DT are TV stations in New York. WNYW-DT
and WWOR-DT can be captured simultaneously because they share a
transponder frequency.)</pre>
<pre>zvbi-atsc-cc --atsc --ts -c CNN &lt; recorded-from-cnn.ts</pre> <h2>FILES</h2>
<p><i>$HOME/.azap/channels.conf</i></p> <h2>SEE ALSO</h2>
<p>zvbi-ntsc-cc, azap</p>
<p>http://zapping.sourceforge.net</p> <h2>AUTHORS</h2>
<p>Michael H. Schimek (mschimek AT users.sourceforge.net) <br/> timecop@japan.co.jp <br/> Mike Baker <br/> Mark K. Kim</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
