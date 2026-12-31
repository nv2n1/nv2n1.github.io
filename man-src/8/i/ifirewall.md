---
title: "ifirewall(8)"
name: "ifirewall"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifirewall/"
description: "ipmiutil_firewall – configure the IPMI firmware firewall functions"
---

<p>ipmiutil_firewall – configure the IPMI firmware firewall functions</p>
 <h2>SYNOPSIS</h2>
<pre><code>ipmiutil firewall [-mxNUPREFJTVY] parameters</code></pre><h2>DESCRIPTION</h2>
<p>This <i>ipmiutil firewall</i> command supports the IPMI Firmware Firewall capability. It may be used to add or remove security-based restrictions on certain commands/command sub-functions or to list the current firmware firewall restrictions set on any commands. For each firmware firewall command listed below, parameters may be included to cause the command to be executed with increasing granularity on a specific LUN, for a specific NetFn, for a specific IPMI Command, and finally for a specific command's sub-function. See Appendix H in the IPMI 2.0 Specification for a listing of any sub-function numbers that may be associated with a particular command.</p>
<p>This utility can use either the /dev/ipmi0 driver from OpenIPMI, the /dev/imb driver from Intel, the /dev/ipmikcs driver from valinux, direct user-space IOs, or the IPMI LAN interface if -N.</p>
 <h2>OPTIONS</h2>
<p>Command line options are described below.</p>
<dl> 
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
<p>Parameter syntax and dependencies are as follows:</p>
<p>firewall [<i>channel</i> <b>H</b>] [<i>lun</i> <b>L</b> [ <i>netfn</i> <b>N</b> [<i>command</i> <b>C</b> [<i>subfn</i> <b>S</b>]]]]</p>
<p>Note that if &quot;netfn <b>N</b>&quot; is specified, then &quot;lun <b>L</b>&quot; must also be specified; if &quot;command <b>C</b>&quot; is specified, then &quot;netfn <b>N</b>&quot; (and therefore &quot;lun <b>L</b>&quot;) must also be specified, and so forth.</p>
<p>&quot;channel <b>H</b>&quot; is an optional and standalone parameter. If not specified, the requested operation will be performed on the current channel. Note that command support may vary from channel to channel.</p>
<p>Firmware firewall commands:</p> <dl> 
<dt><i>info</i> [<b>(Parms as described above)</b>]</dt> 
<dd> <p>List firmware firewall information for the specified LUN, NetFn, and Command (if supplied) on the current or specified channel. Listed information includes the support, configurable, and enabled bits for the specified command or commands.</p> <p>Some usage examples:</p> </dd>
</dl> <dl> 
<dt><i>info</i> [<b>channel H</b>] [<b>lun L</b>]</dt> 
<dd> <p>This command will list firmware firewall information for all NetFns for the specified LUN on either the current or the specified channel.</p> </dd> 
<dt><i>info</i> [<b>channel H</b>] [<b>lun L</b> [ <b>netfn N</b> ]</dt> 
<dd> <p>This command will print out all command information for a single LUN/NetFn pair.</p> </dd> 
<dt><i>info</i> [<b>channel H</b>] [<b>lun L</b> [ <b>netfn N</b> [<b>command C</b>] ]]</dt> 
<dd> <p>This prints out detailed, human-readable information showing the support, configurable, and enabled bits for the specified command on the specified LUN/NetFn pair. Information will be printed about each of the command subfunctions.</p> </dd> 
<dt><i>info</i> [<b>channel H</b>] [<b>lun L</b> [ <b>netfn N</b> [<b>command C</b> [<b>subfn S</b>]]]]</dt> 
<dd> <p>Print out information for a specific sub-function.</p> </dd>
</dl> <dl> 
<dt><i>enable</i> [<b>(Parms as described above)</b>]</dt> 
<dd> <p>This command is used to enable commands for a given NetFn/LUN combination on the specified channel.</p> </dd> 
<dt><i>disable</i> [<b>(Parms as described above)</b>] [<b>force</b>]</dt> 
<dd> <p>This command is used to disable commands for a given NetFn/LUN combination on the specified channel. Great care should be taken if using the &quot;force&quot; option so as not to disable the &quot;Set Command Enables&quot; command.</p> </dd> 
<dt><i>reset</i> [<b>(Parms as described above)</b>]</dt> 
<dd> <p>This command may be used to reset the firmware firewall back to a state where all commands and command sub-functions are enabled.</p>   </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ipmiutil/">ipmiutil</a>(8) <a href="/docs/linux/man/8-ialarms/">ialarms</a>(8) <a href="/docs/linux/man/8-iconfig/">iconfig</a>(8) <a href="/docs/linux/man/8-idiscover/">idiscover</a>(8) <a href="/docs/linux/man/8-ievents/">ievents</a>(8) <a href="/docs/linux/man/8-ifru/">ifru</a>(8) <a href="/docs/linux/man/8-igetevent/">igetevent</a>(8) <a href="/docs/linux/man/8-ihealth/">ihealth</a>(8) <a href="/docs/linux/man/8-ilan/">ilan</a>(8) <a href="/docs/linux/man/8-ireset/">ireset</a>(8) <a href="/docs/linux/man/8-isel/">isel</a>(8) <a href="/docs/linux/man/8-isensor/">isensor</a>(8) <a href="/docs/linux/man/8-iserial/">iserial</a>(8) <a href="/docs/linux/man/8-isol/">isol</a>(8) <a href="/docs/linux/man/8-iwdt/">iwdt</a>(8)</p>
 <h2>WARNINGS</h2>
<p>See http://ipmiutil.sourceforge.net/ for the latest version of ipmiutil and any bug fix list.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Kontron America, Inc.</p>
<p>See the file COPYING in the distribution for more details regarding redistribution.</p>
<p>This utility is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY.</p>
 <h2>AUTHOR</h2>
<p>Andy Cress &lt;arcress at users.sourceforge.net&gt;</p>
