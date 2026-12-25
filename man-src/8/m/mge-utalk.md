---
title: "mge-utalk(8)"
name: "mge-utalk"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mge-utalk/"
description: "mge-utalk – Driver for MGE UPS SYSTEMS UTalk protocol equipment"
---

<p>mge-utalk – Driver for MGE UPS SYSTEMS UTalk protocol equipment</p> <h2>SYNOPSIS</h2>
<p>mge-utalk -h</p><p>mge-utalk -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the mge-utalk driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>mge-utalk supports the following legacy units, using the MGE UTalk protocol:</p>

<p>•Pulsar ESV+</p>

<p>•Pulsar ES+</p>

<p>•Pulsar EL</p>

<p>•Pulsar EX</p>

<p>•Pulsar EXtreme</p>

<p>•Comet EXtreme</p>

<p>•Comet (Utalk Serial Card, ref 66060)</p>

<p>•Galaxy (Utalk Serial Card, ref 66060)</p>
<p>This driver also support some newer models with backward UTalk compatibility, such as Pulsar Evolution and Pulsar EXtreme C. As these models also support the SHUT protocol, prefer <b><a href="/docs/linux/man/8-mge-shut/">mge-shut</a></b>(8) for serial communication, or use the USB port, if available, with the <b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8)] driver.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5):</p>
<p><b>lowbatt</b>=<i>num</i></p>
<p>Set the low battery warning threshold at which shutdown is initiated by <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8).</p><p>The factory default value is <i>30</i> (in percent), and can be settable depending on the exact model.</p> <p><b>offdelay</b>=<i>num</i></p>
<p>Set the timer before the UPS is turned off after the kill power command is sent (via the -k switch).</p><p>The default value is 20 (in seconds).</p> <p><b>ondelay</b>=<i>num</i></p>
<p>Set the delay before the UPS is turned on, after the power returns.</p><p>The default value is 1 (in minutes).</p> <p><b>oldmac</b></p>
<p>Set this flag if you are running Linux on an Oldworld Macintosh box (all beige Apple Macintosh). This might also be needed for other OSs (like *BSD) running on PowerMac.</p> <h2>KNOWN ISSUES</h2> <h3>Repetitive timeout and staleness</h3>
<p>Older models, such as ES/ESV ones, might report repetitive &quot;data stale&quot; errors. This is due to the fact that these models don’t support too much polling. To solve this problem, add pollinterval=20 in ups.conf, and change the value of MAXAGE to <i>25</i> in upsd.conf, and DEADTIME to <i>25</i> in upsmon.conf.</p> <h2>AUTHORS</h2>
<p>•Hans Ekkehard Plesser</p>

<p>•Arnaud Quette</p>

<p>•Martin Loyer</p>

<p>•Patrick Agrain</p>

<p>•Nicholas Reilly</p>

<p>•Dave Abbott</p>

<p>•Marek Kralewski</p> <h2>SEE ALSO</h2> <h3>The core driver</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
