---

title: "acpitool(1)"
name: "acpitool"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acpitool/"
description: "acpitool – a Linux ACPI client, allowing you to query or set ACPI values"
---

<p>acpitool – a Linux ACPI client, allowing you to query or set ACPI values</p> <h2>SYNOPSIS</h2>
<pre><code>acpitool [ -aAbBcefFhjlmnosStTvVwWz ]</code></pre><h2>DESCRIPTION</h2>
<p><b>acpitool</b> is a Linux ACPI client. It simply reads <i>/proc/acpi</i> or <i>/sys/class</i> entries and presents the output in a meaningful, human-readable format.</p>
<p>It provides a.o. information on battery status, AC adapter presence, thermal reading, etc. This command is most useful on laptops with an ACPI compliant BIOS and a Linux kernel, preferably from the 2.6 series, with ACPI enabled.</p>
<p><b>Acpitool</b> also allows the machine to be put into standby, if your laptop supports it.</p>
<p>If your laptop is a <b>Toshiba</b> , it allows you to set the LCD brightness level and toggle the fan on/off.</p>
<p>If you have an <b>Asus</b> laptop, it can also set the LCD brightness level, switch the LCD panel on or off, and control the mail led and wireless led.</p>
<p>If you have an <b>IBM Thinkpad</b> laptop, it can once again set the LCD brightness level, and also eject the ultrabay device.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a, --ac_adapter</b></dt> 
<dd>Show AC adapter presence</dd> 
<dt><b>-A</b></dt> 
<dd>Show supported Asus ACPI extensions (LCD brightness level, video out routing DSDT/acpi4asus info)</dd> 
<dt><b>-b</b></dt> 
<dd>Show battery status information, available batteries only.</dd> 
<dt><b>-B, --battery</b></dt> 
<dd>Show detailed battery status information, for all battery entries found.</dd> 
<dt><b>-c, --cpu</b></dt> 
<dd>Show CPU information (type, speed, PM capabilities, throttling states, c-state usage, frequency scaling).</dd> 
<dt><b>-e</b></dt> 
<dd>Show just about everything : more info on the batteries, ACPI version, kernel version, CPU, . . .</dd> 
<dt><b>-f, --fan</b></dt> 
<dd>Show fan status (shows fan info specific to Toshiba or IBM Thinkpad, if applicable).</dd> 
<dt><b>-F x</b></dt> 
<dd>Force the fan on (x=1) or switch back to auto mode (x=0). Works only on Toshiba laptops. The fan is switched off ONLY if it was forced on first, not if it was switched on automatically. Requires write access to <i>/proc/acpi/toshiba/fan</i></dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help text.</dd> 
<dt><b>-j</b></dt> 
<dd>Eject Thinkpad ultrabay device. Requires write access to <i>/proc/acpi/ibm/bay</i></dd> 
<dt><b>-l x</b></dt> 
<dd>Set LCD brightness level to x, where x is in the range 0..7. Works only on Toshiba and IBM Thinkpad laptops. Requires write access to <i>/proc/acpi/toshiba/lcd</i> or <i>/proc/acpi/ibm/brightness</i> <br/> Illegal values for x will result in the value being set to either 0 or 7.</dd> 
<dt><b>-m x</b></dt> 
<dd>Switch the mail led on (x=1) or off (x=0). Works only on Asus laptops. Requires write access to <i>/proc/acpi/asus/mled</i></dd> 
<dt><b>-n x</b></dt> 
<dd>Switch the wireless led on (x=1) or off (x=0). Works only on Asus laptops. Requires write access to <i>/proc/acpi/asus/wled</i></dd> 
<dt><b>-o x</b></dt> 
<dd>Switch the LCD panel on (x=1) or off (x=0). Works only on Asus laptops. Requires write access to <i>/proc/acpi/asus/lcd</i></dd> 
<dt><b>-s, --suspend to memory</b></dt> 
<dd>Put the machine into sleep state S3, if possible. Requires write access to <i>/proc/acpi/sleep</i> (kernel 2.4.x) or <i>/sys/power/state</i> (kernel 2.6.x)</dd> 
<dt><b>-S, --suspend to disk ?</b></dt> 
<dd>Put the machine into sleep state S4, if possible. Requires write access to <i>/proc/acpi/sleep</i> (kernel 2.4.x) or <i>/sys/power/state</i> (kernel 2.6.x)</dd> 
<dt><b>-t, --thermal</b></dt> 
<dd>Show thermal zone(s) information, including trip_points.</dd> 
<dt><b>-T, --Toshiba</b></dt> 
<dd>Show supported Toshiba ACPI extensions, currently being LCD brightness level, video out routing (what display is the video chip sending to) and fan status (on/off, forced or not).</dd> 
<dt><b>-v</b></dt> 
<dd>Show more verbose output when something is not found. Makes sense only when used together with other options.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show acpitool version number and release date, then exit.</dd> 
<dt><b>-w</b></dt> 
<dd>Show the wakeup capable devices. (Available since ACPI 20040715, check your version).</dd> 
<dt><b>-W x</b></dt> 
<dd>Enable/disable wakeup capable device x. Run 'acpitool -w' to see valid numbers for x. Requires write access to <i>/proc/acpi/wakeup</i></dd> 
<dt><b>-z x</b></dt> 
<dd>Set Asus LCD brightness level to x, where x is 0..15. Works only on Asus laptops. Requires write access to <i>/proc/acpi/asus/brn</i></dd>
</dl> <h2>REMARKS</h2>
<p>This program absolutely requires a Linux kernel with ACPI support enabled. This program will not work without it.</p>
<p>IBM Thinkpad support is part of the Linux kernel since kernel 2.6.10.</p>
<p>Don't blame me if <b>acpitool</b> can't suspend your laptop : there are quite some problematic laptops out there. Check the acpi-bugzilla list if you don't believe me ;)</p>
<p>Note that some options, like -F, -l , -j, -s, -W and -z, require write access to some of the <i>/proc/acpi</i> entries. This requires <b>acpitool</b> either to be run as <b>root</b> or either administrative measures must be taken, most likely by root, to allow ordinary users to write to these files. Creating a group for ACPI users and setting permissions accordingly comes to mind.</p>
<p>Also note that older laptops (&lt; 2000) often simply don't have ACPI support, they usually support APM only.</p> <h2>BUGS</h2>
<p>Let me know if you think you found one.</p> <h2>FILES</h2>
<p><i>/proc/acpi/...</i> <br/> <i>/proc/acpi/toshiba</i> <br/> <i>/proc/acpi/asus</i> <br/> <i>/proc/acpi/ibm</i> <br/> <i>/sys/power/state</i></p> <h2>HOMEPAGE</h2>
<p>http://freeunix.dyndns.org:8000/site2/acpitool.shtml</p> <h2>AUTHOR</h2>
<p>This program is written and maintained by David Leemans (davidleemans |at| scarlet |dot| be) and may be freely distributed under the terms of the GNU General Public License. There is ABSOLUTELY NO WARRANTY for this program.</p>
