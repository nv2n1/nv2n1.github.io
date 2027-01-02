---
title: "rc_keymap(5)"
name: "rc_keymap"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rc_keymap/"
description: "rc_keymap – toml file describing remote control keymap"
---

<p>rc_keymap – toml file describing remote control keymap</p> <h2>DESCRIPTION</h2>
<p>An rc_keymap describes a remote control. It list the protocols used, and the mapping from decoded IR to linux input keycodes. This file is used by ir-keytable(1) for IR decoding, and by ir-ctl(1) for sending IR.</p>
<p>The file format is toml. Since a remote control can use multiple protocols, the top level is an array of protocols. The vast majority of remotes only use one protocol.</p> <h2>KEYMAP PROTOCOL ENTRY</h2>
<p>For each protocol the remote uses, there should be one entry in the top level <b>protocols</b> array.</p> <h3>Name Field</h3>
<p>Each protocols entry has a <b>name</b> field. The name is not used by ir-keytable or ir-ctl, but can be used to give the remote control a more descriptive name than the file name, e.g. the model number.</p> <h3>Protocol Field</h3>
<p>The <b>protocol</b> field specifies the protocol. This can either be one of the linux kernel decoders, in which case it is <b>nec</b>, <b>rc-5</b>, <b>rc-6</b>, <b>jvc</b>, <b>sony</b>, <b>sanyo</b>, <b>rc-5-sz</b>, <b>sharp</b>, <b>mce-kbd</b>, <b>xmp</b>, <b>imon</b>, <b>rc-mm</b>, <b>other</b> or <b>unknown</b>. If it does not match any of these entries, then it is assumed to be a BPF based decoder. The <b>unknown</b> and <b>other</b> are protocols decoded by specific RC devices where the protocol is either unknown or proprietary, respectively.</p>
<p>There are some pre-defined BPF protocol decoders, which are listed below. See <a href="https://lwn.net/Articles/759188/">https://lwn.net/Articles/759188/</a> for how to write your own.</p> <h3>Variant Field</h3>
<p>The <b>variant</b> field specifies which variant a particular protocol uses. The <b>sony</b>, <b>rc-5</b>, <b>rc-6</b> protocols have different bit length variants, for example. This field is used by ir-ctl when sending IR.</p>
<p>The following variants are currently defined:</p>
<p>Protocol <b>rc-5</b> has variants <b>rc-5</b>, <b>rc-5x-20</b>, <b>rc-5-sz</b>.</p>
<p>Protocol <b>nec</b> has variants <b>nec</b>, <b>nec-x</b>, <b>nec-32</b>.</p>
<p>Protocol <b>sony</b> has variants <b>sony-12</b>, <b>sony-15</b>, <b>sony-20</b>.</p>
<p>Protocol <b>rc-6</b> has variants <b>rc-6-0</b>, <b>rc-6-6a-20</b>, <b>rc-6-6a-24</b>, <b>rc-6-6a-32</b>, <b>rc-6-mce</b>.</p>
<p>Protocol <b>rc-mm</b> has variants <b>rc-mm-12</b>, <b>rc-mm-24</b>, and <b>rc-mm-32</b>.</p> <h3>Scancodes field</h3>
<p>The <b>scancodes</b> table list the scancodes and the mapping to linux input keycode. Multiple scancodes can map to the same keycode. The scancodes field is not present for <b>raw</b> protocols.</p>
<p>If the scancode start with 0x, it is interpreted as a hexadecimal number. If it starts with a 0, it is interpreted as an octal number.</p>
<p>Valid keycodes are listed in the <b>input-event-codes.h</b> header file. Examples are <b>KEY_ENTER</b>, <b>KEY_ESC</b> or <b>BTN_LEFT</b> for the left mouse button. Note that if the keymap is only used for sending IR, then the key does not have to be a valid linux keycode. It can be any string without whitespace.</p> <h3>Raw field</h3>
<p>If the protocol is <b>raw</b>, the <b>raw</b> field is an array of keycode to raw mapping. For each entry, there is a <b>keycode</b> field and <b>raw</b> field. The <b>keycode</b> is a linux input keycode, as explained in the scancodes field above.</p>
<p>The <b>raw</b> field is an string, which lists pulse and space values, separated by whitespace. The first is a pulse value microseconds, and the second a space, third pulse, etc. The space values can be preceded by a - sign and the pulse value can be preceded by a +sign. There should be an odd number of value so that the last entry is a pulse.</p> <h3>Remaining fields (BPF parameters)</h3>
<p>If the protocol is a BPF based decoder, it may have any number of numeric parameters. These parameters are used to support protocols with non-standard signaling lengths for standard IR protocols. Any other field specified here which is required by the selected BPF decoder will be used. All other fields are ignored.</p>
<p>Kernel based non-BPF protocol decoders do not have any parameters.</p> <h2>BPF PROTOCOLS</h2>
<p>Some of the BPF protocol decoders are generic and will need parameters to work. Other are for specific remotes and should work without any parameters. The timing parameters are all in microseconds (µs).</p> <h3>raw</h3>
<p>This decoder must be used when the keymap is raw; for each key, there is an entry in raw array with the pulse and space values for that key. No decoding is done, the incoming IR is simply matched against the different pulse and space values.</p> <h3>imon_rsc</h3>
<p>This decoder is specifically for the iMON RSC remote, which was packaged with the iMON Station (amongst others). The decoder is for the directional stick in the middle; it will decode them into mouse movements. The buttons are all encoded using nec-x so the keymap needs two protocols to work correctly.</p>
<p>This is unrelated to the <b>imon</b> protocol.</p>
<dl> 
<dt><b>margin</b></dt> 
<dd>Define how much tolerance there is for message length. Default 200.</dd>
</dl> <h3>grundig</h3>
<p>This decoder is specifically for old grundig remotes.</p>
<dl> 
<dt><b>header_pulse</b></dt> 
<dd>Length of first pulse, default 900.</dd> 
<dt><b>header_space</b></dt> 
<dd>Length of following space, default 2900.</dd> 
<dt><b>leader_pulse</b></dt> 
<dd>Length of second pulse, default 1300.</dd>
</dl> <h3>xbox</h3>
<p>This decoder is specifically for the XBox Remote DVD, which is for the first generation XBox.</p>
<dl> 
<dt><b>margin</b></dt> 
<dd>Define how much tolerance there is for message length. Default 200.</dd>
</dl> <h3>manchester</h3>
<p>Most manchester encoded remote controls are either rc-5, rc-6, or rc-mm. Some remote use a different variant (e.g. they might have a header pulse) and that is what the decoder is for. Some parameters must be specified, by default it is set up for rc-5.</p>
<dl> 
<dt><b>margin</b></dt> 
<dd>Define how much tolerance there is for message length. Default 200.</dd> 
<dt><b>header_pulse</b></dt> 
<dd>Define how long a leading pulse is. This is not always present. Default 0.</dd> 
<dt><b>header_space</b></dt> 
<dd>Define how long the space is after the leading pulse. Must be set if <b>header_pulse</b> is set.</dd> 
<dt><b>zero_pulse</b>, <b>zero_space</b>, <b>one_pulse</b>, <b>one_space</b></dt> 
<dd>Signally lengths for bits. See <a href="https://clearwater.com.au/code/rc5">https://clearwater.com.au/code/rc5</a> for these are defined.</dd> 
<dt><b>bits</b></dt> 
<dd>Number of bits. Default 14.</dd> 
<dt><b>scancode_mask</b></dt> 
<dd>Bits to mask out of resulting scancode.</dd> 
<dt><b>toggle_bit</b></dt> 
<dd>Bit that specifies the toggle. If this value is greater than the number of bits, no toggle is defined.</dd>
</dl> <h3>pulse_distance</h3>
<p>This is a generic decoder for protocols that define bits by distance between pulses, and the pulses are always of the same length. The most well known protocol like this is <b>nec</b>. This decoder is cases where <b>nec</b> is not used. The parameters must be set.</p>
<dl> 
<dt><b>margin</b></dt> 
<dd>Define how much tolerance there is for message length. Default 200.</dd> 
<dt><b>header_pulse</b></dt> 
<dd>Length of the first leading pulse. Default 2125.</dd> 
<dt><b>header_space</b></dt> 
<dd>Length of the space after the leading pulse. Default 1875.</dd> 
<dt><b>repeat_pulse</b></dt> 
<dd>Length of the leading pulse for key repeat. Default 0.</dd> 
<dt><b>repeat_space</b></dt> 
<dd>Length of the space after the leading pulse for key repeat. Default 0.</dd> 
<dt><b>bit_pulse</b></dt> 
<dd>Length of the pulse for each bit. Default 625.</dd> 
<dt><b>bit_0_space</b></dt> 
<dd>Length of the space for a zero bit. Default 375.</dd> 
<dt><b>bit_1_space</b></dt> 
<dd>Length of the space for a one bit. Default 1625.</dd> 
<dt><b>trailer_pulse</b></dt> 
<dd>Length of the pulse after the last bit. Needed to bookend the last bit. Default 625.</dd> 
<dt><b>bits</b></dt> 
<dd>Number of bits. Default 4.</dd> 
<dt><b>reverse</b></dt> 
<dd>Should the bits be read in least significant bit first. Set to non-zero to enable. Default 0.</dd> 
<dt><b>header_optional</b></dt> 
<dd>Some remotes do not send the header pulse and space for key repeats, so set this to non-zero to make the header optional. Default 0. <p>An alternative implementation might only allow missing headers for repeat messages, but this would fail to decode key presses if the first message with the header did not decode correctly to due interference.</p> </dd>
</dl> <h3>pulse_length</h3>
<p>This is a generic decoder for protocols that define bits by length of pulses, and the spaces are always the same. The <b>sony</b> protocol is the most well-known protocol, but this decoder is for protocols which are not <b>sony</b>.</p>
<dl> 
<dt><b>margin</b></dt> 
<dd>Define how much tolerance there is for message length. Default 200.</dd> 
<dt><b>header_pulse</b></dt> 
<dd>Length of the first leading pulse. Default 2125.</dd> 
<dt><b>header_space</b></dt> 
<dd>Length of the space after the leading pulse. Default 1875.</dd> 
<dt><b>repeat_pulse</b></dt> 
<dd>Length of the leading pulse for key repeat. Default 0.</dd> 
<dt><b>repeat_space</b></dt> 
<dd>Length of the space after the leading pulse for key repeat. Default 0.</dd> 
<dt><b>bit_space</b></dt> 
<dd>Length of the space for each bit. Default 625.</dd> 
<dt><b>bit_0_pulse</b></dt> 
<dd>Length of the pulse for a zero bit. Default 375.</dd> 
<dt><b>bit_1_pulse</b></dt> 
<dd>Length of the pulse for a one bit. Default 1625.</dd> 
<dt><b>trailer_pulse</b></dt> 
<dd>Length of the pulse after the last bit. Optional. Default 0.</dd> 
<dt><b>bits</b></dt> 
<dd>Number of bits. Default 4.</dd> 
<dt><b>reverse</b></dt> 
<dd>Should the bits be read in least significant bit first. Set to non-zero to enable. Default 0.</dd> 
<dt><b>header_optional</b></dt> 
<dd>Some remotes do not send the header pulse and space for key repeats, so set this to non-zero to make the header optional. Default 0. <p>An alternative implementation might only allow missing headers for repeat messages, but this would fail to decode key presses if only the first message did not decode correctly to due interference.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<pre>[[protocols]]
name = &quot;iMON Station RSC&quot;
protocol = &quot;nec&quot;
variant = &quot;necx&quot;
[protocols.scancodes]
0x801010 = &quot;KEY_EXIT&quot;
0x80102f = &quot;KEY_POWER&quot;
0x80104a = &quot;KEY_SCREENSAVER&quot;
0x801049 = &quot;KEY_TIME&quot;
0x801054 = &quot;KEY_NUMERIC_1&quot;
0x801055 = &quot;KEY_NUMERIC_2&quot;
0x801056 = &quot;KEY_NUMERIC_3&quot;
0x801057 = &quot;KEY_NUMERIC_4&quot;
0x801058 = &quot;KEY_NUMERIC_5&quot;
0x801059 = &quot;KEY_NUMERIC_6&quot;
0x80105a = &quot;KEY_NUMERIC_7&quot;
0x80105b = &quot;KEY_NUMERIC_8&quot;
0x80105c = &quot;KEY_NUMERIC_9&quot;
0x801081 = &quot;KEY_SCREEN&quot;
0x80105d = &quot;KEY_NUMERIC_0&quot;
0x801082 = &quot;KEY_MAX&quot;
0x801048 = &quot;KEY_ESC&quot;
0x80104b = &quot;KEY_MEDIA&quot;
0x801083 = &quot;KEY_MENU&quot;
0x801045 = &quot;KEY_APPSELECT&quot;
0x801084 = &quot;KEY_STOP&quot;
0x801046 = &quot;KEY_CYCLEWINDOWS&quot;
0x801085 = &quot;KEY_BACKSPACE&quot;
0x801086 = &quot;KEY_KEYBOARD&quot;
0x801087 = &quot;KEY_SPACE&quot;
0x80101e = &quot;KEY_RESERVED&quot;
0x801098 = &quot;BTN_0&quot;
0x80101f = &quot;KEY_TAB&quot;
0x80101b = &quot;BTN_LEFT&quot;
0x80101d = &quot;BTN_RIGHT&quot;
0x801016 = &quot;BTN_MIDDLE&quot;
0x801088 = &quot;KEY_MUTE&quot;
0x80105e = &quot;KEY_VOLUMEDOWN&quot;
0x80105f = &quot;KEY_VOLUMEUP&quot;
0x80104c = &quot;KEY_PLAY&quot;
0x80104d = &quot;KEY_PAUSE&quot;
0x80104f = &quot;KEY_EJECTCD&quot;
0x801050 = &quot;KEY_PREVIOUS&quot;
0x801051 = &quot;KEY_NEXT&quot;
0x80104e = &quot;KEY_STOP&quot;
0x801052 = &quot;KEY_REWIND&quot;
0x801053 = &quot;KEY_FASTFORWARD&quot;
0x801089 = &quot;KEY_ZOOM&quot;
[[protocols]]
protocol = &quot;imon_rsc&quot;
</pre> <h2>BUGS</h2>
<p>Report bugs to <b>Linux Media Mailing List &lt;linux-media@vger.kernel.org&gt;</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2019 by Sean Young &lt;sean@mess.org&gt;</p>
<p>License GPLv2: GNU GPL version 2 &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>ir-keytable(1) and ir-ctl(1)</p>
<p>https://lwn.net/Articles/759188/</p>
<p>https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/uapi/linux/input-event-codes.h#n64</p>
