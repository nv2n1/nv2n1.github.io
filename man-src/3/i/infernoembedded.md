---
title: "InfernoEmbedded(3)"
name: "infernoembedded"
section: "3"
letter: "i"
url: "/docs/linux/man/3-infernoembedded/"
description: "InfernoEmbedded"
---

<dl> 
<dt><b>InfernoEmbedded</b></dt> 
<dd>- InfernoEmbedded Softdevices: RGBW Controllers, Switch Masters, Firmware Updater</dd>
</dl> <h2>SYNOPSIS</h2>
<p>Software-implemented devices based on https://github.com/InfernoEmbedded/onewire-softdevice</p><p>ED [.]XXXXXXXXXXXX[XX][/[ device | version | status | enter_firmware_update | address | crc8 | id | locator | r_address | r_id | r_locator | type ]]</p><h2>FAMILY CODE</h2>
<p><i>ED</i></p> <h2>GENERIC PROPERTIES</h2>
<p>These properties are applicable to all Inferno Embedded softdevices.</p> <h3>device</h3>
<p><i>read-only, ascii text</i> <br/> The type of InfernoEmbedded Softdevice detected.</p> <h3>version</h3>
<p><i>read-only, integer</i> <br/> The version number reported by the device.</p> <h3>status</h3>
<p><i>read-only, integer</i> <br/> The 64 bit status register of the device.</p> <h3>enter_firmware_update</h3>
<p><i>write-only, yes-no</i> <br/> Write anything to reboot the device into the bootloader for firmware update. This may also be forced if you have physical access to the device by shorting SWCLK to ground on the device's programming header when powering up the device.</p>
 <h2>FIRMWARE UPDATER PROPERTIES</h2>
<p>These properties are available when the device has entered firmware update mode.</p>
 <h3>firmware_bootloader_size</h3>
<p><i>read-only, integer</i> <br/> The reserved size for the bootloader.</p> <h3>firmware_range</h3>
<p><i>read-only, ascii text</i> <br/> The range of addresses available for the application (0xNNNN-0xNNNN).</p> <h3>erase_firmware</h3>
<p><i>write-only, yes-no</i> <br/> Write anything to erase the current application and prepare the device to accept a new firmware.</p> <h3>update_firmware</h3>
<p><i>write-only, binary data</i> <br/> Write the binary data for a firmware update here to reprogram the device after erasing.</p> <h3>exit_firmware_update</h3>
<p><i>write-only, yes-no</i> <br/> Write anything to exit firmware update and start the application.</p>
 <h2>RGBW CONTROLLER PROPERTIES</h2>
<p>These controllers control a number of channels of RGBW lights.</p> <h3>rgbw_all_off</h3>
<p><i>write-only, yes-no</i> <br/> Write anything to turn off all channels</p> <h3>rgbw_channels</h3>
<p><i>read-only, integer</i> <br/> The number of RGBW channels supported by this device.</p> <h3>rgbw_channelNN</h3>
<p><i>read-write, ascii text</i> <br/> Set the current value of channel NN, as: RRR,GGG,BBB,WWW,nnn where: <br/> RRR,GGG,BBB,WWW is the red, green, blue values respectively (0-255) <br/> nnn is the time to fade from the current colour to the new one, in milliseconds (0-16M). On read, this is time remaining for the current fade to complete.</p>
 <h2>SWITCH MASTERS</h2>
<p>These devices have a number of indicator LEDs, switch inputs and relay outputs. Each are grouped into ports of a certain number of channels.</p>
 <h3>switch_ports</h3>
<p><i>read-only, integer</i> <br/> The number of switch ports available.</p> <h3>switch_channels</h3>
<p><i>read-only, integer</i> <br/> The number of channels available per switch port.</p> <h3>switch_refresh_activations</h3>
<p><i>write-only, yes-no</i> <br/> Write anything here to update the values of all switch ports from the device.</p> <h3>switch_portN</h3>
<p><i>read-only, ascii text</i> <br/> The last fetched state for the port (use switch_refresh_activations to fetch the state). Formatted as &quot;channel0,channel1...channelN&quot;, where each channel is '0' or '1' depending on whether it is activated.</p> <h3>set_switch_type</h3>
<p><i>write-only, ascii text</i> <br/> Sets the type of switch connected to the device. Format &quot;port,channel,type&quot; where port and channel are integer IDs, and type is: <br/> 0 Toggle switch to VCC with pull-downs enabled on the device <br/> 1 Toggle switch to Gnd with pull-ups enabled on the device <br/> 2 Momentary switch to VCC with pull-downs enabled on the device <br/> 3 Momentary switch to Gnd with pull-ups enabled on the device</p> <h3>led_ports</h3>
<p><i>read-only, integer</i> <br/> The number of LED ports available.</p> <h3>led_channels</h3>
<p><i>read-only, integer</i> <br/> The number of channels available per LED port.</p> <h3>led_portN</h3>
<p><i>read-write, ascii text</i> <br/> The state for the port. Formatted as &quot;channel0,channel1...channelN&quot;, where each channel is '0' or '1' depending on whether the LED is lit.</p> <h3>relay_ports</h3>
<p><i>read-only, integer</i> <br/> The number of relay ports available.</p> <h3>relay_channels</h3>
<p><i>read-only, integer</i> <br/> The number of channels available per relay port.</p> <h3>relay_portN</h3>
<p><i>read-write, ascii text</i> <br/> The state for the port. Formatted as &quot;channel0,channel1...channelN&quot;, where each channel is '0' or '1' depending on whether the relay is activated.</p> <h3>relay_modeN</h3>
<p><i>read-write, ascii text</i> <br/> The mode for each relay on the port. Formatted as &quot;channel0,channel1...channelN&quot;, where each channel is one of the following modes: <br/> 0 Channel operates independently <br/> 1 Channel operates as a member of an even/odd pair <br/> If the channels are operated as pairs, the even numbered relay is activated when the even numbered channel is turned on, and the odd numbered relay is activated when the even numbered channel is turned off. The odd numbered channel has no effect. This is useful when controlling devices such as roller shutters, projector screens and air conditioning dampers, which require one relay to be activated to open, and another to close.</p> <h3>relay_timeoutN</h3>
<p><i>read-write, ascii text</i> <br/> The timeout for each relay on the port. Formatted as &quot;channel0,channel1...channelN&quot;, where each channel is an integer (0-255) representing the number of seconds the relay will remain activated when operating as an even/odd pair.</p>
 <h2>ADDRESSING</h2>
