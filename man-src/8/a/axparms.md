---
title: "axparms(8)"
name: "axparms"
section: "8"
letter: "a"
url: "/docs/linux/man/8-axparms/"
description: "axparms – Configure AX.25 interfaces."
---

<p>axparms – Configure AX.25 interfaces.</p> <h2>SYNOPSIS</h2>
<pre><code>axparms --assoc|--forward|--route|--setcall|--version ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>axparms</b> command is designed to be a multi-function command that allows miscellaneous commands to be issued to the Linux AX.25 protocol layer. The different modes of the command are chosen by the first argument. Subsequent arguments depend upon this argument and so no generalised command format can be given.</p> <h2>--assoc Argument</h2>
<p>The format of this option is:</p>

<pre><b>axparms --assoc &lt;callsign&gt; &lt;username|uid&gt;</b>
<b>axparms --assoc &lt;callsign&gt; delete</b>
<b>axparms --assoc policy [default|deny]</b>
<b>axparms --assoc show</b></pre>
<p>This option manipulates the kernel uid/callsign mapping table, allowing callsigns to be associated and dis-associated with a user. The <b>policy</b> option permits the superuser to have all other uid's either default to the actual port name, or to block traffic.</p>
<p>At power up the table is blank and the policy is 'default', which is thus backward compatible.</p> <h2>--forward Argument</h2>
<p>Allows the use of many receivers with one transmitter, known as packet forwarding in many systems. The format of this command is:</p>

<pre><b>axparms --forward &lt;portfrom&gt; &lt;portto&gt;</b>
<b>axparms --forward &lt;portfrom&gt; delete</b></pre>
<p>Any packets to be transmitted on port portfrom will be transmitted on port portto. This will stay in force until the second form of the command is issued which will remove the association.</p> <h2>--route Argument</h2>
<p>This option allows the internal AX.25 routing table to be manipulated. This table is available for reading in /proc/net/ax25_route, and will be built up dynamically by stations heard. However it is possible to add, delete and list entries via this option.</p>
<p>The formats of this option are:</p>

<pre><b>axparms --route add &lt;port&gt; &lt;callsign&gt; [&lt;digis&gt;] [--ipmode V|D]</b>
<b>axparms --route del &lt;port&gt; &lt;callsign&gt;</b></pre><p><b>axparms --route list</b>
</p><p>Routes added via this command will not be removed from the internal routing table when they are “old” as normal entries are. The <b>--ipmode</b> option sets mode vc or mode datagram for this destination.</p>
<p>If the &lt;callsign&gt; argument is set to “default” then this will set the default route for all outgoing AX.25 connections which will be used when there is no specific route to the required destination.</p> <h2>--setcall Argument</h2>
<p>The format of this option is:</p>
<p><b>axparms --setcall &lt;interface&gt; &lt;callsign&gt;</b></p>
<p>This changes the callsign associated at the given physical ax25 interface.</p>
<p>Cave: The interface name is not the symbolic port name from axports, but the real interface name (from <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)): ax0, ax1, .., sp0, .., bpq0, ... etc..</p>
<p>The change is permanent as long as the interface exists, or another “axparms --setcall” is issued.</p>
<p>The interface has to exist already in order to use this option; it may be in state UP or DOWN.</p> <h2>--version Argument</h2>
<p>This option displays the version of the AX.25 utilities that <b>axparms</b> belongs to.</p> <h2>FILES</h2>
<p>/proc/net/bpqether <br/> /proc/net/ax25_calls <br/> /etc/ax25/axports</p> <h2>SEE ALSO</h2>
<p><b>call</b>(1), <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/8-axctl/">axctl</a></b>(8), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5).</p> <h2>AUTHORS</h2>
<pre>Alan Cox GW4PTS &lt;alan@cymru.net&gt;
Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;
Joerg Reuter DL1BKE &lt;jreuter@poboxes.com&gt;</pre>
