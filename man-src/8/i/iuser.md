---
title: "iuser(8)"
name: "iuser"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iuser/"
description: "ipmiutil_user – handle user functions"
---

<p>ipmiutil_user – handle user functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>ipmiutil user [-cmsx -NUPREFTVY] &lt;function&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This <i>ipmiutil user</i> subcommand handles IPMI LAN user functions separately. These functions can also be handled from ipmiutil lan -q, -u, -p, -v.</p>
<p>This utility can use either the /dev/ipmi0 driver from OpenIPMI, the /dev/imb driver from Intel, the /dev/ipmikcs driver from valinux, direct user-space IOs, or the IPMI LAN interface if -N.</p>
 <h2>OPTIONS</h2>
<p>Command line options are described below.</p>
<dl> 
<dt>-c</dt> 
<dd>Canonical, delimited output format</dd> 
<dt>-m 002000</dt> 
<dd>Target a specific MC (e.g. bus 00, sa 20, lun 00). This could be used for PICMG or ATCA blade systems. The trailing character, if present, indicates SMI addressing if 's', or IPMB addressing if 'i' or not present.</dd> 
<dt>-s</dt> 
<dd>When getting info, also get the DCMI sensor information.</dd> 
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
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>list [channel]</dt> 
<dd>List the IPMI LAN users with enabled status, privilege level, and username. Optionally specify a channel number.  </dd> 
<dt>enable &lt;user_num&gt; [channel]</dt> 
<dd>Enable the specified user number and optionally specify an IPMI LAN channel number.</dd> 
<dt>disable &lt;user_num&gt;]</dt> 
<dd>Disable the specified user number, so that it has 'No access'.  </dd> 
<dt>set &lt;user_num&gt; name &lt;username&gt;</dt> 
<dd>Set the username for a specified user number.  </dd> 
<dt>set &lt;user_num&gt; password &lt;password&gt;</dt> 
<dd>Set the password for a specified user number.  </dd> 
<dt>set &lt;user_num&gt; priv &lt;priv_level&gt; [channel]</dt> 
<dd>Set the privilege level for a specified user number, where the privilege level is 4=Admin, 3=Operator, 2=User. Also optionally specify a channel number.  </dd> 
<dt>help</dt> 
<dd>Show the help (usage) message  </dd>
</dl> <h2>EXAMPLES</h2>
<p>ipmiutil user set 2 name user2 <br/> Sets the username for user 2 to &quot;user2&quot;.</p>

 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ipmiutil/">ipmiutil</a>(8) <a href="/docs/linux/man/8-ialarms/">ialarms</a>(8) <a href="/docs/linux/man/8-iconfig/">iconfig</a>(8) <a href="/docs/linux/man/8-idiscover/">idiscover</a>(8) <a href="/docs/linux/man/8-ievents/">ievents</a>(8) <a href="/docs/linux/man/8-ifru/">ifru</a>(8) <a href="/docs/linux/man/8-igetevent/">igetevent</a>(8) <a href="/docs/linux/man/8-ihealth/">ihealth</a>(8) <a href="/docs/linux/man/8-ilan/">ilan</a>(8) <a href="/docs/linux/man/8-ireset/">ireset</a>(8) <a href="/docs/linux/man/8-isel/">isel</a>(8) <a href="/docs/linux/man/8-isensor/">isensor</a>(8) <a href="/docs/linux/man/8-iserial/">iserial</a>(8) <a href="/docs/linux/man/8-isol/">isol</a>(8) <a href="/docs/linux/man/8-iwdt/">iwdt</a>(8)</p>
 <h2>WARNINGS</h2>
<p>See http://ipmiutil.sourceforge.net/ for the latest version of ipmiutil and any bug fix list.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2017 Andy Cress</p>
<p>See the file COPYING in the distribution for more details regarding redistribution.</p>
<p>This utility is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY.</p>
 <h2>AUTHOR</h2>
<p>Andy Cress &lt;arcress at users.sourceforge.net&gt;</p>
