---
title: "fs_listquota(1)"
name: "fs_listquota"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_listquota/"
description: "fs_listquota – Displays quota information for a volume"
---

<p>fs_listquota – Displays quota information for a volume</p> <h2>SYNOPSIS</h2>
<p>fs listquota [-path &lt;dir/file path&gt;+] [-human] [-help]</p><p>fs listq [-p &lt;dir/file path&gt;+] [-hu] [-he]</p><p>fs lq [-p &lt;dir/file path&gt;+] [-hu] [-he]</p><h2>DESCRIPTION</h2>
<p>The <b>fs listquota</b> command displays information about the volume containing each specified directory or file (its name, quota, and amount of disk space used), along with an indicator of the percentage of space used on the host partition.</p>
<p>To display more information about the host partition, use the <b>fs</b> <b>examine</b> command.</p>
<p>To set volume quota, use the <b>fs setquota</b> or <b>fs setvol</b> command.</p> <h2>CAUTIONS</h2>
<p>Currently, the maximum quota for a volume is 2 terabytes (2^41 bytes). Note that this only affects the volume's quota; a volume may grow much larger if the volume quota is disabled. However, volumes over 2 terabytes in size may be impractical to move, and may have their size incorrectly reported by some tools, such as <b>fs_listquota</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;+</dt> 
<dd>Names a file or directory that resides in the volume about which to produce output. Partial pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted.</dd> 
<dt><b>-human</b></dt> 
<dd>Print space in a &quot;human-readable&quot; format. Instead of always printing space in kilobytes, show disk space in kilobytes, megabytes, gigabytes, terabytes, or petabytes, as appropriate.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output displays information about the volume that houses each specified directory or file, in a tabular format that uses the following headers:</p>
<dl> 
<dt>Volume Name</dt> 
<dd>The name of the volume.</dd> 
<dt>Quota</dt> 
<dd>The volume's quota in kilobytes, or the string &quot;no limit&quot; to indicate an unlimited quota.</dd> 
<dt>Used</dt> 
<dd>The amount of space used. If <b>-human</b> is not specified, this value is in kilobytes.</dd> 
<dt>% Used</dt> 
<dd>The percentage of the volume's quota that is used (the &quot;Used&quot; statistic divided by the &quot;Quota&quot; statistic, times 100).</dd> 
<dt>Partition</dt> 
<dd>The percentage of space used on the partition that houses the volume. Although not directly related to how much of the user's quota is used, it is reported because a full partition can cause writing of data back to the volume to fail even when the volume has not reached its quota. <p>Note that due to limitations in the current wire protocol, OpenAFS cannot accurately calculate this field for partitions over 2 terabytes (2^41 bytes) in size. As a result, the percentage displayed in this field may be smaller than reality. For example, if the partition has over 2 terabytes (2^41 bytes) free, <b>fs listquota</b> will report the partition usage as 0%. If the partition has less than 2 terabytes (2^41 bytes) free, but is larger than 2 terabytes (2^41 bytes) in size, the reported partition usage will be larger than 0%, but will still be less than the actual usage.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example shows the output for the volume &quot;user.smith&quot;:</p>

<pre>   % fs listquota -path /afs/example.com/usr/smith
   Volume Name     Quota    Used    % Used   Partition
   user.smith      15000    5071       34%         86%
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;r&quot; (read) permission on the ACL of the root directory of the volume that houses the file or directory named by the <b>-path</b> argument, and &quot;l&quot; (list) permission on the ACL of each directory that precedes it in the pathname.</p> <h2>SEE ALSO</h2>
<p><b>fs_diskfree</b>(1), <b>fs_examine</b>(1), <b>fs_quota</b>(1), <b>fs_setquota</b>(1), <b>fs_setvol</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
