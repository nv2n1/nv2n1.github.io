---
title: "fs_quota(1)"
name: "fs_quota"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_quota/"
description: "fs_quota – Displays the quota used in the volume containing a directory or file"
---

<p>fs_quota – Displays the quota used in the volume containing a directory or file</p> <h2>SYNOPSIS</h2>
<p>fs quota [-path &lt;dir/file path&gt;+] [-help]</p><p>fs q [-p &lt;dir/file path&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs quota</b> command displays the percent of quota consumed in the volume that contains each specified directory or file.</p>
<p>To display more detailed information about the volume and the partition it resides on, use the <b>fs examine</b> and <b>fs listquota</b> commands.</p>
<p>To set volume quota, use the <b>fs setquota</b> or <b>fs setvol</b> command.</p> <h2>CAUTIONS</h2>
<p>Currently, the maximum quota for a volume is 2 terabytes (2^41 bytes). Note that this only affects the volume's quota; a volume may grow much larger if the volume quota is disabled. However, volumes over 2 terabytes in size may be impractical to move, and may have their size incorrectly reported by some tools, such as <b>fs_listquota</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;</dt> 
<dd>Names each file or directory for which to display the quota consumed in its parent volume. Partial pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>The output reports the percent of volume quota used, in the following format:</p>

<pre>   &lt;percent&gt;% of quota used.
</pre> <h2>EXAMPLES</h2>
<p>The following command lists the percent quota used of the volume housing the current working directory:</p>

<pre>   % fs quota
   17% of quota used.
</pre>
<p>The following command lists the percent quota used of both the volume housing the current working directory's parent directory and the volume housing the directory <i>/afs/example.com/usr/smith</i>:</p>

<pre>   % fs quota -path .. /afs/example.com/usr/smith
   43% of quota used.
   92% of quota used.
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;r&quot; (read) permission on the ACL of the root directory of the volume that houses the file or directory named by the <b>-path</b> argument, and &quot;l&quot; (list) permission on the ACL of each directory that precedes it in the pathname.</p> <h2>SEE ALSO</h2>
<p><b>fs_examine</b>(1), <b>fs_listquota</b>(1), <b>fs_setquota</b>(1), <b>fs_setvol</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
