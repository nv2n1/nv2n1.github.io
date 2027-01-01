---
title: "safe(4)"
name: "safe"
section: "4"
letter: "s"
url: "/docs/linux/man/4-safe/"
description: "safe – SafeNet crypto accelerator"
---

<p><code>safe</code> – SafeNet crypto accelerator</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device crypto device cryptodev device safe</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>safe_load="YES"</code></pre><table> <tr> <td><code>sysctl <var>hw.safe.debug</var></code></td> <td></td> </tr>
</table><table> <tr> <td><code>sysctl <var>hw.safe.dump</var></code></td> <td></td> </tr>
</table><table> <tr> <td><code>sysctl <var>hw.safe.rnginterval</var></code></td> <td></td> </tr>
</table><table> <tr> <td><code>sysctl <var>hw.safe.rngbufsize</var></code></td> <td></td> </tr>
</table><table> <tr> <td><code>sysctl <var>hw.safe.rngmaxalarm</var></code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>safe</code> driver supports cards containing SafeNet crypto accelerator chips.</p>
<p>The <code>safe</code> driver registers itself to accelerate DES, Triple-DES, AES, MD5-HMAC, SHA1-HMAC, and NULL operations for ipsec(4) and crypto(4).</p>
<p>On all models, the driver registers itself to provide random data to the <a href="/docs/linux/man/4-random/">random</a>(4) subsystem. Periodically the driver will poll the hardware RNG and retrieve data for use by the system. If the driver detects that the hardware RNG is resonating with any local signal, it will reset the oscillators that generate random data. Three <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) settings control this procedure: <var>hw.safe.rnginterval</var> specifies the time, in seconds, between polling operations, <var>hw.safe.rngbufsize</var> specifies the number of 32-bit words to retrieve on each poll, and <var>hw.safe.rngmaxalarm</var> specifies the threshold for resetting the oscillators.</p>
<p>When the driver is compiled with <code>SAFE_DEBUG</code> defined, two <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables are provided for debugging purposes: <var>hw.safe.debug</var> can be set to a non-zero value to enable debugging messages to be sent to the console for each cryptographic operation, <var>hw.safe.dump</var> is a write-only variable that can be used to force driver state to be sent to the console. Set this variable to “<code>ring</code>” to dump the current state of the descriptor ring, to “<code>dma</code>” to dump the hardware DMA registers, or to “<code>int</code>” to dump the hardware interrupt registers.</p> <h2>HARDWARE</h2>
<p>The <code>safe</code> driver supports cards containing any of the following chips:</p> <dl> 
<dt>SafeNet 1141</dt> 
<dd>The original chipset. Supports DES, Triple-DES, AES, MD5, and SHA-1 symmetric crypto operations, RNG, public key operations, and full IPsec packet processing.</dd> 
<dt>SafeNet 1741</dt> 
<dd>A faster version of the 1141.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-crypt/">crypt</a>(3), crypto(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ipsec(4), <a href="/docs/linux/man/4-random/">random</a>(4), crypto(9)</p> <h2>BUGS</h2>
<p>Public key support is not implemented.</p>
