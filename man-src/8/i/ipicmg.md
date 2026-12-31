---
title: "ipicmg(8)"
name: "ipicmg"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipicmg/"
description: "ipmiutil_picmg – send specific PICMG extended IPMI commands"
---

<p>ipmiutil_picmg – send specific PICMG extended IPMI commands</p>
 <h2>SYNOPSIS</h2>
<pre><code>ipmiutil picmg [-mixNUPREFJTVY] parameters</code></pre><h2>DESCRIPTION</h2>
<p>This <i>ipmiutil picmg</i> subcommand sends specific PICMG/ATCA extended IPMI commands to the firmware.</p>
<p>This utility can use either the /dev/ipmi0 driver from OpenIPMI, the /dev/imb driver from Intel, the /dev/ipmikcs driver from valinux, direct user-space IOs, or the IPMI LAN interface if -N.</p>
 <h2>OPTIONS</h2>
<p>Command line options are described below.</p>
<dl> 
<dt>-i 00</dt> 
<dd>This option specifies a specific FRU ID to show. The input value should be in hex (0b, 1a, etc.), as shown from the sensor SDR output. The default FRU ID is zero (0).</dd> 
<dt>-m 002000</dt> 
<dd>Show FRU for a specific MC (e.g. bus 00, sa 20, lun 00). This could be used for PICMG or ATCA blade systems. The trailing character, if present, indicates SMI addressing if 's', or IPMB addressing if 'i' or not present.</dd> 
<dt>-x</dt> 
<dd>Causes extra debug messages to be displayed.</dd> 
<dt>-N nodename</dt> 
<dd>Nodename or IP address of the remote target system. If a nodename is specified, IPMI LAN interface is used. Otherwise the local system management interface is used.</dd> 
<dt>-U rmt_user</dt> 
<dd>Remote username for the nodename given. The default is a null username.</dd> 
<dt>-P/-R rmt_pswd</dt> 
<dd>Remote password for the nodename given. The default is a null password.</dd> 
<dt>-E</dt> 
<dd>Use the remote password from Environment variable IPMI_PASSWORD.</dd> 
<dt>-F drv_t</dt> 
<dd>Force the driver type to one of the followng: imb, va, open, gnu, landesk, lan, lan2, lan2i, kcs, smb. Note that lan2i means lan2 with intelplus. The default is to detect any available driver type and use it.</dd> 
<dt>-J</dt> 
<dd>Use the specified LanPlus cipher suite (0 thru 17): 0=none/none/none, 1=sha1/none/none, 2=sha1/sha1/none, 3=sha1/sha1/cbc128, 4=sha1/sha1/xrc4_128, 5=sha1/sha1/xrc4_40, 6=md5/none/none, ... 14=md5/md5/xrc4_40. Default is 3.</dd> 
<dt>-T</dt> 
<dd>Use a specified IPMI LAN Authentication Type: 0=None, 1=MD2, 2=MD5, 4=Straight Password, 5=OEM.</dd> 
<dt>-V</dt> 
<dd>Use a specified IPMI LAN privilege level. 1=Callback level, 2=User level, 3=Operator level, 4=Administrator level (default), 5=OEM level.</dd> 
<dt>-Y</dt> 
<dd>Yes, do prompt the user for the IPMI LAN remote password. Alternatives for the password are -E or -P.  </dd>
</dl> <h2>PARAMETERS</h2>
<p><i>picmg</i> <b>parameters</b></p> 
<dl> 
<dt><i>properties</i></dt> 
<dd>Get PICMG properties may be used to obtain and print Extension major version information, PICMG identifier, FRU Device ID and Max FRU Device ID.  </dd> 
<dt><i>addrinfo</i></dt> 
<dd> <p>Get address information. This command may return information on the Hardware address, IPMB-0 Address, FRU ID, Site/Entity ID, and Site/Entity Type.</p> </dd> 
<dt><i>frucontrol</i> <b>fru id</b> <b>options</b></dt> 
<dd> <p>Set various control options:</p> </dd>
</dl> <dl> 
<dt><i>0x00</i> - Cold Reset</dt> 
<dd></dd> 
<dt><i>0x01</i> - Warm Reset</dt> 
<dd></dd> 
<dt><i>0x02</i> - Graceful Reboot</dt> 
<dd></dd> 
<dt><i>0x03</i> - Issue Diagnostic Interrupt</dt> 
<dd></dd> 
<dt><i>0x04</i> - Quiesce [AMC only]</dt> 
<dd></dd> 
<dt><i>0x05-0xFF</i> - Cold Reset</dt> 
<dd></dd>
</dl> <dl> 
<dt><i>activate</i> <b>fru id</b></dt> 
<dd> <p>Activate the specified FRU.</p> </dd> 
<dt><i>deactivate</i> <b>fru id</b></dt> 
<dd> <p>Deactivate the specified FRU.</p> </dd> 
<dt><i>policy</i> <i>get</i> <b>fru id</b></dt> 
<dd> <p>Get FRU activation policy.</p> </dd> 
<dt><i>policy</i> <i>set</i> <b>fru id</b> <b>lockmask</b> <b>lock</b></dt> 
<dd> <p>Set FRU activation policy. <b>lockmask</b> is 1 or 0 to indicate action on the deactivation or activation locked bit respectively. <b>lock</b> is 1 or 0 to set/clear locked bit.</p> </dd> 
<dt><i>portstate</i> <b>set</b>|<b>getall</b>|<b>getgranted</b>|<b>getdenied</b> <b>parameters</b></dt> 
<dd> <p>Get or set various port states. See usage for parameter details.</p>    </dd>
</dl> <h2>EXAMPLES</h2>
<p>ipmiutil picmg properties <br/> Gets PICMG properties from the default target address (slave address 0x20).</p>
<p>ipmiutil picmg -N 192.168.1.1 -U root -P pswd addrinfo <br/> Gets PICMG Address Information from the specified IP address.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ipmiutil/">ipmiutil</a>(8) <a href="/docs/linux/man/8-ialarms/">ialarms</a>(8) <a href="/docs/linux/man/8-iconfig/">iconfig</a>(8) <a href="/docs/linux/man/8-idiscover/">idiscover</a>(8) <a href="/docs/linux/man/8-ievents/">ievents</a>(8) <a href="/docs/linux/man/8-ifru/">ifru</a>(8) <a href="/docs/linux/man/8-igetevent/">igetevent</a>(8) <a href="/docs/linux/man/8-ihealth/">ihealth</a>(8) <a href="/docs/linux/man/8-ilan/">ilan</a>(8) <a href="/docs/linux/man/8-ireset/">ireset</a>(8) <a href="/docs/linux/man/8-isel/">isel</a>(8) <a href="/docs/linux/man/8-isensor/">isensor</a>(8) <a href="/docs/linux/man/8-iserial/">iserial</a>(8) <a href="/docs/linux/man/8-isol/">isol</a>(8) <a href="/docs/linux/man/8-iwdt/">iwdt</a>(8)</p>
 <h2>WARNINGS</h2>
<p>See http://ipmiutil.sourceforge.net/ for the latest version of ipmiutil and any bug fix list.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Kontron America, Inc.</p>
<p>See the file COPYING in the distribution for more details regarding redistribution.</p>
<p>This utility is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY.</p>
 <h2>AUTHOR</h2>
<p>Andy Cress &lt;arcress at users.sourceforge.net&gt;</p>
