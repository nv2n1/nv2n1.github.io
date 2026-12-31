---
title: "vdptool(8)"
name: "vdptool"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdptool/"
description: "vdptool – manage the VSI associations and status of lldpad"
---

<p>vdptool – manage the VSI associations and status of lldpad</p> <h2>SYNOPSIS</h2>
<pre><code>vdptool &lt;command&gt; [options] [argument]</code></pre><h2>DESCRIPTION</h2>
<p><b>vdptool</b> is used to query and configure the VSI associations in <b>lldpad.</b> Only the ratified stardard version of the VDP protocol (also referred to as vdp22) is supported. It connects to the client interface of <b>lldpad</b> to perform these operations. <b>vdptool</b> will operate in interactive mode if it is executed without a <i>command</i>. In interactive mode, <b>vdptool</b> will also function as an event listener to print out events as they are received asynchronously from <b>lldpad</b>(still to be done). It will use libreadline for interactive input when available (still to be done).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i [ifname]</b></dt> 
<dd>specifies the network interface to which the command applies. Most <b>vdptool</b> commands require specifying a network interface.</dd> 
<dt><b>-V [tlvid]</b></dt> 
<dd>specifies the VDP tlv identifier to be set or queried. <br/> The tlvid is an integer value used to identify specific VDP TLVs. The tlvid value is the type value for types not equal to 127 (the organizationally specific type). For organizationally specific TLVs, the tlvid is the value represented by the 3 byte OUI and 1 byte subtype - where the subtype is the lowest order byte of the tlvid. <br/> The tlvid can be entered as a numerical value (e.g. 10 or 0xa), or for supported TLVs, as a keyword (such as assoc, deassoc, preassoc, preassoc-rr, etc). Review the <b>vdptool</b> help output to see the list of supported TLV keywords. <p>Use option -c to specify the parameters and its values to be set or queried.</p> </dd> 
<dt><b>-n</b></dt> 
<dd>&quot;neighbor&quot; option for commands which can use it (e.g. get-tlv). Use this flag to retrieve the last VDP22 data returned from the bridge. (not yet supported).</dd> 
<dt><b>-c &lt;argument list&gt;</b></dt> 
<dd>Specifies additional parameters for TLV queries and associations commands. The argument list varies, depending on the command option <b>(-T)</b> or <b>(-t)</b>. To establish a VSI association use the command option <b>(-T)</b> and specify additional information as arguments in the form of key=value. See the <i>VSI Parameter</i> subsection and <i>Example</i> section below. To query a VSI specific association use the command option <b>(-t)</b> and specify the value of the VSI Instance Identifier (keyword uuid followed be the VSI UUID value) of the VSI association as configuration parameter.</dd> 
<dt><b>-r</b></dt> 
<dd>show raw client interface messages</dd> 
<dt><b>-R</b></dt> 
<dd>show only raw Client interface messages</dd> 
<dt><b>-W</b></dt> 
<dd>Wait for the bridge response message</dd>
</dl> <h3>VSI Parameter</h3>
<p>Each VDP22 TLVs contains a command mode, manager identifier, type identifier, type identifier version, VSI instance identifier, migration hints and filter information. The fields are explained next:</p>
<dl> 
<dt><b>mode (Command Mode):</b></dt> 
<dd>The command mode determines the type of the VSI association to be established. It is an ascii string can be one of:</dd>
</dl> <dl> 
<dt>assoc:</dt> 
<dd>Create an VSI association.</dd> 
<dt>preassoc:</dt> 
<dd>Create an VSI preassociation. The association is only announced to the switch.</dd> 
<dt>preassoc-rr:</dt> 
<dd>Create an VSI preassociation. The association is only announced to the switch and the switch should reserve the resources.</dd> 
<dt>deassoc:</dt> 
<dd>Delete an VSI association.</dd>
</dl><p>Other strings are not recognized and return an error.</p><dl> 
<dt><b>mgrid2 (Manager identifier):</b></dt> 
<dd>The manager identifier is a string of up to 16 alphanumeric characters. It can also be an UUID according to RFC 4122 with optional dashes in between.</dd> 
<dt><b>typeid (Type Identifier):</b></dt> 
<dd>The type identifier is a number in the range of 0 to 2^24 - 1.</dd> 
<dt><b>typeidver (Type Identifier Version):</b></dt> 
<dd>The type identifier version is a number in the range of 0 to 255.</dd> 
<dt><b>uuid (VSI Instance Identifier):</b></dt> 
<dd>The VSI instance identifier is an UUID according to RFC 4122 with optional dashes in between.</dd> 
<dt><b>hints (Migration Hints):</b></dt> 
<dd>The migration hints is a string aiding in migration of virtual machines:</dd>
</dl> <dl> 
<dt>none:</dt> 
<dd>No hints available.</dd> 
<dt>from:</dt> 
<dd>The virtual machine is migrating away.</dd> 
<dt>to:</dt> 
<dd>The virtual machine is migrating to.</dd>
</dl> <dl> 
<dt><b>fid (Filter Information Data):</b></dt> 
<dd>The filter information data can be supplied in four different formats identified by numbers in parathesis. Multiple filter information fields can be supplied, but all have to be of the same format.</dd>
</dl> <dl> 
<dt>vlan (1)</dt> 
<dd>A vlan number only, also known as filter information format 1. The vlan identifier is a number in the range of 1 to 2^16 - 1. The high order 4 bits are used as quality of service bits. The vlan identifier can be zero, a vlan identifier is then selected by the switch. Refer to IEEE 802.1 Qbg ratified standard for details.</dd> 
<dt>vlan-mac (2)</dt> 
<dd>A vlan number and MAC address delimited by a slash ('-'), also known as filter information format 2. The MAC address is specified in the format xx:xx:xx:xx:xx:xx. The colons are mandatory. For vlan details see (1).</dd> 
<dt>vlan-mac-group (4)</dt> 
<dd>A vlan number, MAC address and group identifier, each delimited by a slash ('-'), also known as filter information format 4. The group identifier is a 32 bit number. For vlan and MAC address details see (1) and (2).</dd> 
<dt>vlan--group (3)</dt> 
<dd>A vlan number and group identifier, delimited by two slashes ('--'), also known as filter information format 3. For vlan and group details see (1) and (4).</dd>
</dl> <dl> 
<dt><b>oui (Organizationally Unique Identifier):</b></dt> 
<dd>This defines the optional Organizationally defined information field. This contains the specific sets of values for this entry. There can be multiple organizational specific fields, in which case there will be multiple keywords <i>oui=</i> followed by the values. The value is of the following format: <pre>oui=OUI,[Organization specific values ]
    </pre> The OUI specifies the name of the Organization that is responsible for defining this content. A comma is mandatory after the OUI field. The fields following this <br/> is specified by the organization and hence will be decoded based on the value of this OUI field. Currently, the following values for OUI are supported.</dd>
