---

title: "cups-config(1)"
name: "cups-config"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cups-config/"
description: "cups-config – get cups api, compiler, directory, and link information (deprecated)."
---

<p>cups-config – get cups api, compiler, directory, and link information (deprecated).</p> <h2>SYNOPSIS</h2>
<pre><code>cups-config --api-version
cups-config --build
cups-config --cflags
cups-config --datadir
cups-config --help
cups-config --ldflags
cups-config [ --image ] [ --static ] --libs
cups-config --serverbin
cups-config --serverroot
cups-config --version</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cups-config</b> command allows application developers to determine the necessary command-line options for the compiler and linker, as well as the installation directories for filters, configuration files, and drivers. All values are reported to the standard output. <b>Note:</b> This command is deprecated and will be removed in a future version of CUPS. The <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) command should be used instead.</p> <h2>OPTIONS</h2>
<p>The <b>cups-config</b> command accepts the following command-line options:</p>
<dl> 
<dt><b>--api-version</b></dt> 
<dd>Reports the current API version (major.minor).</dd> 
<dt><b>--build</b></dt> 
<dd>Reports a system-specific build number.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Reports the necessary compiler options.</dd> 
<dt><b>--datadir</b></dt> 
<dd>Reports the default CUPS data directory.</dd> 
<dt><b>--help</b></dt> 
<dd>Reports the program usage message.</dd> 
<dt><b>--ldflags</b></dt> 
<dd>Reports the necessary linker options.</dd> 
<dt><b>--libs</b></dt> 
<dd>Reports the necessary libraries to link to.</dd> 
<dt><b>--serverbin</b></dt> 
<dd>Reports the default CUPS binary directory, where filters and backends are stored.</dd> 
<dt><b>--serverroot</b></dt> 
<dd>Reports the default CUPS configuration file directory.</dd> 
<dt><b>--static</b></dt> 
<dd>When used with <i>--libs</i>, reports the static libraries instead of the default (shared) libraries.</dd> 
<dt><b>--version</b></dt> 
<dd>Reports the full version number of the CUPS installation (major.minor.patch).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Show the currently installed version of CUPS:</p>
<pre>    cups-config --version
</pre>
<p>Compile a simple one-file CUPS filter:</p>
<pre>    cc `cups-config --cflags --ldflags` -o filter filter.c \
        `cups-config --libs`</pre> <h2>DEPRECATED OPTIONS</h2>
<p>The following options are deprecated but continue to work for backwards compatibility:</p>
<dl> 
<dt><b>--image</b></dt> 
<dd>Formerly used to add the CUPS imaging library to the list of libraries.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cups/">cups</a></b>(1), <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
