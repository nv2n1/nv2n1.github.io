---
title: "dcb-dcbx(8)"
name: "dcb-dcbx"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcb-dcbx/"
description: "dcb-dcbx – show / manipulate port DCBX (Data Center Bridging eXchange)"
---

<p>dcb-dcbx – show / manipulate port DCBX (Data Center Bridging eXchange)</p> <h2>SYNOPSIS</h2>
<p>dcb [ OPTIONS ] dcbx { COMMAND | help }</p><p>dcb dcbx show dev DEV</p><p>dcb dcbx set dev DEV [ host ] [ lld-managed ] [ cee ] [ ieee ] [ static ]</p><h2>DESCRIPTION</h2>
<p>Data Center Bridging eXchange (DCBX) is a protocol used by DCB devices to exchange configuration information with directly connected peers. The Linux DCBX object is a 1-byte bitfield of flags that configure whether DCBX is implemented in the device or in the host, and which version of the protocol should be used. <b>dcb dcbx</b> is used to access the per-port Linux DCBX object.</p>
<p>There are two principal modes of operation: in <b>host</b> mode, DCBX protocol is implemented by the host LLDP agent, and the DCB interfaces are used to propagate the negotiate parameters to capable devices. In <b>lld-managed</b> mode, the configuration is handled by the device, and DCB interfaces are used for inspection of negotiated parameters, and can also be used to set initial parameters.</p>
 <h2>PARAMETERS</h2>
<p>When used with <b>dcb dcbx set,</b> the following keywords enable the corresponding configuration. The keywords that are not mentioned on the command line are considered disabled. When used with <b>show,</b> each enabled feature is shown by its corresponding keyword.</p>

<dl> 
<dt><b>host</b></dt> 
 
<dt><b>lld-managed</b></dt> 
<dd>The device is in the host mode of operation and, respectively, the lld-managed mode of operation, as described above. In principle these two keywords are mutually exclusive, but <b>dcb dcbx</b> allows setting both and lets the driver handle it as appropriate.  </dd> 
<dt><b>cee</b></dt> 
 
<dt><b>ieee</b></dt> 
<dd>The device supports CEE (Converged Enhanced Ethernet) and, respectively, IEEE version of the DCB specification. Typically only one of these will be set, but <b>dcb dcbx</b> does not mandate this.  </dd> 
<dt><b>static</b></dt> 
<dd>Indicates the engine supports static configuration. No actual negotiation is performed, negotiated parameters are always the initial configuration.  </dd>
</dl> <h2>EXAMPLE &amp; USAGE</h2>
<p>Put the DCB engine into the &quot;host&quot; mode of operation, and use IEEE-standardized DCB interfaces:</p>

<p># dcb dcbx set dev eth0 host ieee</p>
<p>Show what was set:</p>

<p># dcb dcbx show dev eth0 <br/> host ieee</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Petr Machata &lt;me@pmachata.org&gt;</p>
