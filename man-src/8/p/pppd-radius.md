---
title: "pppd-radius(8)"
name: "pppd-radius"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pppd-radius/"
description: "radius.so – RADIUS authentication plugin for pppd(8)"
---

<p>radius.so – RADIUS authentication plugin for <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8)</p> <h2>SYNOPSIS</h2>
<pre><code>pppd [ options ] plugin radius.so</code></pre><h2>DESCRIPTION</h2>
<p>The RADIUS plugin for pppd permits pppd to perform PAP, CHAP, MS-CHAP and MS-CHAPv2 authentication against a RADIUS server instead of the usual <i>/etc/ppp/pap-secrets</i> and <i>/etc/ppp/chap-secrets</i> files.</p>
<p>The RADIUS plugin is built on a library called <b>radiusclient</b> which has its own configuration files (usually in <i>/etc/radiusclient</i>), consult those files for more information on configuring the RADIUS plugin</p>
 <h2>OPTIONS</h2>
<p>The RADIUS plugin introduces one additional pppd option:</p>
<dl> 
<dt><b>radius-config-file </b><i>filename</i></dt> 
<dd>The file <i>filename</i> is taken as the radiusclient configuration file. If this option is not used, then the plugin uses <i>/etc/radiusclient/radiusclient.conf</i> as the configuration file.</dd> 
<dt><b>avpair </b><i>attribute=value</i></dt> 
<dd>Adds an Attribute-Value pair to be passed on to the RADIUS server on each request.</dd> 
<dt><b>map-to-ifname</b></dt> 
<dd>Sets Radius NAS-Port attribute to number equal to interface name (Default)</dd> 
<dt><b>map-to-ttyname</b></dt> 
<dd>Sets Radius NAS-Port attribute value via libradiusclient library  </dd>
</dl> <h2>USAGE</h2>
<p>To use the plugin, simply supply the <b>plugin radius.so</b> option to pppd, and edit <i>/etc/radiusclient/radiusclient.conf</i> appropriately. If you use the RADIUS plugin, the normal pppd authentication schemes (login, checking the /etc/ppp/*-secrets files) are skipped. The RADIUS server should assign an IP address to the peer using the RADIUS Framed-IP-Address attribute.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8)<b> pppd-radattr</b>(8)</p>
 <h2>AUTHOR</h2>
<p>Dianne Skoll &lt;dianne@skoll.ca&gt;</p>
