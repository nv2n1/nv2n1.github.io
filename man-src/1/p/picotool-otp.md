---
title: "picotool-otp(1)"
name: "picotool-otp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-otp/"
description: "picotool-otp – Commands related to the RP2350 OTP (One-Time-Programmable) Memory"
---

<p>picotool-otp – Commands related to the RP2350 OTP (One-Time-Programmable) Memory</p> <h2>SYNOPSIS</h2>
<p>picotool otp list [-p] [-n] [-f] [-i &lt;filename&gt;] [&lt;selector&gt;..]</p><p>picotool otp get [-c &lt;copies&gt;] [-r] [-e] [-n] [-i &lt;filename&gt;] [device-selection] [-z] [&lt;selector&gt;..]</p><p>picotool otp set [-c &lt;copies&gt;] [-r] [-e] [-s] [-i &lt;filename&gt;] [-z] &lt;selector&gt; &lt;value&gt; [device-selection]</p><p>picotool otp load [-r] [-e] [-s &lt;row&gt;] [-i &lt;filename&gt;] &lt;filename&gt; [-t &lt;type&gt;] [device-selection]</p><p>picotool otp dump [-r] [-e] [-p] [--output &lt;filename&gt;] [device-selection]</p><p>picotool otp dump [-r] [-e] [-p] [--output &lt;filename&gt;] &lt;input&gt; [-t &lt;type&gt;]</p><p>picotool otp permissions &lt;filename&gt; [--led &lt;pin&gt;] [--hash] [--sign] &lt;key&gt; [device-selection]</p><p>picotool otp white-label -s &lt;row&gt; &lt;filename&gt; [device-selection]</p><h2>SUB COMMANDS</h2>
<dl> 
<dt><b>list</b></dt> 
<dd>List matching known registers/fields</dd> 
<dt><b>get</b></dt> 
<dd>Get the value of one or more OTP registers/fields (RP2350only)</dd> 
<dt><b>set</b></dt> 
<dd>Set the value of an OTP row/field (RP2350 only)</dd> 
<dt><b>load</b></dt> 
<dd>Load the row range stored in a file into OTP and verify. Datais 2 bytes/row for ECC, 4 bytes/row for raw (MSB is ignored).(RP2350 only)</dd> 
<dt><b>dump</b></dt> 
<dd>Dump entire OTP (RP2350 only)</dd> 
<dt><b>permissions</b></dt> 
<dd>Set the OTP access permissions (RP2350 only)</dd> 
<dt><b>white-label</b></dt> 
<dd>Set the white labelling values in OTP (RP2350 only)</dd>
</dl>
