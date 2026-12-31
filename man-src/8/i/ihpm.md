---
title: "ihpm(8)"
name: "ihpm"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ihpm/"
description: "ipmiutil_hpm – PICMG HPM.1 Upgrade Agent"
---

<p>ipmiutil_hpm – PICMG HPM.1 Upgrade Agent</p>
 <h2>SYNOPSIS</h2>
<pre><code>ipmiutil hpm [-mxNUPREFJTVY] parameters</code></pre><h2>DESCRIPTION</h2>
<p>This <i>ipmiutil hpm</i> subcommand updates HPM components using PICMG HPM.1 file</p>
<p>This utility can use either the /dev/ipmi0 driver from OpenIPMI, the /dev/imb driver from Intel, the /dev/ipmikcs driver from valinux, direct user-space IOs, or the IPMI LAN interface if -N.</p>
 <h2>OPTIONS</h2>
<p>Command line options are described below.</p>
<dl> 
<dt>-m 002000</dt> 
<dd>Target a specific MC (e.g. bus 00, sa 20, lun 00). This could be used for PICMG or ATCA blade systems. The trailing character, if present, indicates SMI addressing if 's', or IPMB addressing if 'i' or not present.</dd> 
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
<p><i>hpm</i> <b>parameters</b></p> 
<dl> 
<dt><i>check</i></dt> 
<dd>Check the target information.  </dd> 
<dt><i>check</i> <b>filename</b></dt> 
<dd>Display both the existing target version and image version on the screen.  </dd> 
<dt><i>download</i> <b>filename</b></dt> 
<dd>Download specified firmware.  </dd> 
<dt><i>upgrade</i> <b>filename</b> [<b>all</b>] [<b>component x</b>] [<b>activate</b>]</dt> 
<dd>Upgrade the firmware using a valid HPM.1 image file. If no option is specified, the firmware versions are checked first and the firmware is upgraded only if they are different.  </dd>
</dl> <dl> 
<dt><i>all</i></dt> 
<dd>Upgrade all components even if the firmware versions are the same (use this only after using &quot;check&quot; command).  </dd> 
<dt><i>component</i> <b>x</b></dt> 
<dd>Upgrade only given component from the given file. <br/> component 0 - BOOT <br/> component 1 - RTK  </dd> 
<dt><i>activate</i></dt> 
<dd>Activate new firmware right away.  </dd>
</dl> 
<dl> 
<dt><i>activate</i></dt> 
<dd>Activate the newly uploaded firmware.  </dd> 
<dt><i>targetcap</i></dt> 
<dd>Get the target upgrade capabilities.  </dd> 
<dt><i>compprop</i> <b>id</b> <b>opt</b></dt> 
<dd>Get the specified component properties. Valid component <b>id</b>: 0-7. <b>Opt</b> can be one of following: <br/> 0 - General properties <br/> 1 - Current firmware version <br/> 2 - Description string <br/> 3 - Rollback firmware version <br/> 4 - Deferred firmware version  </dd> 
<dt><i>abort</i></dt> 
<dd>Abort the on-going firmware upgrade.  </dd> 
<dt><i>upgstatus</i></dt> 
<dd>Show status of the last long duration command.  </dd> 
<dt><i>rollback</i></dt> 
<dd>Perform manual rollback on the IPM Controller firmware.  </dd> 
<dt><i>rollbackstatus</i></dt> 
<dd>Show the rollback status.  </dd> 
<dt><i>selftestresult</i></dt> 
<dd>Query the self test results.  </dd>
</dl>  <h2>EXAMPLES</h2>
<p>ipmiutil hpm targetcap <br/> Gets HPM target capabilities</p>
<p>ipmiutil hpm -N 192.168.1.1 -U root -P pswd download firmware.img <br/> Downloads the HPM firmware version contained in firmware.img over IPMI LAN.</p>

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