</dl> <dl> 
<dt>cisco</dt> 
<dd>Specifies Cisco defined OUI.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>license</b></dt> 
<dd>show license information</dd> 
<dt><b>-h, help</b></dt> 
<dd>show usage information</dd> 
<dt><b>-v, version</b></dt> 
<dd>show version information</dd> 
<dt><b>-t, get-vsi</b></dt> 
<dd>get VSI information for the specified interface</dd> 
<dt><b>-T, set-vsi</b></dt> 
<dd>set VSI information for the specified interface</dd> 
<dt><b>-p, ping</b></dt> 
<dd>display the process identifier of the running lldpad process</dd> 
<dt><b>-q, quit</b></dt> 
<dd>exit from interactive mode</dd>
</dl> <h2>NOTES</h2>
<p>This tool is in its early design and development phase. It it buggy, incomplete and most of the ideas have not even been thought of.... It reflects the current state of development when I had been given another work assignment. I append it so some else can continue to work on this.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Display process identifier of lldpad</dt> 
<dd>vdptool -p</dd> 
<dt>Create a VSI association on interface eth2</dt> 
<dd><pre>vdptool -i eth2 -T -V assoc -c mode=assoc -c mgrid2=blabla \
	-c typeid=5 -c uuid=1122 -c typeidver=4 -c hints=none \
	-c filter=2-52:00:00:11:22:33-200</pre> </dd> 
