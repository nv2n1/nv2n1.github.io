---
title: "usbip(8)"
name: "usbip"
section: "8"
letter: "u"
url: "/docs/linux/man/8-usbip/"
description: "usbip – manage USB/IP devices"
---

<p>usbip – manage USB/IP devices</p> <h2>SYNOPSIS</h2>
<pre><code>usbip [options] &lt;command&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p>On a USB/IP server, devices can be listed, bound, and unbound using this program. On a USB/IP client, devices exported by USB/IP servers can be listed, attached and detached.</p>
 <h2>OPTIONS</h2>
<p><b>--debug</b></p>
<dl> 
 
<dd>Print debugging information.</dd>
</dl>
<p><b>--log</b></p>
<dl> 
 
<dd>Log to syslog.</dd>
</dl>
<p><b>--tcp-port PORT</b></p>
<dl> 
 
<dd>Connect to PORT on remote host (used for attach and list --remote).</dd>
</dl> <h2>COMMANDS</h2>
<p><b>version</b></p>
<dl> 
 
<dd>Show version and exit.</dd>
</dl>
<p><b>help</b> [<i>command</i>]</p>
<dl> 
 
<dd>Print the program help message, or help on a specific command, and then exit.</dd>
</dl>
<p><b>attach</b> --remote=&lt;<i>host</i>&gt; --busid=&lt;<i>bus_id</i>&gt;</p>
<dl> 
 
<dd>Attach a remote USB device.</dd>
</dl>
<p><b>attach</b> --remote=&lt;<i>host</i>&gt; --device=&lt;<i>dev_id</i>&gt;</p>
<dl> 
 
<dd>Attach a remote USB gadget. Only used when the remote usbipd is in device mode.</dd>
</dl>
<p><b>detach</b> --port=&lt;<i>port</i>&gt;</p>
<dl> 
 
<dd>Detach an imported USB device/gadget.</dd>
</dl>
<p><b>bind</b> --busid=&lt;<i>busid</i>&gt;</p>
<dl> 
 
<dd>Make a device exportable.</dd>
</dl>
<p><b>unbind</b> --busid=&lt;<i>busid</i>&gt;</p>
<dl> 
 
<dd>Stop exporting a device so it can be used by a local driver.</dd>
</dl>
<p><b>list</b> --remote=&lt;<i>host</i>&gt;</p>
<dl> 
 
<dd>List USB devices exported by a remote host.</dd>
</dl>
<p><b>list</b> --device</p>
<dl> 
 
<dd>List USB gadgets of local usbip-vudc. Only used when the local usbipd is in device mode. Note that this can not list usbip-vudc USB gadgets of the remote device mode usbipd.</dd>
</dl>
<p><b>list</b> --local</p>
<dl> 
 
<dd>List local USB devices.</dd>
</dl>
<p><b>port</b></p>
<dl> 
 
<dd>List imported devices/gadgets.</dd>
</dl>

 <h2>EXAMPLES</h2><p> client:# usbip list --remote=server <br/> - List devices exported by remote server.</p>
<p> <br/> client:# modprobe vhci-hcd</p>
<p> <br/> client:# usbip attach --remote=server --busid=1-2 <br/> - Connect the remote USB device.</p>
<p> <br/> client:# usbip port <br/> - List imported devices/gadgets.</p>
<p> <br/> client:# usbip detach --port=0 <br/> - Detach the usb device.</p>
<p>The following example shows the usage of device mode</p>
<p> <br/> server:# usbip list --device <br/> - List gadgets exported by local usbipd server.</p>
<p> <br/> client:# modprobe vhci-hcd</p>
<p> <br/> client:# usbip attach --remote=server --device=usbip-vudc.0 <br/> - Connect the remote USB gadget.</p>
<p> <br/> client:# usbip port <br/> - List imported devices/gadgets.</p>
<p> <br/> client:# usbip detach --port=0 <br/> - Detach the usb gadget.</p>
 <h2>SEE ALSO</h2>
<p><b>usbipd</b><b>(8)</b><b></b><b></b></p>
