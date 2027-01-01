---
title: "acpi_hp(4)"
name: "acpi_hp"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_hp/"
description: "acpi_hp – ACPI extras driver for HP laptops"
---

<p><code>acpi_hp</code> – ACPI extras driver for HP laptops</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device acpi_hp</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>acpi_hp_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_hp</code> driver provides support for ACPI-controlled features found on HP laptops that use a WMI enabled BIOS (e.g., HP Compaq 8510p and 6510p).</p>
<p>The main purpose of this driver is to provide an interface, accessible via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), devd(8) and devfs(8), through which applications can determine and change the status of various laptop components and BIOS settings.</p> <h3>devd(8) Events</h3>
<p>Devd events received by devd(8) provide the following information:</p>
 <dl> 
<dt>system</dt> 
<dd>&quot;<code>ACPI</code>&quot;</dd> 
<dt>subsystem</dt> 
<dd>&quot;<code>HP</code>&quot;</dd> 
<dt>type</dt> 
<dd>The source of the event in the ACPI namespace. The value depends on the model.</dd> 
<dt>notify</dt> 
<dd>Event code (see below).</dd>
</dl> <p>Event codes:</p>
 <dl> 
<dt><code>0xc0</code></dt> 
<dd>WLAN on air status changed to 0 (not on air)</dd> 
<dt><code>0xc1</code></dt> 
<dd>WLAN on air status changed to 1 (on air)</dd> 
<dt><code>0xd0</code></dt> 
<dd>Bluetooth on air status changed to 0 (not on air)</dd> 
<dt><code>0xd1</code></dt> 
<dd>Bluetooth on air status changed to 1 (on air)</dd> 
<dt><code>0xe0</code></dt> 
<dd>WWAN on air status changed to 0 (not on air)</dd> 
<dt><code>0xe1</code></dt> 
<dd>WWAN on air status changed to 1 (on air)</dd>
</dl> <h3>devfs(8) Device</h3>
<p>You can read /dev/hpcmi to see your current BIOS settings. The detail level can be adjusted by setting the sysctl <var>cmi_detail</var> as described below.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following sysctls are currently implemented:</p> <h3>WLAN:</h3>
<dl> 
<dt><var>dev.acpi_hp.0.wlan_enabled</var></dt> 
<dd>Toggle WLAN chip activity.</dd> 
<dt><var>dev.acpi_hp.0.wlan_radio</var></dt> 
<dd>(read-only) WLAN radio status (controlled by hardware switch)</dd> 
<dt><var>dev.acpi_hp.0.wlan_on_air</var></dt> 
<dd>(read-only) WLAN on air (chip enabled, hardware switch enabled + enabled in BIOS)</dd> 
<dt><var>dev.acpi_hp.0.wlan_enabled_if_radio_on</var></dt> 
<dd>If set to 1, the WLAN chip will be enabled if the radio is turned on</dd> 
<dt><var>dev.acpi_hp.0.wlan_disable_if_radio_off</var></dt> 
<dd>If set to 1, the WLAN chip will be disabled if the radio is turned off</dd>
</dl> <h3>Bluetooth:</h3>
<dl> 
<dt><var>dev.acpi_hp.0.bt_enabled</var></dt> 
<dd>Toggle Bluetooth chip activity.</dd> 
<dt><var>dev.acpi_hp.0.bt_radio</var></dt> 
<dd>(read-only) Bluetooth radio status (controlled by hardware switch)</dd> 
<dt><var>dev.acpi_hp.0.bt_on_air</var></dt> 
<dd>(read-only) Bluetooth on air (chip enabled, hardware switch enabled + enabled in BIOS)</dd> 
<dt><var>dev.acpi_hp.0.bt_enabled_if_radio_on</var></dt> 
<dd>If set to 1, the Bluetooth chip will be enabled if the radio is turned on</dd> 
<dt><var>dev.acpi_hp.0.bt_disable_if_radio_off</var></dt> 
<dd>If set to 1, the Bluetooth chip will be disabled if the radio is turned off</dd>
</dl> <h3>WWAN:</h3>
<dl> 
<dt><var>dev.acpi_hp.0.wwan_enabled</var></dt> 
<dd>Toggle WWAN chip activity.</dd> 
<dt><var>dev.acpi_hp.0.wwan_radio</var></dt> 
<dd>(read-only) WWAN radio status (controlled by hardware switch)</dd> 
<dt><var>dev.acpi_hp.0.wwan_on_air</var></dt> 
<dd>(read-only) WWAN on air (chip enabled, hardware switch enabled + enabled in BIOS)</dd> 
<dt><var>dev.acpi_hp.0.wwan_enabled_if_radio_on</var></dt> 
<dd>If set to 1, the WWAN chip will be enabled if the radio is turned on</dd> 
<dt><var>dev.acpi_hp.0.wwan_disable_if_radio_off</var></dt> 
<dd>If set to 1, the WWAN chip will be disabled if the radio is turned off</dd>
</dl> <h3>Misc:</h3>
<dl> 
<dt><var>dev.acpi_hp.0.als_enabled</var></dt> 
<dd>Toggle ambient light sensor (ALS)</dd> 
<dt><var>dev.acpi_hp.0.display</var></dt> 
<dd>(read-only) Display status (bitmask)</dd> 
<dt><var>dev.acpi_hp.0.hdd_temperature</var></dt> 
<dd>(read-only) HDD temperature</dd> 
<dt><var>dev.acpi_hp.0.is_docked</var></dt> 
<dd>(read-only) Docking station status (1 if docked)</dd> 
<dt><var>dev.acpi_hp.0.cmi_detail</var></dt> 
<dd>Bitmask to control detail level in /dev/hpcmi output (values can be ORed). <dl> 
<dt><code>0x01</code></dt> 
<dd>Show path component of BIOS setting</dd> 
<dt><code>0x02</code></dt> 
<dd>Show a list of valid options for the BIOS setting</dd> 
<dt><code>0x04</code></dt> 
<dd>Show additional flags of BIOS setting (ReadOnly etc.)</dd> 
<dt><code>0x08</code></dt> 
<dd>Query highest BIOS entry instance. This is broken on many HP models and therefore disabled by default.</dd> </dl> </dd> 
<dt><var>dev.acpi_hp.0.verbose</var></dt> 
<dd>(read-only) Set verbosity level</dd>
</dl>
<p>Defaults for these sysctls can be set in <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5).</p> <h2>HARDWARE</h2>
<p>The <code>acpi_hp</code> driver has been reported to support the following hardware:</p>

