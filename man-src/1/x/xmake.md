---
title: "xmake(1)"
name: "xmake"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmake/"
description: "xmake – cross-platform build utility based on Lua"
---

<p>xmake – cross-platform build utility based on Lua</p>

 <h2>SYNOPSIS</h2>
<pre><code>xmake [task] [options] [target]</code></pre><h2>DESCRIPTION</h2>
<p><b>xmake</b> is a lightweight cross-platform build utility based on Lua. It uses <i>xmake.lua</i> to maintain project builds. Compared with <i>makefile</i>/<i>CMakeLists.txt</i>, the configuration syntax is more concise and intuitive. It is very friendly to novices and can quickly get started in a short time. Let users focus more on actual project development.</p>

 <h2>ACTIONS</h2>
<dl> 
<dt><b>b, build</b></dt> 
<dd>Build targets if no given tasks.  </dd> 
<dt><b>u, uninstall</b></dt> 
<dd>Uninstall the project binary files.  </dd> 
<dt><b>p, package</b></dt> 
<dd>Package target.  </dd> 
<dt><b>r, run</b></dt> 
<dd>Run the project target.  </dd> 
<dt><b>g, global</b></dt> 
<dd>Configure the global options for xmake.  </dd> 
<dt><b>i, install</b></dt> 
<dd>Package and install the target binary files.  </dd> 
<dt><b>c, clean</b></dt> 
<dd>Remove all binary and temporary files.  </dd> 
<dt><b>create</b></dt> 
<dd>Create a new project.  </dd> 
<dt><b>q, require</b></dt> 
<dd>Install and update required packages.  </dd> 
<dt><b>update</b></dt> 
<dd>Update and uninstall the xmake program.  </dd> 
<dt><b>f, config</b></dt> 
<dd>Configure the project.   </dd>
</dl> <h2>PLUGINS</h2>
<dl> 
<dt><b>plugin</b></dt> 
<dd>Manage plugins of xmake.  </dd> 
<dt><b>m, macro</b></dt> 
<dd>Run the given macro.  </dd> 
<dt><b>doxygen</b></dt> 
<dd>Generate the doxygen document.  </dd> 
<dt><b>l, lua</b></dt> 
<dd>Run the lua script.  </dd> 
<dt><b>repo</b></dt> 
<dd>Manage package repositories.  </dd> 
<dt><b>service</b></dt> 
<dd>Start service for remote or distributed compilation and etc. (Experimental, still in development)  </dd> 
<dt><b>project</b></dt> 
<dd>Generate the project file.  </dd> 
<dt><b>show</b></dt> 
<dd>Show the given project information.   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet operation.  </dd> 
<dt><b>-y, --yes</b></dt> 
<dd>Input yes by default if need user confirm.  </dd> 
<dt><b>--confirm</b>=<i>CONFIRM</i></dt> 
<dd>Input the given result if need user confirm. <br/> - yes <br/> - no <br/> - def  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print lots of verbose information for users.  </dd> 
<dt><b>--root</b></dt> 
<dd>Allow one to run xmake as root.  </dd> 
<dt><b>-D, --diagnosis</b></dt> 
<dd>Print lots of diagnosis information (backtrace, check info ..) only for developers. And we can append <b>-v</b> to get more whole information. <br/> e.g. $ xmake -vD  </dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print this help message and exit.  </dd> 
<dt><b>-F</b><i> FILE</i><b>, --file=</b><i>FILE</i></dt> 
<dd>Read a given <b>xmake.lua</b> file.  </dd> 
<dt><b>-P</b><i> PROJECT</i><b>, --project=</b><i>PROJECT</i></dt> 
<dd>Change to the given project directory. Search priority: <br/> 1. The Given Command Argument <br/> 2. The Environment Variable: <b>XMAKE_PROJECT_DIR</b> <br/> 3. The Current Directory   </dd>
</dl> <h2>BUILD OPTIONS</h2>
<dl> 
<dt><b>-b, --build</b></dt> 
<dd>Build target. This is default building mode and optional.  </dd> 
<dt><b>-r, --rebuild</b></dt> 
<dd>Rebuild the target.  </dd> 
<dt><b>-a, --all</b></dt> 
<dd>Build all targets.  </dd> 
<dt><b>--dry-run</b></dt> 
<dd>Dry run to build target.  </dd> 
<dt><b>-j</b><i> JOBS</i><b>, --jobs=</b><i>JOBS</i></dt> 
<dd>Specifies the number of jobs to build simultaneously. (default: 6)  </dd> 
<dt><b>-w, --warning</b></dt> 
<dd>Enable the warnings output.  </dd> 
<dt><b>--files=</b><i>FILES</i></dt> 
<dd>Build the given source files. <p>e.g.</p> </dd>
</dl> <pre>  - xmake --files=src/main.c
  - xmake --files='src/*.c' [target]
  - xmake --files='src/**c|excluded_file.c'
  - xmake --files='src/main.c:src/test.c'
</pre> 
<dl> 
<dt><b>target</b></dt> 
<dd>The target name. It will build all default targets if this parameter is not specified.   </dd>
</dl> <h2>AUTHOR</h2>
<p><b>xmake</b> is written by <a href="mailto:waruqi@gmail.com">ruki</a>.</p>
<p>This manual page was written by <a href="mailto:mmyangfl@gmail.com">Yangfl</a> for the Debian Project (and may be used by others).</p>
