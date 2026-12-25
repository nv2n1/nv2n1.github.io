---
title: "depmod(8)"
name: "depmod"
section: "8"
letter: "d"
url: "/docs/linux/man/8-depmod/"
description: "depmod – Generate modules.dep and map files."
---

<p>depmod – Generate modules.dep and map files.</p> <h2>SYNOPSIS</h2>
<p>depmod [-b basedir] [-m moduledir] [-o outdir] [-e] [-E Module.symvers] [-F System.map] [-n] [-v] [-A] [-P prefix] [-w] [version]</p><p>depmod [-e] [-E Module.symvers] [-F System.map] [-n] [-v] [-P prefix] [-w] [version] [filename...]</p><h2>DESCRIPTION</h2>
<p>Linux kernel modules can provide services (called &quot;symbols&quot;) for other modules to use (using one of the EXPORT_SYMBOL variants in the code). If a second module uses this symbol, that second module clearly depends on the first module. These dependencies can get quite complex.</p>
<p><b>depmod</b> creates a list of module dependencies by reading each module under &lt;BASEDIR&gt;/&lt;MODULEDIR&gt;/<i>version</i>. By default &lt;MODULEDIR&gt; is /lib/modules and &lt;BASEDIR&gt; is empty. See options below to override when needed. It determines what symbols each module exports and needs. This list is written to <b>modules.dep</b>, and a binary hashed version named modules.dep.bin, in the same directory. If filenames are given on the command line, only those modules are examined (which is rarely useful unless all modules are listed). <b>depmod</b> also creates a list of symbols provided by modules in the file named modules.symbols and its binary hashed version, modules.symbols.bin. Finally, <b>depmod</b> will output a file named modules.devname if modules supply special device names (devname) that should be populated in /dev on boot (by a utility such as systemd-tmpfiles).</p>
<p>If a <i>version</i> is provided, then that kernel version's module directory is used rather than the current kernel version (as returned by <b>uname -r</b>).</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b></p>
<p>Probe all modules. This option is enabled by default if no file names are given in the command-line.</p>
<p><b>-A</b>, <b>--quick</b></p>
<p>This option scans to see if any modules are newer than the <b>modules.dep</b> file before any work is done: if not, it silently exits rather than regenerating the files.</p>
<p><b>-b</b> <i>basedir</i>, <b>--basedir</b>=<i>basedir</i></p>
<p>Override the base directory &lt;BASEDIR&gt; where modules are located. If your modules are not currently in the (normal) directory /lib/modules/<i>version</i>, but in a staging area, you can specify a <i>basedir</i> which is prepended to the directory name. This <i>basedir</i> is stripped from the resulting <b>modules.dep</b> file, so it is ready to be moved into the normal location. Use this option if you are a distribution vendor who needs to pre-generate the meta-data files rather than running <b>depmod</b> again later.</p><p>If a relative path is given, it's relative to the current working directory.</p>
<p>Example:</p>
<p>depmod -b /my/build/staging/dir/</p>
<p>This expects all input files under <i>/my/build/staging/dir/lib/modules/$(uname -r)</i> and generates index files under that same directory.</p> <p><b>-m</b> <i>moduledir</i>, <b>--moduledir</b>=<i>moduledir</i></p>
<p>Override the module directory &lt;MODULEDIR&gt;, which defaults to /lib/modules prefix set at build time. This is useful when building <b>modules.dep</b> file in <i>basedir</i> for a system that uses a different prefix, e.g. <i>/usr/lib/modules</i> vs <i>/lib/modules</i>.</p><p>Relative and absolute paths are accepted, but they are always relative to the <i>basedir</i>.</p>
<p>Examples:</p>
<p>depmod -b /tmp/build -m /kernel-modules
<br/>
depmod -b /tmp/build -m kernel-modules</p>
<p>This expects all input files under <i>/tmp/build/kernel-modules/$(uname -r)</i> and generates index files under that same directory.</p>
<p>Without an accompanying <b>-b</b> argument, the moduledir is relative to <i>/</i>. Example:</p>

