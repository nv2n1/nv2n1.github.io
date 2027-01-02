---
title: "bootptest(8)"
name: "bootptest"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bootptest/"
description: "bootptest – send BOOTP queries and print responses"
---

<p>bootptest – send BOOTP queries and print responses</p> <h2>SYNOPSIS</h2>
<pre><code>bootptest [ -f bootfile ] [ -h ] [ -m magic_number ] server-name [template-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>bootptest</b> sends BOOTP requests to the host specified as <i>server-name</i> at one-second intervals until either a response is received, or until ten requests have gone unanswered. After a response is received, <b>bootptest</b> will wait one more second listening for additional responses.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd><i>bootfile</i> Fill in the boot file field of the request with <i>bootfile</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Use the hardware (Ethernet) address to identify the client. By default, the IP address is copied into the request indicating that this client already knows its IP address.</dd> 
<dt><b>-m</b></dt> 
<dd><i>magic_number</i> Initialize the first word of the vendor options field with <i>magic_number</i>.</dd>
</dl>
<p>A <i>template-file</i> may be specified, in which case <b>bootptest</b> uses the (binary) contents of this file to initialize the <i>options</i> area of the request packet.</p> <h2>CREDITS</h2>
<p>The bootptest program is a combination of original and derived works. The main program module (bootptest.c) is original work by Gordon W. Ross &lt;gwr@mc.com&gt;. The packet printing module (print-bootp.c) is a slightly modified version of a file from the BSD tcpdump program.</p>
<p>This program includes software developed by the University of California, Lawrence Berkeley Laboratory and its contributors. (See the copyright notice in print-bootp.c)</p> <h2>SEE ALSO</h2>
<p>bootpd(8)</p> <h2>REFERENCES</h2>
<dl> 
<dt>RFC951</dt> 
<dd>BOOTSTRAP PROTOCOL (BOOTP)</dd> 
<dt>RFC1048</dt> 
<dd>BOOTP Vendor Information Extensions</dd>
</dl>
