---
title: "ip-macsec(8)"
name: "ip-macsec"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-macsec/"
description: "ip-macsec – MACsec device configuration"
---

<p>ip-macsec – MACsec device configuration</p> <h2>SYNOPSIS</h2>
<p>ip link add link DEVICE name NAME type macsec [ [ address &lt;lladdr&gt; ] port PORT | sci &lt;u64&gt; ] [ cipher { default | gcm-aes-128 | gcm-aes-256 | gcm-aes-xpn-128 | gcm-aes-xpn-256 } ] [ icvlen ICVLEN ] [ encrypt { on | off } ] [ send_sci { on | off } ] [ end_station { on | off } ] [ scb { on | off } ] [ protect { on | off } ] [ replay { on | off } ] [ window WINDOW ] [ validate { strict | check | disabled } ] [ encodingsa SA ] [ offload { off | phy | mac } ]</p><p>ip macsec add DEV tx sa { 0..3 } [ OPTS ] key ID KEY ip macsec set DEV tx sa { 0..3 } [ OPTS ] ip macsec del DEV tx sa { 0..3 }</p><p>ip macsec add DEV rx SCI [ on | off ] ip macsec set DEV rx SCI [ on | off ] ip macsec del DEV rx SCI</p><p>ip macsec add DEV rx SCI sa { 0..3 } [ OPTS ] key ID KEY ip macsec set DEV rx SCI sa { 0..3 } [ OPTS ] ip macsec del DEV rx SCI sa { 0..3 }</p><p>ip macsec offload DEV { off | phy | mac }</p><p>ip macsec show [ DEV ]</p><p>OPTS := [ pn { 1..2^32-1 } | xpn { 1..2^64-1 } ] [ salt SALT ] [ ssci &lt;u32&gt; ] [ on | off ] SCI := { sci &lt;u64&gt; | port PORT address &lt;lladdr&gt; } PORT := { 1..2^16-1 } SALT := 96-bit hex string</p><h2>DESCRIPTION</h2>
<p>The <b>ip macsec</b> commands are used to configure transmit secure associations and receive secure channels and their secure associations on a MACsec device created with the <b>ip link add</b> command using the <i>macsec</i> type.</p>
 <h2>EXAMPLES</h2> <h3>Create a MACsec device on link eth0 (offload is disabled by default)</h3>
<pre># ip link add link eth0 macsec0 type macsec port 11 encrypt on</pre> <h3>Configure a secure association on that device</h3>
<pre># ip macsec add macsec0 tx sa 0 pn 1024 on key 01 81818181818181818181818181818181</pre> <h3>Configure a receive channel</h3>
<pre># ip macsec add macsec0 rx port 1234 address c6:19:52:8f:e6:a0</pre> <h3>Configure a receive association</h3>
<pre># ip macsec add macsec0 rx port 1234 address c6:19:52:8f:e6:a0 sa 0 pn 1 on key 00 82828282828282828282828282828282</pre> <h3>Display MACsec configuration</h3>
<pre># ip macsec show</pre> <h3>Configure offloading on an interface</h3>
<pre># ip macsec offload macsec0 phy</pre> <h3>Configure offloading upon MACsec device creation</h3>
<pre># ip link add link eth0 macsec0 type macsec port 11 encrypt on offload mac
</pre> <h2>EXTENDED PACKET NUMBER EXAMPLES</h2> <h3>Create a MACsec device on link eth0 with enabled extended packet number (offload is disabled by default)</h3>
<pre># ip link add link eth0 macsec0 type macsec port 11 encrypt on cipher gcm-aes-xpn-128</pre> <h3>Configure a secure association on that device</h3>
<pre># ip macsec add macsec0 tx sa 0 xpn 1024 on salt 838383838383838383838383 ssci 123 key 01 81818181818181818181818181818181</pre> <h3>Configure a receive channel</h3>
<pre># ip macsec add macsec0 rx port 11 address c6:19:52:8f:e6:a0</pre> <h3>Configure a receive association</h3>
<pre># ip macsec add macsec0 rx port 11 address c6:19:52:8f:e6:a0 sa 0 xpn 1 on salt 838383838383838383838383 ssci 123 key 00 82828282828282828282828282828282</pre> <h3>Display MACsec configuration</h3>
<pre># ip macsec show</pre>
<pre></pre> <h2>NOTES</h2>
<p>This tool can be used to configure the 802.1AE keys of the interface. Note that 802.1AE uses GCM-AES with a initialization vector (IV) derived from the packet number. The same key must not be used with the same IV more than once. Instead, keys must be frequently regenerated and distributed. This tool is thus mostly for debugging and testing, or in combination with a user-space application that reconfigures the keys. It is wrong to just configure the keys statically and assume them to work indefinitely. The suggested and standardized way for key management is 802.1X-2010, which is implemented by wpa_supplicant.</p>
 <h2>EXTENDED PACKET NUMBER NOTES</h2>
<p>Passing cipher <b>gcm-aes-xpn-128</b> or <b>gcm-aes-xpn-256</b> to <b>ip link add</b> command using the <i>macsec</i> type requires using the keyword <b>'xpn'</b> instead of <b>'pn'</b> in addition to providing a salt using the <b>'salt'</b> keyword and ssci using the <b>'ssci'</b> keyword when using the <b>ip macsec</b> command.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip-link/">ip-link</a></b>(8) <b><a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Sabrina Dubroca &lt;sd@queasysnail.net&gt;</p>