<ul> <li>HP Compaq 8510p</li> <li>HP Compaq nx7300</li>
</ul>
<p>It should work on most HP laptops that feature a WMI enabled BIOS.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/hpcmi</dt> 
<dd>Interface to read BIOS settings</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following can be added to devd.conf(5) in order disable the LAN interface when WLAN on air and reenable if it is not:</p> <pre>notify 0 {
	match &quot;system&quot;          &quot;ACPI&quot;;
	match &quot;subsystem&quot;       &quot;HP&quot;;
	match &quot;notify&quot;          &quot;0xc0&quot;;
	action                  &quot;ifconfig em0 up&quot;;
};

notify 0 {
	match &quot;system&quot;          &quot;ACPI&quot;;
	match &quot;subsystem&quot;       &quot;HP&quot;;
	match &quot;notify&quot;          &quot;0xc1&quot;;
	action                  &quot;ifconfig em0 down&quot;;
};</pre> <p>Enable the ambient light sensor:</p> <pre>sysctl dev.acpi_hp.0.als_enabled=1</pre> <p>Enable Bluetooth:</p> <pre>sysctl dev.acpi_hp.0.bt_enabled=1</pre> <p>Get BIOS settings:</p> <pre>cat /dev/hpcmi

Serial Port                                Disable
Infrared Port                              Enable
Parallel Port                              Disable
Flash Media Reader                         Disable
USB Ports including Express Card slot      Enable
1394 Port                                  Enable
Cardbus Slot                               Disable
Express Card Slot                          Disable
(...)</pre> <p>Set maximum detail level for /dev/hpcmi output:</p> <pre>sysctl dev.acpi_hp.0.cmi_detail=7</pre> <h2>SEE ALSO</h2>
<p>acpi(4), acpi_wmi(4), <a href="/docs/linux/man/5-sysctl-conf/">sysctl.conf</a>(5), devd(8), devfs(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>acpi_hp</code> device driver first appeared in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>The <code>acpi_hp</code> driver was written by Michael Gmelin &lt;<a href="mailto:freebsd@grem.de">freebsd@grem.de</a>&gt;.</p>
<p>It has been inspired by hp-wmi driver, which implements a subset of these features (hotkeys) on Linux.</p>
<dl> 
<dt>HP CMI whitepaper:</dt> 
<dd>http://h20331.www2.hp.com/Hpsub/downloads/cmi_whitepaper.pdf</dd> 
<dt>wmi-hp for Linux:</dt> 
<dd>http://www.kernel.org</dd> 
<dt>WMI and ACPI:</dt> 
<dd>http://www.microsoft.com/whdc/system/pnppwr/wmi/wmi-acpi.mspx</dd>
</dl>
<p>This manual page was written by Michael Gmelin &lt;<a href="mailto:freebsd@grem.de">freebsd@grem.de</a>&gt;.</p> <h2>BUGS</h2>
<p>This driver is experimental and has only been tested on i386 on an HP Compaq 8510p which featured all supported wireless devices (WWAN/BT/WLAN). Expect undefined results when operating on different hardware.</p>
<p>Loading the driver is slow. Reading from /dev/hpcmi is even slower.</p>
<p>Additional features like HP specific sensor readings or writing BIOS settings are not supported.</p>
