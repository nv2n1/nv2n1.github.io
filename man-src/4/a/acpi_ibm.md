---
title: "acpi_ibm(4)"
name: "acpi_ibm"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_ibm/"
description: "acpi_ibm – ACPI extras driver for IBM laptops"
---

<p><code>acpi_ibm</code> – ACPI extras driver for IBM laptops</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device acpi_ibm</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>acpi_ibm_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_ibm</code> driver provides support for hotkeys and other components of IBM laptops. The main purpose of this driver is to provide an interface, accessible via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) and devd(8), through which applications can determine the status of various laptop components.</p>
<p>While the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface is enabled automatically after loading the driver, the devd(8) interface has to be enabled explicitly, as it may alter the default action of certain keys. This is done by setting the <var>events</var> sysctl as described below. Specifying which keys should generate events is done by setting a bitmask, whereas each bit represents one key or key combination. This bitmask, accessible via the <var>eventmask</var> sysctl, is set to <var>availmask</var> by default, a value representing all possible keypress events on the specific ThinkPad model.</p> <h3>devd(8) Events</h3>
<p>Hotkey events received by devd(8) provide the following information:</p>
 <dl> 
<dt>system</dt> 
<dd>&quot;<code>ACPI</code>&quot;</dd> 
<dt>subsystem</dt> 
<dd>&quot;<code>IBM</code>&quot;</dd> 
<dt>type</dt> 
<dd>The source of the event in the ACPI namespace. The value depends on the model.</dd> 
<dt>notify</dt> 
<dd>Event code (see below).</dd>
</dl> <p>Depending on the ThinkPad model, event codes may vary. On a ThinkPad T41p these are as follows:</p>
 <dl> 
