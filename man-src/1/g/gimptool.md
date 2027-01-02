---
title: "gimptool(1)"
name: "gimptool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gimptool/"
description: "gimptool – script to perform various GIMPy functions"
---

<p>gimptool – script to perform various GIMPy functions</p>

 <h2>SYNOPSIS</h2>
<pre><code>gimptool [--prefix[=DIR]] [--exec-prefix[=DIR]] [--version] [--help] [--quiet] [--silent] [-n] [--just-print] [--dry-run] [--recon] [--msvc-syntax] [--bindir] [--sbindir] [--libexecdir] [--datadir] [--sysconfdir] [--sharedstatedir] [--localstatedir] [--libdir] [--infodir] [--mandir] [--includedir] [--gimpplugindir] [--gimpdatadir] [--libs] [--libs-noui] [--cflags] [--cflags-noi] [--build plug-in.c] [--build-strip plug-in.c] [--install plug-in.c] [--install-strip plug-in.c] [--install-admin plug-in.c] [--install-bin plug-in] [--install-admin-strip plug-in.c] [--install-bin-strip plug-in] [--install-admin-bin plug-in] [--install-script script.scm] [--install-admin-script script.scm] [--uninstall-bin plug-in] [--uninstall-admin-bin plug-in] [--uninstall-script script.scm] [--uninstall-admin-script script.scm]</code></pre><h2>DESCRIPTION</h2>
<p><i>gimptool</i> is a tool that can, among other things, build plug-ins or scripts and install them if they are distributed in one source file.</p>
<p><i>gimptool</i> can also be used by programs that need to know what libraries and include-paths <i>GIMP</i> was compiled with. <i>gimptool</i> uses <i>pkg-config</i> for this task. For use in Makefiles, it is recommended that you use <i>pkg-config</i> directly instead of calling <i>gimptool</i>.</p>

 <h2>OPTIONS</h2>
