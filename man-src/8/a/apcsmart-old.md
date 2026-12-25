---
title: "apcsmart-old(8)"
name: "apcsmart-old"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apcsmart-old/"
description: "apcsmart-old – Driver for American Power Conversion Smart Protocol UPS equipment"
---

<p>apcsmart-old – Driver for American Power Conversion Smart Protocol UPS equipment</p> <h2>SYNOPSIS</h2>
<p>apcsmart-old -h</p><p>apcsmart-old -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the apcsmart-old driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>apcsmart-old should recognize all recent APC models that use a serial protocol at 2400 bps. This is primarily the Smart-UPS, Matrix-UPS and Back-UPS Pro lines.</p>
<p>The driver attempts to support every bell and whistle of the APC reporting interface, whether or not this is strictly sensible.</p>
<p>Some older hardware may only report a handful of variables. This is usually not a bug—they just don’t support anything else.</p> <h2>CABLING</h2>
<p>This driver expects to see a 940-0024C cable or a clone by default. You can switch to the 940-0095B dual-mode cable support with the cable= definition described below.</p>
<p>If your 940-0024C cable is broken or missing, use this diagram to build a clone:</p>
<p>https://www.networkupstools.org/cables/940-0024C.jpg</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5):</p>
<p><b>cable=940-0095B</b></p>
<p>Configure the serial port for the APC 940-0095B dual-mode cable.</p>
<p><b>sdtype=</b><i>num</i></p>
<p>Use shutdown type <i>num</i>, according to this table:</p><p>0</p>
<p>soft shutdown or powerdown, depending on battery status</p>
<p>1</p>
<p>soft shutdown followed by powerdown</p>
<p>2</p>
<p>instant power off</p>
<p>3</p>
<p>power off with grace period</p>
<p>4</p>
<p>&quot;force OB&quot; hack method for CS 350</p> <p>Modes 0 and 1 will power up the load when power returns. Modes 2 and 3 will keep the load turned off when the power returns.</p>
<p>Mode 4 exploits an oddity in the CS 350 models since they only seem to support the S command, but then only when running on battery. As a result, the driver will force the UPS to go on battery if necessary before sending the shutdown command. This ensures that the load gets reset.</p> <h2>BUGS</h2>
<p>Some older APC UPS models return bogus data in the status register during a front panel test. This is usually detected and discarded, but some other unexpected values have occasionally slipped through.</p>
<p>APC UPS models with both USB and serial ports require a power cycle when switching from USB communication to serial, and perhaps vice versa.</p> <h2>AUTHORS AND HISTORY</h2>
<p>Nigel Metheringham &lt;Nigel.Metheringham@Intechnology.co.uk&gt; (drawing heavily on the original apcsmart driver by Russell Kroll).</p>
<p>This driver was called newapc for a time and was renamed in the 1.5 series.</p>
<p>In 2.6.2 the driver was renamed to apcsmart-old, being superseded by updated version with new features which currently holds the apcsmart name.</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
