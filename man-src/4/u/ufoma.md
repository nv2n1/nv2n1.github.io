---
title: "ufoma(4)"
name: "ufoma"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ufoma/"
description: "ufoma – USB mobile phone support"
---

<p><code>ufoma</code> – USB mobile phone support</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device ufoma</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ufoma_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ufoma</code> driver provides support for USB mobile phone terminals in the subset of the Mobile Computing Promotion Consortium USB Implementation Guideline, which is adopted by FOMA, the NTT DoCoMo 3G system, terminal. These are partly like CDC ACM model based modems, which are supported by umodem(4), but the <code>ufoma</code> driver recognizes a specific USB descriptor that describes its role and interface structure, and it will negotiate its role when the device is open. They support a regular AT command set and the commands can either be multiplexed with the data stream or handled through separate pipes. In the latter case the AT commands have to be given on a device separate from the data device.</p>
<p>The device is accessed through the ucom(4) driver which makes it behave like a <a href="/docs/linux/man/4-tty/">tty</a>(4).</p> <h2>SYSCTLS</h2>
<p>These devices often have a few interface sets and these interfaces have their role, sometimes multiplexed. These roles are identified with the following sysctl MIBs:</p>
<dl> 
<dt><var>dev.ucom.%d.supportmode</var></dt> 
<dd>The modes which are supported by the interface.</dd> 
<dt><var>dev.ucom.%d.currentmode</var></dt> 
<dd>Current mode of the interface.</dd> 
<dt><var>dev.ucom.%d.openmode</var></dt> 
<dd>Mode to transit when the device is open next.</dd>
</dl><p>The modes are as follows:</p><dl> 
<dt><code>modem</code></dt> 
<dd>Accepts AT commands and go and pass packet communication data.</dd> 
<dt><code>handsfree</code></dt> 
<dd>Accepts AT commands but it does not pass data.</dd> 
<dt><code>obex</code></dt> 
<dd>Accepts OBEX frame which is used to exchange telephone book, etc.</dd> 
<dt><code>vendor1</code>, <code>vendor2</code></dt> 
<dd>Vendor specific data may be passed.</dd> 
<dt><code>deactivated</code></dt> 
<dd>When an interface is recognized by the system but not used, the interface will be set to this mode.</dd> 
<dt><code>unlinked</code></dt> 
<dd>When an interface is not yet negotiated, the interface is in this mode.</dd>
</dl> <h2>HARDWARE</h2>
<p>Devices supported by the <code>ufoma</code> driver include:</p>

<ul> <li>SHARP FOMA SH902i</li> <li>KYOCERA PHS AH-K3001V (a.k.a Kyopon)</li> <li>SANYO Vodafone3G V801SA</li>
</ul> <h2>SEE ALSO</h2>
<p>Specification can be found at:</p>

<ul> <li>http://www.nttdocomo.co.jp/corporate/technology/document/foma/index.html</li> <li>http://www.mcpc-jp.org/doclist.htm</li>
</ul>
<p><a href="/docs/linux/man/4-tty/">tty</a>(4), ucom(4), umodem(4), usb(4)</p> <h2>HISTORY</h2>
<p>The <code>ufoma</code> driver appeared in FreeBSD 7.0, partly derived from the umodem(4) code.</p> <h2>BUGS</h2>
<p>Interfaces with multiplexed commands and data and interfaces with commands only are supported.</p>
