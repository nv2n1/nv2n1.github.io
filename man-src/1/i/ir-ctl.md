---
title: "ir-ctl(1)"
name: "ir-ctl"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ir-ctl/"
description: "ir-ctl – a swiss-knife tool to handle raw IR and to set lirc options"
---

<p>ir-ctl – a swiss-knife tool to handle raw IR and to set lirc options</p> <h2>SYNOPSIS</h2>
<pre><code>ir-ctl [OPTION]...
ir-ctl [OPTION]... --features
ir-ctl [OPTION]... --send [file to send]
ir-ctl [OPTION]... --scancode [protocol and scancode to send]
ir-ctl [OPTION]... --keycode [keycode to send]
ir-ctl [OPTION]... --receive</code></pre><h2>DESCRIPTION</h2>
<p>ir-ctl is a tool that allows one to list the features of a lirc device, set its options, receive raw IR, and send IR.</p>
<p>IR can be sent as the keycode of a keymap, or using a scancode, or using raw IR.</p>
<p>Note: You need to have read or write permissions on the /dev/lirc device for options to work.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--device</b>=<i>DEV</i></dt> 
<dd>lirc device to control, /dev/lirc0 by default</dd> 
<dt><b>-f</b>, <b>--features</b></dt> 
<dd>List the features of the lirc device.</dd> 
<dt><b>-r</b>, <b>--receive</b></dt> 
<dd>Receive IR and print to standard output.</dd> 
<dt><b>-s</b>, <b>--send</b>=<i>FILE</i></dt> 
<dd>Send IR in text file. It must be in the format described below. If this option is specified multiple times, send all files in-order with a 125ms gap between them. The gap length can be modified with <b>--gap</b>.</dd> 
<dt><b>-S</b>, <b>--scancode</b>=<i>PROTOCOL:SCANCODE</i></dt> 
<dd>Send the IR scancode in the protocol specified. The protocol must one of the protocols listed below, followed by a colon and the scancode number. If this option is specified multiple times, send all scancodes in-order with a 125ms gap between them. The gap length can be modified with <b>--gap</b>.</dd> 
<dt><b>-K</b>, <b>--keycode</b>=<i>KEYCODE</i></dt> 
<dd>Send the <b>KEYCODE</b> from the keymap which must be specified with <b>--keymap</b>. If this option is specified multiple times, send all keycodes in-order with a 125ms gap between them. The gap length can be modified with <b>--gap</b>.</dd> 
<dt><b>-k</b>, <b>--keymap</b>=<i>KEYMAP</i></dt> 
<dd>The rc keymap file in toml format. The format is described in the rc_keymap(5) man page. This file is used to select the <b>KEYCODE</b> from.</dd> 
<dt><b>-1</b>, <b>--oneshot</b></dt> 
<dd>When receiving, stop receiving after the first message, i.e. after a space or timeout of more than 19ms is received.</dd> 
<dt><b>--mode2</b></dt> 
<dd>When receiving, output IR in mode2 format. One line per space or pulse.</dd> 
<dt><b>-w</b>, <b>--wideband</b></dt> 
<dd>Use the wideband receiver if available on the hardware. This is also known as learning mode. The measurements should be more precise and any carrier frequency should be accepted.</dd> 
<dt><b>-n</b>, <b>--narrowband</b></dt> 
<dd>Switches back to the normal, narrowband receiver if the wideband receiver was enabled.</dd> 
<dt><b>-R</b>, <b>--carrier-range</b>=<i>RANGE</i></dt> 
<dd>Set the accepted carrier range for the narrowband receiver. It should be specified in the form <i>30000-50000</i>.</dd> 
<dt><b>-m</b>, <b>--measure-carrier</b></dt> 
<dd>If the hardware supports it, report what the carrier frequency is on receiving. You will get the keyword <i>carrier</i> followed by the frequency. This might use the wideband receiver although this is hardware specific.</dd> 
<dt><b>-M</b>, <b>--no-measure-carrier</b></dt> 
<dd>Disable reporting of the carrier frequency. This should make it possible to use the narrowband receiver. This is the default.</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>TIMEOUT</i></dt> 
<dd>Set the length of a space at which the receiver goes idle, specified in microseconds.</dd> 
<dt><b>-c</b>, <b>--carrier</b>=<i>CARRIER</i></dt> 
<dd>Sets the send carrier frequency.</dd> 
<dt><b>-D</b>, <b>--duty-cycle</b>=<i>DUTY</i></dt> 
<dd>Set the duty cycle for sending in percent if the hardware support it.</dd> 
<dt><b>-e</b>, <b>--emitters</b>=<i>EMITTERS</i></dt> 
<dd>Comma separated list of emitters to use for sending. The first emitter is number 1. Some devices only support enabling one emitter (the winbond-cir driver).</dd> 
<dt><b>-g</b>, <b>--gap</b>=<i>GAP</i></dt> 
<dd>Set the gap between scancodes or the gap between files when multiple files are specified on the command line. The default is 125000 microseconds.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Prints the help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output; this prints the IR before sending.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the v4l2-utils version</dd>
</dl> <h3>Format of file</h3>
<p>When sending or receiving raw IR, two formats can be used. The first is a list of integers representing pulse and space values. A pulse value can be prefixed with + and a space with -, but this is optional. The rc-5 scancode 0x1e01 is encoded so:</p>
<p>+889 -889 +1778 -1778 +889 -889 +889 -889 +889 -889 +1778 -889 +889 -889 +889 -889 +889 -889 +889 -889 +889 -1778 +889</p>
<p>The other format mimics the mode2 tool. This produces one line per space or pulse. For receiving it can selected by specifying <b>--mode2</b>. Here is the same message as above, now encoded in mode2:</p>
<p>	carrier 36000 <br/> pulse 940 <br/> space 860 <br/> pulse 1790 <br/> space 1750 <br/> pulse 880 <br/> space 880 <br/> pulse 900 <br/> space 890 <br/> pulse 870 <br/> space 900 <br/> pulse 1750 <br/> space 900 <br/> pulse 890 <br/> space 910 <br/> pulse 840 <br/> space 920 <br/> pulse 870 <br/> space 920 <br/> pulse 840 <br/> space 920 <br/> pulse 870 <br/> space 1810 <br/> pulse 840</p>
<p>Note that in this format, the carrier can also be specified. This can only by done with a separate <b>--carrier=38000</b> command line option with the first format.</p>
<p>Rather than specifying just the raw IR, in this format you can also specify the scancode and protocol you want to send. This will also automatically set the correct carrier. The above can be written as:</p>
<p>	scancode rc5:0x1e01</p>
<p>If multiple scancodes are specified in a file, a gap is inserted between scancodes if there is no space between them (see <b>--gap</b>). One file can only have one carrier frequency, so this might cause problems if different protocols are specified in one file if they use different carrier frequencies.</p>
<p>Note that there are device-specific limits of how much IR can be sent at a time. This can be both the length of the IR and the number of different lengths of space and pulse.</p> <h3>Supported Protocols</h3>
<p>A scancode with protocol can be specified on the command line or in the pulse and space file. The following protocols are supported: <b>rc5</b>, <b>rc5x_20</b>, <b>rc5_sz</b>, <b>jvc</b>, <b>sony12</b>, <b>sony</b><b>15</b>, <b>sony20</b>, <b>nec</b>, <b>necx</b>, <b>nec32</b>, <b>sanyo</b>, <b>rc6_0</b>, <b>rc6_6a_20</b>, <b>rc6_6a_24</b>, <b>rc6_6a_32</b>, <b>rc6_mce</b>, <b>sharp</b>, <b>imon</b>, <b>rc_mm_12</b>, <b>rc_mm_24</b>, <b>rc_mm_32</b>. If the scancode starts with 0x it will be interpreted as a hexadecimal number, and if it starts with 0 it will be interpreted as an octal number.</p> <h3>Wideband and narrowband receiver</h3>
<p>Most IR receivers have a narrowband and wideband receiver. The narrowband receiver can receive over longer distances (usually around 10 metres without interference) and is limited to certain carrier frequencies.</p>
<p>The wideband receiver is for higher precision measurements and when the carrier frequency is unknown; however it only works over very short distances (about 5 centimetres). This is also known as <b>learning mode</b>.</p>
<p>For most drivers, enabling <b>carrier reports</b> using <b>-m</b> also enables the wideband receiver.</p> <h3>Global state</h3>
<p>All the options which can be set for lirc devices are maintained until the device is powered down or a new option is set.</p> <h2>EXIT STATUS</h2>
<p>On success, it returns 0. Otherwise, it will return the error code.</p> <h2>EXAMPLES</h2>
<p>To list all capabilities of /dev/lirc2: <br/> <b>ir-ctl -f -d /dev/lirc2</b></p>
<p>To show the IR of the first button press on a remote in learning mode: <br/> <b>ir-ctl -r -m -w</b></p>
<p>To restore the normal (longer distance) receiver: <br/> <b>ir-ctl -n -M</b></p>
<p>To send the pulse and space file <b>play</b> on emitter 3: <br/> <b>ir-ctl -e 3 --send=play</b></p>
<p>To send the rc-5 hauppauge '1' scancode: <br/> <b>ir-ctl -S rc5:0x1e01</b></p>
<p>To send the rc-5 hauppauage '1' key from the hauppauge keymap: <br/> <b>ir-ctl -k hauppauge.toml -K KEY_NUMERIC_1</b></p> <h2>BUGS</h2>
<p>Report bugs to <b>Linux Media Mailing List &lt;linux-media@vger.kernel.org&gt;</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2016 by Sean Young.</p>
<p>License GPLv2: GNU GPL version 2 &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>To display decoded IR, or set IR decoding options, see ir-keytable(1).</p>
<p>The keymap format is described in rc_keymap(5).</p>
