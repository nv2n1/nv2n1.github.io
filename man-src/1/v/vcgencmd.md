---
title: "vcgencmd(1)"
name: "vcgencmd"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcgencmd/"
description: "vcgencmd – query the VideoCore for information"
---

<p>vcgencmd – query the VideoCore for information</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>vcgencmd</code></td> <td><i>command</i> [<i>params</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>vcgencmd</b> is a command line utility that can get various pieces of information from the VideoCore GPU on the Raspberry Pi.</p> <h2>COMMANDS</h2>
<p>To get a list of all the commands that <b>vcgencmd</b> supports, type <i>vcgencmd commands</i>. Some of the more useful commands are described below.</p>
<dl> 
<dt><b>vcos</b><i> sub-command</i></dt> 
<dd>The <b>vcos</b> command has a number of sub-commands:</dd>
</dl> <dl> 
<dt><b>version</b></dt> 
<dd>Displays the build date and version of the firmware on the VideoCore.</dd> 
<dt><b>log status</b></dt> 
<dd>Displays the error log status of the various VideoCore software areas.</dd>
</dl> <dl> 
<dt><b>version</b></dt> 
<dd>Displays the build date and version of the firmware on the VideoCore.</dd> 
<dt><b>get_camera</b></dt> 
<dd>Displays the enabled and detected state of the official camera. 1 means yes, 0 means no. Whilst all firmware (except cutdown versions) will support the camera, this support needs to be enabled by using the <i>start_x</i> boot option <b>[BOOT]</b>.</dd> 
<dt><b>get_throttled</b></dt> 
<dd>Returns the throttled state of the system. This is a bit pattern - a bit being set indicates the following meanings: <table> <tr> <td>Bit</td> <td>Meaning</td> </tr> <tr> <td>_</td> <td>_</td> </tr> <tr> <td style="text-align: right;">0</td> <td>Under-voltage detected</td> </tr> <tr> <td style="text-align: right;">1</td> <td>Arm frequency capped</td> </tr> <tr> <td style="text-align: right;">2</td> <td>Currently throttled</td> </tr> <tr> <td style="text-align: right;">3</td> <td>Soft temperature limit active</td> </tr> <tr> <td style="text-align: right;">16</td> <td>Under-voltage has occurred</td> </tr> <tr> <td style="text-align: right;">17</td> <td>Arm frequency capping has occurred</td> </tr> <tr> <td style="text-align: right;">18</td> <td>Throttling has occurred</td> </tr> <tr> <td style="text-align: right;">19</td> <td>Soft temperature limit has occurred</td> </tr> </table> </dd>
<dd>A value of zero indicates that none of the above conditions is true.</dd> 
 
<dd>To find if one of these bits has been set, convert the value returned to binary, then number each bit along the top. You can then see which bits are set. For example:</dd> 
 
<dd> <pre>0x50000 = 0101 0000 0000 0000 0000
    </pre> </dd> 
 
<dd>Adding the bit numbers along the top we get: <table> <tr> <td style="text-align: right;">19</td> <td style="text-align: right;">18</td> <td style="text-align: right;">17</td> <td style="text-align: right;">16</td> <td style="text-align: right;">15</td> <td style="text-align: right;">14</td> <td style="text-align: right;">13</td> <td style="text-align: right;">12</td> <td style="text-align: right;">11</td> <td style="text-align: right;">10</td> <td style="text-align: right;">9</td> <td style="text-align: right;">8</td> <td style="text-align: right;">7</td> <td style="text-align: right;">6</td> <td style="text-align: right;">5</td> <td style="text-align: right;">4</td> <td style="text-align: right;">3</td> <td style="text-align: right;">2</td> <td style="text-align: right;">1</td> <td style="text-align: right;">0</td> </tr> <tr> <td style="text-align: right;">0</td> <td style="text-align: right;">1</td> <td style="text-align: right;">0</td> <td style="text-align: right;">1</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> <td style="text-align: right;">0</td> </tr> </table> </dd> 
 
<dd>From this we can see that bits 18 and 16 are set, indicating that the Pi has previously been throttled due to under-voltage, but is not currently throttled for any reason.</dd></dl>
<dl> 
<dt><b>measure_temp</b></dt> 
<dd>Returns the temperature of the SoC as measured by the on-board temperature sensor.</dd> 
<dt><b>measure_clock</b><i> clock</i></dt> 
<dd>This returns the current frequency of the specified clock. The options are: <table> <tr> <td>Clock</td> <td>Description</td> </tr> <tr> <td>_</td> <td>_</td> </tr> <tr> <td>arm</td> <td>ARM cores</td> </tr> <tr> <td>core</td> <td>VC4 scaler cores</td> </tr> <tr> <td>h264</td> <td>H.264 block</td> </tr> <tr> <td>isp</td> <td>Image Signal Processor</td> </tr> <tr> <td>v3d</td> <td>3D block</td> </tr> <tr> <td>uart</td> <td>UART</td> </tr> <tr> <td>pwm</td> <td>PWM block (analog audio output)</td> </tr> <tr> <td>emmc</td> <td>SD card interface</td> </tr> <tr> <td>pixel</td> <td>Pixel valve</td> </tr> <tr> <td>vec</td> <td>Analog video encoder</td> </tr> <tr> <td>hdmi</td> <td>HDMI</td> </tr> <tr> <td>dpi</td> <td>Display Peripheral Interface</td> </tr> </table> </dd>
<dd>For example, <i>vcgencmd measure_clock arm</i>.</dd></dl>
<dl> 
<dt><b>measure_volts</b><i> block</i></dt> 
<dd>Displays the current voltages used by the specific block. <table> <tr> <td>Block</td> <td>Description</td> </tr> <tr> <td>_</td> <td>_</td> </tr> <tr> <td>core</td> <td>VC4 core voltage</td> </tr> <tr> <td>sdram_c</td> </tr> <tr> <td>sdram_i</td> </tr> <tr> <td>sdram_p</td> </tr> </table> </dd> 
<dt><b>otp_dump</b></dt> 
<dd>Displays the content of the One Time Programmable (OTP) memory, which is part of the SoC. These are 32 bit values, indexed from 8 to 64. See the <b>raspi-otp</b>(7) for more details.</dd> 
<dt><b>get_mem</b><i> type</i></dt> 
<dd>Reports on the amount of memory allocated to the ARM cores with <i>vcgencmd get_mem arm</i> or the VC4 with <i>vcgencmd get_mem gpu</i>.</dd>
<dd><b>Note:</b> On a Raspberry Pi 4 with greater than 1GB of RAM, the <i>arm</i> option is inaccurate. This is because the GPU firmware which implements this command is only aware of the first gigabyte of RAM on the system, so the <i>arm</i> setting will always return 1GB minus the <i>gpu</i> memory value. To get an accurate report of the amount of ARM memory, use one of the standard Linux commands, such as <i>free</i> or <i>cat /proc/meminfo</i>.</dd></dl>
<dl> 
<dt><b>codec_enabled</b><i> type</i></dt> 
<dd>Reports whether the specified CODEC type is enabled. Possible options for type are AGIF, FLAC, H263, H264, MJPA, MJPB, MJPG, MPG2, MPG4, MVC0, PCM, THRA, VORB, VP6, VP8, WMV9, WVC1.</dd>
<dd>MPG2, WMV9, and WVC1 currently require a paid for licence (see the <b>[FAQ]</b> for more info), except on the Pi4, where these hardware codecs are disabled in preference to software decoding, which requires no licence. Note that because the H265 hardware block on the Raspberry Pi4 is not part of the VideoCore GPU, its status is not accessed via this command.</dd></dl>
<dl> 
<dt><b>get_config</b><i> type|name</i></dt> 
<dd>This returns all the configuration items of the specified type that have been set in config.txt, or a single configuration item. Possible values for type parameter are <i>int</i>, <i>str</i>, or simply use the name of the configuration item.</dd> 
<dt><b>get_lcd_info</b></dt> 
<dd>Displays the resolution and colour depth of any attached display.</dd> 
<dt><b>mem_oom</b></dt> 
<dd>Displays statistics on any Out Of Memory events occuring in the VC4 memory space.</dd> 
<dt><b>mem_reloc_stats</b></dt> 
<dd>Displays statistics from the relocatable memory allocator on the VC4.</dd> 
<dt><b>read_ring_osc</b></dt> 
<dd>Returns the curent speed voltage and temperature of the ring oscillator.</dd> 
<dt><b>hdmi_timings</b></dt> 
<dd>Displays the current HDMI settings timings. See <b>[VIDEO]</b> for details of the values returned.</dd> 
<dt><b>dispmanx_list</b></dt> 
<dd>Dump a list of all dispmanx items currently being displayed.</dd> 
<dt><b>display_power</b><i> 0|1|-1</i></dt> 
 
<dt><b>display_power</b><i> 0|1|-1 display</i></dt> 
<dd>Show current display power state, or set the display power state. <i>vcgencmd display_power 0</i> will turn off power to the current display. <i>vcgencmd display_power 1</i> will turn on power to the display. If no parameter is set, this will display the current power state. The final parameter is an optional display ID, as returned by <i>tvservice -l</i> or from the table below, which allows a specific display to be turned on or off.</dd>
<dd><i>vcgencmd display_power 0 7</i> will turn off power to display ID 7, which is HDMI 1 on a Raspberry Pi 4. <table> <tr> <td>Display</td> <td>ID</td> </tr> <tr> <td>_</td> <td>_</td> </tr> <tr> <td>Main LCD</td> <td style="text-align: right;">0</td> </tr> <tr> <td>Secondary LCD</td> <td style="text-align: right;">1</td> </tr> <tr> <td>HDMI 0</td> <td style="text-align: right;">2</td> </tr> <tr> <td>Composite</td> <td style="text-align: right;">3</td> </tr> <tr> <td>HDMI 1</td> <td style="text-align: right;">7</td> </tr> </table> </dd> 
 
<dd>To determine if a specific display ID is on or off, use -1 as the first parameter.</dd> 
 
<dd><i>vcgencmd display_power -1 7</i> will return 0 if display ID 7 is off, 1 if display ID 7 is on, or -1 if display ID 7 is in an unknown state, for example undetected.</dd></dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Command completed successfully</dd> 
<dt>-1</dt> 
<dd>Problem with VHCI</dd> 
<dt>-2</dt> 
<dd>VideoCore returned an error</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>[DOCS]</b> https://www.raspberrypi.com/documentation/computers/os.html#vcgencmd</p>
