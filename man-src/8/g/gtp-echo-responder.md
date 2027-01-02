---
title: "gtp-echo-responder(8)"
name: "gtp-echo-responder"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gtp-echo-responder/"
description: "gtp-echo-responder – gtp-echo-responder"
---

<p>gtp-echo-responder – gtp-echo-responder</p> <h2>SYNOPSIS</h2>
<pre><code>gtp-echo-responder [-h] [-V] [-l listen_addr]</code></pre><h2>DESCRIPTION</h2>
<p>Stand alone program to respond to echo requests.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>This help text</dd> 
<dt><b>-V</b> <b>--version</b></dt> 
<dd>Print the version of gtp-echo-responder</dd> 
<dt><b>-l</b> <b>--listen-addr</b></dt> 
<dd>Listend address for GTPCv1 and GTPCv2</dd>
</dl>
<p><b>-R</b> <b>--recovery-counter</b> GTP Recovery Counter to transmit in GTP Echo Response message</p>
<dl> 
<dt><b>-n</b> <b>--node-features</b></dt> 
<dd>GTPCv2 Node Features bitmask to transmit in GTP Echo Response message</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="https://downloads.osmocom.org/docs/osmo-ggsn/1.9.1/osmoggsn-usermanual.pdf">https://downloads.osmocom.org/docs/osmo-ggsn/1.9.1/osmoggsn-usermanual.pdf</a></p>
<p><a href="https://downloads.osmocom.org/docs/osmo-ggsn/1.9.1/osmoggsn-vty-reference.pdf">https://downloads.osmocom.org/docs/osmo-ggsn/1.9.1/osmoggsn-vty-reference.pdf</a></p>
<p>The full documentation for <b>gtp-echo-responder</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gtp-echo-responder</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gtp-echo-responder</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
