---
title: "visa(7)"
name: "visa"
section: "7"
letter: "v"
url: "/docs/linux/man/7-visa/"
description: "visa – Virtual Instrument Software Architecture"
---

<p>visa – Virtual Instrument Software Architecture</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;visa.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The Virtual Instrument Software Architecture provides a generic interface for communication with test and measurement equipment.</p> <h3>Resource Names</h3>
<p>Each device is identified by a resource name that specifies the type of connection used, location information and the device type.</p>
<dl> 
<dt><b>USB Devices</b></dt> 
<dd><b>USB</b>[<i>bus</i>]<b>::</b><i>manufacturer</i><b>::</b><i>product</i><b>::</b><i>serial</i>[<b>::</b><i>type</i>] <p>The <i>manufacturer</i> and <i>product</i> identifiers must be given as hexadecimal numbers prefixed with <b>0x</b>. The <i>serial</i> number is mandatory, even if the device would be unique otherwise.</p> </dd> 
<dt><b>Ethernet/VXI-11 Devices</b></dt> 
<dd><b>TCPIP</b>[<i>interface</i>]<b>::</b><i>host</i>[<b>::</b><i>type</i>]</dd>
</dl> <h3>Resource Manager</h3>
<p>Access to resources is mediated through a resource manager; while technically there could be multiple instances, usually only the default resource manager is used.</p>
<p>A handle to the default resource manager can be obtained from the <b>viOpenDefaultRM</b>(3visa) function.</p> <h3>Finding Devices</h3>
<p>If the resource name is not known in advance, the resource manager can be queried for a list of known devices by using the <b>viFindRsrc</b>(3visa) function.</p>
<p>This function returns a <b>ViFindList</b> object (along with the first known resource), and further resource names are then queried from the find list using <b>viFindNext</b>(3visa) before finally freeing the list using <b>viClose</b>(3visa).</p>
