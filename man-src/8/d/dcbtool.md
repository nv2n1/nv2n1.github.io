---
title: "dcbtool(8)"
name: "dcbtool"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcbtool/"
description: "dcbtool – manage the Data Center Bridging (DCB) settings of a CEE DCB interface"
---

<p>dcbtool – manage the Data Center Bridging (DCB) settings of a CEE DCB interface</p> <h2>SYNOPSIS</h2>
<pre><code>dcbtool -h
dcbtool -v
dcbtool [-rR]
dcbtool [-rR] [command] [command arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>dcbtool</b> is used to query and set the DCB settings of a Converged Enhanced Ethernet (CEE) DCB capable Ethernet interface. It connects to the client interface of <b>lldpad</b> to perform these operations. <b>dcbtool</b> will operate in interactive mode if it is executed without a <i>command</i>. In interactive mode, <b>dcbtool</b> also functions as an event listener and will print out events received from <b>lldpad</b> as they arrive. It will use libreadline for interactive input when available. 802.1Qaz DCBX is not controllable from <b>dcbtool</b> instead <b>lldptool</b> can be used in this case.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>show the <b>dcbtool</b> usage message</dd> 
<dt><b>-v</b></dt> 
<dd>shows <b>dcbtool</b> version information</dd> 
<dt><b>-r</b></dt> 
<dd>display the raw <b>lldpad</b> client interface messages as well as the readable output.</dd> 
<dt><b>-R</b></dt> 
<dd>display only the raw <b>lldpad</b> client interface messages</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>help</b></dt> 
<dd>shows the dcbtool usage message</dd> 
<dt><b>ping</b></dt> 
<dd>test command. <b>lldpad</b> responds with &quot;PPONG&quot; if the client interface is operational.</dd> 
<dt><b>license</b></dt> 
<dd>displays <b>dcbtool</b> license information</dd> 
<dt><b>quit</b></dt> 
<dd>exit from interactive mode  </dd>
</dl>
<p>The following commands interact with <b>lldpad</b> to manage the daemon and DCB features on DCB capable interfaces.</p>
<p><b>dcbtool</b> general configuration commands:</p>
<dl> 
<dt>&lt;<b>gc</b>|<b>go</b>&gt;<b> dcbx</b></dt> 
<dd>Get the configured or operational legacy version of the DCBX protocol which will be supported by <b>lldpad.</b> The configured version, if different from the operational version, will take effect after <b>lldpad</b> is restarted.</dd> 
<dt><b>sc dcbx v:</b>[<b>cin</b>|<b>cee</b>|<b>force-cin</b>|<b>force-cee</b>]</dt> 
<dd>Set the legacy version of DCBX which will be supported by <b>lldpad</b> the next time it is started. <br/> Information about the CIN version can be found at: <br/> &lt;http://download.intel.com/technology/eedc/dcb_cep_spec.pdf&gt; <br/> Information about the CEE version can be found at: <br/> &lt;http://www.ieee802.org/1/files/public/docs2008/az-wadekar-dcbx-capability-exchange-discovery-protocol-1108-v1.01.pdf&gt; <br/> The dcbx setting is a global setting and changes only take effect when <b>lldpad</b> is restarted. The default DCBX version used is the IEEE standard version. If a pre-IEEE DCBX version is received (per port) which matches the dcbx setting, then <b>lldpad</b> will fall back to the configured global dcbx setting. If the dcbx setting is set to either 'force-cin' or 'force-cee' then any port doing DCBX will start out in the corresponding legacy DCBX mode.</dd>
</dl>
<p>DCB per-interface commands:</p>
<dl> 
<dt><b>gc </b>&lt;<i>ifname</i>&gt; &lt;<i>feature</i>&gt;</dt> 
<dd>get configuration of <i>feature</i> on interface <i>ifname</i>.</dd> 
<dt><b>go </b>&lt;<i>ifname</i>&gt; &lt;<i>feature</i>&gt;</dt> 
<dd>get operational status of <i>feature</i> on interface <i>ifname</i>.</dd> 
<dt><b>gp </b>&lt;<i>ifname</i>&gt; &lt;<i>feature</i>&gt;</dt> 
<dd>get peer configuration of <i>feature</i> on interface <i>ifname</i>.</dd> 
<dt><b>sc </b>&lt;<i>ifname</i>&gt; &lt;<i>feature</i>&gt; &lt;<i>args</i>&gt;</dt> 
<dd>set the configuration of <i>feature</i> on interface <i>ifname</i>.</dd>
</dl>
<p><i>feature</i> may be one of the following:</p>
<dl> 
<dt><b>dcb</b></dt> 
<dd>DCB state of the port</dd> 
<dt><b>pg</b></dt> 
<dd>priority groups</dd> 
<dt><b>pfc</b></dt> 
<dd>priority flow control</dd> 
<dt><b>app:</b>&lt;<i>subtype</i>&gt;</dt> 
<dd>application specific data</dd> 
<dt><b>ll:</b>&lt;<i>subtype</i>&gt;</dt> 
<dd>logical link status</dd>
</dl>
<p><i>subtype</i> can be:</p>
<dl> 
<dt><b>0</b>|<b>fcoe</b></dt> 
<dd>Fiber Channel over Ethernet (FCoE)</dd> 
<dt><b>1</b>|<b>iscsi</b></dt> 
<dd>Internet Small Computer System Interface (iSCSI)</dd> 
<dt><b>2</b>|<b>fip</b></dt> 
<dd>FCoE Initialization Protocol (FIP)</dd>
</dl>
<p><i>args</i> can include:</p>
<dl> 
<dt><b>e:</b>&lt;<b>0</b>|<b>1</b>&gt;</dt> 
<dd>controls feature enable</dd> 
<dt><b>a:</b>&lt;<b>0</b>|<b>1</b>&gt;</dt> 
<dd>controls whether the feature is advertised via DCBX to the peer</dd> 
<dt><b>w:</b>&lt;<b>0</b>|<b>1</b>&gt;</dt> 
<dd>controls whether the feature is willing to change its operational configuration based on what is received from the peer</dd> 
<dt>[<i>feature specific args</i>]</dt> 
<dd>arguments specific to a DCB feature  </dd>
</dl>
<p>Feature specific arguments for <b>dcb</b>:</p>
<dl> 
<dt><b>on</b>|<b>off</b></dt> 
<dd>enable or disable DCB for the interface. The <b>go</b> and <b>gp</b> commands are not needed for the <b>dcb</b> feature. Also, the enable(<i>e</i>), advertise(<i>a</i>) and willing(<i>w</i>) arguments are not required.  </dd>
</dl>
<p>Feature specific arguments for <b>pg</b>:</p>
<dl> 
<dt><b>pgid:</b><i>xxxxxxxx</i></dt> 
<dd>Priority group ID for the 8 priorities. From left to right (priorities 0-7), <i>x</i> is the corresponding priority group ID value, which can be <i>0-7</i> for priority groups with bandwidth allocations or <i>f</i> (priority group ID 15) for the unrestricted priority group.  </dd> 
<dt><b>pgpct:</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i></dt> 
<dd>Priority group percentage of link bandwidth. From left to right (priority groups 0-7), <i>x</i> is the percentage of link bandwidth allocated to the corresponding priority group. The total bandwidth must equal 100%.  </dd> 
<dt><b>uppct:</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i><b>,</b><i>x</i></dt> 
<dd>Priority percentage of priority group bandwidth. From left to right (priorities 0-7), <i>x</i> is the percentage of priority group bandwidth allocated to the corresponding priority. The sum of percentages for priorities which belong to the same priority group must total 100% (except for priority group 15).  </dd> 
<dt><b>strict:</b><i>xxxxxxxx</i></dt> 
<dd>Strict priority setting. From left to right (priorities 0-7), <i>x</i> is <b>0</b> or <b>1</b>. <b>1</b> indicates that the priority may utilize all of the bandwidth allocated to its priority group.  </dd> 
<dt><b>up2tc:</b><i>xxxxxxxx</i></dt> 
<dd>Priority to traffic class mapping. From left to right (priorities 0-7), <i>x</i> is the traffic class (0-7) to which the priority is mapped.  </dd>
</dl>
<p>Feature specific arguments for <b>pfc</b>:</p>
<dl> 
<dt><b>pfcup:</b><i>xxxxxxxx</i></dt> 
<dd>Enable/disable priority flow control. From left to right (priorities 0-7), <i>x</i> is <b>0</b> or <b>1</b>. <b>1</b> indicates that the corresponding priority is configured to transmit priority pause.  </dd> 
<dt>Feature specific arguments for <b>app:</b>&lt;<i>subtype</i>&gt;:</dt> 
<dd>The app features uses global enable and willing bits for all subtypes. To remove or add subtypes to the TLV set the advertise bit.  </dd> 
<dt><b>appcfg:</b><i>xx</i></dt> 
<dd><i>xx</i> is a hexadecimal value representing an 8 bit bitmap where 1 bits indicate the priorities which frames for the applications specified by <i>subtype</i> should use. The lowest order bit maps to priority 0.  </dd>
</dl>
<p>Feature specific arguments for <b>ll:</b>&lt;<i>subtype</i>&gt;:</p>
<dl> 
<dt><b>status:</b>[<b>0</b>|<b>1</b>]</dt> 
<dd>For testing purposes, the logical link status may be set to 0 or 1. Changes to the logical link status are not saved in the configuration file.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Enable DCB on interface <i>eth2</i></p>
<p><b>dcbtool sc eth2 dcb on</b></p>

<p>Assign priorities 0-3 to priority group 0, priorities 4-6 to priority group 1 and priority 7 to the unrestricted priority. Also, allocate 25% of link bandwidth to priority group 0 and 75% to group 1.</p>
<p><b>dcbtool sc eth2 pg pgid:0000111f pgpct:25,75,0,0,0,0,0,0</b></p>

<p>Enable transmit of Priority Flow Control for priority 3 and assign FCoE to priority 3.</p>
<p><b>dcbtool sc eth2 pfc pfcup:00010000</b> <br/> <b>dcbtool sc eth2 app:0 appcfg:08</b></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lldpad/">lldpad</a></b>(8), <b><a href="/docs/linux/man/8-lldptool/">lldptool</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-dcbx/">lldptool-dcbx</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-ets/">lldptool-ets</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-pfc/">lldptool-pfc</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-app/">lldptool-app</a></b>(8)</p>
 <h2>COPYRIGHT</h2>
<p>dcbtool - DCB configuration utility <br/> Copyright(c) 2007-2012 Intel Corporation. Portions of dcbtool are based on:</p>
<dl> 
<dt>hostapd-0.5.7</dt> 
 
<dt>Copyright</dt> 
<dd>(c) 2004-2008, Jouni Malinen &lt;j@w1.fi&gt;  </dd>
</dl> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms and conditions of the GNU General Public License, version 2, as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin St - Fifth Floor, Boston, MA 02110-1301 USA.</p>
<p>The full GNU General Public License is included in this distribution in the file called &quot;COPYING&quot;.</p> <h2>SUPPORT</h2>
<p>Contact Information: open-lldp Mailing List &lt;lldp-devel@open-lldp.org&gt;</p>
