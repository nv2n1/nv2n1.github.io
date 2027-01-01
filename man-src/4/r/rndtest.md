---
title: "rndtest(4)"
name: "rndtest"
section: "4"
letter: "r"
url: "/docs/linux/man/4-rndtest/"
description: "rndtest – FIPS 140-2 random number generator test monitor"
---

<p><code>rndtest</code> – FIPS 140-2 random number generator test monitor</p> <h2>SYNOPSIS</h2>
<pre><code>device rndtest</code></pre><h2>DESCRIPTION</h2>
<p>The <code>rndtest</code> driver “hooks up” to hardware crypto devices to monitor the entropy data passed to the <a href="/docs/linux/man/4-random/">random</a>(4) subsystem. This data is periodically tested for FIPS 140-2 compliance and statistics are collected. If the harvested entropy fails any of the FIPS test suite, then it is discarded and testing is continuously applied until “good data” is received from the device. Failures are optionally reported on the console.</p> <h2>SEE ALSO</h2>
<p>crypto(4), hifn(4), <a href="/docs/linux/man/4-random/">random</a>(4), safe(4), ubsec(4), crypto(9)</p> <h2>HISTORY</h2>
<p>The idea for this and the original code came from Jason L. Wright. The <code>rndtest</code> device driver first appeared in FreeBSD 5.0.</p> <h2>BUGS</h2>
<p>Crypto device drivers must be compiled specially to make use of this driver; this should not be necessary. This feature might better be integrated into the <a href="/docs/linux/man/4-random/">random</a>(4) subsystem where it can be applied to devices that claim to supply “pure entropy”.</p>
