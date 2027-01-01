---
title: "acpi_panasonic(4)"
name: "acpi_panasonic"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_panasonic/"
description: "acpi_panasonic – ACPI hotkey driver for Panasonic laptops"
---

<p><code>acpi_panasonic</code> – ACPI hotkey driver for Panasonic laptops</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device acpi_panasonic</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>acpi_panasonic_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_panasonic</code> driver enables such hotkey facilities of various Panasonic laptops as changing LCD brightness, controlling mixer volumes, entering sleep or suspended state and so on. On the following models it is reported to work: Let's note (or Toughbook, outside Japan) CF-R1N, CF-R2A and CF-R3. It may also work on other models as well.</p>
<p>The driver consists of three functionalities. The first is to detect hotkey events and take corresponding actions, which include changing LCD luminance and speaker mute state. The second role is to notify occurrences of the event by way of devctl(4) and eventually to devd(8). The third and last is to provide a way to adjust LCD brightness and sound mute state via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p> <h3>Hotkeys</h3>
<p>There are 9 hotkeys available on the supported hardware:</p>
 <dl> 
<dt><b>Fn+F1</b></dt> 
<dd>Make LCD backlight darker.</dd> 
<dt><b>Fn+F2</b></dt> 
<dd>Make LCD backlight brighter.</dd> 
<dt><b>Fn+F3</b></dt> 
<dd>Switch video output between LCD and CRT. Not supported by the <code>acpi_panasonic</code> driver.</dd> 
<dt><b>Fn+F4</b></dt> 
<dd>Toggle muting the speaker.</dd> 
<dt><b>Fn+F5</b></dt> 
<dd>Turn the mixer volume down.</dd> 
<dt><b>Fn+F6</b></dt> 
<dd>Turn the mixer volume up.</dd> 
<dt><b>Fn+F7</b></dt> 
<dd>Enter suspend-to-RAM state.</dd> 
<dt><b>Fn+F9</b></dt> 
<dd>Show battery status.</dd> 
<dt><b>Fn+F10</b></dt> 
<dd>Enter suspend-to-disk state.</dd>
</dl> <p>Actions are automatically taken within the driver for <b>Fn+F1</b>, <b>Fn+F2</b> and <b>Fn+F4</b>. For the other events such as mixer control and showing battery status, devd(8) should take the role as described below.</p> <h3>devd(8) Events</h3>
<p>When notified to devd(8), the hotkey event provides the following information:</p>
 <dl> 
<dt>system</dt> 
<dd>&quot;<code>ACPI</code>&quot;</dd> 
<dt>subsystem</dt> 
<dd>&quot;<code>Panasonic</code>&quot;</dd> 
<dt>type</dt> 
<dd>The source of the event in ACPI namespace. The value depends on the model but typically &quot;<code>\_SB_.HKEY</code>&quot;.</dd> 
<dt>notify</dt> 
<dd>Event code (see below).</dd>
</dl> <p>Event codes to be generated are assigned as follows:</p> <dl> 
<dt>0x81-0x86, 0x89</dt> 
<dd><b>Fn+F&lt;n&gt;</b> pressed. 0x81 corresponds to <b>Fn+F1</b>, 0x82 corresponds to <b>Fn+F2</b>, and so on.</dd> 
<dt>0x01-0x07, 0x09, 0x1a</dt> 
<dd><b>Fn+F&lt;n&gt;</b> released. 0x01 corresponds to <b>Fn+F1</b>, 0x02 corresponds to <b>Fn+F2</b>, and so on.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following MIBs are available:</p>
<dl> 
<dt><var>hw.acpi.panasonic.lcd_brightness_max</var></dt> 
<dd>The maximum level of brightness. This read-only value is automatically set according to hardware model.</dd> 
<dt><var>hw.acpi.panasonic.lcd_brightness_min</var></dt> 
<dd>The minimum level of brightness. This read-only value is automatically set according to hardware model.</dd> 
<dt><var>hw.acpi.panasonic.lcd_brightness</var></dt> 
<dd>Current brightness level of the LCD (read-write). The value ranges from <var>hw.acpi.panasonic.lcd_brightness_min</var> to <var>hw.acpi.panasonic.lcd_brightness_max</var>.</dd> 
<dt><var>hw.acpi.panasonic.sound_mute</var></dt> 
<dd>A read-write boolean flag to control whether to mute the speaker. The value 1 means to mute and 0 not.</dd>
</dl> <h2>SEE ALSO</h2>
<p>acpi(4), devd.conf(5), devd(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>acpi_panasonic</code> driver first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>acpi_panasonic</code> driver and this manual page were written by OGAWA Takaya &lt;<a href="mailto:t-ogawa@triaez.kaisei.org">t-ogawa@triaez.kaisei.org</a>&gt; and TAKAHASHI Yoshihiro &lt;<a href="mailto:nyan@FreeBSD.org">nyan@FreeBSD.org</a>&gt;.</p>