<dt><code>0x01</code></dt> 
<dd>Fn + F1</dd> 
<dt><code>0x02</code></dt> 
<dd>Fn + F2</dd> 
<dt><code>0x03</code></dt> 
<dd>Fn + F3 (LCD backlight)</dd> 
<dt><code>0x04</code></dt> 
<dd>Fn + F4 (Suspend to RAM)</dd> 
<dt><code>0x05</code></dt> 
<dd>Fn + F5 (Bluetooth)</dd> 
<dt><code>0x06</code></dt> 
<dd>Fn + F6</dd> 
<dt><code>0x07</code></dt> 
<dd>Fn + F7 (Screen expand)</dd> 
<dt><code>0x08</code></dt> 
<dd>Fn + F8</dd> 
<dt><code>0x09</code></dt> 
<dd>Fn + F9</dd> 
<dt><code>0x0a</code></dt> 
<dd>Fn + F10</dd> 
<dt><code>0x0b</code></dt> 
<dd>Fn + F11</dd> 
<dt><code>0x0c</code></dt> 
<dd>Fn + F12 (Suspend to disk)</dd> 
<dt><code>0x0d</code></dt> 
<dd>Fn + Backspace</dd> 
<dt><code>0x0e</code></dt> 
<dd>Fn + Insert</dd> 
<dt><code>0x0f</code></dt> 
<dd>Fn + Delete</dd> 
<dt><code>0x10</code></dt> 
<dd>Fn + Home (Brightness up)</dd> 
<dt><code>0x11</code></dt> 
<dd>Fn + End (Brightness down)</dd> 
<dt><code>0x12</code></dt> 
<dd>Fn + PageUp (ThinkLight)</dd> 
<dt><code>0x13</code></dt> 
<dd>Fn + PageDown</dd> 
<dt><code>0x14</code></dt> 
<dd>Fn + Space (Zoom)</dd> 
<dt><code>0x15</code></dt> 
<dd>Volume Up</dd> 
<dt><code>0x16</code></dt> 
<dd>Volume Down</dd> 
<dt><code>0x17</code></dt> 
<dd>Mute</dd> 
<dt><code>0x18</code></dt> 
<dd>Access IBM Button</dd>
</dl> <h3>led(4) Interface</h3>
<p>The <code>acpi_ibm</code> driver provides a led(4) interface for the ThinkLight. The ThinkLight can be made to blink by writing ASCII strings to the /dev/led/thinklight device.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following sysctls are currently implemented:</p>
<dl> 
<dt><var>dev.acpi_ibm.0.initialmask</var></dt> 
<dd>(read-only) Bitmask of ACPI events before the <code>acpi_ibm</code> driver was loaded.</dd> 
<dt><var>dev.acpi_ibm.0.availmask</var></dt> 
<dd>(read-only) Bitmask of all supported ACPI events.</dd> 
<dt><var>dev.acpi_ibm.0.events</var></dt> 
<dd>Enable ACPI events and set the <var>eventmask</var> to <var>availmask</var>. Without the <code>acpi_ibm</code> driver being loaded, only the Fn+F4 button generates an ACPI event.</dd> 
<dt><var>dev.acpi_ibm.0.eventmask</var></dt> 
<dd>Sets the ACPI events which are reported to devd(8). Fn+F3, Fn+F4 and Fn+F12 always generate ACPI events, regardless which value <var>eventmask</var> has. Depending on the ThinkPad model, the meaning of different bits in the <var>eventmask</var> may vary. On a ThinkPad T41p this is a bitwise OR of the following:  <dl> 
<dt><code>1</code></dt> 
<dd>Fn + F1</dd> 
<dt><code>2</code></dt> 
<dd>Fn + F2</dd> 
<dt><code>4</code></dt> 
<dd>Fn + F3 (LCD backlight)</dd> 
<dt><code>8</code></dt> 
<dd>Fn + F4 (Suspend to RAM)</dd> 
<dt><code>16</code></dt> 
<dd>Fn + F5 (Bluetooth)</dd> 
<dt><code>32</code></dt> 
<dd>Fn + F6</dd> 
<dt><code>64</code></dt> 
<dd>Fn + F7 (Screen expand)</dd> 
<dt><code>128</code></dt> 
<dd>Fn + F8</dd> 
<dt><code>256</code></dt> 
<dd>Fn + F9</dd> 
<dt><code>512</code></dt> 
<dd>Fn + F10</dd> 
<dt><code>1024</code></dt> 
<dd>Fn + F11</dd> 
<dt><code>2048</code></dt> 
<dd>Fn + F12 (Suspend to disk)</dd> 
<dt><code>4096</code></dt> 
<dd>Fn + Backspace</dd> 
<dt><code>8192</code></dt> 
<dd>Fn + Insert</dd> 
<dt><code>16384</code></dt> 
<dd>Fn + Delete</dd> 
<dt><code>32768</code></dt> 
<dd>Fn + Home (Brightness up)</dd> 
<dt><code>65536</code></dt> 
<dd>Fn + End (Brightness down)</dd> 
<dt><code>131072</code></dt> 
<dd>Fn + PageUp (ThinkLight)</dd> 
<dt><code>262144</code></dt> 
<dd>Fn + PageDown</dd> 
<dt><code>524288</code></dt> 
<dd>Fn + Space (Zoom)</dd> 
<dt><code>1048576</code></dt> 
<dd>Volume Up</dd> 
<dt><code>2097152</code></dt> 
<dd>Volume Down</dd> 
<dt><code>4194304</code></dt> 
<dd>Mute</dd> 
<dt><code>8388608</code></dt> 
<dd>Access IBM Button</dd> </dl> </dd> 
<dt><var>dev.acpi_ibm.0.hotkey</var></dt> 
<dd>(read-only) Status of several buttons. Every time a button is pressed, the respecting bit is toggled. It is a bitwise OR of the following:  <dl> 
<dt><code>1</code></dt> 
<dd>Home Button</dd> 
<dt><code>2</code></dt> 
<dd>Search Button</dd> 
<dt><code>4</code></dt> 
<dd>Mail Button</dd> 
<dt><code>8</code></dt> 
<dd>Access IBM Button</dd> 
<dt><code>16</code></dt> 
<dd>Zoom</dd> 
<dt><code>32</code></dt> 
<dd>Wireless LAN Button</dd> 
<dt><code>64</code></dt> 
<dd>Video Button</dd> 
<dt><code>128</code></dt> 
<dd>Hibernate Button</dd> 
<dt><code>256</code></dt> 
<dd>ThinkLight Button</dd> 
<dt><code>512</code></dt> 
<dd>Screen Expand</dd> 
<dt><code>1024</code></dt> 
<dd>Brightness Up/Down Button</dd> 
<dt><code>2048</code></dt> 
<dd>Volume Up/Down/Mute Button</dd> </dl> </dd> 
<dt><var>dev.acpi_ibm.0.lcd_brightness</var></dt> 
<dd>Current brightness level of the display.</dd> 
<dt><var>dev.acpi_ibm.0.volume</var></dt> 
<dd>Speaker volume.</dd> 
<dt><var>dev.acpi_ibm.0.mute</var></dt> 
<dd>Indicates, whether the speakers are muted or not.</dd> 
<dt><var>dev.acpi_ibm.0.thinklight</var></dt> 
<dd>Indicates, whether the ThinkLight keyboard light is activated or not.</dd> 
<dt><var>dev.acpi_ibm.0.bluetooth</var></dt> 
<dd>Toggle Bluetooth chip activity.</dd> 
<dt><var>dev.acpi_ibm.0.wlan</var></dt> 
<dd>(read-only) Indicates whether the WLAN chip is active or not.</dd> 
<dt><var>dev.acpi_ibm.0.fan</var></dt> 
<dd>Indicates whether the fan is in automatic (1) or manual (0) mode. Default is automatic mode. This sysctl should be used with extreme precaution, since disabling automatic fan control might overheat the ThinkPad and lead to permanent damage if the <var>fan_level</var> is not set accordingly.</dd> 
<dt><var>dev.acpi_ibm.0.fan_level</var></dt> 
<dd>Indicates at what speed the fan should run when being in manual mode. Valid values range from 0 (off) to 7 (max) and 8. Level 8 is used by the driver to set the fan in unthrottled mode. In this mode, the fan is set to spin freely and will quickly reach a very high speed. Use this mode only if absolutely necessary, e.g., if the system has reached its critical temperature and it is about to shut down. The resulting speed differs from model to model. On a T41p this is as follows:  <dl> 
<dt><code>0</code></dt> 
<dd>off</dd> 
<dt><code>1, 2</code></dt> 
<dd>~3000 RPM</dd> 
<dt><code>3, 4, 5</code></dt> 
<dd>~3600 RPM</dd> 
<dt><code>6, 7</code></dt> 
<dd>~4300 RPM</dd> 
<dt><code>8</code></dt> 
<dd>~6400 RPM (Full-speed, unthrottled)</dd> </dl> </dd> 
<dt><var>dev.acpi_ibm.0.fan_speed</var></dt> 
<dd>(read-only) Fan speed in rounds per minute. A few older ThinkPads report the fan speed in levels ranging from 0 (off) to 7 (max).</dd> 
<dt><var>dev.acpi_ibm.0.thermal</var></dt> 
<dd>(read-only) Shows the readings of up to eight different temperature sensors. Most ThinkPads include six or more temperature sensors but only expose the CPU temperature through acpi_thermal(4). Some ThinkPads have the below sensor layout which might vary depending on the specific model:  <ol> <li>CPU</li> <li>Mini PCI Module</li> <li>HDD</li> <li>GPU</li> <li>Built-in battery</li> <li>UltraBay battery</li> <li>Built-in battery</li> <li>UltraBay battery</li> </ol> </dd> 
<dt><var>dev.acpi_ibm.0.handlerevents</var></dt> 
<dd>devd(8) events handled by <code>acpi_ibm</code> when <var>events</var> is set to 1. Events are specified as a whitespace-separated list of event code in hexadecimal or decimal form. Note that the event maybe handled twice (e.g., Brightness up/down) if ACPI BIOS already handled the event.</dd>
</dl>
<p>Defaults for these sysctls can be set in <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5).</p> <h2>FILES</h2>
<dl> 
<dt>/dev/led/thinklight</dt> 
<dd>ThinkLight led(4) device node</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following can be added to devd.conf(5) in order to pass button events to a /usr/local/sbin/acpi_oem_exec.sh script:</p> <pre>notify 10 {
        match &quot;system&quot;          &quot;ACPI&quot;;
        match &quot;subsystem&quot;       &quot;IBM&quot;;
        action &quot;/usr/local/sbin/acpi_oem_exec.sh $notify ibm&quot;;
};</pre> <p>A possible /usr/local/sbin/acpi_oem_exec.sh script might look like:</p> <pre>#!/bin/sh
#
if [ &quot;$1&quot; = &quot;&quot; -o &quot;$2&quot; = &quot;&quot; ]
then
        echo &quot;usage: $0 notify oem_name&quot;
        exit 1
