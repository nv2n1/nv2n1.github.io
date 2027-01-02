---
title: "poncho_package_run(1)"
name: "poncho_package_run"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poncho_package_run/"
description: "poncho_package_run – wrapper script that executes Python script within an isolated Conda environment"
---

<p><b>poncho_package_run</b> - wrapper script that executes Python script within an isolated Conda environment</p>
 <h2>SYNOPSIS</h2>
<pre><code>poncho_package_run [options] --environment &lt;file&gt; &lt;command and args ...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>poncho_package_run</b> tool acts as a wrapper script for a Python task, running the task within the specified Conda environment. <b>poncho_package_run</b> can be utilized on different machines within the Work Queue system to unpack and activate a Conda environment, and run a task within the isolated environment.</p>
<p>The --environment <i>&lt;file&gt;</i> argument is the name of the Conda environment as a tarball file in which to run the Python task. The --environment <i>&lt;file&gt;</i> argument is the name of the Conda environment as a tarball file in which to run the Python task. command and args (the COMMAND) are interpreted as ARGV for a command to be run inside the Conda environment.</p>
<p>By default, the conda environment is unpacked into a temporary directory which is removed at the end of execution. If the --unpack-to <i>&lt;dir&gt;</i> is given, then the environment is unpacked to <i>&lt;dir&gt;</i>, and it is not removed at the end of execution. Further (even simultaneous) executions of python_package_run will not unpack the environment if <i>&lt;dir&gt;</i> is already populated. Instances of python_package_run coordinate via a writing lock. By default, the wait for a writing lock is 300 seconds, but this can be modified with the --wait-for-lock <i>&lt;secs&gt;</i> option.</p>
<p>If the argument to --unpack-to does not exist, then it is created as an empty directory. If it is an existing directory, but it is not empty, then unpacking is not performed, regardless on whether this directory contains a valid conda environment.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b> -e,--environment=<i>&lt;file&gt;</i></b></dt> 
<dd>Conda environment as a tar file. (Required.)</dd> 
<dt><b> -u,--unpack-to=<i>&lt;dir&gt;</i></b></dt> 
<dd>Directory to unpack the environment. If not given, a temporary directory is used.</dd> 
<dt><b> -w,--wait-for-lock=<i>&lt;secs&gt;</i></b></dt> 
<dd>Number of seconds to wait to get a writing lock on <i>&lt;dir&gt;</i>. Default is 300.</dd> 
<dt><b> -d,--debug</b></dt> 
<dd>Print debug messages.</dd> 
<dt><b> --help-env-creation</b></dt> 
<dd>Show instructions to create conda environments as tar files.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show the help screen.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns 0. On failure, returns non-zero.</p>
 <h2>EXAMPLE</h2>
<p>poncho_package_run --environment example_venv.tar.gz python3 example.py</p>
<p>This will run the command python3 example.py within the Conda environment in example_venv.tar.gz. Note that this command can be performed either locally, on the same machine that analyzed the script and created the environment, or remotely, on a different machine that contains the Conda environment tarball and the example.py script.</p>
<p>poncho_package_run --unpack-to my_persistent_env --environment example_venv.tar.gz python3 example.py</p>
<p>The previous command will run faster the second time it is executed, as the environment is only unpacked once to my_persistent_env.</p>

 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
