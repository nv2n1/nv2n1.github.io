---
title: "sane-xerox_mfp(5)"
name: "sane-xerox_mfp"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-xerox_mfp/"
description: "sane-xerox_mfp – SANE backend for Xerox Phaser 3200MFP device et al."
---

<p>sane-xerox_mfp – SANE backend for Xerox Phaser 3200MFP device et al.</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-xerox_mfp</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to several Samsung-based Samsung, Xerox, and Dell scanners. Please see full list of supported devices at <i>http://www.sane-project.org/sane-supported-devices.html</i>.</p>
 <h2>CONFIGURATION</h2>
<dl> 
<dt><i>/etc/sane.d/xerox_mfp.conf</i></dt> 
<dd>USB scanners do not need any configuration. <p>For SCX-4500W in network mode you need to specify</p> </dd>
</dl>

<p><b>tcp host_address [port]</b></p>
<p>The <b>host_address</b> is passed through resolver, thus can be a dotted quad or a name from <i>/etc/hosts</i> or resolvable through DNS.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/xerox_mfp.conf</i></dt> 
<dd>The backend configuration file. By default all scanner types/models are enabled, you may want to comment out unwanted entries.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-xerox_mfp.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-xerox_mfp.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_XEROX_MFP</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output. <p>Example: export SANE_DEBUG_XEROX_MFP=4</p>  </dd>
</dl> <h2>LIMITATIONS</h2>
<p>Multicast autoconfiguration for LAN scanners is not implemented yet. IPv6 addressing has never been tested.</p>
 <h2>BUGS AND SUPPORT</h2>
<p>If you have found a bug or need support please follow open-source way of acquiring support via mail-lists <i>http://www.sane-project.org/mailing-lists.html</i> or SANE bug tracker <i>http://www.sane-project.org/bugs.html</i>.</p>
 <h2>AUTHORS</h2>
<p>Alex Belkin &lt;<i>abc@telekom.ru</i>&gt;. <br/> Samsung SCX-4500W scan over network support by Alexander Kuznetsov &lt;<i>acca(at)cpan.org</i>&gt;. <br/> Color scanning on Samsung M2870 model and Xerox Cognac 3215 &amp; 3225 models by Laxmeesh Onkar Markod &lt;<i>m.laxmeesh@samsung.com</i>&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5)</p>
