---
title: "sane-pie(5)"
name: "sane-pie"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-pie/"
description: "sane-pie – SANE backend for PIE, Devcom and AdLib SCSI flatbed scanners"
---

<p>sane-pie – SANE backend for PIE, Devcom and AdLib SCSI flatbed scanners</p>
 <h2>DESCRIPTION</h2>
<p>The <b>sane-pie</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to PIE, Devcom and AdLib SCSI flatbed scanners. <br/> At present, the following scanners should work with this backend:</p>

<pre>Model:                  Status
----------------------  ------
Devcom 9636PRO          OK
Devcom 9636S            Untested
Devcom 9630S            Untested
ScanAce 1236S           Untested
ScanAce 1230S           Untested
ScanAce II              Untested
ScanAce III             OK
ScanAce Plus            Untested
ScanAce II Plus         Untested
ScanAce III Plus        Untested
ScanAce V               Untested
ScanAce ScanMedia       Untested
ScanAce ScanMedia II    Untested
ScanAce 630S            Untested
ScanAce 636S            Untested
JetScan 630             OK
JetScan 636PRO          Untested</pre> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/pie.conf</i></dt> 
<dd>The backend configuration file</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-pie.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-pie.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7)</p>
 <h2>CONTACT AND BUG-REPORTS</h2>
<p>Please send any information and bug-reports to: <br/> Simon Munton &lt;<i>simon@munton.demon.co.uk</i>&gt;</p>
