---
title: "iseltime(8)"
name: "iseltime"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iseltime/"
description: "iseltime – synchronize BIOS RTC and firmware SEL time from system time"
---

<p>iseltime – synchronize BIOS RTC and firmware SEL time from system time</p> <h2>SYNOPSIS</h2>
<pre><code>iseltime [-sx -N node -U user -P/-R pswd -EFJTVYZ]</code></pre><h2>DESCRIPTION</h2>
<p><i>iseltime</i> is a program that allows synchronizing the hardware time values for RTC (BIOS Real-Time-Clock) and SEL (IPMI firmware SEL time) with the OS system time. Run without options, iseltime shows each of these times to show whether they are the same or not.</p>
<p>The OS system time should be in sync with the BIOS Real-Time-Clock. The OS system time may also be kept from drifting via an NTP server. Normally the BIOS will set the firmware SEL time from the RTC during boot, but running this command may be necessary periodically if the system does not reboot for a long time, for instance. Note that some applications may not handle setting the time backward well. Note that this command should not be run too frequently to avoid firmware timing issues.	It should not be set more than once per day.</p>
 <h2>OPTIONS</h2>
<p>Command line options are described below.</p>
<dl> 
<dt>-s</dt> 
<dd>Set the RTC and IPMI firmware SEL time to match the system time. This should not be performed more often than once a day.  </dd> 
<dt>-x</dt> 
<dd>Causes eXtra debug messages to be displayed.</dd> 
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
<dd>Yes, do prompt the user for the IPMI LAN remote password. Alternatives for the password are -E or -P.</dd> 
<dt>-Z</dt> 
<dd>Set the slave address for a local MC   </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ipmiutil/">ipmiutil</a>(8) <a href="/docs/linux/man/8-ialarms/">ialarms</a>(8) <a href="/docs/linux/man/8-iconfig/">iconfig</a>(8) <a href="/docs/linux/man/8-icmd/">icmd</a>(8) <a href="/docs/linux/man/8-idiscover/">idiscover</a>(8) <a href="/docs/linux/man/8-ievents/">ievents</a>(8) <a href="/docs/linux/man/8-igetevent/">igetevent</a>(8) <a href="/docs/linux/man/8-ihealth/">ihealth</a>(8) <a href="/docs/linux/man/8-ilan/">ilan</a>(8) <a href="/docs/linux/man/8-ireset/">ireset</a>(8) <a href="/docs/linux/man/8-isel/">isel</a>(8) <a href="/docs/linux/man/8-isensor/">isensor</a>(8) <a href="/docs/linux/man/8-iserial/">iserial</a>(8) <a href="/docs/linux/man/8-isol/">isol</a>(8) <a href="/docs/linux/man/8-iwdt/">iwdt</a>(8)</p>
 <h2>WARNINGS</h2>
<p>See http://ipmiutil.sourceforge.net/ for the latest version of ipmiutil and any bug fix list.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009 Kontron America, Inc.</p>
<p>See the file COPYING in the distribution for more details regarding redistribution.</p>
<p>This utility is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY.</p>
 <h2>AUTHOR</h2>
<p>Andy Cress &lt;arcress at users.sourceforge.net&gt;</p>
