---
title: "dunecontrol(1)"
name: "dunecontrol"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dunecontrol/"
description: "dunecontrol – Control program for the Dune build system"
---

<p>dunecontrol – Control program for the Dune build system</p> <h2>SYNOPSIS</h2>
<pre><code>dunecontrol [OPTIONS] COMMANDS [COMMAND-OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>dunecontrol</b> is the control program for the build system of the Dune libraries.</p>
<p>The Dune libraries form a set of modules. Each can be built independently using CMake. Additionally, though, there are dependencies between modules, which are expected to form a directed acyclic graph. These dependencies are set in a file called <b>dune.module</b> contained in the main directory of each Dune module.</p>
<p>The <b>dunecontrol</b> program helps to build sets of inter-dependent modules. It allows to construct the entire dependency graph and obtain information about it. Then it allows to run various build-related commands for all modules. These are executed in the order mandated by the dependency graph.</p>
 <h2>COMMANDS</h2>
<p>Colon-separated list of commands. Available commands are:</p>
<p><b>help</b></p>
<dl> 
 
<dd>Show a help message and exit</dd>
</dl>
<p><b>print</b></p>
<dl> 
 
<dd>Print the list of modules sorted according to their dependency relations</dd>
</dl>
<p><b>info</b></p>
<dl> 
 
<dd>Same as `print', but including whether it is a dependency or suggestion</dd>
</dl>
<p><b>printdeps</b></p>
<dl> 
 
<dd>Print recursive dependencies of a module</dd>
</dl>
<p><b>vcsetup</b></p>
<dl> 
 
<dd>Setup version control repository (Git etc.) or working copy (SVN)</dd>
</dl>
<p><b>update</b></p>
<dl> 
 
<dd>Update all modules from the repository from their respective version control systems</dd>
</dl>
<p><b>configure</b></p>
<dl> 
 
<dd>Run cmake for each module</dd>
</dl>
<p><b>make</b></p>
<dl> 
 
<dd>Run make for each module</dd>
</dl>
<p><b>all</b></p>
<dl> 
 
<dd>Run the 'configure' and 'make' commands for each module</dd>
</dl>
<p><b>exec</b></p>
<dl> 
 
<dd>Execute an arbitrary command in each module source directory</dd>
</dl>
<p><b>bexec</b></p>
<dl> 
 
<dd>Execute an arbitrary command in each module build directory</dd>
</dl>
<p><b>status</b></p>
<dl> 
 
<dd>Show version control status for each module</dd>
</dl>
<p><b>svn</b></p>
<dl> 
 
<dd>Run svn command for each svn-managed module</dd>
</dl>
<p><b>git</b></p>
<dl> 
 
<dd>Run git command for each git-managed module</dd>
</dl>
<p><b>export</b></p>
<dl> 
 
<dd>Run eval `dunecontrol export` to save the list of dune.module files to the DUNE_CONTROL_PATH variable</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Show this help</dd>
</dl>
<p><b>--debug</b></p>
<dl> 
 
<dd>Run with debugging output enabled</dd>
</dl>
<p><b>--module=</b><i>mod</i></p>
<dl> 
 
<dd>Apply the actions on module <i>mod</i> and all modules it depends on</dd>
</dl>
<p><b>--only=</b><i>mod</i></p>
<dl> 
 
<dd>Only apply the actions on module <i>mod</i> , but not on the modules it depends on</dd>
</dl>
<p><b>--current</b></p>
<dl> 
 
<dd>Only apply the actions on the current module, the one whose source tree we are in</dd>
</dl>
<p><b>--current-dep</b></p>
<dl> 
 
<dd>Apply the actions on the current module, and all modules it depends on</dd>
</dl>
<p><b>--resume</b></p>
<dl> 
 
<dd>Resume a previous run (only consider the modules not built successfully on the previous run)</dd>
</dl>
<p><b>--skipfirst</b></p>
<dl> 
 
<dd>Skip the first module (use with --resume)</dd>
</dl>
<p><b>--skipversioncheck</b></p>
<dl> 
 
<dd>When looking for Dune modules, do not check whether they have the required versions</dd>
</dl>
<p><b>--opts=</b><i>file</i></p>
<dl> 
 
<dd>Load default options from <i>file</i>, for details see the section below. <p>Instead of a command line parameter, it is also possible to define an environment variable <i>DUNE_OPTS_FILE</i>.</p> </dd>
</dl>
<p><b>--builddir=</b><i>name</i></p>
<dl> 
 
<dd>Make out-of-source builds in a subdir <i>name</i>. <p>If <i>name</i> is a relative path, this directory is created inside each module, if it is an absolute path, a subdirectory for each module is created inside.</p> <p>Instead of a command line parameter, it is also possible to define an environment variable <i>DUNE_BUILDDIR</i> (see below) or to specify a <i>BUILDDIR</i> variable in the opts file.</p> </dd>
</dl>
<p><b>--[COMMAND]-opts=</b><i>opts</i></p>
<dl> 
 
<dd>Set options for COMMAND (this is mainly useful for the 'all' COMMAND)  </dd>
</dl> <h2>OPTS FILE</h2>
<p>The options file contains different entries to specify the build environment, e.g., which compiler to use, which options to pass to cmake, where to build DUNE, etc.</p>
<p>Variables are:</p>

<p><b>DUNE_CONTROL_PATH</b></p>
<dl> 
 
<dd>just as the environment variable DUNE_CONTROL_PATH, it is possible to define it in the options file. For details see the description below.  </dd>
</dl>
<p><b>BUILDDIR</b>=<i>name</i></p>
<dl> 
 
<dd>to specify the build directory, just as via the command line. Defining the build directory in the opts file, allows to easily switch between different build directories for different DUNE configurations.  </dd>
</dl>
<p><b>[COMMAND]_FLAGS</b>=<i>opts</i></p>
<dl> 
 
<dd>Set options for a specific <i>COMMAND</i>. In the case of the CMAKE command, e.g., this might look like <p>CMAKE_FLAGS=&quot;-DCMAKE_CXX_COMPILER=g++-14 -DCMAKE_CXX_FLAGS='-fPIC -g -O3' -DFOO_PREFIX=/path/to/libfoo&quot;</p> <p>In case of the MAKE command, a common use is to enable concurrency:</p> <p>MAKE_FLAGS=&quot;-j4&quot;</p>  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>DUNE_CONTROL_PATH</b></p>
<dl> 
 
<dd>Colon-separated list to specify where <b>dunecontrol</b> searches for Dune modules. Entries are either directories, which are then used recursively for <b>dune.module</b> files or the user can directly specify the full path to specific dune.module files.</dd> 
 
<dd><b>default:</b> The default for the case that DUNE_CONTROL_PATH is empty is to search the current directory, its subdirectories and a system-wide installation in /usr.  </dd>
</dl>
<p><b>DUNE_OPTS_FILE</b></p>
<dl> 
 
<dd>Specify a default value for an options file, if the user does not specify the --opts= parameter on the commandline.  </dd>
</dl>
<p><b>DUNE_BUILDIR</b></p>
<dl> 
 
<dd>Specify a default value for an build directory, if the user does not specify the --builddir= parameter on the commandline.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Dune was written by the Dune team (https://www.dune-project.org/community/people).</p>
<p>This manual page was written by Oliver Sander and Christian Engwer.</p>
 <h2>COPYRIGHT</h2>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
