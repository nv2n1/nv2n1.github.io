---
title: "fs_examine(1)"
name: "fs_examine"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_examine/"
description: "fs_examine – Shows data about the volume containing a directory or file"
---

<p>fs_examine – Shows data about the volume containing a directory or file</p> <h2>SYNOPSIS</h2>
<p>fs examine [-path &lt;dir/file path&gt;+] [-help]</p><p>fs exa [-p &lt;dir/file path&gt;+] [-h]</p><p>fs listvol [-p &lt;dir/file path&gt;+] [-h]</p><p>fs listv [-p &lt;dir/file path&gt;+] [-h]</p><p>fs lv [-p &lt;dir/file path&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The fs examine command displays information about the volume containing each specified directory or file, including its volume ID number, quota and the percentage of its quota that is used.</p>
<p>This command provides the most information about a volume, but the <b>fs</b> <b>listquota</b> command displays similar information in tabular format, and the <b>fs quota</b> command reports only the percentage of quota used.</p>
<p>To set volume quota, use the <b>fs setquota</b> or <b>fs setvol</b> command.</p> <h2>CAUTIONS</h2>
<p>The partition-related statistics in this command's output do not always agree with the corresponding values in the output of the standard UNIX <b>df</b> command. The statistics reported by this command can be up to five minutes old, because the Cache Manager polls the File Server for partition information at that frequency. Also, on some operating systems, the <b>df</b> command's report of partition size includes reserved space not included in this command's calculation, and so is likely to be about 10% larger.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;+</dt> 
<dd>Names a file or directory that resides in the volume about which to produce output. Partial pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output displays information about the volume that houses each specified directory or file, in the following format</p>

<pre>   Volume status for vid = I&lt;volume ID&gt; named I&lt;volume name&gt;
   Current offline message is I&lt;message&gt;
   Current disk quota is I&lt;quota in kilobytes&gt;
   Current blocks used are I&lt;volume size in kilobytes&gt;
   The partition has I&lt;available partition&gt; blocks available out of
      I&lt;partition size&gt;
</pre>
<p>where the first line specifies the volume's ID number and name. The &quot;Current offline message&quot; line appears only if an administrator has included the <b>-offlinemsg</b> argument to the <b>fs setvol</b> command. The remaining lines report, respectively,</p>
<ul> <li>The volume's quota in kilobytes, or the string &quot;unlimited&quot; to indicate an unlimited quota.</li> <li>The volume's current size in kilobytes.</li> <li>The number of blocks available and total size of the host partition, both in kilobytes.</li>
</ul> <h2>EXAMPLES</h2>
<p>The following example shows the output for the volume &quot;user.smith&quot; and the partition housing it:</p>

<pre>   % fs examine -path /afs/example.com/usr/smith
   Volume status for vid = 50489902 named user.smith
   Current maximum quota is 15000
   Current blocks used are 5073
   The partition has 336662 blocks available out of 4177920
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;l&quot; (list) permission on the ACL of each directory that precedes the file or directory named by the <b>-path</b> argument.</p> <h2>SEE ALSO</h2>
<p><b>fs_listquota</b>(1), <b>fs_quota</b>(1), <b>fs_setquota</b>(1), <b>fs_setvol</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
