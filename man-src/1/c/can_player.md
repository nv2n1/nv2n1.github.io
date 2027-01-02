---
title: "can_player(1)"
name: "can_player"
section: "1"
letter: "c"
url: "/docs/linux/man/1-can_player/"
description: "can_player – replay CAN traffic"
---

<p>can_player – replay CAN traffic</p> <h2>DESCRIPTION</h2>
<p>usage: can_player [-h] [-f LOG_FILE] [-v] [--ignore-timestamps]</p>
<dl> 
 
<dd>[--error-frames] [-g GAP] [-s SKIP] [-c CHANNEL] [-i INTERFACE] [-b BITRATE] [--fd] [--data-bitrate DATA_BITRATE] [--timing TIMING_ARG [TIMING_ARG ...]] [--bus-kwargs BUS_KWARG [BUS_KWARG ...]] input-file ...</dd>
</dl>
<p>Replay CAN traffic.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>Player arguments:</h3>
<dl> 
<dt><b>-f</b>, <b>--file_name</b> LOG_FILE</dt> 
<dd>Path and base log filename, for supported types see can.LogReader.</dd> 
<dt><b>-v</b></dt> 
<dd>Also print can frames to stdout. You can add several of these to enable debugging</dd> 
<dt><b>--ignore-timestamps</b></dt> 
<dd>Ignore timestamps (send all frames immediately with minimum gap between frames)</dd> 
<dt><b>--error-frames</b></dt> 
<dd>Also send error frames to the interface.</dd> 
<dt><b>-g</b>, <b>--gap</b> GAP</dt> 
<dd>&lt;s&gt; minimum time between replayed frames</dd> 
<dt><b>-s</b>, <b>--skip</b> SKIP</dt> 
<dd>&lt;s&gt; skip gaps greater than 's' seconds</dd> 
<dt>input-file</dt> 
<dd>The file to replay. For supported types see can.LogReader.</dd> 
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
<dt><b>--bus-kwargs</b> BUS_KWARG [BUS_KWARG ...]</dt> 
<dd>Pass keyword arguments down to the instantiation of the bus class. For example, `-i vector <b>-c</b> 1 <b>--buskwargs</b> app_name=MyCanApp serial=1234` is equivalent to opening the bus with `can.Bus('vector', channel=1, app_name='MyCanApp', serial=1234)</dd>
</dl>
