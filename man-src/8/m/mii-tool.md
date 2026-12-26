---
title: "mii-tool(8)"
name: "mii-tool"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mii-tool/"
description: "mii-tool – view, manipulate media-independent interface status"
---

<p>mii-tool – view, manipulate media-independent interface status</p>
 <h2>SYNOPSIS</h2>
<pre><code>mii-tool [-v, --verbose] [-V,
    --version] [-R, --reset] [-r, --restart]
    [-w, --watch] [-l, --log] [-A,
    --advertise=media,...] [-F,
    --force=media] [-p, --phy=addr]
    interface ...</code></pre><h2>DESCRIPTION</h2>
<p>This utility checks or sets the status of a network interface's Media Independent Interface (MII) unit. Most fast ethernet adapters use an MII to autonegotiate link speed and duplex setting.</p>
<p>Most intelligent network devices use an autonegotiation protocol to communicate what media technologies they support, and then select the fastest mutually supported media technology. The <b>-A</b> or <b>--advertise</b> options can be used to tell the MII to only advertise a subset of its capabilities. Some passive devices, such as single-speed hubs, are unable to autonegotiate. To handle such devices, the MII protocol also allows for establishing a link by simply detecting either a 10baseT or 100baseT link beat. The <b>-F</b> or <b>--force</b> options can be used to force the MII to operate in one mode, instead of autonegotiating. The <b>-A</b> and <b>-F</b> options are mutually exclusive.</p>
<p>The default short output reports the negotiated link speed and link status for each interface.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display more detailed MII status information. If used twice, also display raw MII register contents. <br/> <b>Alert:</b> If used three times, will force reading all MII registers, including non standard ones. It's not guaranteed any valid answer from PHY while PHY communication can even hang. With driver e1000e will fail while reading register 0x07.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display program version information.</dd> 
<dt><b>-R</b>, <b>--reset</b></dt> 
<dd>Reset the MII to its default configuration.</dd> 
<dt><b>-r</b>, <b>--restart</b></dt> 
<dd>Restart autonegotiation.</dd> 
<dt><b>-w</b>, <b>--watch</b></dt> 
<dd>Watch interface(s) and report changes in link status. The MII interfaces are polled at one second intervals.</dd> 
<dt><b>-l</b>, <b>--log</b></dt> 
<dd>Used with <b>-w</b>, records link status changes in the system log instead of printing on standard output.</dd> 
<dt><b>-F</b><i> media</i>, <b>--force=</b><i>media</i></dt> 
<dd>Disable autonegotiation, and force the MII to either <b>100baseTx-FD</b>, <b>100baseTx-HD</b>, <b>10baseT-FD</b>, or <b>10baseT-HD</b> operation.</dd> 
<dt><b>-A</b><i> media,...</i>, <b>--advertise=</b><i>media,...</i></dt> 
<dd>Enable and restart autonegotiation, and advertise only the specified media technologies. Multiple technologies should be separated by commas. Valid media are <b>100baseT4</b>, <b>100baseTx-FD</b>, <b>100baseTx-HD</b>, <b>10baseT-FD</b>, and <b>10baseT-HD</b>.</dd> 
<dt><b>-p</b><i> addr</i>, <b>--phy=</b><i>addr</i></dt> 
<dd>Override the MII address provided by kernel with value <b>addr</b>.  </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>SIOCGMIIPHY on 'eth?' failed: Invalid argument</dt> 
<dd>If the interface is not running (up), kernel will refuse to report its link state.</dd> 
<dt>SIOCGMIIPHY on 'eth?' failed: Operation not permitted</dt> 
<dd>Most kernels restrict access to root.</dd> 
<dt>SIOCGMIIPHY on 'eth?' failed: No such device</dt> 
<dd>This error is shown, if the kernel does not know about the named device.</dd> 
<dt>SIOCGMIIPHY on 'eth?' failed: Operation not supported</dt> 
<dd>The interface in question does not support MII queries. Most likely, it does not have MII transceivers, at all.  </dd>
</dl> <h2>AUTHORS</h2>
<p>David Hinds - dhinds@pcmcia.sourceforge.org <br/> Donald Becker - becker@scyld.com <br/> Bernd Eckenfels - net-tools@lina.inka.de</p>
 <h2>SEE ALSO</h2>
<p>http://net-tools.sourceforge.net - Homepage of the net-tools project</p>
