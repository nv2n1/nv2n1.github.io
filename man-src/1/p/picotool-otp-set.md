---
title: "picotool-otp-set(1)"
name: "picotool-otp-set"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-otp-set/"
description: "picotool-otp-set – Set the value of an OTP row/field"
---

<p>picotool-otp-set – Set the value of an OTP row/field</p> <h2>SYNOPSIS</h2>
<pre><code>picotool otp set [-c &lt;copies&gt;] [-r] [-e] [-s] [-i &lt;filename&gt;] [-z] &lt;selector&gt; &lt;value&gt; [device-selection]</code></pre><h2>OPTIONS</h2>
<p>Redundancy/Error Correction Overrides</p>
<dl> 
<dt><b>-c</b> &lt;<i>copies</i>&gt;</dt> 
<dd>Write multiple redundant values</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Set raw 24-bit values</dd> 
<dt><b>-e</b>, <b>--ecc</b></dt> 
<dd>Use error correction</dd> 
<dt><b>-s</b>, <b>--set-bits</b></dt> 
<dd>Set bits only</dd> 
<dt><b>-i</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Include extra otp definition</dd> 
<dt>&lt;<i>value</i>&gt;</dt> 
<dd>The value to set</dd>
</dl>
<p>Row/Field Selection</p>
<dl> 
<dt><b>-z</b>, <b>--fuzzy</b></dt> 
<dd>Allow fuzzy name searches in selector vs exact match</dd> 
<dt>&lt;<i>selector</i>&gt;</dt> 
<dd>The row/field selector, which can select a whole row:</dd>
</dl>
<p>ROW_NAME to select a whole row by name. ROW_NUMBER to select a whole row by number. PAGE:PAGE_ROW_NUMBER to select a whole row by page and number within page.</p>
<p>... or can select a single field/subset of a row (where ROW_SEL is one of the above row selectors):</p>
<p>ROW_SEL.FIELD_NAME to select a field within a row by name. ROW_SEL.n-m to select a range of bits within a row. ROW_SEL.n to select a single bit within a row. .FIELD_NAME to select any row’s field by name.</p> <h2>TARGET SELECTION</h2>
<p>Target device selection</p>
<dl> 
<dt><b>--bus</b> &lt;<i>bus</i>&gt;</dt> 
<dd>Filter devices by USB bus number</dd> 
<dt><b>--address</b> &lt;<i>addr</i>&gt;</dt> 
<dd>Filter devices by USB device address</dd> 
<dt><b>--vid</b> &lt;<i>vid</i>&gt;</dt> 
<dd>Filter by vendor id</dd> 
<dt><b>--pid</b> &lt;<i>pid</i>&gt;</dt> 
<dd>Filter by product id</dd> 
<dt><b>--ser</b> &lt;<i>ser</i>&gt;</dt> 
<dd>Filter by serial number</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force a device not in BOOTSEL mode but running compatible code toreset so the command can be executed. After executing the command(unless the command itself is a `reboot') the device will berebooted back to application mode</dd> 
<dt><b>-F</b>, <b>--force-no-reboot</b></dt> 
<dd>Force a device not in BOOTSEL mode but running compatible code toreset so the command can be executed. After executing the command(unless the command itself is a `reboot') the device will be leftconnected and accessible to picotool, but without the USB drivemounted</dd>
</dl>