fi
NOTIFY=`echo $1`
LOGGER=&quot;logger&quot;
CALC=&quot;bc&quot;
BC_PRECOMMANDS=&quot;scale=2&quot;
ECHO=&quot;echo&quot;
CUT=&quot;cut&quot;
MAX_LCD_BRIGHTNESS=7
MAX_VOLUME=14
OEM=$2
DISPLAY_PIPE=/tmp/acpi_${OEM}_display

case ${NOTIFY} in
        0x05)
                LEVEL=`sysctl -n dev.acpi_${OEM}.0.bluetooth`
                if [ &quot;$LEVEL&quot; = &quot;1&quot; ]
                then
                        sysctl dev.acpi_${OEM}.0.bluetooth=0
                        MESSAGE=&quot;bluetooth disabled&quot;
                else
                        sysctl dev.acpi_${OEM}.0.bluetooth=1
                        MESSAGE=&quot;bluetooth enabled&quot;
                fi
                ;;
        0x10|0x11)
                LEVEL=`sysctl -n dev.acpi_${OEM}.0.lcd_brightness`
                PERCENT=`${ECHO} &quot;${BC_PRECOMMANDS} ; \
                         ${LEVEL} / ${MAX_LCD_BRIGHTNESS} * 100&quot; |\
                         ${CALC} | ${CUT} -d . -f 1`
                MESSAGE=&quot;brightness level ${PERCENT}%&quot;
                ;;
        0x12)
                LEVEL=`sysctl -n dev.acpi_${OEM}.0.thinklight`
                if [ &quot;$LEVEL&quot; = &quot;1&quot; ]
                then
                        MESSAGE=&quot;thinklight enabled&quot;
                else
                        MESSAGE=&quot;thinklight disabled&quot;
                fi
                ;;
        0x15|0x16)
                LEVEL=`sysctl -n dev.acpi_${OEM}.0.volume`
                PERCENT=`${ECHO} &quot;${BC_PRECOMMANDS} ; \
                        ${LEVEL} / ${MAX_VOLUME} * 100&quot; | \
                         ${CALC} | ${CUT} -d . -f 1`
                MESSAGE=&quot;volume level ${PERCENT}%&quot;
                ;;
        0x17)
                LEVEL=`sysctl -n dev.acpi_${OEM}.0.mute`
                if [ &quot;$LEVEL&quot; = &quot;1&quot; ]
                then
                        MESSAGE=&quot;volume muted&quot;
                else
                        MESSAGE=&quot;volume unmuted&quot;
                fi
                ;;
        *)
                ;;
