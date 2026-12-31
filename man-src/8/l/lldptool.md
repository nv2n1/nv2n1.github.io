---
title: "lldptool(8)"
name: "lldptool"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lldptool/"
description: "lldptool – manage the LLDP settings and status of lldpad"
---

<p>lldptool – manage the LLDP settings and status of lldpad</p> <h2>SYNOPSIS</h2>
<pre><code>lldptool &lt;command&gt; [options] [argument]</code></pre><h2>DESCRIPTION</h2>
<p><b>lldptool</b> is used to query and configure <b>lldpad.</b> It connects to the client interface of <b>lldpad</b> to perform these operations. <b>lldptool</b> will operate in interactive mode if it is executed without a <i>command</i>. In interactive mode, <b>lldptool</b> will also function as an event listener to print out events as they are received asynchronously from <b>lldpad.</b> It will use libreadline for interactive input when available.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i [ifname]</b></dt> 
<dd>specifies the network interface to which the command applies. Most lldptool commands require specifying a network interface.</dd> 
<dt><b>-V [tlvid]</b></dt> 
<dd>specifies the TLV identifier <br/> The tlvid is an integer value used to identify specific LLDP TLVs. The tlvid value is the Type value for types not equal to 127 (the organizationally specific type). For organizationally specific TLVs, the tlvid is the value represented by the 3 byte OUI and 1 byte subtype - where the subtype is the lowest order byte of the tlvid. <br/> The tlvid can be entered as a numerical value (e.g. 10 or 0xa), or for supported TLVs, as a keyword. Review the <b>lldptool</b> help output to see the list of supported TLV keywords.</dd> 
<dt><b>-n</b></dt> 
<dd>&quot;neighbor&quot; option for commands which can use it (e.g. get-tlv)</dd> 
<dt><b>-g [bridge scope]</b></dt> 
<dd>specify the bridge scope this command operates on. Allows one to set and query all LLDP TLV modules for &quot;nearest_bridge&quot; (short: &quot;nb&quot;), &quot;nearest_customer_bridge&quot; (&quot;ncb&quot;) and &quot;nearest_nontpmr_bridge&quot; (&quot;nntpmrb&quot;) group mac addresses. Configurations are saved into independent sections in lldpad.conf. If no bridge scope is supplied this defaults to &quot;nearest bridge&quot; to preserve the previous behaviour.</dd> 
<dt><b>-c &lt;argument list&gt;</b></dt> 
<dd>&quot;config&quot; option for TLV queries. Indicates that the query is for the configuration elements for the specified TLV. The argument list specifies the specific elements to query. If no arguments are listed, then all configuration elements for the TLV are returned.</dd> 
<dt><b>-r</b></dt> 
<dd>show raw client interface messages</dd> 
<dt><b>-R</b></dt> 
<dd>show only raw Client interface messages</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>license</b></dt> 
<dd>show license information</dd> 
<dt><b>-h, help</b></dt> 
<dd>show usage information</dd> 
<dt><b>-v, version</b></dt> 
<dd>show version information</dd> 
<dt><b>-S, stats</b></dt> 
<dd>get LLDP statistics for the specified interface</dd> 
<dt><b>-t, get-tlv</b></dt> 
<dd>get TLV information for the specified interface</dd> 
<dt><b>-T, set-tlv</b></dt> 
<dd>set TLV information for the specified interface</dd> 
<dt><b>-l, get-lldp</b></dt> 
<dd>get LLDP parameters for the specified interface</dd> 
<dt><b>-L, set-lldp</b></dt> 
<dd>set LLDP parameters for the specified interface</dd> 
<dt><b>-p, ping</b></dt> 
<dd>display the process identifier of the running lldpad process</dd> 
<dt><b>-q, quit</b></dt> 
<dd>exit from interactive mode</dd>
</dl> <h2>ARGUMENTS</h2>
<p>This section lists arguments which are available for administration of LLDP parameters. Arguments for basic TLV's (non-organizationally specific TLVs) are also described. See the SEE ALSO section for references to other lldptool man pages which contain usage details and arguments for various organizationally specific TLVs.</p>

