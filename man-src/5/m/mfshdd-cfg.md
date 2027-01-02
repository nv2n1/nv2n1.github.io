---
title: "mfshdd.cfg(5)"
name: "mfshdd-cfg"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mfshdd-cfg/"
description: "mfshdd.cfg – list of MooseFS storage directories for mfschunkserver"
---

<p>mfshdd.cfg – list of MooseFS storage directories for <b>mfschunkserver</b></p> <h2>DESCRIPTION</h2>
<p>The file <b>mfshdd.cfg</b> contains list of directories (mountpoints) used for MooseFS storage.</p> <h3>SYNTAX</h3>
<p>Syntax is:</p>
<dl> 
<dt>[<b>*</b>|<b>&lt;</b>|<b>&gt;</b>|<b>~</b>]<i>PATH</i> [<i>SPACE OPTIONS</i>]</dt> 

</dl>
<p>Lines starting with <b>#</b> character are ignored as comments.</p>
<p>Path can be prefixed with one or more special characters. These characters work as additional options.</p> <dl> 
<dt><b>*</b></dt> 
<dd>means this directory (hard drive) is &quot;marked for removal&quot; and all data will be replicated to other hard drives, usually on other chunkservers</dd> 
<dt><b>&lt;</b></dt> 
<dd>means that all data from this hard drive should be moved to other local hard drives</dd> 
<dt><b>&gt;</b></dt> 
<dd>means that all data from other local hard drives should be moved to this hard drive</dd> 
<dt><b>~</b></dt> 
<dd>means that significant (more than 10% in less than a minute) change of total blocks count will not mark this drive as damaged (useful for compressed filesystems)</dd>
</dl> <p><i>PATH</i> is path to the mounting point of storage directory, usually a single hard drive.</p>
<p><i>SPACE OPTIONS</i> allow to define limits in used space and alter disk usage reporting. A <i>SPACE OPTION</i> can be:</p>
<dl> 
 
<dd>a positive space limit, indicating a space limit definition (i.e. only this amount of space on the indicated path should be used for chunk storage)</dd> 
 
<dd>a negative space limit, indicating a reserved space definition (i.e. at least this amount of space should always be left free on the indicated path)</dd> 
 
<dd>an equals '=' sign, optionally followed by a space limit indicator</dd>
</dl>
<p>Space limit can be either a defined amount of space (format: [0-9]*(.[0-9]*)?([kMGTPE]|[KMGTPE]i)?B?) or a percent of total device size.</p>
<p>An equals sign indicates, that a disk is &quot;shared&quot; with another process (either another chunk server process or an unrelated process) and the amount of space used on the disk is not necessarily indicative of the amount of space used by chunks. Additionally, an indicator of a space limit can be defined. Percent says how many percent of the available disk space should be considered as available for the chunkserver. Size says how much exact space should be considered available for the chunkserver. If the percent or space are negative, then we define the unavailable amount of space instead.</p>
<p>The presence or absence of <i>SPACE OPTION</i> changes the way chunk server calculates available and used space on a given path.</p>
<p>Let's define 3 base values: <br/> total_hdd - total device size, as returned by statvfs <br/> avail_hdd - total available space, as returned by statvfs <br/> calc_size - used space (sum of chunk's disk usage)</p>
<p>When there is no <i>SPACE OPTION</i> defined then total and available space are reported as follows:</p>
<p>- reported total = total_hdd <br/> - reported avail = avail_hdd</p>
<p>Otherwise available space is calculated using formulas:</p>
<p>1. With constant reserved space (negative space limit -X) <br/> - reported avail = total_hdd - X - calc_size (or zero if X + calc_size &gt; total_hdd)</p>
<p>2. With perecent of reserved space (negative space limit -X%) <br/> - reported avail = total_hdd - total_hdd*X/100 - calc_size (or zero if total_hdd*X/100 + calc_size &gt; total_hdd)</p>
<p>3. With constant space limit (positive space limit X) <br/> - reported avail = X - calc_size (or zero if calc_size &gt; X)</p>
<p>4. With percent space limit (positive space limit X%) <br/> - reported avail = total_hdd*X/100 - calc_size (or zero if calc_size &gt; total_hdd*X/100)</p>
<p>5. With shared space indicator (= sign) <br/> - reported avail = avail_hdd</p>
<p>6. With shared space indicator and space indicator (=X) <br/> - reported avail = X (or avail_hdd if avail_hdd &lt; X)</p>
<p>7. With shared space indicator and percent indicator (=X%) <br/> - reported avail = avail_hdd*X/100</p>
<p>8. With shared space indicator and negative space indicator (=-X) <br/> - reported avail = avail_hdd - X (or 0, if X&gt;avail_hdd)</p>
<p>9. With shared space indicator and negative percent indicator (=-X%) <br/> - reported avail = avail_hdd - avail_hdd*X/100</p>
<p>In all those cases total space is calculated as: <br/> - reported total = reported avail + calc_size</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfschunkserver</b>(8), <b>mfschunkserver.cfg</b>(5)</p>
