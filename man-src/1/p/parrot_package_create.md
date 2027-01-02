---
title: "parrot_package_create(1)"
name: "parrot_package_create"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parrot_package_create/"
description: "parrot_package_create – generate a package based on the accessed files and the preserved environment variables"
---

<p><b>parrot_package_create</b> - generate a package based on the accessed files and the preserved environment variables</p>
 <h2>SYNOPSIS</h2>
<pre><code>parrot_package_create [options]</code></pre><h2>DESCRIPTION</h2>
<p>After recording the accessed files and environment variables of one program with the help of the --name-list parameter and the --env-list of parrot_run, parrot_package_create can generate a package containing all the accessed files. You can also add the dependencies recorded in a new namelist file into an existing package.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -a,--add=<i>&lt;path&gt;</i></b></dt> 
<dd>The path of an existing package.</dd> 
<dt><b> -e,--env-list=<i>&lt;path&gt;</i></b></dt> 
<dd>The path of the environment variables.</dd> 
<dt><b> --new-env=<i>&lt;path&gt;</i></b></dt> 
<dd>The relative path of the environment variable file under the package.</dd> 
<dt><b> -n,--name-list=<i>&lt;path&gt;</i></b></dt> 
<dd>The path of the namelist list.</dd> 
<dt><b> -p,--package-path=<i>&lt;path&gt;</i></b></dt> 
<dd>The path of the package.</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this sub-system.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show the help info.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To generate the package corresponding to <b>namelist</b> and <b>envlist</b>:</p>
<dl> 
 
<dd> <pre>% parrot_package_create --name-list namelist --env-list envlist --package-path /tmp/package</pre> </dd>
</dl>
<p>After executing this command, one package with the path of <b>/tmp/package</b> will be generated.</p>
<p>Here is a short instruction about how to make use of parrot_run, parrot_package_create and parrot_package_run to generate one package for your experiment and repeat your experiment within your package.</p>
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
 
<dd> <pre>% parrot_package_run --package-path /tmp/package --shell-type bash ...</pre> </dd>
</dl>
<p>After the execution of this command, one shell will be returned, where you can repeat your original program (Please replace <b>--shell-type</b> parameter with the shell type you actually used). After everything is done, exit parrot_package_run:</p>
<dl> 
 
<dd> <pre>% exit</pre> </dd>
</dl>
<p>You can also add the dependencies recorded in a new namelist file, <b>namelist1</b>, into an existing package:</p>
<dl> 
 
<dd> <pre>% parrot_package_create --name-list namelist1 --env-list envlist1 --new-env envlist1  --add /tmp/package</pre> </dd>
</dl>
<p>After executing this command, all the new dependencies mentioned in <b>namelist1</b> will be added into <b>/tmp/package</b>, the new envlist, <b>envlist1</b>, will also be added into <b>/tmp/package</b> with the name specified by the <b>--new-env</b> option.</p>
 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Parrot User Manual</b></li> <li><b>parrot_run(1)</b> <b>parrot_cp(1)</b> <b>parrot_getacl(1)</b> <b>parrot_setacl(1)</b> <b>parrot_mkalloc(1)</b> <b>parrot_lsalloc(1)</b> <b>parrot_locate(1)</b> <b>parrot_timeout(1)</b> <b>parrot_whoami(1)</b> <b>parrot_mount(1)</b> <b>parrot_md5(1)</b> <b>parrot_package_create(1)</b> <b>parrot_package_run(1)</b> <b>chroot_package_run(1)</b>   </li>
</ul>
