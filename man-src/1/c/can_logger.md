---
title: "can_logger(1)"
name: "can_logger"
section: "1"
letter: "c"
url: "/docs/linux/man/1-can_logger/"
description: "can_logger – log CAN traffic, printing messages to stdout or to a given file"
---

<p>can_logger – log CAN traffic, printing messages to stdout or to a given file</p> <h2>DESCRIPTION</h2>
<p>usage: can_logger [-h] [-f LOG_FILE] [-a] [-s FILE_SIZE] [-v] [--active |</p>
<dl> 
 
<dd><b>--passive]</b> [-c CHANNEL] [-i INTERFACE] [-b BITRATE] [--fd] [--data-bitrate DATA_BITRATE] [--timing TIMING_ARG [TIMING_ARG ...]] [--filter {&lt;can_id&gt;:&lt;can_mask&gt;,&lt;can_id&gt;~&lt;can_mask&gt;} [{&lt;can_id&gt;:&lt;can_mask&gt;,&lt;can_id&gt;~&lt;can_mask&gt;} ...]] [--bus-kwargs BUS_KWARG [BUS_KWARG ...]] ...</dd>
</dl>
<p>Log CAN traffic, printing messages to stdout or to a given file.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>logger arguments:</h3>
<dl> 
<dt><b>-f</b>, <b>--file_name</b> LOG_FILE</dt> 
<dd>Path and base log filename, for supported types see can.Logger.</dd> 
<dt><b>-a</b>, <b>--append</b></dt> 
<dd>Append to the log file if it already exists.</dd> 
<dt><b>-s</b>, <b>--file_size</b> FILE_SIZE</dt> 
<dd>Maximum file size in bytes. Rotate log file when size threshold is reached. (The resulting file sizes will be consistent, but are not guaranteed to be exactly what is specified here due to the rollover conditions being logger implementation specific.)</dd> 
<dt><b>-v</b></dt> 
<dd>How much information do you want to see at the command line? You can add several of these e.g., <b>-vv</b> is DEBUG</dd> 
<dt><b>--active</b></dt> 
<dd>Start the bus as active, this is applied by default.</dd> 
<dt><b>--passive</b></dt> 
<dd>Start the bus as passive.</dd> 
<dt>extra_args</dt> 
<dd>The remaining arguments will be used for logger/player initialisation. For example, `can_logger <b>-i</b> virtual <b>-c</b> test <b>-f</b> logfile.blf <b>--compression-level</b>=<i>9</i>` passes the keyword argument `compression_level=9` to the BlfWriter.</dd>
</dl> <h3>bus arguments:</h3>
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
<dt><b>--timing</b> TIMING_ARG [TIMING_ARG ...]</dt> 
<dd>Configure bit rate and bit timing. For example, use `--timing f_clock=8_000_000 tseg1=5 tseg2=2 sjw=2 brp=2 nof_samples=1` for classical CAN or `--timing f_clock=80_000_000 nom_tseg1=119 nom_tseg2=40 nom_sjw=40 nom_brp=1 data_tseg1=29 data_tseg2=10 data_sjw=10 data_brp=1` for CAN FD. Check the pythoncan documentation to verify whether your CAN interface supports the `timing` argument.</dd> 
<dt><b>--filter</b> {&lt;can_id&gt;:&lt;can_mask&gt;,&lt;can_id&gt;~&lt;can_mask&gt;} [{&lt;can_id&gt;:&lt;can_mask&gt;,&lt;can_id&gt;~&lt;can_mask&gt;} ...]</dt> 
<dd>R|Space separated CAN filters for the given CAN interface: &lt;can_id&gt;:&lt;can_mask&gt; (matches when &lt;received_can_id&gt; &amp; mask == can_id &amp; mask) &lt;can_id&gt;~&lt;can_mask&gt; (matches when &lt;received_can_id&gt; &amp; mask != can_id &amp; mask) Fx to show only frames with ID 0x100 to 0x103 and 0x200 to 0x20F: python3 <b>-m</b> can.viewer <b>--filter</b> 100:7FC 200:7F0 Note that the ID and mask are always interpreted as hex values</dd> 
<dt><b>--bus-kwargs</b> BUS_KWARG [BUS_KWARG ...]</dt> 
<dd>Pass keyword arguments down to the instantiation of the bus class. For example, `-i vector <b>-c</b> 1 <b>--buskwargs</b> app_name=MyCanApp serial=1234` is equivalent to opening the bus with `can.Bus('vector', channel=1, app_name='MyCanApp', serial=1234)</dd>
</dl>
