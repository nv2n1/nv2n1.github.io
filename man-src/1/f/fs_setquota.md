---
title: "fs_setquota(1)"
name: "fs_setquota"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_setquota/"
description: "fs_setquota – Sets the quota for the volume containing a file or directory"
---

<p>fs_setquota – Sets the quota for the volume containing a file or directory</p> <h2>SYNOPSIS</h2>
<p>fs setquota [-path &lt;dir/file path&gt;] -max &lt;max quota in kbytes&gt; [-help]</p><p>fs setq [-p &lt;dir/file path&gt;] -m &lt;max quota&gt; [-h]</p><p>fs sq [-p &lt;dir/file path&gt;] -m &lt;max quota&gt; [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs setquota</b> command sets the quota (maximum possible size) of the read/write volume that contains the directory or file named by the <b>-path</b> argument.</p>
<p>To set the quota on multiple volumes at the same time, use the <b>fs</b> <b>setvol</b> command.</p>
<p>To display a volume's quota, use the <b>fs examine</b>, <b>fs listquota</b>, or <b>fs quota</b> command.</p> <h2>CAUTIONS</h2>
<p>Currently, the maximum quota for a volume is 2 terabytes (2^41 bytes). Note that this only affects the volume's quota; a volume may grow much larger if the volume quota is disabled. However, volumes over 2 terabytes in size may be impractical to move, and may have their size incorrectly reported by some tools, such as <b>fs_listquota</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;</dt> 
<dd>Names the directory or file for which to set the host volume's quota. Partial pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted. <p>Specify the read/write path to the file or directory, to avoid the failure that results from attempting to change a read-only volume. By convention, the read/write path is indicated by placing a period before the cell name at the pathname's second level (for example, <i>/afs/.example.com</i>). For further discussion of the concept of read/write and read-only paths through the filespace, see the <b>fs mkmount</b> reference page.</p> </dd> 
<dt><b>-max</b> &lt;<i>max quota</i>&gt;</dt> 
<dd>Sets the maximum amount of file server disk space the volume can occupy. The quota value should be a positive integer followed by an optional suffix: &quot;K&quot; for kibibytes (1024 bytes, the default), &quot;M&quot; for mebibytes (1024 kibibytes), &quot;G&quot; for gibibytes (1024 mebibytes), and &quot;T&quot; for tebibytes (1024 gibibytes). A value of 0 sets an unlimited quota, but the size of the disk partition that houses the volume places an absolute limit on the volume's size. <p>If the <b>-path</b> argument is omitted (to set the quota of the volume housing the current working directory), the <b>-max</b> switch must be included with this argument.</p> </dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command imposes a maximum quota of 3000 kilobytes on the volume that houses the <i>/afs/example.com/usr/smith</i> directory:</p>

<pre>   % fs setquota -path /afs/example.com/usr/smith -max 3000
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must belong to the system:administrators group.</p> <h2>SEE ALSO</h2>
<p><b>fs_examine</b>(1), <b>fs_listquota</b>(1), <b>fs_quota</b>(1), <b>fs_mkmount</b>(1), <b>fs_setvol</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