<p>All 1-wire devices are factory assigned a unique 64-bit address. This address is of the form:</p>
<dl> 
<dt><b>Family Code</b></dt> 
<dd>8 bits</dd> 
<dt><b>Address</b></dt> 
<dd>48 bits</dd> 
<dt><b>CRC</b></dt> 
<dd>8 bits</dd>
</dl>
<p>Addressing under OWFS is in hexadecimal, of form:</p>
<dl> 
 
<dd><b>01.123456789ABC</b></dd>
</dl>
<p>where <b>01</b> is an example 8-bit family code, and <b>12345678ABC</b> is an example 48 bit address.</p>
<p>The dot is optional, and the CRC code can included. If included, it must be correct.</p> <h2>SEE ALSO</h2> <h3>Programs</h3>
<p><b>owfs (1) owhttpd (1) owftpd (1) owserver (1)</b> <b>owdir (1) owread (1) owwrite (1) owpresent (1)</b> <b>owtap (1)</b></p> <h3>Configuration and testing</h3>
<p><b>owfs (5) owtap (1) owmon (1)</b></p> <h3>Language bindings</h3>
<p><b>owtcl (3) owperl (3) owcapi (3)</b></p> <h3>Clocks</h3>
<p><b>DS1427 (3) DS1904 (3) DS1994 (3) DS2404 (3) DS2404S (3) DS2415 (3) DS2417 (3)</b></p> <h3>ID</h3>
<p><b>DS2401 (3) DS2411 (3) DS1990A (3)</b></p> <h3>Memory</h3>
<p><b>DS1982 (3) DS1985 (3) DS1986 (3) DS1991 (3) DS1992 (3) DS1993 (3) DS1995 (3) DS1996 (3) DS2430A (3) DS2431 (3) DS2433 (3) DS2502 (3) DS2506 (3) DS28E04 (3) DS28EC20 (3)</b></p> <h3>Switches</h3>
<p><b>DS2405 (3) DS2406 (3) DS2408 (3) DS2409 (3) DS2413 (3) DS28EA00 (3) InfernoEmbedded (3)</b></p> <h3>Temperature</h3>
<p><b>DS1822 (3) DS1825 (3) DS1820 (3) DS18B20 (3) DS18S20 (3) DS1920 (3) DS1921 (3) DS1821 (3) DS28EA00 (3) DS28E04 (3) EDS0064 (3) EDS0065 (3) EDS0066 (3) EDS0067 (3) EDS0068 (3) EDS0071 (3) EDS0072 (3) MAX31826 (3)</b></p> <h3>Humidity</h3>
<p><b>DS1922 (3) DS2438 (3) EDS0065 (3) EDS0068 (3)</b></p> <h3>Voltage</h3>
<p><b>DS2450 (3)</b></p> <h3>Resistance</h3>
<p><b>DS2890 (3)</b></p> <h3>Multifunction (current, voltage, temperature)</h3>
<p><b>DS2436 (3) DS2437 (3) DS2438 (3) DS2751 (3) DS2755 (3) DS2756 (3) DS2760 (3) DS2770 (3) DS2780 (3) DS2781 (3) DS2788 (3) DS2784 (3)</b></p> <h3>Counter</h3>
<p><b>DS2423 (3)</b></p> <h3>LCD Screen</h3>
<p><b>LCD (3) DS2408 (3)</b></p> <h3>Crypto</h3>
<p><b>DS1977 (3)</b></p> <h3>Pressure</h3>
<p><b>DS2406 (3) TAI8570 (3) EDS0066 (3) EDS0068 (3)</b></p> <h3>Moisture</h3>
<p><b>EEEF (3) DS2438 (3)</b></p> <h2>AVAILABILITY</h2>
<p>https://github.com/InfernoEmbedded/onewire-softdevice</p> <h2>AUTHOR</h2>
<p>Alastair D'Silva (alastair@d-silva.org)</p>
