---
title: "generic_modbus(8)"
name: "generic_modbus"
section: "8"
letter: "g"
url: "/docs/linux/man/8-generic_modbus/"
description: "generic_modbus – Driver for contact (direct) signal UPS devices connected via modbus remote I/O gateways"
---

<p>generic_modbus – Driver for contact (direct) signal UPS devices connected via modbus remote I/O gateways</p> <h2>SYNOPSIS</h2>
<p>generic_modbus -h</p><p>generic_modbus -a DEVICE_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the specific features of the generic_modbus driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This is a generic modbus driver expected to work with contact (direct) signal UPS devices, connected via modbus RIO (remote I/O) either serial or TCP/IP.</p>
<p>The driver has been tested against PULS UPS (model UB40.241) via MOXA ioLogikR1212 (RS485) and ioLogikE1212 (TCP/IP).</p>
<p>More information about this UPS can be found here:</p>
<p>https://products.pulspower.com/ca/ubc10-241-n1.html</p>
<p>More information about Moxa ioLogik R1212, E1212 can be found here:</p>
<p>https://www.moxa.com/en/products/industrial-edge-connectivity/controllers-and-ios</p>
<p>The PULS UPS UB40.241 supports the following signals:</p>
 <pre>Ready contact      (DO) &lt;--&gt; HB
Buffering contact  (DO) &lt;--&gt; OL | OB
Battery-low        (DO) &lt;--&gt; LB
Replace Battery    (DO) &lt;--&gt; RB
Inhibit            (DI) &lt;--&gt; FSD</pre> <p>Digital port direction (DI/DO) assumes the device perspective</p>
<p>The driver’s concept is to map the UPS states (as defined in NUT) onto UPS contacts' states. The driver has an extended configuration interface implemented using variables defined in ups.conf.</p> <h2>HARDWARE INTERCONNECTION</h2>
<p>The commission of modbus remote I/O server as well as UPS device is carried out following the corresponding instruction manuals. The following figure depicts the anticipated communication path and hardware interconnection:</p>
 <pre>+------+       +----------------+       +------------+       +------------+
| UPSD | &lt;---&gt; | GENERIC_MODBUS | &lt;---&gt; | MODBUS RIO | &lt;---&gt; | UPS DEVICE |
+------+  (1)  +----------------+  (2)  +------------+  (3)  +------------+
   |                   |
   +-------------------+
      HOST CONTROLLER
(1) Unix IPC
(2) RS232 | TCP/IP
(3) contacts</pre> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b><a href="/docs/linux/man/5-ups-conf/">ups.conf</a></b>(5) file:</p> <h3>Generic:</h3>
<p><b>device_mfr</b>=<i>value</i></p>
<p>A string specifying the manufacturer of the UPS device (default UNKNOWN).</p>
<p><b>device_model</b>=<i>value</i></p>
<p>A string specifying the model of the UPS device (default UNKNOWN).</p> <h3>Serial:</h3>
<p><b>ser_baud_rate</b>=<i>value</i></p>
<p>A integer specifying the serial port baud rate (default 9600).</p>
<p><b>ser_data_bit</b>=<i>value</i></p>
<p>A integer specifying the serial port data bit (default 8).</p>
<p><b>ser_parity</b>=<i>value</i></p>
<p>A character specifying the serial port parity (default N).</p>
<p><b>ser_stop_bit</b>=<i>value</i></p>
<p>An integer specifying the serial port stop bit (default 1).</p> <h3>Modbus:</h3>
<p><b>rio_slave_id</b>=<i>value</i></p>
<p>An integer specifying the RIO modbus slave ID (default 1).</p> <h3>States (X = OL, OB, LB, HB, RB, CHRG, DISCHRG, FSD)</h3>
<p><b>&lt;X&gt;_addr</b>=<i>value</i></p>
<p>A number specifying the modbus address for the X state.</p>
<p><b>&lt;X&gt;_regtype</b>=<i>value</i></p>
<p>A number specifying the modbus register type for the X state</p>
<p>Default values:</p>  <pre>1 for X = OL, OB, LB ,HB, RB, CHRG, DISCHRG
0 for X = FSD</pre> <p>Valid values:</p>  <pre>0:COIL, 1:INPUT_B, 2:INPUT_R, 3:HOLDING</pre> <p><b>&lt;X&gt;_noro</b>=<i>value</i></p>
<p>A number specifying the contact configuration for the X state (default 1).</p>
<p>Valid values:</p>  <pre>0:NC, 1:NO</pre> 
<p><br/>
<b>Note</b>
<br/>
NO stands for normally open and NC for normally closed contact</p> <h3>Shutdown</h3>
<p><b>FSD_pulse_duration</b>=<i>value</i></p>
<p>A number specifying the duration in ms for the inhibit pulse. If it’s not defined, signal has only one transition depending on FSD_noro configuration.</p><p>Examples for FSD signal configuration:</p>  <pre>FSD_noro = 1
FSD_pulse_duration = 150
                     +-----+
                     |     |