<p><i>gimptool</i> accepts the following options:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of <i>GIMP</i> on the standard output.</dd> 
<dt><b>--help</b></dt> 
<dd>Print out the help blurb, showing commonly used commandline options.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Run quietly without echoing any of the build commands.</dd> 
<dt><b>--silent</b></dt> 
<dd>Run silently without echoing any of the build commands. Same as --quiet.</dd> 
<dt><b>-n</b></dt> 
<dd>Test mode. Print the commands but don't actually execute them. Useful for making dry runs for testing.</dd> 
<dt><b>--just-print</b></dt> 
<dd>Test mode. Print the commands but don't actually execute them. Same as -n.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Test mode. Print the commands but don't actually execute them. Same as -n.</dd> 
<dt><b>--recon</b></dt> 
<dd>Test mode. Print the commands but don't actually execute them. Same as -n.</dd> 
<dt><b>--msvc-syntax</b></dt> 
<dd>Useful on Windows. Outputs the compiler and linker flags in the syntax used by Microsoft's toolchain. Passed to the pkg-config command that does most of <i>gimptool</i>'s work.</dd> 
<dt><b>--bindir</b></dt> 
<dd>Outputs the bindir used to install the <i>GIMP</i>.</dd> 
<dt><b>--sbindir</b></dt> 
<dd>Outputs the sbindir used to install the <i>GIMP</i>.</dd> 
<dt><b>--libexecdir</b></dt> 
<dd>Outputs the libexecdir used to install the <i>GIMP</i>.</dd> 
<dt><b>--datadir</b></dt> 
<dd>Outputs the datadir used to install the <i>GIMP</i>.</dd> 
<dt><b>--sysconfdir</b></dt> 
<dd>Outputs the sysconfdir used to install the <i>GIMP</i>.</dd> 
<dt><b>--sharedstatedir</b></dt> 
<dd>Outputs the sharedstatedir used to install the <i>GIMP</i>.</dd> 
<dt><b>--localstatedir</b></dt> 
<dd>Outputs the localstatedir used to install the <i>GIMP</i>.</dd> 
<dt><b>--libdir</b></dt> 
<dd>Outputs the libdir used to install the <i>GIMP</i>.</dd> 
<dt><b>--infodir</b></dt> 
<dd>Outputs the infodir used to install the <i>GIMP</i>.</dd> 
<dt><b>--mandir</b></dt> 
<dd>Outputs the mandir used to install the <i>GIMP</i>.</dd> 
<dt><b>--includedir</b></dt> 
<dd>Outputs the includedir used to install the <i>GIMP</i>.</dd> 
<dt><b>--gimpdatadir</b></dt> 
<dd>Outputs the actual directory where the <i>GIMP</i> data files were installed.</dd> 
<dt><b>--gimpplugindir</b></dt> 
<dd>Outputs the actual directory where the <i>GIMP</i> plug-ins were installed.</dd> 
<dt><b>--build <i>plug-in.c</i></b></dt> 
<dd>Compile and link <i>plug-in.c</i> into a <i>GIMP</i> plug-in.</dd> 
<dt><b>--build-strip <i>plug-in.c</i></b></dt> 
<dd>Compile,link, and strip <i>plug-in.c</i> into a <i>GIMP</i> plug-in.</dd> 
<dt><b>--install <i>plug-in.c</i></b></dt> 
<dd>Compile, link, and install <i>plug-in.c</i> into the user's personal <i>GIMP</i> plug-in directory ($XDG_CONFIG_HOME/GIMP/3.2/plug-ins)</dd> 
<dt><b>--install-strip <i>plug-in.c</i></b></dt> 
<dd>Compile, link,strip, and install <i>plug-in.c</i> into the user's personal <i>GIMP</i> plug-in directory ($XDG_CONFIG_HOME/GIMP/3.2/plug-ins)</dd> 
<dt><b>--install-admin <i>plug-in.c</i></b></dt> 
<dd>Compile, link, and install <i>plug-in.c</i> into the system-wide <i>GIMP</i> plug-in directory (/usr/lib/aarch64-linux-gnu/gimp/3.0/plug-ins)</dd> 
<dt><b>--install-bin <i>plug-in</i></b></dt> 
<dd>Install <i>plug-in</i> into the user's personal <i>GIMP</i> plug-in directory ($XDG_CONFIG_HOME/GIMP/3.2/plug-ins)</dd> 
<dt><b>--install-admin-bin <i>plug-in</i></b></dt> 
<dd>Install <i>plug-in</i> into the system-wide <i>GIMP</i> plug-in directory (/usr/lib/aarch64-linux-gnu/gimp/3.0/plug-ins)</dd> 
<dt><b>--install-bin-strip <i>plug-in</i></b></dt> 
<dd>Install stripped <i>plug-in</i> into the user's personal <i>GIMP</i> plug-in directory ($XDG_CONFIG_HOME/GIMP/3.2/plug-ins)</dd> 
<dt><b>--install-admin-bin-strip <i>plug-in</i></b></dt> 
<dd>Install stripped <i>plug-in</i> into the system-wide <i>GIMP</i> plug-in directory (/usr/lib/aarch64-linux-gnu/gimp/3.0/plug-ins)</dd> 
<dt><b>--install-script <i>script.scm</i></b></dt> 
<dd>Install <i>script.scm</i> into the user's personal <i>GIMP</i> script directory ($XDG_CONFIG_HOME/GIMP/3.2/scripts)</dd> 
<dt><b>--install-admin-script <i>script.scm</i></b></dt> 
<dd>Install <i>script.scm</i> into the system-wide <i>GIMP</i> script directory (/usr/share/gimp/3.0/scripts)</dd> 
<dt><b>--uninstall-bin <i>plug-in</i></b></dt> 
<dd>Uninstall <i>plug-in</i> from the user's personal <i>GIMP</i> plug-in directory ($XDG_CONFIG_HOME/GIMP/3.2/plug-ins)</dd> 
<dt><b>--uninstall-admin-bin <i>plug-in</i></b></dt> 
<dd>Uninstall <i>plug-in</i> from the system-wide <i>GIMP</i> plug-in directory (/usr/lib/aarch64-linux-gnu/gimp/3.0/plug-ins)</dd> 
<dt><b>--uninstall-script <i>script.scm</i></b></dt> 
<dd>Uninstall <i>script.scm</i> from the user's personal <i>GIMP</i> script directory ($XDG_CONFIG_HOME/GIMP/3.2/scripts)</dd> 
<dt><b>--uninstall-admin-script <i>script.scm</i></b></dt> 
<dd>Uninstall <i>script.scm</i> from the system-wide <i>GIMP</i> script directory (/usr/share/gimp/3.0/scripts)</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>GIMP</i> plug-in.</dd> 
<dt><b>--libs-noui</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>GIMP</i> plug-in, for plug-ins that do not require the GTK libraries.</dd> 
<dt><b>--libs-geglop</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>GEGL</i> filter.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>GIMP</i> plug-in.</dd> 
<dt><b>--clags-noui</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>GIMP</i> plug-in for plug-ins that do not require the GTK libraries.</dd> 
<dt><b>--clags-geglop</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>GEGL</i> filter.</dd> 
<dt><b>--prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation prefix that <i>GIMP</i> was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options.</dd> 
<dt><b>--exec-prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation exec prefix that <i>GIMP</i> was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>CC</b></dt> 
<dd>to get the name of the desired C compiler.</dd> 
<dt><b>CFLAGS</b></dt> 
<dd>to get the preferred flags to pass to the C compiler for plug-in building.</dd> 
<dt><b>LDFLAGS</b></dt> 
<dd>to get the preferred flags for passing to the linker.</dd> 
<dt><b>LIBS</b></dt> 
<dd>for passing extra libs that may be needed in the build process. For example, LIBS=-lintl .</dd> 
<dt><b>PKG_CONFIG</b></dt> 
<dd>to get the location of the <i>pkg-config</i> program that is used to determine details about your glib, pango, gtk and gimp installation.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1), <b><a href="/docs/linux/man/5-gimprc/">gimprc</a></b>(5), <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1)</p>

 <h2>AUTHORS</h2>
<p>gimptool was written by Manish Singh (yosh@gimp.org) and is based on gtk-config by Owen Taylor (owen@gtk.org).</p>
<p>This man page was written by Ben Gertzfield (che@debian.org), and tweaked by Manish Singh (yosh@gimp.org), Adrian Likins (adrian@gimp.org) and Marc Lehmann (pcg@goof.com&gt;).</p>
