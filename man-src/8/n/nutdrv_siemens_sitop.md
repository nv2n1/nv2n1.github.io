---
title: "nutdrv_siemens_sitop(8)"
name: "nutdrv_siemens_sitop"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nutdrv_siemens_sitop/"
description: "nutdrv_siemens_sitop – Driver for the Siemens SITOP UPS500 series UPS"
---

<p>nutdrv_siemens_sitop – Driver for the Siemens SITOP UPS500 series UPS</p> <h2>SYNOPSIS</h2>
<p>nutdrv_siemens_sitop -h</p><p>nutdrv_siemens_sitop -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the nutdrv_siemens_sitop driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p><b>nutdrv_siemens_sitop</b> supports Siemens UPS models from the SITOP UPS500 series. Some models have a serial port, others have a USB port. The models with USB port actually contain a serial-over-USB chip, so as far as this driver is concerned, all models are serial models. This driver should work with all models in the SITOP UPS500 series, as long as your kernel has support for the serial port device (see section <b>USB driver</b> below).</p>

<p><br/>
<b>Note</b></p><p>This driver has only been tested with the SITOP UPS500S-2.5 with USB port (Siemens product number 6EP1933-2EC41).</p>
 <h2>DEVICE SETTINGS</h2>
<p>The UPS is configured via DIP-switches. For correct functioning in combination with NUT, set the DIP-switches to the following:</p>
<p><b>switch 1-4</b></p>
<p>Choose whatever suits your situation. Any combination will work with NUT.</p>
<p><b>switch 5</b> (⇒ / t)</p>
<p>Set to OFF (t). This ensures that the UPS will not cut power unless NUT tells it to do so (or unless the batteries are exhausted).</p>
<p><b>switch 6-10</b> (delay)</p>
<p>Set to OFF (minimum delay). Setting a higher delay will actually also work, but any command from NUT will be delayed as well before being executed by the UPS. With the minimum setting, it will already take 5 seconds before a command from NUT is executed.</p>
<p><b>switch 11</b> (INTERR.)</p>
<p>Set to ON (interrupt the output after the timer expires). This ensures that the UPS briefly interrupts the output power in response to the shutdown.return command. See the section <b>Instant Commands</b> below.</p>
<p><b>switch 12</b> (ON/OFF)</p>
<p>set to ON (enable the UPS functionality). Without this, the UPS will never supply power from its batteries.</p> <h2>USB DRIVER</h2>
<p>The USB-versions of the UPS contain an FTDI USB-to-serial converter chip. It is programmed with a non-standard product ID (for example <i>0403:e0e3</i>), but can still be used with the normal ftdi_sio driver.</p>

<p><br/>
<b>Note</b></p><p>The following hints may be specific to GNU/Linux.</p>
 <p>Use <b>lsusb</b> to figure out which product ID is used in your model, and replace all occurrences of <i>e0e3</i> in the following examples with the actual Product ID.</p>
 <pre>modprobe ftdi_sio
echo 0403 e0e3 &gt; /sys/bus/usb-serial/drivers/ftdi_sio/new_id</pre> <p>If your system uses <b>udev</b>, this can be automated via an <b>udev</b> rule:</p>
 <pre>ACTION==&quot;add&quot;, ATTRS{idVendor}==&quot;0403&quot;, ATTRS{idProduct}==&quot;e0e3&quot;, \
  RUN+=&quot;/sbin/modprobe ftdi_sio&quot;, \
  RUN+=&quot;/bin/sh -c 'echo 0403 e0e3 &gt; /sys/bus/usb-serial/drivers/ftdi_sio/new_id'&quot;</pre> <p>You can use the following udev rule to obtain a predictable device name, for example /dev/ttyUPS:</p>
 <pre>SUBSYSTEM==&quot;tty&quot; ATTRS{idVendor}==&quot;0403&quot;, ATTRS{idProduct}==&quot;e0e3&quot; SYMLINK+=&quot;ttyUPS&quot;</pre> <h2>POLLING</h2>
<p>The UPS does not have a special <i>get status</i> command. Instead, it continuously sends out status update messages (tens of messages per second). Every <b>pollinterval</b>, these messages are read from the serial port buffer.</p>
<p>In order to react quickly on status changes from the UPS, and to prevent the serial buffer from overflowing, <b>pollinterval</b> should be set to a relatively low value. The recommended value is 1 (second).</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings:</p>
<p><b>max_polls_without_data</b>=<i>num</i></p>
<p>The serial port is polled periodically for new data (see <b>Polling</b>). If there is no valid new data after <i>num</i> polls, it is assumed that communication with the UPS is lost.</p><p>The default value is <i>2</i>. Lower values may cause spurious <i>Data stale</i> messages, especially at startup.</p> <h2>INSTANT COMMANDS</h2>
<p><b>shutdown.return</b></p>
<p>The behavior of this command depends on the line state:</p>
<p>•<b>on line</b>: after 5 seconds (or longer, if DIP switches 6-10 are not OFF), the UPS will shut off its output. After another 5 seconds, the output is activated again.</p>

<p>•<b>on battery</b>: after 5 seconds (or longer, if DIP switches 6-10 are not OFF), the UPS will shut off its output. The output will stay off, until the line voltage has returned.</p> <p><b>shutdown.stayoff</b></p>
<p>The behavior of this command depends on the line state:</p>
<p>•<b>on line</b>: after 5 seconds (or longer, if DIP switches 6-10 are not OFF), the UPS will shut off its output. The output stays off, until the line voltage has been removed for at least 1 second, and has been re-applied.</p>

<p>•<b>on battery</b>: this command behaves the same as <b>shutdown.return</b>.</p> <h2>INSTALLATION</h2>
<p>Make sure that your operating system has created a serial device for the UPS. See the section <b>USB driver</b> for more information.</p>
<p>Next, make sure that NUT has access rights to this device file. For example, by creating an udev rule that grants permission to the NUT user, or by adding the NUT user to a user group that can access serial devices (e.g. the <b>dialout</b> group on Debian-based systems).</p> <h2>DIAGNOSTICS</h2>
<p>You can verify the correct functioning of the hardware, by monitoring the serial port with a terminal program, for example picocom:</p>
 <pre>:; picocom -b 9600 -d 8 -p n /dev/ttyUPS</pre> <p>NUT must not be running when you do this. You should now see a continuous stream of 5-character texts coming in, for example:</p>
 <pre>BUFRD
BA&gt;85
DC_OK</pre> <p>To exit picocom, use Ctrl-A Ctrl-X.</p> <h2>KNOWN ISSUES AND BUGS</h2>
<p><b>Untested models</b></p>
<p>As mentioned under <b>Supported hardware</b>, this driver has not been tested with all models in the SITOP UPS500 series.</p>
<p><b>Data stale messages</b></p>
<p>The firmware in these UPSes is quite buggy. After sending data to the UPS, it sometimes stops sending status updates. This driver tries to prevent this (e.g. by sending commands twice, and by sending additional LF characters after each command).</p><p>Once the UPS is in this state, communication can only be restored by rebooting the UPS, or by unplugging and reconnecting the USB cable.</p>
<p>During normal operation, no commands are sent to the UPS at all (only at shutdown), so this issue is expected to have little impact on usability.</p>
<p>It is not certain if the serial models are affected by this issue as well.</p> <h2>AUTHOR</h2>
<p>Matthijs H. ten Berge</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
