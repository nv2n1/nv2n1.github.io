---
title: "ir-keytable(1)"
name: "ir-keytable"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ir-keytable/"
description: "ir-keytable – a swiss-knife tool to handle Remote Controllers."
---

<p>ir-keytable – a swiss-knife tool to handle Remote Controllers.</p> <h2>SYNOPSIS</h2>
<pre><code>ir-keytable [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>ir-keytable is a tool that lists Remote Controller devices, loads rc keymaps, tests events, and adjusts other Remote Controller options.</p>
<p>Rather than loading a rc keymap, it is also possible to set protocol decoders and set rc scancode to keycode mappings directly.</p>
<p>Note: You need to have read permissions on /dev/input for most of the options to work.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--auto-load</b>=<i>CFGFILE</i></dt> 
<dd>Auto-load keymaps, based on a configuration file. Only works with <b>--sysdev</b>.</dd> 
<dt><b>-c</b>, <b>--clear</b></dt> 
<dd>Clears the scancode to keycode mappings.</dd> 
<dt><b>-D</b>, <b>--delay</b>=<i>DELAY</i></dt> 
<dd>Sets the delay before repeating a keystroke.</dd> 
<dt><b>-k</b>, <b>--set-key</b>=<i>SCANKEY</i></dt> 
<dd>Set scancode to keycode mapping.</dd> 
<dt><b>-p</b>, <b>--protocol</b>=<i>PROTOCOL</i></dt> 
<dd>Comma separated list of kernel protocols or BPF protocol to enable. All other protocols are disabled.</dd> 
<dt><b>-e</b>, <b>--parameter</b>=<i>PARAMETER</i></dt> 
<dd>Comma separated list of parameters for the BPF protocol.</dd> 
<dt><b>-P</b>, <b>--period</b>=<i>PERIOD</i></dt> 
<dd>Sets the period to repeat a keystroke.</dd> 
<dt><b>-r</b>, <b>--read</b></dt> 
<dd>Read and show the current scancode to keycode mapping.</dd> 
<dt><b>-s</b>, <b>--sysdev</b>=<i>SYSDEV</i></dt> 
<dd>rc device to control, defaults to <i>rc0</i> if not specified.</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>test if the rc device is generating events</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enables debug messages.</dd> 
<dt><b>-w</b>, <b>--write</b>=<i>KEYMAP</i></dt> 
<dd>Reads the protocols and scancode to keycode mapping from the <i>KEYMAP</i> file, and enables those on the rc device.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Prints the help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the v4l2-utils version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options. Options can be combined together.</p> <h3>The options arguments are:</h3>
<dl> 
<dt><i>SYSDEV</i></dt> 
<dd>the rc device as found at /sys/class/rc</dd> 
<dt><i>KEYMAP</i></dt> 
<dd>a toml keymap file with a list of protocols and scancodes to keycode mappings. The format is described in rc_keymap(5).</dd> 
<dt><i>SCANKEY</i></dt> 
<dd>a set of scancode1=keycode1,scancode2=keycode2.. value pairs</dd> 
<dt><i>PROTOCOL</i></dt> 
<dd>Comma separated list of kernel protocols to be enabled (case insensitive). Supported kernel protocols are: <b>nec</b>, <b>rc-5</b>, <b>rc-6</b>, <b>jvc</b>, <b>sony</b>, <b>sanyo</b>, <b>rc-5-sz</b>, <b>sharp</b>, <b>mce-kbd</b>, <b>xmp</b>, <b>imon</b>, <b>rc-mm</b>, <b>other</b>, <b>all</b>. It can also be a BPF protocol, e.g. <b>manchester</b>, <b>pulse_distance</b>, <b>pulse_length</b>. If it does not match any of these, it is taken to be the path of BPF decoder to be loaded.</dd> 
<dt><i>PARAMETERS</i></dt> 
<dd>Comma separated list of parameters for the BPF protocol being loaded. They have the format of name=value, where value is an number.</dd> 
<dt><i>DELAY</i></dt> 
<dd>Delay before repeating a keystroke</dd> 
<dt><i>PERIOD</i></dt> 
<dd>Period to repeat a keystroke</dd> 
<dt><i>CFGFILE</i></dt> 
<dd>configuration file that associates a driver/keymap name with a keymap file</dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, it returns 0. Otherwise, it will return the error code.</p> <h2>EXAMPLES</h2>
<p>To list all connected Remote Controller devices: <br/> <b>ir-keytable</b></p>
<p>To clean the keycode mapping and use a newer one: <br/> <b>ir-keytable -c -w /etc/rc_keymaps/nec_terratec_cinergy_xs.toml</b></p>
<p>To append more codes to the existing table: <br/> <b>ir-keytable -w /etc/rc_keymaps/nec_terratec_cinergy_xs.toml</b></p>
<p>To read the current scancode to keycode mapping on the second remote controller: <br/> <b>ir-keytable -s rc1 -r</b></p>
<p>To enable NEC protocol and load a BPF protocol, with a parameter for the BPF protocol: <br/> <b>ir-keytable -p nec,pulse_distance -e pulse_header=9000</b></p>
<p>If you do not know what protocol a remote uses, it can be helpful to first try with all kernel decoders enabled. The decoded protocol and scancodes will be displayed in the output: <br/> <b>ir-keytable -c -p all -t</b></p>
 <h2>BUGS</h2>
<p>Report bugs to <b>Linux Media Mailing List &lt;linux-media@vger.kernel.org&gt;</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2014 by Mauro Carvalho Chehab.</p>
<p>License GPLv2: GNU GPL version 2 &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The keymap format is described in rc_keymap(5).</p>
<p>To transmit IR or receive raw IR, see ir-ctl(1).</p>
