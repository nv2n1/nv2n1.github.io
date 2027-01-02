---
title: "authvar(1)"
name: "authvar"
section: "1"
letter: "a"
url: "/docs/linux/man/1-authvar/"
description: "authvar – handles authenticated variables for pesign"
---

<p><code>authvar</code> – handles authenticated variables for pesign</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>authvar</code></td> <td>⟨<code>-a</code> | <code>-c</code> | <code>-s</code>⟩ <code>-N</code> <var>{guid}</var> <code>-n</code> <var>name</var> ⟨<code>-v</code> <var>value</var> | <code>-f</code> <var>file</var>⟩ [<code>-t</code> <var>time</var>] [<code>-d</code> <var>directory</var>] [<code>-S</code> <var>nickname</var>] [<code>-i</code> <var>file</var>] [<code>-e</code> <var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>authvar</code> is a command line utility for handling authenticated UEFI variables.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-a</code> | <code>--append</code></dt> 
<dd>Append to variable</dd> 
<dt><code>-c</code> | <code>--clear</code></dt> 
<dd>Clear variable</dd> 
<dt><code>-s</code> | <code>--set</code></dt> 
<dd>set variable</dd> 
<dt><code>-N</code> ⟨{guid} | namespace⟩ | <code>--namespace</code> ⟨{guid} | namespace⟩</dt> 
<dd>Variable is in <var>namespace</var> or <var>{guid}</var> (default: global) <p>Use <code>-N</code> <var>help</var> to list namespaces.</p> </dd> 
<dt><code>-n</code> <var>name</var> | <code>--name</code> <var>name</var></dt> 
<dd>Variable <var>name</var></dd> 
<dt><code>-v</code> <var>value</var> | <code>--value</code> <var>value</var></dt> 
<dd>Set or append <var>value</var> to variable</dd> 
<dt><code>-f</code> <var>file</var> | <code>--valuefile</code> <var>file</var></dt> 
<dd>Read value from <var>file</var></dd> 
<dt><code>-t</code> <var>time</var> | <code>--timestamp</code> <var>time</var></dt> 
<dd>Timestamp for the variable (default: now)</dd> 
<dt><code>-d</code> <var>directory</var> | <code>--certdir</code> <var>directory</var></dt> 
<dd>Specify nss certificate database <var>directory</var> (default: /etc/pki/pesign)</dd> 
<dt><code>-S</code> <var>nickname</var> | <code>--sign</code> <var>nickname</var></dt> 
<dd>Sign variable with certificate <var>nickname</var> from the NSS database</dd> 
<dt><code>-i</code> <var>file</var> | <code>--import</code> <var>file</var></dt> 
<dd>Import variable from <var>file</var></dd> 
<dt><code>-e</code> <var>file</var> | <code>--export</code> <var>file</var></dt> 
<dd>Export variable to <var>file</var> instead of setting it in firmware</dd>
</dl> <h2>STANDARDS</h2>
<p><cite>B. Kaliski, <i>PKCS #7: Cryptographic Message Syntax v1.5</i>, <i>Internet Engineering Task Force</i>, RFC 2315, <a href="https://tools.ietf.org/html/rfc2315 ">https://tools.ietf.org/html/rfc2315 </a>, March 1998.</cite></p>
<p><cite>K. Moriarty, M. Nyström, S. Parkinson, A. Rusch, and M. Scott, <i>PKCS #12: Personal Information Exchange Syntax v1.1</i>, <i>Internet Engineering Task Force</i>, RFC 7292, <a href="https://tools.ietf.org/html/rfc7292 ">https://tools.ietf.org/html/rfc7292 </a>, July 2014.</cite></p>
<p><cite>PKCS11 Technical Committee, <i>PKCS#11: Cryptographic Token Interface Standard</i>, <i>OASIS</i>, <a href="https://www.cryptsoft.com/pkcs11doc/ ">https://www.cryptsoft.com/pkcs11doc/ </a>.</cite></p>
<p><cite>UEFI Specification Working Group, <i>Unified Extensible Firmware Interface (UEFI) Specification Version 2.8</i>, <i>Unified Extensible Firmware Interface Forum</i>, <a href="https://uefi.org/specifications ">https://uefi.org/specifications </a>, March 2019.</cite></p> <h2>SEE ALSO</h2>
<p>pesign(1), <a href="/docs/linux/man/1-certutil/">certutil</a>(1)</p> <h2>AUTHORS</h2>
<p>Peter Jones</p>
