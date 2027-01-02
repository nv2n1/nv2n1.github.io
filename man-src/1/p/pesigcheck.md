---
title: "pesigcheck(1)"
name: "pesigcheck"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pesigcheck/"
description: "pesigcheck – tool for verifying UEFI applications"
---

<p><code>pesigcheck</code> – tool for verifying UEFI applications</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pesigcheck</code></td> <td><code>-i</code> <var>file</var> [<code>-n</code>] [<code>-D</code> <var>file</var>] [<code>-X</code> <var>file</var>] [<code>-c</code> <var>file</var>] [<code>-q</code>] [<code>-v</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>pesigcheck</code> is a command line tool for verifying the signature of UEFI applications.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-i</code> <var>file</var> | <code>--in</code> <var>file</var></dt> 
<dd>PE binary <var>file</var> to be checked</dd> 
<dt><code>-n</code> | <code>--no-system-db</code></dt> 
<dd>inhibit the use of DB and DBX from the running system</dd> 
<dt><code>-D</code> <var>file</var> | <code>--dbfile</code> <var>file</var></dt> 
<dd>EFI Signature List or EFI variable <var>file</var> to be used as the allowed security database <p>may be used more than once</p> </dd> 
<dt><code>-X</code> <var>file</var> | <code>--dbxfile</code> <var>file</var></dt> 
<dd>EFI Signature List or EFI variable <var>file</var> to be used as the blacklisted security database <p>may be used more than once</p> </dd> 
<dt><code>-c</code> <var>file</var> | <code>--certfile</code> <var>file</var></dt> 
<dd>DER-encoded certificate Ar file to be added to the allowed security database <p>may be used more than once</p> </dd> 
<dt><code>-q</code> | <code>--quiet</code></dt> 
<dd>be quieter</dd> 
<dt><code>-v</code> | <code>--verbose</code></dt> 
<dd>be more verbose</dd>
</dl> <h2>STANDARDS</h2>
<p><cite>UEFI Specification Working Group, <i>Unified Extensible Firmware Interface (UEFI) Specification Version 2.8</i>, <i>Unified Extensible Firmware Interface Forum</i>, <a href="https://uefi.org/specifications ">https://uefi.org/specifications </a>, March 2019.</cite></p> <h2>SEE ALSO</h2>
<p>authvar(1), pesign(1), efisigdb(1)</p> <h2>AUTHORS</h2>
<p>Peter Jones</p>
