---
title: "acpi_asus_wmi(4)"
name: "acpi_asus_wmi"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_asus_wmi/"
description: "acpi_asus_wmi – Asus Laptop WMI Extras"
---

<p><code>acpi_asus_wmi</code> – Asus Laptop WMI Extras</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device acpi_asus_wmi</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>acpi_asus_wmi_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_asus_wmi</code> driver provides support for the extra WMI-controlled gadgets, such as hotkeys and leds, found on Asus laptops. It allows one to use the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface to manipulate the brightness of the LCD panel and keyboard backlight, power on/off different internal components, such as WiFi, Bluetooth, camera, cardreader, etc, read some sensors. Hotkey events are passed to devd(8) for easy handling in userspace with the default configuration in /etc/devd/asus.conf. Some hotkey events, such as keyboard backlight and touchpad control, are handled inside the driver.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following sysctls are currently implemented:</p>
<dl> 
<dt><var>dev.acpi_asus_wmi.0.handle_keys</var></dt> 
<dd>Specifies whether driver should handle some harwdare keys, such as keyboard backlight, internally.</dd>
</dl>
<p>Number of other variables under the same sysctl branch are model-specific.</p>
<p>Defaults for these variables can be set in <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5), which is parsed at boot-time.</p> <h2>SEE ALSO</h2>
<p>acpi(4), acpi_asus(4), acpi_video(4), <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5), devd(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>acpi_asus_wmi</code> driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt;</p>
