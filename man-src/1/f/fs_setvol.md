---
title: "fs_setvol(1)"
name: "fs_setvol"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_setvol/"
description: "fs_setvol – Set quota and messages for a volume containing a file or directory"
---

<p>fs_setvol – Set quota and messages for a volume containing a file or directory</p> <h2>SYNOPSIS</h2>
<p>fs setvol [-path &lt;dir/file path&gt;+] [-max &lt;disk space quota in 1K units&gt;] [-offlinemsg &lt;offline message&gt;] [-help]</p><p>fs setv [-p &lt;dir/file path&gt;+] [-ma &lt;disk space quota in 1K units&gt;] [-o &lt;offline message&gt;] [-h]</p><p>fs sv [-p &lt;dir/file path&gt;+] [-ma &lt;disk space quota in 1K units&gt;] [-o &lt;offline message&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs setvol</b> command sets the quota (maximum possible size) of the read/write volume that contains each directory or file named by the <b>-path</b> argument. To associate a message with the volume which then appears in the output of the <b>fs examine</b> command, include the <b>-offlinemsg</b> argument.</p>
<p>To display all of the settings made with this command, use the <b>fs</b> <b>examine</b> command. The <b>fs listquota</b> command reports a fileset's quota, and the <b>fs quota</b> command the percent of quota used.</p>
<p>To set quota on one volume at a time, use the <b>fs setquota</b> command.</p> <h2>CAUTIONS</h2>
<p>Currently, the maximum quota for a volume is 2 terabytes (2^41 bytes). Note that this only affects the volume's quota; a volume may grow much larger if the volume quota is disabled. However, volumes over 2 terabytes in size may be impractical to move, and may have their size incorrectly reported by some tools, such as <b>fs_listquota</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;+</dt> 
<dd>Names each file or directory for which to set the host volume's quota and offline message. Partial pathnames are interpreted relative to the current working directory, which is also the default value if this argument is omitted. <p>Specify the read/write path to the file or directory, to avoid the failure that results from attempting to change a read-only volume. By convention, the read/write path is indicated by placing a period before the cell name at the pathname's second level (for example, <i>/afs/.example.com</i>). For further discussion of the concept of read/write and read-only paths through the filespace, see the <b>fs mkmount</b> reference page.</p> </dd> 
<dt><b>-max</b> &lt;<i>disk space quota in 1K units</i>&gt;</dt> 
<dd>Sets the maximum amount of file server disk space the volume can occupy. Provide a positive integer to indicate the number of one-kilobyte blocks (1024 is one megabyte). A value of 0 sets an unlimited quota, but the size of the disk partition that houses the volume places an absolute limit on the volume's size. <p>If the <b>-path</b> argument is omitted (so that the command sets the quota of the volume housing the current working directory), the <b>-max</b> switch must be provided.</p> </dd> 
<dt><b>-offlinemsg</b></dt> 
<dd>Associates a message with the volume which then appears in the output of the <b>fs examine</b> command. Its intended use is to explain why the volume is currently offline.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command imposes a 6500 kilobyte quota on the volumes mounted at the home directories <i>/afs/example.com/usr/smith</i> and <i>/afs/example.com/usr/pat</i>:</p>

<pre>   % cd /afs/example.com/usr
   % fs setvol -path smith pat -max 6500B&lt;&gt;
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must belong to the system:administrators group.</p> <h2>SEE ALSO</h2>
<p><b>fs_examine</b>(1), <b>fs_listquota</b>(1), <b>fs_mkmount</b>(1), <b>fs_quota</b>(1), <b>fs_setquota</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
