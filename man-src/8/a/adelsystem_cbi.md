---
title: "adelsystem_cbi(8)"
name: "adelsystem_cbi"
section: "8"
letter: "a"
url: "/docs/linux/man/8-adelsystem_cbi/"
description: "adelsystem_cbi – Driver for the ADELSYSTEM CB/CBI DC-UPS"
---

<p>adelsystem_cbi – Driver for the ADELSYSTEM CB/CBI DC-UPS</p> <h2>SYNOPSIS</h2>
<p>adelsystem_cbi -h</p><p>adelsystem_cbi -a DEVICE_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the specific features of the adelsystem_cbi driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This is the driver for the adelsystem cb/cbi dc-ups devices.</p>
<p>The driver has been tested against CBI2801224A, all in one 12/24Vdc DC-UPS.</p>
<p>More information about this UPS can be found here:</p>
<p>https://www.adelsystem.com/en/products/dc-ups-/</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b><a href="/docs/linux/man/5-ups-conf/">ups.conf</a></b>(5) file:</p> <h3>Serial:</h3>
<p><b>ser_baud_rate</b>=<i>value</i></p>
<p>A integer specifying the serial port baud rate (default 9600).</p>
<p><b>ser_data_bit</b>=<i>value</i></p>
<p>A integer specifying the serial port data bit (default 8).</p>
<p><b>ser_parity</b>=<i>value</i></p>
<p>A character specifying the serial port parity (default N).</p>
<p><b>ser_stop_bit</b>=<i>value</i></p>
<p>An integer specifying the serial port stop bit (default 1).</p> <h3>Modbus:</h3>
<p><b>dev_slave_id</b>=<i>value</i></p>
<p>An integer specifying the device modbus slave ID (default 1).</p> <h2>CONFIGURATION</h2>
<p>Here is an example of adelsystem_cbi driver configuration in <b>ups.conf</b> file:</p>
 <pre>[adelsystem_cbi]
  driver = adelsystem_cbi
  port = /dev/ttyUSB0
  desc = &quot;adelsystem cb/cbi ups driver&quot;
  # serial settings
  ser_baud_rate = 9600
  ser_parity = N
  ser_data_bit = 8
  ser_stop_bit = 1
  # modbus slave id
  dev_slave_id = 5</pre> <h2>INSTANT COMMANDS</h2>
<p>This driver support the following instant commands:</p>
<p>load.off</p>
<p>executes &quot;instant poweroff&quot;</p> <h2>INSTALLATION</h2>
<p>This driver may be not built by default. You can build it by installing libmodbus and running configure --with-modbus=yes.</p>
<p>You also need to give proper permissions on the local serial device file (/dev/ttyUSB0 for example) to allow the run-time NUT driver user account to access it.</p> <h2>AUTHOR</h2>
<p>Dimitris Economou &lt;dimitris.s.economou@gmail.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8), <b><a href="/docs/linux/man/5-ups-conf/">ups.conf</a></b>(5)</p> <h3>Internet resources:</h3>
<p>•The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>

<p>•libmodbus home page: http://libmodbus.org</p>
