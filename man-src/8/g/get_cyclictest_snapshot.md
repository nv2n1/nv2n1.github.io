---
title: "get_cyclictest_snapshot(8)"
name: "get_cyclictest_snapshot"
section: "8"
letter: "g"
url: "/docs/linux/man/8-get_cyclictest_snapshot/"
description: "get_cyclictest_snapshot – Get a snapshot of running instances of cyclictest"
---

<p># SPDX-License-Identifier: GPL-2.0-or-later</p><h2>NAME</h2>
<p>get_cyclictest_snapshot - Get a snapshot of running instances of cyclictest</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>get_cyclictest_snapshot</code></td> <td>[<b>[-h] [-l] [-s [pid</b> <i>[pid</i>] <br/> [<b>[-p [pid [pid</b> <i>...]]]</i>]</td> </tr>
</table><h2>OPTIONS</h2>
<p>Without options, this program will send USR2 to cyclictest to create a snapshot and then print it out. <br/>
</p>
<dl> 
<dt>Optional arguments:</dt> 
 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-l, --list</b></dt> 
<dd>list the main pid(s) of running instances of cyclictest</dd> 
<dt><b>-s [pid [pid ...]], --snapshot [pid [pid ...]]</b></dt> 
<dd>take a snapshot of running instances of cyclictest <br/> by sending USR2 to cyclictest</dd> 
<dt><b>-p [pid [pid ...]], --print [pid [pid ...]]</b></dt> 
<dd>print the snapshots</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cyclictest</b>(8),</p> <h2>AUTHOR</h2>
<p>get_cyclictest_snapshot was written by John Kacur &lt;jkacur at redhat dot com&gt;</p>
