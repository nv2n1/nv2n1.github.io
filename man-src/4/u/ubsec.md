---
title: "ubsec(4)"
name: "ubsec"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ubsec/"
description: "ubsec – Broadcom and BlueSteel uBsec 5x0x crypto accelerator"
---

<p><code>ubsec</code> – Broadcom and BlueSteel uBsec 5x0x crypto accelerator</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device crypto device cryptodev device ubsec</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ubsec_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>ubsec</code> driver is not present in FreeBSD 13.0 and later. The majority of crypto algorithms supported by this driver are no longer used by the kernel in FreeBSD 13.0.</p> <h2>DESCRIPTION</h2>
<p>The <code>ubsec</code> driver supports cards containing Broadcom and BlueSteel uBsec 5x0x crypto accelerator chips.</p>
<p>The <code>ubsec</code> driver registers itself to accelerate DES, Triple-DES, MD5-HMAC, and SHA1-HMAC operations for ipsec(4) and crypto(4).</p>
<p>On those models which contain a public key engine (almost all of the more recent ones), this feature is registered with the crypto(4) subsystem.</p>
<p>On all models except the Bluesteel 5501 and Broadcom 5801, the driver registers itself to provide random data to the <a href="/docs/linux/man/4-random/">random</a>(4) subsystem.</p> <h2>HARDWARE</h2>
<p>The <code>ubsec</code> driver supports cards containing any of the following chips:</p> <dl> 
<dt>Bluesteel 5501</dt> 
<dd>The original chipset, no longer made. This extremely rare unit was not very fast, lacked an RNG, and had a number of other bugs.</dd> 
<dt>Bluesteel 5601</dt> 
<dd>A faster and fixed version of the original, with a random number unit and large number engine added.</dd> 
<dt>Broadcom BCM5801</dt> 
<dd>A BCM5805 without public key engine or random number generator.</dd> 
<dt>Broadcom BCM5802</dt> 
<dd>A slower version of the BCM5805.</dd> 
<dt>Broadcom BCM5805</dt> 
<dd>Faster version of Bluesteel 5601.</dd> 
<dt>Broadcom BCM5820</dt> 
<dd>64 bit version of the chip, and significantly more advanced.</dd> 
<dt>Broadcom BCM5821</dt> 
<dd>Faster version of the BCM5820. This is the chip found on the Sun Crypto Accelerator 1000.</dd> 
<dt>Broadcom BCM5822</dt> 
<dd>Faster version of the BCM5820.</dd> 
<dt>Broadcom BCM5823</dt> 
<dd>A BCM5822 with AES capability.</dd> 
<dt>Broadcom BCM5825</dt> 
<dd>Faster version of the BCM5823.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-crypt/">crypt</a>(3), crypto(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ipsec(4), <a href="/docs/linux/man/4-random/">random</a>(4), crypto(9)</p> <h2>HISTORY</h2>
<p>The <code>ubsec</code> device driver appeared in OpenBSD 2.8. The <code>ubsec</code> device driver was imported to FreeBSD 5.0.</p> <h2>BUGS</h2>
<p>The BCM5801 and BCM5802 have not actually been tested. The AES capability of the BCM5823 is not yet supported; it is awaiting public disclosure of programming information from Broadcom.</p>
