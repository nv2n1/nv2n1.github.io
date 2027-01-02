---
title: "wj200_vfd(1)"
name: "wj200_vfd"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wj200_vfd/"
description: "wj200_vfd – Hitachi wj200 modbus driver"
---

<p>wj200_vfd – Hitachi wj200 modbus driver</p> <h2>SYNOPSIS</h2>
<pre><code>wj200_vfd</code></pre><h2>PINS</h2>
<dl> 
<dt><b>wj200-vfd.<i>N</i><b>.commanded-frequency</b> float in </b></dt> 
<dd>Frequency of vfd</dd> 
<dt><b>wj200-vfd.<i>N</i><b>.reverse</b> bit in </b></dt> 
<dd>1 when reverse 0 when forward</dd> 
<dt><b>wj200-vfd.<i>N</i><b>.run</b> bit in </b></dt> 
<dd>run the vfd</dd> 
<dt><b>wj200-vfd.<i>N</i><b>.enable</b> bit in </b></dt> 
<dd>1 to enable the vfd. 0 will remote trip the vfd, thereby disabling it.</dd> 
<dt><b>wj200-vfd.<i>N</i><b>.is-running</b> bit out </b></dt> 
<dd>1 when running</dd> 
<dt><b>wj200-vfd.<i>N</i><b>.is-at-speed</b> bit out </b></dt> 
<dd>1 when running at assigned frequency</dd> 
<dt><b>wj200-vfd.<i>N</i><b>.is-ready</b> bit out </b></dt> 
<dd>1 when vfd is ready to run</dd> 
<dt><b>wj200-vfd.<i>N</i><b>.is-alarm</b> bit out </b></dt> 
<dd>1 when vfd alarm is set</dd> 
<dt><b>wj200-vfd.<i>N</i><b>.motor-current</b> float out </b></dt> 
<dd>Output current in amps</dd> 
<dt><b>wj200-vfd.<i>N</i><b>.heatsink-temp</b> float out </b></dt> 
<dd>Temperature of drive heatsink</dd> 
<dt><b>wj200-vfd.<i>N</i><b>.watchdog-out</b> bit out </b></dt> 
<dd>Alternates between 1 and 0 after every update cycle. Feed into a watchdog component to ensure vfd driver is communicating with the vfd properly.</dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt><b>wj200-vfd.<i>N</i><b>.mbslaveaddr</b> u32 rw </b></dt> 
<dd>Modbus slave address</dd>
</dl> <h2>LICENSE</h2>
<p>GPLv2 or greater</p>
