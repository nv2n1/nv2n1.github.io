---
title: "pppoeconf(8)"
name: "pppoeconf"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pppoeconf/"
description: "pppoeconf – configures a PPPoE (ADSL) connection"
---

<p>pppoeconf – configures a PPPoE (ADSL) connection</p> <h2>SYNOPSIS</h2>
<pre><code>pppoeconf [-nox] [iface]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pppoeconf</b> program is user-friendly dialog based setup tool for <b>pppd</b> (and <b>pppoe</b> if needed). It will look for existing ethernet cards and look for ADSL hardware connected to one of them. You can add an interface name <b>iface</b> to force pppoeconf to use it. Then it will get some login info and do some minor modifications to make working settings. Note that you can use ESC key to exit program when you want.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-nox</b></dt> 
<dd>Force ncurses use.</dd>
</dl> <h2>FILES</h2>
<p><b>/etc/ppp/peers/dsl-provider</b> is pppd options file for your dsl provider.</p>
<p><b>/etc/ppp/pap-secrets</b> and <b>/etc/ppp/chap-secrets</b> are described in pppd documentation. pppoeconf may add lines to theses files.</p>
<p><b>/etc/ppp/ip-up.d/0clampmss</b> and <b>/etc/ppp/ip-down.d/0clampmss</b> are used to clamp MSS if needed.</p>
<p><b>/etc/network/interfaces</b> is network interface file for your system.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-pppd/">pppd</a>(8), <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5), <a href="/docs/linux/man/1-pon/">pon</a>(1) and <a href="/docs/linux/man/8-pppoe/">pppoe</a>(8).</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Eduard Bloch (blade@debian.org) and now maintained by Gregory Colpart (reg@evolix.fr) for the <b>Debian GNU/Linux</b> system (but may be used by others). This document is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
