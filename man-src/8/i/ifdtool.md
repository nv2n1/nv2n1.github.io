---
title: "ifdtool(8)"
name: "ifdtool"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifdtool/"
description: "ifdtool – Extract and dump Intel Firmware Descriptor information"
---

<p>ifdtool – Extract and dump Intel Firmware Descriptor information</p> <h2>SYNOPSIS</h2>
<pre><code>usage ifdtool [-vhdix?] &lt;filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Extract and dump Intel Firmware Descriptor information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> | <b>--dump</b></dt> 
<dd>dump intel firmware descriptor</dd> 
<dt><b>-f</b> | <b>--layout</b> &lt;filename&gt;</dt> 
<dd>dump regions into a flashrom layout file</dd> 
<dt><b>-F</b> | <b>--fmap-layout</b> &lt;filename&gt;</dt> 
<dd>dump IFD regions into a fmap layout template (.fmd) file</dd> 
<dt><b>-t</b> | <b>--validate</b></dt> 
<dd>Validate that the firmware descriptor layout matches the fmap layout</dd> 
<dt><b>-x</b> | <b>--extract</b></dt> 
<dd>extract intel fd modules</dd> 
<dt><b>-i</b> | <b>--inject</b> &lt;region&gt;:&lt;module&gt;</dt> 
<dd>inject file &lt;module&gt; into region &lt;region&gt;</dd> 
<dt><b>-n</b> | <b>--newlayout</b> &lt;filename&gt;</dt> 
<dd>update regions using a flashrom layout file</dd> 
<dt><b>-O</b> | <b>--output</b> &lt;filename&gt;</dt> 
<dd>output filename</dd> 
<dt><b>-s</b> | <b>--spifreq</b> &lt;17|20|30|33|48|50&gt;</dt> 
<dd>set the SPI frequency</dd> 
<dt><b>-D</b> | <b>--density</b> &lt;512|1|2|4|8|16|32|64&gt;</dt> 
<dd>set chip density (512 in KByte, others in MByte)</dd> 
<dt><b>-C</b> | <b>--chip</b> &lt;0|1|2&gt;</dt> 
<dd>select spi chip on which to operate can only be used once per run: <pre>0 - both chips (default)
1 - first chip
2 - second chip</pre> </dd> 
<dt><b>-e</b> | <b>--em100</b></dt> 
<dd> <pre>set SPI frequency to 20MHz and disable
Dual Output Fast Read Support</pre> </dd> 
<dt><b>-l</b> | <b>--lock</b></dt> 
<dd> <pre>Lock firmware descriptor and ME region</pre> </dd> 
<dt><b>-r</b> | <b>--read</b></dt> 
<dd> <pre>Enable CPU/BIOS read access for ME region</pre> </dd> 
<dt><b>-u</b> | <b>--unlock</b></dt> 
<dd> <pre>Unlock firmware descriptor and ME region</pre> </dd> 
<dt><b>-g</b> | <b>--gpr0-disable</b></dt> 
<dd> <pre>Disable GPR0 (Global Protected Range) register</pre> </dd> 
<dt><b>-E</b> | <b>--gpr0-enable</b></dt> 
<dd> <pre>Enable GPR0 (Global Protected Range) register</pre> </dd> 
<dt><b>-c</b> | <b>--gpr0-status</b></dt> 
<dd> <pre>Checking GPR0 (Global Protected Range) register status</pre> </dd> 
<dt><b>-M</b> | <b>--altmedisable</b> &lt;0|1&gt;</dt> 
<dd> <pre>Set the MeDisable and AltMeDisable (or HAP for skylake or newer platform)
bits to disable ME</pre> </dd> 
<dt><b>-p</b> | <b>--platform</b></dt> 
<dd> <pre>Add platform-specific quirks
adl    - Alder Lake
aplk   - Apollo Lake
cnl    - Cannon Lake
lbg    - Lewisburg PCH
dnv    - Denverton
ehl    - Elkhart Lake
glk    - Gemini Lake
icl    - Ice Lake
ifd2   - IFDv2 Platform
jsl    - Jasper Lake
mtl    - Meteor Lake
sklkbl - Sky Lake/Kaby Lake
tgl    - Tiger Lake
wbg    - Wellsburg</pre> </dd> 
<dt><b>-S</b> | <b>--setpchstrap</b></dt> 
<dd> <pre>Write a PCH strap</pre> </dd> 
<dt><b>-V</b> | <b>--newvalue</b></dt> 
<dd> <pre>The new value to write into PCH strap specified by <b>-S</b></pre> </dd> 
<dt><b>-v</b> | <b>--version</b></dt> 
<dd> <pre>print the version</pre> </dd> 
<dt><b>-h</b> | <b>--help</b></dt> 
<dd> <pre>print this help</pre> </dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>&lt;region&gt; is one of Descriptor, BIOS, ME, GbE, Platform Data, Secondary BIOS, Device Exp1, EC, Device Exp2, IE, 10GbE_0, 10GbE_1, PTT</dt> 

</dl> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>
