---
title: "can_viewer(1)"
name: "can_viewer"
section: "1"
letter: "c"
url: "/docs/linux/man/1-can_viewer/"
description: "can_viewer – interactive terminal viewer for live CAN bus traffic"
---

<p>can_viewer – interactive terminal viewer for live CAN bus traffic</p> <h2>SYNOPSIS</h2>
<pre><code>python3 -m can.viewer [-c CHANNEL]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>[-i INTERFACE]</dt> 
<dd>[-b BITRATE] [--fd] [--data-bitrate DATA_BITRATE] [--timing ('TIMING_ARG',)] [--filter ('{&lt;can_id&gt;:&lt;can_mask&gt;,&lt;can_id&gt;~&lt;can_mask&gt;}',)] [--bus-kwargs ('BUS_KWARG',)] [-h] [--version] [-d ('{&lt;id&gt;:&lt;format&gt;,&lt;id&gt;:&lt;format&gt;:&lt;scaling1&gt;:...:&lt;scalingN&gt;,file.txt}',)] [-v]</dd>
</dl>
<p>A simple CAN viewer terminal application written in Python</p> <h3>Bus arguments:</h3>
<dl> 
<dt><b>-c</b>, <b>--channel</b> CHANNEL</dt> 
<dd>Most backend interfaces require some sort of channel. For example with the serial interface the channel might be a rfcomm device: &quot;/dev/rfcomm0&quot;. With the socketcan interface valid channel examples include: &quot;can0&quot;, &quot;vcan0&quot;.</dd> 
<dt><b>-i</b>, <b>--interface</b> {canalystii,cantact,etas,gs_usb,iscan,ixxat,kvaser,neousys,neovi,nican,nixnet,pcan,robotell,seeedstudio,serial,slcan,socketcan,socketcand,systec,udp_multicast,usb2can,vector,virtual}</dt> 
<dd>Specify the backend CAN interface to use. If left blank, fall back to reading from configuration files.</dd> 
<dt><b>-b</b>, <b>--bitrate</b> BITRATE</dt> 
<dd>Bitrate to use for the CAN bus.</dd> 
<dt><b>--fd</b></dt> 
<dd>Activate CAN-FD support</dd> 
<dt><b>--data-bitrate</b> DATA_BITRATE</dt> 
<dd>Bitrate to use for the data phase in case of CAN-FD.</dd> 
<dt><b>--timing</b> ('TIMING_ARG',)</dt> 
<dd>Configure bit rate and bit timing. For example, use `--timing f_clock=8_000_000 tseg1=5 tseg2=2 sjw=2 brp=2 nof_samples=1` for classical CAN or `--timing f_clock=80_000_000 nom_tseg1=119 nom_tseg2=40 nom_sjw=40 nom_brp=1 data_tseg1=29 data_tseg2=10 data_sjw=10 data_brp=1` for CAN FD. Check the pythoncan documentation to verify whether your CAN interface supports the `timing` argument.</dd> 
<dt><b>--filter</b> ('{&lt;can_id&gt;:&lt;can_mask&gt;,&lt;can_id&gt;~&lt;can_mask&gt;}',)</dt> 
<dd>Space separated CAN filters for the given CAN interface:</dd> 
<dt>&lt;can_id&gt;:&lt;can_mask&gt; (matches when &lt;received_can_id&gt; &amp; mask == can_id &amp; mask)</dt> 
<dd>&lt;can_id&gt;~&lt;can_mask&gt; (matches when &lt;received_can_id&gt; &amp; mask != can_id &amp; mask)</dd> 
<dt>Fx to show only frames with ID 0x100 to 0x103 and 0x200 to 0x20F:</dt> 
<dd>python3 <b>-m</b> can.viewer <b>--filter</b> 100:7FC 200:7F0</dd>
<dd>Note that the ID and mask are always interpreted as hex values</dd></dl>
<dl> 
<dt><b>--bus-kwargs</b> ('BUS_KWARG',)</dt> 
<dd>Pass keyword arguments down to the instantiation of the bus class. For example, `-i vector <b>-c</b> 1 <b>--buskwargs</b> app_name=MyCanApp serial=1234` is equivalent to opening the bus with `can.Bus('vector', channel=1, app_name='MyCanApp', serial=1234)</dd>
</dl> <h3>Optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit</dd> 
<dt><b>-d</b>, <b>--decode</b> ('{&lt;id&gt;:&lt;format&gt;,&lt;id&gt;:&lt;format&gt;:&lt;scaling1&gt;:...:&lt;scalingN&gt;,file.txt}',)</dt> 
<dd>Specify how to convert the raw bytes into real values. The ID of the frame is given as the first argument and the format as the second. The Python struct package is used to unpack the received data where the format characters have the following meaning:</dd> 
<dt>&lt; = little-endian, &gt; = big-endian</dt> 
<dd>x = pad byte c = char ? = bool b = int8_t, B = uint8_t h = int16, H = uint16 l = int32_t, L = uint32_t q = int64_t, Q = uint64_t f = float (32-bits), d = double (64-bits)</dd> 
<dt>Fx to convert six bytes with ID 0x100 into uint8_t, uint16 and uint32_t:</dt> 
<dd>$ python3 <b>-m</b> can.viewer <b>-d</b> &quot;100:&lt;BHL&quot;</dd> 
<dt>Note that the IDs are always interpreted as hex values.</dt> 
<dd>An optional conversion from integers to real units can be given as additional arguments. In order to convert from raw integer values the values are divided with the corresponding scaling value, similarly the values are multiplied by the scaling value in order to convert from real units to raw integer values. Fx lets say the uint8_t needs no conversion, but the uint16 and the uint32_t needs to be divided by 10 and 100 respectively:</dd>
<dd>$ python3 -m can.viewer -d &quot;101:&lt;BHL:1:10.0:100.0&quot;</dd></dl>
<dl> 
<dt>Be aware that integer division is performed if the scaling value is an integer.</dt> 
<dd>Multiple arguments are separated by spaces:</dd>
<dd>$ python3 -m can.viewer -d &quot;100:&lt;BHL&quot; &quot;101:&lt;BHL:1:10.0:100.0&quot;</dd></dl>
<dl> 
<dt>Alternatively a file containing the conversion strings separated by new lines</dt> 
<dd>can be given as input:</dd>
<dd>$ cat file.txt</dd></dl>
<dl> 
<dt>100:&lt;BHL</dt> 
<dd>101:&lt;BHL:1:10.0:100.0</dd>
<dd>$ python3 -m can.viewer -d file.txt</dd></dl>
<dl> 
<dt><b>-v</b></dt> 
<dd>How much information do you want to see at the command line? You can add several of these e.g., <b>-vv</b> is DEBUG</dd>
</dl> <h3>Shortcuts:</h3>
<p>+---------+-------------------------------+</p>
<dl> 
<dt>|</dt> 
<dd>Key | Description |</dd>
</dl>
<p>+---------+-------------------------------+</p>
<dl> 
<dt>| ESQ/q</dt> 
<dd>| Exit the viewer |</dd> 
<dt>| c</dt> 
<dd>| Clear the stored frames |</dd> 
<dt>| s</dt> 
<dd>| Sort the stored frames |</dd> 
<dt>| h</dt> 
<dd>| Toggle highlight byte changes |</dd> 
<dt>| SPACE</dt> 
<dd>| Pause the viewer |</dd> 
<dt>| UP/DOWN | Scroll the viewer</dt> 
<dd>|</dd>
</dl>
<p>+---------+-------------------------------+</p>
