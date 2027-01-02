---
title: "chroot_package_run(1)"
name: "chroot_package_run"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chroot_package_run/"
description: "chroot_package_run – repeat a program within the package with the help of chroot"
---

<p><b>chroot_package_run</b> - repeat a program within the package with the help of chroot</p>
 <h2>SYNOPSIS</h2>
<pre><code>chroot_package_run --package-path your-package-path [command]</code></pre><h2>DESCRIPTION</h2>
<p>If chroot is used to help repeat one experiment, common directories like <b>/proc</b>, <b>/dev</b>, <b>/net</b>, <b>/sys</b>, <b>/var</b>, <b>/misc</b> and <b>/selinux</b> will be remounted into the package if they exists on your local filesystem. After you finish all your test within chroot_package_run, these remounted directories will be unmounted. If no command is given, a /bin/sh shell will be returned.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -p,--package-path</b></dt> 
<dd>The path of the package.</dd> 
<dt><b> -e,--env-list</b></dt> 
<dd>The path of the environment file, each line is in the format of <i>&lt;key&gt;</i>=<i>&lt;value&gt;</i>. (Default: package-path/env_list)</dd> 
<dt><b> -e,--env-list</b></dt> 
<dd>The path of the environment file, each line is in the format of <i>&lt;key&gt;</i>=<i>&lt;value&gt;</i>. (Default: package-path/env_list)</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show this help message.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To repeat one program within one package <b>/tmp/package</b> in a <b>bash</b> shell:</p>
<dl> 
 
<dd> <pre>% chroot_package_run --package-path /tmp/package /bin/bash</pre> </dd>
</dl>
<p>After the execution of this command, one shell will be returned, where you can repeat your original program. After everything is done, exit chroot_package_run:</p>
<dl> 
 
<dd> <pre>% exit</pre> </dd>
</dl>
<p>You can also directly set your command as the arguments of chroot_package_run. In this case, chroot_package_run will exit automatically after the command is finished, and you do not need to use exit to exit. However, your command must belong to the original command set executed inside parrot_run and preserved by parrot_package_create.</p>
<dl> 
 
<dd> <pre>% chroot_package_run --package-path /tmp/package ls -al</pre> </dd>
</dl>
<p>Here is a short instruction about how to make use of parrot_run, parrot_package_create and chroot_package_run to generate one package for your experiment and repeat your experiment within your package.</p>
<p>Step 1: Run your program under parrot_run and using <b>--name-list</b> and <b>--env-list</b> parameters to record the filename list and environment variables.</p>
<dl> 
 
<dd> <pre>% parrot_run --name-list namelist --env-list envlist /bin/bash</pre> </dd>
</dl>
<p>After the execution of this command, you can run your program inside parrot_run. At the end of step 1, one file named <b>namelist</b> containing all the accessed file names and one file named <b>envlist</b> containing environment variables will be generated. After everything is done, exit parrot_run:</p>
<dl> 
 
<dd> <pre>% exit</pre> </dd>
</dl>
<p>Step 2: Using parrot_package_create to generate a package.</p>
<dl> 
 
<dd> <pre>% parrot_package_create --name-list namelist --env-path envlist --package-path /tmp/package</pre> </dd>
</dl>
<p>At the end of step 2, one package with the path of <b>/tmp/package</b> will be generated.</p>
<p>Step 3: Repeat your program within your package.</p>
<dl> 
 
<dd> <pre>% chroot_package_run --package-path /tmp/package /bin/bash</pre> </dd>
</dl>
<p>After the execution of this command, one shell will be returned, where you can repeat your original program. After everything is done, exit chroot_package_run:</p>
<dl> 
 
<dd> <pre>% exit</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>    </li>
</ul>
