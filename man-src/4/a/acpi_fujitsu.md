---
title: "acpi_fujitsu(4)"
name: "acpi_fujitsu"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_fujitsu/"
description: "acpi_fujitsu – Fujitsu Laptop Extras"
---

<p><code>acpi_fujitsu</code> – Fujitsu Laptop Extras</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device acpi_fujitsu</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>acpi_fujitsu_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_fujitsu</code> driver enables the ACPI-controlled buttons on Fujitsu notebooks. The button events are sent to userspace via devd(8), and a <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface is provided to simulate the hardware events.</p>
<p>Using this driver, one can control the brightness of the display, the volume of the speakers, and the internal (eraserhead) mouse pointer.</p> <h2>SYSCTL VARIABLES</h2>
<p>These sysctls are currently implemented:</p>
<dl> 
<dt><var>hw.acpi.fujitsu.lcd_brightness</var></dt> 
<dd>Makes the LCD backlight brighter or dimmer.</dd> 
<dt><var>hw.acpi.fujitsu.pointer_enable</var></dt> 
<dd>Enables or disables the internal mouse pointer.</dd> 
<dt><var>hw.acpi.fujitsu.volume</var></dt> 
<dd>Controls the speaker volume.</dd> 
<dt><var>hw.acpi.fujitsu.mute</var></dt> 
<dd>Mutes the speakers.</dd>
</dl>
<p>Defaults for these sysctls can be set in <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5).</p> <h2>EXAMPLES</h2>
<p>The following can be added to devd.conf(5) in order to pass button events to a /usr/local/sbin/acpi_oem_exec.sh script:</p> <pre>notify 10 {
        match &quot;system&quot;		&quot;ACPI&quot;;
        match &quot;subsystem&quot;	&quot;FUJITSU&quot;;
        action &quot;/usr/local/sbin/acpi_oem_exec.sh $notify fujitsu&quot;;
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
MAX_VOLUME=16
OEM=$2
DISPLAY_PIPE=/tmp/acpi_${OEM}_display

case ${NOTIFY} in
        0x00)
                LEVEL=`sysctl -n hw.acpi.${OEM}.mute`
                if [ &quot;$LEVEL&quot; = &quot;1&quot; ]
                then
                        MESSAGE=&quot;volume muted&quot;
                else
                        MESSAGE=&quot;volume unmuted&quot;
                fi
                ;;
        0x01)
                LEVEL=`sysctl -n hw.acpi.${OEM}.pointer_enable`
                if [ &quot;$LEVEL&quot; = &quot;1&quot; ]
                then
                        MESSAGE=&quot;pointer enabled&quot;
                else
                        MESSAGE=&quot;pointer disabled&quot;
                fi
                ;;
        0x02)
                LEVEL=`sysctl -n hw.acpi.${OEM}.lcd_brightness`
                PERCENT=`${ECHO} &quot;${BC_PRECOMMANDS} ; \
			 ${LEVEL} / ${MAX_LCD_BRIGHTNESS} * 100&quot; |\
			 ${CALC} | ${CUT} -d . -f 1`
                MESSAGE=&quot;brightness level ${PERCENT}%&quot;
                ;;
        0x03)
                LEVEL=`sysctl -n hw.acpi.${OEM}.volume`
                PERCENT=`${ECHO} &quot;${BC_PRECOMMANDS} ; \
			${LEVEL} / ${MAX_VOLUME} * 100&quot; | \
			 ${CALC} | ${CUT} -d . -f 1`
                MESSAGE=&quot;volume level ${PERCENT}%&quot;
                ;;
        *)
                ;;
        esac
        ${LOGGER} ${MESSAGE}
        if [ -p ${DISPLAY_PIPE} ]
        then
                ${ECHO} ${MESSAGE} &gt;&gt; ${DISPLAY_PIPE} &amp;
        fi
exit 0</pre> <h2>SEE ALSO</h2>
<p>acpi(4), <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5), devd(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>acpi_fujitsu</code> driver first appeared in FreeBSD 5.4.</p> <h2>AUTHORS</h2>
<p>The <code>acpi_fujitsu</code> driver was written by Sean Bullington &lt;<a href="mailto:shegget@gmail.com">shegget@gmail.com</a>&gt;, Anish Mistry &lt;<a href="mailto:mistry.7@osu.edu">mistry.7@osu.edu</a>&gt;, and Marc Santcroos &lt;<a href="mailto:marks@ripe.net">marks@ripe.net</a>&gt;.</p>
<p>This manual page was written by Philip Paeps &lt;<a href="mailto:philip@FreeBSD.org">philip@FreeBSD.org</a>&gt;.</p>
