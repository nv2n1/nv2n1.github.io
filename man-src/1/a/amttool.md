---

title: "amttool(1)"
name: "amttool"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amttool/"
description: "amttool – remotely control Intel AMT managed machines."
---

<p>amttool – remotely control Intel AMT managed machines.</p> <h2>SYNOPSIS</h2>
<pre><code>amttool host [ command ] [ arg(s) ]</code></pre><h2>DESCRIPTION</h2>
<p><b>amttool</b> is a perl script which speaks SOAP to Intel AMT managed machines. It can query informations about the machine in question and also send some commands for basic remote control.</p>
<p><b>host</b> is the hostname or IP address of the machine amttool should control. <b>command</b> is an optional command.</p>
<p>You must set fill AMT_PASSWORD environment variable with the AMT password.</p>
<p>For more inforamtions on Intel AMT check <a href="/docs/linux/man/7-amt-howto/">amt-howto</a>(7).</p>
<p><b>Note:</b> Starting with AMT 9.0 Intel has removed support for the old SOAP protocol which is used by amttool. Only WS Management (added in AMT 3.0) is supported by recent machines. You can use wsmancli (see http://openwsman.sf.net, your distro should have packages ready) instead.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>info</b></dt> 
<dd>gather information (default).</dd> 
<dt><b>reset [ special ]</b></dt> 
<dd>reset machine, with optional special command (see section below).</dd> 
<dt><b>powerup [ special ]</b></dt> 
<dd>turn on machine.</dd> 
<dt><b>powerdown</b></dt> 
<dd>turn off machine.</dd> 
<dt><b>powercycle [ special ]</b></dt> 
<dd>powercycle machine.</dd> 
<dt><b>netinfo</b></dt> 
<dd>print network configuration (requires AMT 2.5+).</dd> 
<dt><b>netconf if link [ ip mask gw [ dns1 [ dns2 ]]]</b></dt> 
<dd>configure network interface (requires AMT 2.5+). <b>if</b> is the interface handle, <b>link</b> the link policy. If in doubt just feed in what the netinfo command prints. <b>ip</b> is the IPv4 address, <b>mask</b> the netmask, <b>gw</b> the default gateway, <b>dns1</b> and <b>dns2</b> are the DNS Servers. If no IP configuration is specified the tool tries to configure the machine in shared mac address mode with dhcp, otherwise in separate mac address mode with static IP address. Default for dns1 is the gateway address, for dns2 it is 0.0.0.0.</dd>
</dl> <h2>SPECIAL COMMANDS</h2>
<p>Special commands can optionally be specified for reset, powerup and powercycle. They change the default boot behavior of the machine.</p>
<dl> 
<dt><b>bios</b></dt> 
<dd>Asks for the BIOS boot messages being redirected to serial-over-lan.</dd> 
<dt><b>pxe</b></dt> 
<dd>Network boot via PXE.</dd> 
<dt><b>hd</b></dt> 
<dd>Boot from local disk.</dd> 
<dt><b>hdsafe</b></dt> 
<dd>Boot from local disk (safe mode).</dd> 
<dt><b>cd</b></dt> 
<dd>Boot from CD/DVD.</dd> 
<dt><b>diag</b></dt> 
<dd>Boot in diagnostics mode.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>AMT_PASSWORD</b></dt> 
<dd>AMT password.</dd> 
<dt><b>AMT_DEBUG</b></dt> 
<dd>Enable debug output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-amtterm/">amtterm</a>(1), <a href="/docs/linux/man/1-gamt/">gamt</a>(1), <a href="/docs/linux/man/7-amt-howto/">amt-howto</a>(7)</p> <h2>AUTHOR</h2>
<p>(c) 2007 Gerd Hoffmann &lt;kraxel@redhat.com&gt;</p>