<p>depmod -m foo/bar</p>
<p>This expects all input files under <i>/foo/bar/$(uname -r)</i> and generates index files under the same directory. Unless libkmod is prepared to handle that arbitrary location, it won't work in runtime.</p> <p><b>-o</b> <i>outdir</i>, <b>--outdir</b>=<i>outdir</i></p>
<p>Set the output directory where <b>depmod</b> will store any generated file. <i>outdir</i> serves as a root to that location, similar to how <i>basedir</i> is used. Also this setting takes precedence and if used together with <i>basedir</i> it will result in the input being that directory, but the output being the one set by <i>outdir</i>.</p><p>If a relative path is given, it's relative to the current working directory.</p>
<p>Example:</p>
<p>depmod -o /my/build/staging/dir/</p>
<p>This expects all input files under <i>/lib/modules/$(uname -r)</i> and generates index files under <i>/my/build/staging/dir/lib/modules/$(uname -r)</i>.</p> <p><b>-C</b> <i>file</i> <i>or</i> <i>directory</i>, <b>--config</b>=<i>file</i> <i>or</i> <i>directory</i></p>
<p>This option overrides the default configuration files. See <b>depmod.d</b>(5).</p>
<p><b>-e</b>, <b>--errsyms</b></p>
<p>When combined with the <b>-F</b> option, this reports any symbols which a module needs which are not supplied by other modules or the kernel. Normally, any symbols not provided by modules are assumed to be provided by the kernel (which should be true in a perfect world), but this assumption can break especially when additionally updated third party drivers are not correctly installed or were built incorrectly.</p>
<p><b>-E</b> <i>Module.symvers</i>, <b>--symvers</b>=<i>Module.symvers</i></p>
<p>When combined with the <b>-e</b> option, this reports any symbol versions supplied by modules that do not match with the symbol versions provided by the kernel in its <i>Module.symvers</i>. This option is mutually incompatible with <b>-F</b>.</p>
<p><b>-F</b> <i>System.map</i>, <b>--filesyms</b>=<i>System.map</i></p>
<p>Supplied with the <i>System.map</i> produced when the kernel was built, this allows the <b>-e</b> option to report unresolved symbols. This option is mutually incompatible with <b>-E</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print the help message and exit.</p>
<p><b>-n</b>, <b>--show</b>, <b>--dry-run</b></p>
<p>This sends the resulting <b>modules.dep</b> and the various map files to standard output rather than writing them into the module directory.</p>
<p><b>-P</b></p>
<p>Some architectures prefix symbols with an extraneous character. This specifies a prefix character (for example '_') to ignore.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>In verbose mode, <b>depmod</b> will print (to stdout) all the symbols each module depends on and the module's file name which provides that symbol.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version of program and exit. See below for caveats when run on older kernels.</p>
<p><b>-w</b></p>
<p>Warn on duplicate dependencies, aliases, symbol versions, etc.</p> <h2>COPYRIGHT</h2>
<p>This manual page originally Copyright 2002, Rusty Russell, IBM Corporation. Portions Copyright Jon Masters, and others.</p> <h2>SEE ALSO</h2>
<p><b>depmod.d</b>(5), <b><a href="/docs/linux/man/8-modprobe/">modprobe</a></b>(8), <b>modules.dep</b>(5)</p> <h2>BUGS</h2>
<p>Please direct any bug reports to kmod's issue tracker at https://github.com/kmod-project/kmod/issues/ alongside with version used, steps to reproduce the problem and the expected outcome.</p> <h2>AUTHORS</h2>
<p>Numerous contributions have come from the linux-modules mailing list &lt;linux-modules@vger.kernel.org&gt; and Github. If you have a clone of kmod.git itself, the output of <b><a href="/docs/linux/man/1-git-shortlog/">git-shortlog</a></b>(1) and <b><a href="/docs/linux/man/1-git-blame/">git-blame</a></b>(1) can show you the authors for specific parts of the project.</p>
<p><b>Lucas De Marchi</b> &lt;lucas.de.marchi@gmail.com&gt; is the current maintainer of the project.</p>
