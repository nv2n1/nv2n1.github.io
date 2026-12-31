---
title: "pppd-radattr(8)"
name: "pppd-radattr"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pppd-radattr/"
description: "radattr.so – RADIUS utility plugin for pppd(8)"
---

<p>radattr.so – RADIUS utility plugin for <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8)</p> <h2>SYNOPSIS</h2>
<pre><code>pppd [ options ] plugin radius.so plugin radattr.so</code></pre><h2>DESCRIPTION</h2>
<p>The radattr plugin for pppd causes all radius attributes returned by the RADIUS server at authentication time to be stored in the file <i>/var/run/radattr.pppN</i> where <i>pppN</i> is the name of the PPP interface. The RADIUS attributes are stored one per line in the format &quot;Attribute-Name Attribute-Value&quot;. This format is convenient for use in /etc/ppp/ip-up and /etc/ppp/ip-down scripts.</p>
<p>Note that you <i>must</i> load the radius.so plugin before loading the radattr.so plugin; radattr.so depends on symbols defined in radius.so.</p>
 <h2>USAGE</h2>
<p>To use the plugin, simply supply the <b>plugin radius.so plugin radattr.so</b> options to pppd.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8)<b> pppd-radius</b>(8)</p>
 <h2>AUTHOR</h2>
<p>Dianne Skoll &lt;dianne@skoll.ca&gt;</p>
