---
title: "quotatool(8)"
name: "quotatool"
section: "8"
letter: "q"
url: "/docs/linux/man/8-quotatool/"
description: "quotatool – manipulate filesystem quotas"
---

<p>quotatool – manipulate filesystem quotas</p> <h2>SYNOPSIS</h2>
<pre><code>quotatool [-u [:]uid | -g [:]gid] [-b | -i] [-r | -l NUM | -q NUM] [-nvR] [-d] filesystem
quotatool (-u | -g) (-b | -i) -t TIME [-nv] filesystem
quotatool [-hV]</code></pre><h2>DESCRIPTION</h2>
<p><b>quotatool</b> is a tool for manipulating filesystem quotas. Depending on the commandline options given, it can set hard or soft limits on block and inode usage, set and reset grace periods, for both users and (if your system supports this) groups. The filesystem to set the quota on is given as the first (and only) non-option element, and it is either the block special file (i.e /dev/sda3) or the mount point (i.e. /home) for the filesystem.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-u [[:]uid]</dt> 
<dd>Set user quotas</dd> 
<dt>-g [[:]gid]</dt> 
<dd>Set group quotas</dd>
</dl>
<p><i>uid</i> and <i>gid</i> are either the numerical ID of the user or group, or its name in the <b>/etc/passwd</b> and <b>/etc/group</b> files. Prefix <i>:</i> allows using numerical uid/gid not present in /etc/passwd or /etc/group.</p>
<dl> 
<dt>-b</dt> 
<dd>Set block quotas [default]</dd> 
<dt>-i</dt> 
<dd>Set inode quotas</dd>
</dl>
<p>The -b and -i options are persistent -- they stay in effect until they are overridden.</p>
<dl> 
<dt>-R</dt> 
<dd>Only raise quotas, never lower. Makes sure you don't accidentally lower quotas for a user/group.</dd> 
<dt>-t TIME</dt> 
<dd>Set the system-wide grace period to TIME. TIME consists of an optional '-' or '+' character, a number, and optionally one of the following modifiers: &quot;seconds&quot;, &quot;minutes&quot;, &quot;hours&quot;, &quot;days&quot;, &quot;weeks&quot;, or &quot;months&quot;. Abbreviations of at least two characters for ambiguous units are required: &quot;mi&quot; for minutes, &quot;mo&quot; for months. Bare &quot;m&quot; is rejected as ambiguous. The default is &quot;seconds&quot;. The argument should be preceded by -u|-g and -b|-i</dd> 
<dt>-r</dt> 
<dd>Reset the grace period</dd> 
<dt>-l NUM</dt> 
<dd>Set hard limit to NUM</dd> 
<dt>-q NUM</dt> 
<dd>Set soft limit (quota) to NUM</dd>
</dl>
<p>NUM consists of an optional '-' or '+' character, a number (integer or floating point), and optionally one of the following modifiers: &quot;Kb&quot;, &quot;Mb&quot;, &quot;Gb&quot;, &quot;Tb&quot;, &quot;bytes&quot;, or &quot;blocks&quot;. Unique abbreviations are also accepted. The default is &quot;blocks&quot;. Modifiers are base 2 for block quotas (1k = 1024), and base 10 for inode quotas (1k = 1000)</p>
<p>If +/- is supplied, the existing quota is increased or reduced by the specified amount.</p>
<dl> 
<dt><i>-d</i></dt> 
<dd>Dump quota info for user/group in a machine readable format:</dd>
<dd>|------- BLOCKS --------| |-------- FILES --------| <br/> <b>uid/gid mountpoint current quota limit grace current quota limit grace</b></dd> 
 
<dd><b>grace</b> is the number of seconds remaining until the grace time ends. Zero when quota is not exceeded or grace has expired.</dd></dl>
<dl> 
<dt>-n</dt> 
<dd>dry-run: show what would have been done but don't change anything. Use together with -v</dd> 
<dt>-v</dt> 
<dd>Verbose output. Use twice or thrice for even more output (debugging)</dd> 
<dt><i>-h</i></dt> 
<dd>Print a usage message to stdout and exit successfully</dd> 
<dt><i>-V</i></dt> 
<dd>Print version information to stdout and exit successfully</dd>
</dl> <h2>FILESYSTEMS / FORMATS</h2>
<p>On Linux, <b>quotatool</b> works with both &quot;old&quot;, &quot;vfsv0&quot; and &quot;vfsv1&quot; + &quot;generic&quot; kernel-quota formats. Supported filesystems: ext2, ext3, ext4, ReiserFS and XFS.</p>
<p>FreeBSD / OpenBSD: filesystems UFS and FFS</p> <h2>EXAMPLES</h2>
<p>Set soft block limit to 800Mb, hard block limit to 1.2 Gb for user mpg4 on /home:</p>
<p> <br/> quotatool -u mpg4 -b -q 800M -l 1.2G /home</p>
<p>Raise soft block limit by 100M for non-existent gid 12345 on /dev/loop3:</p>
<p> <br/> quotatool -g :12345 -b -q +100M /dev/loop3</p>
<p>Set soft inode limit to 1.8k (1800), hard inode limit to 2000 for user johan on /var:</p>
<p> <br/> quotatool -u johan -i -q 1.8K -l 2000 /var</p>
<p>Set the global block grace period to one week on /home:</p>
<p> <br/> quotatool -u -b -t &quot;1 week&quot; /home</p>
<p>Restart inode grace period for user johan on root filesystem:</p>
<p> <br/> quotatool -u johan -i -r /</p>
 <h2>NOTES</h2>
<p>Grace periods are set on a &quot;global per quotatype and filesystem&quot; basis only. Each quotatype (usrquota / grpquota) on each filesystem has two grace periods - one for block limits and one for inode limits. It is not possible to set different grace periods for users on the same filesystem.</p>
<p>On BSD (FreeBSD, OpenBSD), the grace period is cached by the kernel at quotaon time. After setting the grace period with -t, a quotaoff/quotaon cycle is required for the new value to take effect. This is the same behavior as edquota -t on BSD — it is a BSD kernel design choice, not a limitation of quotatool.</p>
<p>Using non-existent uids/gids like &quot;:12345&quot; can be useful when configuring quotas on a mounted filesystem which is a separate system in it self, like when preparing an install image or repairing a filesystem from another installation.</p>
<p>Limit arguments can be specified in several ways, these are all equivalent: <br/> 1M <br/> 1m <br/> 1Mb <br/> 1 &quot;Mb&quot;</p>
<p>Use +/- to raise/lower quotas relative to current limits</p>
<p>Use -v (or -v -v) to see verbose/debug info when running commands</p>
 <h2>FILES</h2>
<p><b>quota.user</b> , <b>quota.group</b> (Linux, FreeBSD, OpenBSD)</p> <h2>BUGS</h2>
<p>Please check https://github.com/ekenberg/quotatool for any open issues. Feel free to add a new issue if you find an unresolved bug!</p>
<p>Calling <b>quotatool</b> with more than one -v option may cause a segfault on some systems if vprintf (3) fails to check for NULL arguments.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-quota/">quota</a></b>(1), <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2), <b><a href="/docs/linux/man/8-edquota/">edquota</a></b>(8), <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a></b>(8), <b><a href="/docs/linux/man/8-quotaon/">quotaon</a></b>(8), <b><a href="/docs/linux/man/8-repquota/">repquota</a></b>(8)</p>
