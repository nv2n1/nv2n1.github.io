---
title: "tsmoke(1)"
name: "tsmoke"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsmoke/"
description: "tSmoke – Commandline tool for sending SmokePing information"
---

<p>tSmoke – Commandline tool for sending SmokePing information</p> <h2>SYNOPSIS</h2>
<p>tSmoke [ --testmail | --morning | --weekly | --version | --help | --man | --slaves ]</p><pre><code> Options:
 --man      Show the manpage
 --help     Help :-)
 --version  Show SmokePing Version
 --testmail Send a test message
 --listrrds List the RRDs used by this Smokeping
 --morning  Send a morning synopsis
 --weekly   Send a weekly status report
 --to       E-mail address to send message (i.e. '--to=xyz@company.com.invalid'
 --detail   How much detail to send in weekly report (i.e. '--detail=1')
 --quiet    Do not print welcome
 --slaves   Enable slave support assumes all slaves unless csv list of slaves
            is added (i.e. '--slaves' or '--slaves=slave1[,slave2...]')</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tSmoke</b> tool is a commandline tool which interfaces with the SmokePing system. Its main function is to send a message indicating the current status of the systems being monitored by Smokeping or an HTML mail file containing the status over the past day, past week and past month including an overview.</p>
<p>Typical crontab used to invoke this are</p>

<pre> # Quick morning alert to see what's down
 0 6 * * * /usr/sbin/tSmoke --q --to=mobilephone@att.net.invalid --morning
 # Weekly report on the percent availability of network systems with no detail
 0 8 * * * /usr/sbin/tSmoke --q --to=mailbox@company.com.invalid --weekly --detail=0
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-smokeping/">smokeping</a></b>(1), <b><a href="/docs/linux/man/5-smokeping_config/">smokeping_config</a></b>(5)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 by Dan McGinn-Combs. All right reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Dan McGinn-Combs &lt;d.mcginn-combs@mindspring.com&gt;</p>
<p>Modified for Smokeping official distribution by Niko Tyni &lt;ntyni@iki.fi&gt;</p>
