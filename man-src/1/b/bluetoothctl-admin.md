---
title: "bluetoothctl-admin(1)"
name: "bluetoothctl-admin"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-admin/"
description: "bluetoothctl-admin – Admin Policy Submenu"
---

<p>bluetoothctl-admin - Admin Policy Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [admin.commands]</p><p>This submenu configures administrative policies using the org.bluez.AdminPolicySet(5) and org.bluez.AdminPolicyStatus(5) interfaces.</p><h2>Admin Policy Commands</h2> <h3>allow</h3>
<p>Allow service UUIDs and block rest of them.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; allow [clear/uuid1 uuid2 ...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.AdminPolicySet(5)</b> property <b>ServiceAllowList</b></dd> 
<dt><b>[clear/uuid1 uuid2 ...]</b></dt> 
<dd>List of service UUIDs to allow, or &quot;clear&quot; to remove all restrictions</dd> 
<dt><b>Example Get current allowed UUIDs list</b></dt> 
<dd> <pre><b>&gt; allow</b></pre>  </dd> 
<dt><b>Example Allow Serial Port Profile only</b></dt> 
<dd> <pre><b>&gt; allow 0x1101</b></pre>  </dd> 
<dt><b>Example Allow Serial Port Profile and LAN Access Profile</b></dt> 
<dd> <pre><b>&gt; allow 0x1101 0x1102</b></pre>  </dd> 
<dt><b>Example Allow Serial Port Profile, LAN Access Profile, and Dialup Networking Profile</b></dt> 
<dd> <pre><b>&gt; allow 0x1101 0x1102 0x1103</b></pre>  </dd> 
<dt><b>Example Allow Advanced Audio Distribution Profile only</b></dt> 
<dd> <pre><b>&gt; allow 0x110e</b></pre>  </dd> 
<dt><b>Example Allow A2DP Source and Sink profiles</b></dt> 
<dd> <pre><b>&gt; allow 0x110e 0x110f</b></pre>  </dd> 
<dt><b>Example Allow Serial Port Profile using full UUID</b></dt> 
<dd> <pre><b>&gt; allow 00001101-0000-1000-8000-00805f9b34fb</b></pre>  </dd> 
<dt><b>Example Allow SPP and LAP using full UUIDs</b></dt> 
<dd> <pre><b>&gt; allow 00001101-0000-1000-8000-00805f9b34fb 00001102-0000-1000-8000-00805f9b34fb</b></pre>  </dd> 
<dt><b>Example Remove all UUID restrictions</b></dt> 
<dd> <pre><b>&gt; allow clear</b></pre>  </dd> 
<dt><b>Example Allow SPP, LAP, and DUN using mixed UUID formats</b></dt> 
<dd> <pre><b>&gt; allow 0x1101 00001102-0000-1000-8000-00805f9b34fb 0x1103</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
