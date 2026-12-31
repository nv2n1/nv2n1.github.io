---
title: "string2key(8)"
name: "string2key"
section: "8"
letter: "s"
url: "/docs/linux/man/8-string2key/"
description: "string2key – map a password into a key"
---

<p><code>string2key</code> – map a password into a key</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>string2key</code></td> <td>[<code>-5</code> | <code>--version5</code>] [<code>-4</code> | <code>--version4</code>] [<code>-a</code> | <code>--afs</code>] [<code>-c</code> <var>cell</var> | <code>--cell=</code><var>cell</var>] [<code>-w</code> <var>password</var> | <code>--password=</code><var>password</var>] [<code>-p</code> <var>principal</var> | <code>--principal=</code><var>principal</var>] [<code>-k</code> <var>string</var> | <code>--keytype=</code><var>string</var>] <var>password</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>string2key</code> performs the string-to-key function. This is useful when you want to handle the raw key instead of the password. Supported options:</p>
<dl> 
<dt><code>-5</code>, <code>--version5</code></dt> 
<dd>Output Kerberos v5 string-to-key</dd> 
<dt><code>-4</code>, <code>--version4</code></dt> 
<dd>Output Kerberos v4 string-to-key</dd> 
<dt><code>-a</code>, <code>--afs</code></dt> 
<dd>Output AFS string-to-key</dd> 
<dt><code>-c</code> <var>cell</var>, <code>--cell=</code><var>cell</var></dt> 
<dd>AFS cell to use</dd> 
<dt><code>-w</code> <var>password</var>, <code>--password=</code><var>password</var></dt> 
<dd>Password to use</dd> 
<dt><code>-p</code> <var>principal</var>, <code>--principal=</code><var>principal</var></dt> 
<dd>Kerberos v5 principal to use</dd> 
<dt><code>-k</code> <var>string</var>, <code>--keytype=</code><var>string</var></dt> 
<dd>Keytype</dd> 
<dt><code>--version</code></dt> 
<dd>print version</dd> 
<dt><code>--help</code></dt> <dd style="width: auto;"> </dd>
</dl>
