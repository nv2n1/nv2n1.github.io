---
title: "acpi_wmi(4)"
name: "acpi_wmi"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_wmi/"
description: "acpi_wmi – ACPI to WMI mapping driver"
---

<p><code>acpi_wmi</code> – ACPI to WMI mapping driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device acpi_wmi</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>acpi_wmi_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_wmi</code> driver provides an interface for vendor specific WMI implementations (e.g. HP and Acer laptops). It creates /dev/wmistat%d, which can be read to get information about GUIDs found in the system.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/wmistat%d</dt> 
<dd>WMI status device.</dd>
</dl> <h2>EXAMPLES</h2> <pre># cat /dev/wmistat0
GUID                                  INST EXPE METH STR EVENT OID
{5FB7F034-2C63-45E9-BE91-3D44E2C707E4}   1 NO   WMAA NO  NO    AA
{95F24279-4D7B-4334-9387-ACCDC67EF61C}   1 NO   NO   NO  0x80+ -
{2B814318-4BE8-4707-9D84-A190A859B5D0}   1 NO   NO   NO  0xA0  -
{05901221-D566-11D1-B2F0-00A0C9062910}   1 NO   NO   NO  NO    AB
{1F4C91EB-DC5C-460B-951D-C7CB9B4B8D5E}   1 NO   WMBA NO  NO    BA
{2D114B49-2DFB-4130-B8FE-4A3C09E75133}  57 NO   NO   NO  NO    BC
{988D08E3-68F4-4C35-AF3E-6A1B8106F83C}  20 NO   NO   NO  NO    BD
{14EA9746-CE1F-4098-A0E0-7045CB4DA745}   1 NO   NO   NO  NO    BE
{322F2028-0F84-4901-988E-015176049E2D}   2 NO   NO   NO  NO    BF
{8232DE3D-663D-4327-A8F4-E293ADB9BF05}   0 NO   NO   NO  NO    BG
{8F1F6436-9F42-42C8-BADC-0E9424F20C9A}   0 NO   NO   NO  NO    BH
{8F1F6435-9F42-42C8-BADC-0E9424F20C9A}   0 NO   NO   NO  NO    BI</pre> <h2>SEE ALSO</h2>
<p>acpi(4)</p> <h2>HISTORY</h2>
<p>The <code>acpi_wmi</code> device driver first appeared in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>The <code>acpi_wmi</code> driver was written by Michael Gmelin &lt;<a href="mailto:freebsd@grem.de">freebsd@grem.de</a>&gt;.</p>
<p>Work has been inspired by the Linux acpi-wmi driver written by Carlos Corbacho.</p>
<p>See http://www.microsoft.com/whdc/system/pnppwr/wmi/wmi-acpi.mspx for the specification of ACPI-WMI.</p>
<p>This manual page was written by Michael Gmelin &lt;<a href="mailto:freebsd@grem.de">freebsd@grem.de</a>&gt;.</p>
