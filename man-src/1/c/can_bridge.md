---
title: "can_bridge(1)"
name: "can_bridge"
section: "1"
letter: "c"
url: "/docs/linux/man/1-can_bridge/"
description: "can_bridge – bridge two CAN buses"
---

<p>can_bridge – bridge two CAN buses</p> <h2>DESCRIPTION</h2>
<p>usage: can_bridge [-h] [--bus1-channel CHANNEL]</p>
<dl> 
 
<dd>[--bus1-interface INTERFACE] [--bus1-bitrate BITRATE] [--bus1-fd] [--bus1-data-bitrate DATA_BITRATE] [--bus1-timing TIMING_ARG [TIMING_ARG ...]] [--bus1-bus-kwargs BUS_KWARG [BUS_KWARG ...]] [--bus2-channel CHANNEL] [--bus2-interface INTERFACE] [--bus2-bitrate BITRATE] [--bus2-fd] [--bus2-data-bitrate DATA_BITRATE] [--bus2-timing TIMING_ARG [TIMING_ARG ...]] [--bus2-bus-kwargs BUS_KWARG [BUS_KWARG ...]]</dd>
</dl>
<p>Bridge two CAN buses. Both can buses will be connected so that messages from bus1 will be sent on bus2 and messages from bus2 will be sent to bus1.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>Bus 1 arguments:</h3>
<dl> 
<dt><b>--bus1-channel</b> CHANNEL</dt> 
<dd>Most backend interfaces require some sort of channel. For example with the serial interface the channel might be a rfcomm device: &quot;/dev/rfcomm0&quot;. With the socketcan interface valid channel examples include: &quot;can0&quot;, &quot;vcan0&quot;.</dd> 
<dt><b>--bus1-interface</b> {canalystii,cantact,etas,gs_usb,iscan,ixxat,kvaser,neousys,neovi,nican,nixnet,pcan,robotell,seeedstudio,serial,slcan,socketcan,socketcand,systec,udp_multicast,usb2can,vector,virtual}</dt> 
<dd>Specify the backend CAN interface to use. If left blank, fall back to reading from configuration files.</dd> 
<dt><b>--bus1-bitrate</b> BITRATE</dt> 
<dd>Bitrate to use for the CAN bus.</dd> 
<dt><b>--bus1-fd</b></dt> 
<dd>Activate CAN-FD support</dd> 
<dt><b>--bus1-data-bitrate</b> DATA_BITRATE</dt> 
<dd>Bitrate to use for the data phase in case of CAN-FD.</dd> 
<dt><b>--bus1-timing</b> TIMING_ARG [TIMING_ARG ...]</dt> 
<dd>Configure bit rate and bit timing. For example, use `--timing f_clock=8_000_000 tseg1=5 tseg2=2 sjw=2 brp=2 nof_samples=1` for classical CAN or `--timing f_clock=80_000_000 nom_tseg1=119 nom_tseg2=40 nom_sjw=40 nom_brp=1 data_tseg1=29 data_tseg2=10 data_sjw=10 data_brp=1` for CAN FD. Check the pythoncan documentation to verify whether your CAN interface supports the `timing` argument.</dd> 
<dt><b>--bus1-bus-kwargs</b> BUS_KWARG [BUS_KWARG ...]</dt> 
<dd>Pass keyword arguments down to the instantiation of the bus class. For example, `-i vector <b>-c</b> 1 <b>--buskwargs</b> app_name=MyCanApp serial=1234` is equivalent to opening the bus with `can.Bus('vector', channel=1, app_name='MyCanApp', serial=1234)</dd>
</dl> <h3>Bus 2 arguments:</h3>
<dl> 
<dt><b>--bus2-channel</b> CHANNEL</dt> 
<dd>Most backend interfaces require some sort of channel. For example with the serial interface the channel might be a rfcomm device: &quot;/dev/rfcomm0&quot;. With the socketcan interface valid channel examples include: &quot;can0&quot;, &quot;vcan0&quot;.</dd> 
<dt><b>--bus2-interface</b> {canalystii,cantact,etas,gs_usb,iscan,ixxat,kvaser,neousys,neovi,nican,nixnet,pcan,robotell,seeedstudio,serial,slcan,socketcan,socketcand,systec,udp_multicast,usb2can,vector,virtual}</dt> 
<dd>Specify the backend CAN interface to use. If left blank, fall back to reading from configuration files.</dd> 
<dt><b>--bus2-bitrate</b> BITRATE</dt> 
<dd>Bitrate to use for the CAN bus.</dd> 
<dt><b>--bus2-fd</b></dt> 
<dd>Activate CAN-FD support</dd> 
<dt><b>--bus2-data-bitrate</b> DATA_BITRATE</dt> 
<dd>Bitrate to use for the data phase in case of CAN-FD.</dd> 
<dt><b>--bus2-timing</b> TIMING_ARG [TIMING_ARG ...]</dt> 
<dd>Configure bit rate and bit timing. For example, use `--timing f_clock=8_000_000 tseg1=5 tseg2=2 sjw=2 brp=2 nof_samples=1` for classical CAN or `--timing f_clock=80_000_000 nom_tseg1=119 nom_tseg2=40 nom_sjw=40 nom_brp=1 data_tseg1=29 data_tseg2=10 data_sjw=10 data_brp=1` for CAN FD. Check the pythoncan documentation to verify whether your CAN interface supports the `timing` argument.</dd> 
<dt><b>--bus2-bus-kwargs</b> BUS_KWARG [BUS_KWARG ...]</dt> 
<dd>Pass keyword arguments down to the instantiation of the bus class. For example, `-i vector <b>-c</b> 1 <b>--buskwargs</b> app_name=MyCanApp serial=1234` is equivalent to opening the bus with `can.Bus('vector', channel=1, app_name='MyCanApp', serial=1234)</dd>
</dl>
