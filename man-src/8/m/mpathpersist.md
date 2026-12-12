---
title: "mpathpersist(8)"
name: "mpathpersist"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mpathpersist/"
description: "mpathpersist"
---

<p>mpathpersist</p>
<h2>Synopsis</h2>
<p><code>mpathpersist</code> [<i>OPTIONS</i>] [<i>DEVICE</i>]</p>
<h2>Description</h2>
<dl>
<dd>Options:</dd>
<dt><code>--verbose</code>|-v level</dt>
<dd>verbosity level</dd>
<dt>0</dt>
<dd>Critical and error messages</dd>
<dt>1</dt>
<dd>Warning messages</dd>
<dt>2</dt>
<dd>Informational messages</dd>
<dt>3</dt>
<dd>Informational messages with trace enabled</dd>
<dt><code>--clear</code>|-C</dt>
<dd>PR Out: Clear</dd>
<dt><code>--device</code>=<i>DEVICE</i>|-d DEVICE</dt>
<dd>query or change DEVICE</dd>
<dt><code>--help</code>|-h</dt>
<dd>output this usage message</dd>
<dt><code>--hex</code>|-H</dt>
<dd>output response in hex</dd>
<dt><code>--in</code>|-i</dt>
<dd>request PR In command</dd>
<dt><code>--out</code>|-o</dt>
<dd>request PR Out command</dd>
<dt><code>--param-aptpl</code>|-Z</dt>
<dd>PR Out parameter &#8216;APTPL&#8217;</dd>
<dt><code>--read-keys</code>|-k</dt>
<dd>PR In: Read Keys</dd>
<dt><code>--param-sark</code>=<i>SARK</i>|-S SARK</dt>
<dd>PR Out parameter service action reservation key (SARK is in hex)</dd>
<dt><code>--preempt</code>|-P</dt>
<dd>PR Out: Preempt</dd>
<dt><code>--preempt-abort</code>|-A</dt>
<dd>PR Out: Preempt and Abort</dd>
<dt><code>--prout-type</code>=<i>TYPE</i>|-T TYPE</dt>
<dd>PR Out command type</dd>
<dt><code>--read-status</code>|-s</dt>
<dd>PR In: Read Full Status</dd>
<dt><code>--read-keys</code>|-k</dt>
<dd>PR In: Read Keys</dd>
<dt><code>--read-reservation</code>|-r</dt>
<dd>PR In: Read Reservation</dd>
<dt><code>--register</code>|-G</dt>
<dd>PR Out: Register</dd>
<dt><code>--register-ignore</code>|-I</dt>
<dd>PR Out: Register and Ignore</dd>
<dt><code>--release</code>|-L</dt>
<dd>PR Out: Release</dd>
<dt><code>--report-capabilities</code>|-c</dt>
<dd>PR In: Report Capabilities</dd>
<dt><code>--reserve</code>|-R</dt>
<dd>PR Out: Reserve</dd>
<dt><code>--transport-id</code>=<i>TIDS</i>|-X TIDS</dt>
<dd>TransportIDs can be mentioned in several forms</dd>
<dd>Examples:</dd>
<dd>mpathpersist <code>--out</code> <code>--register</code> <code>--param-sark</code>=<i>123abc</i> <code>--prout-type</code>=<i>5</i> /dev/mapper/mpath9 mpathpersist <code>-i</code> <code>-k</code> /dev/mapper/mpath9</dd></dl>
