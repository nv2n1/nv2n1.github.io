---
title: "acctdump(8)"
name: "acctdump"
section: "8"
letter: "a"
url: "/docs/linux/man/8-acctdump/"
description: "acctdump – accounting data dump utility"
---

<p>acctdump – accounting data dump utility</p> <h2>SYNOPSIS</h2>
<pre><code>acctdump [-f|--forwards] [-q|--no-banner] [-p|--stdin] [-r|--raw] [-u|--resource] [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><b>acctdump</b> reads process accounting data from <b>file</b> or, by default, from the system process account file <i>/var/log/account/pacct</i> and outputs it as a table on stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f|--forwards</b></dt> 
<dd>Output data with the oldest entry first rather than last.</dd> 
<dt><b>-q|--no-banner</b></dt> 
<dd>Don´t output a header in the first line.</dd> 
<dt><b>-p|--stdin</b></dt> 
<dd>Read accounting data from stdin.</dd> 
<dt><b>-r|--raw</b></dt> 
<dd>Don´t convert date, uid, gid, tty, and exit status to human readable forms.</dd> 
<dt><b>-u|--resource</b></dt> 
<dd>Additionally display resource usage data.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ac/">ac</a></b>(1) <b><a href="/docs/linux/man/8-accton/">accton</a></b>(8) <b><a href="/docs/linux/man/8-dump-acct/">dump-acct</a></b>(8) <b><a href="/docs/linux/man/8-dump-utmp/">dump-utmp</a></b>(8) <b><a href="/docs/linux/man/1-lastcomm/">lastcomm</a></b>(1) <b><a href="/docs/linux/man/8-sa/">sa</a></b>(8)</p> <h2>AUTHOR</h2>
<p><b>acctdump</b> is Copyright (C) 1998, 2001, 2006 Ian Jackson &lt;ian@chiark.greenend.org.uk&gt;</p>
<p>This manpage was written by Jonathan Amery. It is Copyright (C) 2014 Jonathan Amery &lt;jdamery@chiark.greenend.org.uk&gt;</p>
<p>This is free software, distributed under the GNU General Public Licence, version 3 or (at your option) any later version; see /usr/share/doc/chiark-utils-bin/copyright or /usr/share/common-licenses/GPL-3 for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