esac
${LOGGER} ${MESSAGE}
if [ -p ${DISPLAY_PIPE} ]
then
        ${ECHO} ${MESSAGE} &gt;&gt; ${DISPLAY_PIPE} &amp;
fi
exit 0</pre> <p>The following example specify that event code 0x04 (Suspend to RAM), 0x10 (Brightness up) and 0x11 (Brightness down) are handled by <code>acpi_ibm</code>.</p> <pre>sysctl dev.acpi_ibm.0.handlerevents='0x04 0x10 0x11'</pre> <p>in <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5):</p> <pre>dev.acpi_ibm.0.handlerevents=0x04\ 0x10\ 0x11</pre> <h2>SEE ALSO</h2>
<p>acpi(4), led(4), <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5), devd(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>acpi_ibm</code> device driver first appeared in FreeBSD 6.0.</p> <h2>AUTHORS</h2>
<p>The <code>acpi_ibm</code> driver was written by Takanori Watanabe &lt;<a href="mailto:takawata@FreeBSD.org">takawata@FreeBSD.org</a>&gt; and later mostly rewritten by Markus Brueffer &lt;<a href="mailto:markus@FreeBSD.org">markus@FreeBSD.org</a>&gt;. This manual page was written by Christian Brueffer &lt;<a href="mailto:brueffer@FreeBSD.org">brueffer@FreeBSD.org</a>&gt; and Markus Brueffer &lt;<a href="mailto:markus@FreeBSD.org">markus@FreeBSD.org</a>&gt;.</p>