inhibit pulse  &gt;-----+     +------------------&gt;
                      &lt;---&gt;
                      150ms
FSD_noro = 0
inhibit pulse  &gt;-----+
                     |
                     +------------------------&gt;</pre> <h2>CONFIGURATION</h2>
<p>Here is an example of generic_modbus driver configuration in <b>ups.conf</b> file:</p>
 <pre>[generic_modbus]
  driver = generic_modbus
  port = /dev/ttyUSB0
  desc = &quot;generic ups driver&quot;
  # device info
  device_mfr = &quot;PULS&quot;
  device_model = &quot;UB40.241&quot;
  # serial settings
  ser_baud_rate = 9600
  ser_parity = N
  ser_data_bit = 8
  ser_stop_bit = 1
  # modbus slave id
  rio_slave_id = 5
  # UPS signal state attributes
  OB_addr = 0x0
  OB_regtype = 1
  OB_noro = 0
  LB_addr = 0x1
  LB_regtype = 1
  HB_addr = 0x2
  HB_regtype = 1
  RB_addr = 0x3
  RB_regtype = 1
  FSD_addr = 0x0
  FSD_regtype = 0
  FSD_pulse_duration = 150</pre> <h2>INSTANT COMMANDS</h2>
<p>This driver support the following instant commands:</p>
<p>load.off</p>
<p>executes &quot;instant poweroff&quot;</p> <h2>INSTALLATION</h2>
<p>This driver may be not built by default. You can build it by installing libmodbus and running configure --with-modbus=yes.</p>
<p>You also need to give proper permissions on the local serial device file (/dev/ttyUSB0 for example) to allow the run-time NUT driver user account to access it.</p> <h2>OTHER NOTES</h2>
<p>The generic_modbus driver intends to support generic UPS devices with contact signals through modbus TCP/RTU gateways (also known as RIO — remote I/Os). The data and signal path looks like this:</p>
 <pre>[UPSD] &lt;--- IPC ---&gt; [GENERIC_UPS] &lt;--- modbus TCP/RTU ---&gt; MODBUS-RIO &lt;--- contacts ---&gt; [UPS DEVICE]</pre> <p>On the other hand, you can setup any kind of modbus server, and configure the generic_modbus driver to connect and read or write specific registers. Your application / modbus server could then drive NUT statuses (e.g. OL, OB, HB etc) by writing over those registers.</p> <h2>KNOWN ISSUES</h2> <h3>Using host names for UPS NMC</h3>
<p>An UPS network management card may be assigned a fixed/static IP address or a dynamic one (e.g. by DHCP) in your network. Due to this, you may want or have to use a dynamic naming service to access the UPS. Note that this may become a problem specifically during large outages and shutdowns, when your DHCP/DNS server might already go down while the driver needs to resolve the name involved (especially during late-shutdown hooks, when a new instance of the driver program might start just to tell the UPS to power off or to power-cycle).</p>
<p>It may be wise to ensure your OS name service client can cache the UPS name sufficiently long, or to use fixed IP addressing (and an entry in /etc/hosts for good measure, so you only have one spot to eventually re-configure this).</p> <h2>AUTHOR</h2>
<p>Dimitris Economou &lt;dimitris.s.economou@gmail.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8), <b><a href="/docs/linux/man/5-ups-conf/">ups.conf</a></b>(5)</p> <h3>Internet resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•libmodbus home page: http://libmodbus.org</p>