<dt>Create a VSI association on interface eth2 and wait for the</dt> 
<dd>response from the bridge <br/> <pre>vdptool -i eth2 -T -W -V assoc -c mode=assoc -c mgrid2=blabla \
	-c typeid=5 -c uuid=1122 -c typeidver=4 -c hints=none \
	-c filter=0-52:00:00:11:22:33-200</pre> </dd> 
<dt>Create a VSI association on interface eth2 with OUI parameters</dt> 
<dd>and wait for the response from the bridge <br/> <pre>vdptool -i eth2 -T -W -V assoc -c mode=assoc -c mgrid2=blabla \
	-c typeid=5 -c uuid=1122 -c typeidver=4 -c hints=none \
	-c filter=0-52:00:00:11:22:33-200 -c oui=CompanyA,data</pre> </dd> 
<dt>Create a VSI association on interface eth2 with multiple OUI parameters</dt> 
<dd>and wait for the response from the bridge <br/> <pre>vdptool -i eth2 -T -W -V assoc -c mode=assoc -c mgrid2=blabla \
	-c typeid=5 -c uuid=1122 -c typeidver=4 -c hints=none \
	-c filter=0-52:00:00:11:22:33-200 -c oui=CompanyA,data \
	-c oui=CompanyB,data</pre>  </dd> 
<dt>Query all VSI association on interface eth2</dt> 
<dd>vdptool -i eth2 -t -V assoc  </dd> 
<dt>Query VSI association on interface eth2 that matches specific</dt> 
<dd>VSI parameters. Any of the VSI parameters below can be omitted. <br/> vdptool -i eth2 -t -V assoc -t -V assoc -c mode=assoc \ <br/> -c mgrid2=blabla -c typeid=5 -c uuid=1122 \ <br/> -c typeidver=4 -c hints=none</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lldptool-dcbx/">lldptool-dcbx</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-ets/">lldptool-ets</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-pfc/">lldptool-pfc</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-app/">lldptool-app</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-med/">lldptool-med</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-vdp/">lldptool-vdp</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-evb/">lldptool-evb</a></b>(8), <b><a href="/docs/linux/man/8-lldptool-evb22/">lldptool-evb22</a></b>(8), <b><a href="/docs/linux/man/8-dcbtool/">dcbtool</a></b>(8), <b><a href="/docs/linux/man/8-lldpad/">lldpad</a></b>(8)</p> <h2>COPYRIGHT</h2>
<p>vdptool - VSI configuration utility <br/>
</p>
<dl> 
<dt>Copyright(c)</dt> 
<dd>(c) 2014 IBM Corporation. Portions of vdptool are based on:</dd> 
<dt>open-lldp-0.96</dt> 
 
<dt>lldptool - LLDP agent configuration utility</dt> 
 
<dt>Copyright(c)</dt> 
<dd>2007-2012 Intel Corporation. Portions of lldptool are based on:</dd> 
<dt>hostapd-0.5.7</dt> 
 
<dt>Copyright</dt> 
<dd>(c) 2004-2008, Jouni Malinen &lt;j@w1.fi&gt;  </dd>
</dl> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms and conditions of the GNU General Public License, version 2, as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin St - Fifth Floor, Boston, MA 02110-1301 USA.</p>
<p>The full GNU General Public License is included in this distribution in the file called &quot;COPYING&quot;.</p> <h2>SUPPORT</h2>
<p>Contact Information: open-lldp Mailing List &lt;lldp-devel@open-lldp.org&gt;</p>