<dl> 
<dt><b>adminStatus</b></dt> 
<dd>Argument for the <b>get-lldp/set-lldp</b> commands. Configures the LLDP adminStatus parameter for the specified interface. Valid values are: <i>disabled</i>, <i>rx</i>, <i>tx</i>, <i>rxtx</i>  </dd> 
<dt><b>enableTx</b></dt> 
<dd>Argument for the <b>get-tlv/set-tlv</b> commands. May be applied per interface for a specified TLV. Valid values are: <i>yes</i>, <i>no</i>. If the DCBX TLV enableTx is set to <i>no</i>, then all of the DCB feature TLVs DCBX advertise settings will be turned off as well. Setting enableTx to <i>yes</i> will enable the DCBX advertise settings.  </dd> 
<dt><b>ipv4</b></dt> 
<dd>Argument for the <b>get-tlv/set-tlv</b> commands with respect to the Management Address TLV. The get command will retrieve the configured value. Set values take the form of an IPv4 address: <i>A.B.C.D</i>  </dd> 
<dt><b>ipv6</b></dt> 
<dd>Argument for the <b>get-tlv/set-tlv</b> commands with respect to the Management Address TLV. The get command will retrieve the configured value. Set values take the form of an IPv6 address: <i>1111:2222:3333:4444:5555:6666:7777:8888</i> and various shorthand variations.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Configure LLDP adminStatus to Receive and Transmit for interface <i>eth2</i></dt> 
<dd><b>lldptool -L -i eth2 adminStatus=rxtx</b> <br/> <b>lldptool set-lldp -i eth2 adminStatus=rxtx</b>  </dd> 
<dt>Query the LLDP adminStatus for interface <i>eth3</i></dt> 
<dd><b>lldptool -l -i eth3 adminStatus</b> <br/> <b>lldptool get-lldp -i eth3 adminStatus</b>  </dd> 
<dt>Query the LLDP statistics for interface <i>eth3</i></dt> 
<dd><b>lldptool -S -i eth3</b> <br/> <b>lldptool stats -i eth3</b>  </dd> 
<dt>Query the local TLVs which are being transmitted for a given interface:</dt> 
<dd><b>lldptool -t -i eth3</b> <br/> <b>lldptool get-tlv -i eth3</b>  </dd> 
<dt>Query the received neighbor TLVs received on a given interface:</dt> 
<dd><b>lldptool -t -n -i eth3</b> <br/> <b>lldptool get-tlv -n -i eth3</b>  </dd> 
<dt>Query the value of the System Description TLV as received from the neighbor on a given interface:</dt> 
<dd><b>lldptool -t -n -i eth3 -V sysDesc</b> <br/> <b>lldptool get-tlv -n -i eth3 -V 6</b>  </dd> 
<dt>Disable transmit of the IEEE 802.3 MAC/PHY Configuration Status TLV for a given interface:</dt> 
<dd><b>lldptool -T -i eth3 -V macPhyCfg enableTx=no</b> <br/> <b>lldptool set-tlv -i eth3 -V 0x120f01 enableTx=no</b>  </dd> 
<dt>Query value of the transmit setting for the Port Description TLV for a given interface:</dt> 
<dd><b>lldptool -t -i eth3 -V portDesc -c enableTx</b> <br/> <b>lldptool get-tlv -i eth3 -V 4 -c enableTx</b>  </dd> 
<dt>Set a Management Address TLV on eth3 to carry IPv4 address 192.168.10.10</dt> 
<dd><b>lldptool -T -i eth3 -V mngAddr ipv4=192.168.10.10</b>  </dd> 
<dt>Set a Management Address TLV on eth3 to carry IPv6 address ::192.168.10.10</dt> 
<dd><b>lldptool -T -i eth3 -V mngAddr ipv6=::192.168.10.10</b>  </dd> 
<dt>Get the configured IPv4 address for the Management Address TLV on eth3</dt> 
<dd><b>lldptool -t -i eth3 -V mngAddr -c ipv4</b>  </dd> 
<dt>Get all configured attributes for the Management Address TLV on eth3</dt> 
<dd><b>lldptool -t -i eth3 -V mngAddr -c</b>  </dd> 
<dt>Enable transmit of the Edge Virtual Bridging TLV for interface eth4</dt> 
<dd><b>lldptool -i eth4 -T -g ncb -V evbCfg enableTx=yes</b>  </dd> 
<dt>Enable transmit of VDP for interface eth4</dt> 
<dd><b>lldptool -i eth4 -T -V vdp enableTx=yes</b>  </dd> 
<dt>Display process identifier of lldpad</dt> 
<dd><b>lldptool -p</b>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lldptool-dcbx/">lldptool-dcbx</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-ets/">lldptool-ets</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-pfc/">lldptool-pfc</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-app/">lldptool-app</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-med/">lldptool-med</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-vdp/">lldptool-vdp</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-evb/">lldptool-evb</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-evb22/">lldptool-evb22</a></b>(8), <b><a href="/docs/linux/man/8-dcbtool/">dcbtool</a></b>(8), <b><a href="/docs/linux/man/8-lldpad/">lldpad</a></b>(8)</p>
 <h2>COPYRIGHT</h2>
<p>lldptool - LLDP agent configuration utility <br/> Copyright(c) 2007-2012 Intel Corporation. Portions of lldptool are based on:</p>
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
