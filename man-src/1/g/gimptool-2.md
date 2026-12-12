---

title: "gimptool-2(1)"
name: "gimptool-2"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gimptool-2/"
description: "gimptool-2.0 – script to perform various GIMPy functions"
---

<p> gimptool-2.0 &#8211; script to perform various GIMPy functions </p>
<h2>SYNOPSIS</h2>
<p> <code>gimptool-2.0</code> [--prefix<i>[=DIR]</i>] [--exec-prefix<i>[=DIR]</i>] [--version] [--help] [--quiet] [--silent] [-n] [--just-print] [--dry-run] [--recon] [--msvc-syntax] [--bindir] [--sbindir] [--libexecdir] [--datadir] [--sysconfdir] [--sharedstatedir] [--localstatedir] [--libdir] [--infodir] [--mandir] [--includedir] [--gimpplugindir] [--gimpdatadir] [--libs] [--libs-noui] [--cflags] [--cflags-noi] [--build <i>plug-in.c</i>] [--build-strip <i>plug-in.c</i>] [--install <i>plug-in.c</i>] [--install-strip <i>plug-in.c</i>] [--install-admin <i>plug-in.c</i>] [--install-bin <i>plug-in</i>] [--install-admin-strip <i>plug-in.c</i>] [--install-bin-strip <i>plug-in</i>] [--install-admin-bin <i>plug-in</i>] [--install-script <i>script.scm</i>] [--install-admin-script <i>script.scm</i>] [--uninstall-bin <i>plug-in</i>] [--uninstall-admin-bin <i>plug-in</i>] [--uninstall-script <i>script.scm</i>] [--uninstall-admin-script <i>script.scm</i>] </p>
<h2>DESCRIPTION</h2>
<p> <i>gimptool-2.0</i> is a tool that can, among other things, build plug-ins or scripts and install them if they are distributed in one source file. </p>
<p> <i>gimptool-2.0</i> can also be used by programs that need to know what libraries and include-paths <i>GIMP</i> was compiled with. <i>gimptool-2.0</i> uses <i>pkg-config</i> for this task. For use in Makefiles, it is recommended that you use <i>pkg-config</i> directly instead of calling <i>gimptool-2.0</i>. </p>
<h2>OPTIONS</h2>
<p> <i>gimptool-2.0</i> accepts the following options:</p>
<dl>
<dt><code>--version</code></dt>
<dd> Print the currently installed version of <i>GIMP</i> on the standard output.</dd>
<dt><code>--help</code></dt>
<dd> Print out the help blurb, showing commonly used commandline options.</dd>
<dt><code>--quiet</code></dt>
<dd> Run quietly without echoing any of the build commands.</dd>
<dt><code>--silent</code></dt>
<dd> Run silently without echoing any of the build commands. Same as --quiet.</dd>
<dt><code>-n</code></dt>
<dd> Test mode. Print the commands but don&#8217;t actually execute them. Useful for making dry runs for testing.</dd>
<dt><code>--just-print</code></dt>
<dd> Test mode. Print the commands but don&#8217;t actually execute them. Same as -n.</dd>
<dt><code>--dry-run</code></dt>
<dd> Test mode. Print the commands but don&#8217;t actually execute them. Same as -n.</dd>
<dt><code>--recon</code></dt>
<dd> Test mode. Print the commands but don&#8217;t actually execute them. Same as -n.</dd>
<dt><code>--msvc-syntax</code></dt>
<dd> Useful on Windows. Outputs the compiler and linker flags in the syntax used by Microsoft&#8217;s toolchain. Passed to the pkg-config command that does most of <i>gimptool-2.0</i>&#8216;s work.</dd>
<dt><code>--bindir</code></dt>
<dd> Outputs the bindir used to install the <i>GIMP</i>.</dd>
<dt><code>--sbindir</code></dt>
<dd> Outputs the sbindir used to install the <i>GIMP</i>.</dd>
<dt><code>--libexecdir</code></dt>
<dd> Outputs the libexecdir used to install the <i>GIMP</i>.</dd>
<dt><code>--datadir</code></dt>
<dd> Outputs the datadir used to install the <i>GIMP</i>.</dd>
<dt><code>--sysconfdir</code></dt>
<dd> Outputs the sysconfdir used to install the <i>GIMP</i>.</dd>
<dt><code>--sharedstatedir</code></dt>
<dd> Outputs the sharedstatedir used to install the <i>GIMP</i>.</dd>
<dt><code>--localstatedir</code></dt>
<dd> Outputs the localstatedir used to install the <i>GIMP</i>.</dd>
<dt><code>--libdir</code></dt>
<dd> Outputs the libdir used to install the <i>GIMP</i>.</dd>
<dt><code>--infodir</code></dt>
<dd> Outputs the infodir used to install the <i>GIMP</i>.</dd>
<dt><code>--mandir</code></dt>
<dd> Outputs the mandir used to install the <i>GIMP</i>.</dd>
<dt><code>--includedir</code></dt>
<dd> Outputs the includedir used to install the <i>GIMP</i>.</dd>
<dt><code>--gimpdatadir</code></dt>
<dd> Outputs the actual directory where the <i>GIMP</i> data files were installed.</dd>
<dt><code>--gimpplugindir</code></dt>
<dd> Outputs the actual directory where the <i>GIMP</i> plug-ins were installed.</dd>
<dt><code>--build </code><i>plug-in.c</i></dt>
<dd> Compile and link <i>plug-in.c</i> into a <i>GIMP</i> plug-in.</dd>
<dt><code>--build-strip </code><i>plug-in.c</i></dt>
<dd> Compile,link, and strip <i>plug-in.c</i> into a <i>GIMP</i> plug-in.</dd>
<dt><code>--install </code><i>plug-in.c</i></dt>
<dd> Compile, link, and install <i>plug-in.c</i> into the user&#8217;s personal <i>GIMP</i> plug-in directory (<code>$HOME</code>/.gimp-2.6/plug-ins)</dd>
<dt><code>--install-strip </code><i>plug-in.c</i></dt>
<dd> Compile, link,strip, and install <i>plug-in.c</i> into the user&#8217;s personal <i>GIMP</i> plug-in directory (<code>$HOME</code>/.gimp-2.6/plug-ins)</dd>
<dt><code>--install-admin </code><i>plug-in.c</i></dt>
<dd> Compile, link, and install <i>plug-in.c</i> into the system-wide <i>GIMP</i> plug-in directory (/usr/lib64/gimp/2.0/plug-ins)</dd>
<dt><code>--install-bin </code><i>plug-in</i></dt>
<dd> Install <i>plug-in</i> into the user&#8217;s personal <i>GIMP</i> plug-in directory (<code>$HOME</code>/.gimp-2.6/plug-ins)</dd>
<dt><code>--install-admin-bin </code><i>plug-in</i></dt>
<dd> Install <i>plug-in</i> into the system-wide <i>GIMP</i> plug-in directory (/usr/lib64/gimp/2.0/plug-ins)</dd>
<dt><code>--install-bin-strip </code><i>plug-in</i></dt>
<dd> Install stripped <i>plug-in</i> into the user&#8217;s personal <i>GIMP</i> plug-in directory (<code>$HOME</code>/.gimp-2.6/plug-ins)</dd>
<dt><code>--install-admin-bin-strip </code><i>plug-in</i></dt>
<dd> Install stripped <i>plug-in</i> into the system-wide <i>GIMP</i> plug-in directory (/usr/lib64/gimp/2.0/plug-ins)</dd>
<dt><code>--install-script </code><i>script.scm</i></dt>
<dd> Install <i>script.scm</i> into the user&#8217;s personal <i>GIMP</i> script directory (<code>$HOME</code>/.gimp-2.6/scripts)</dd>
<dt><code>--install-admin-script </code><i>script.scm</i></dt>
<dd> Install <i>script.scm</i> into the system-wide <i>GIMP</i> script directory (/usr/share/gimp/2.0/scripts)</dd>
<dt><code>--uninstall-bin </code><i>plug-in</i></dt>
<dd> Uninstall <i>plug-in</i> from the user&#8217;s personal <i>GIMP</i> plug-in directory (<code>$HOME</code>/.gimp-2.6/plug-ins)</dd>
<dt><code>--uninstall-admin-bin </code><i>plug-in</i></dt>
<dd> Uninstall <i>plug-in</i> from the system-wide <i>GIMP</i> plug-in directory (/usr/lib64/gimp/2.0/plug-ins)</dd>
<dt><code>--uninstall-script </code><i>script.scm</i></dt>
<dd> Uninstall <i>script.scm</i> from the user&#8217;s personal <i>GIMP</i> script directory (<code>$HOME</code>/.gimp-2.6/scripts)</dd>
<dt><code>--uninstall-admin-script </code><i>script.scm</i></dt>
<dd> Uninstall <i>script.scm</i> from the system-wide <i>GIMP</i> script directory (/usr/share/gimp/2.0/scripts)</dd>
<dt><code>--libs</code></dt>
<dd> Print the linker flags that are necessary to link a <i>GIMP</i> plug-in.</dd>
<dt><code>--libs-noui</code></dt>
<dd> Print the linker flags that are necessary to link a <i>GIMP</i> plug-in, for plug-ins that do not require the GTK+ libraries.</dd>
<dt><code>--cflags</code></dt>
<dd> Print the compiler flags that are necessary to compile a <i>GIMP</i> plug-in.</dd>
<dt><code>--clags-noui</code></dt>
<dd> Print the compiler flags that are necessary to compile a <i>GIMP</i> plug-in for plug-ins that do not require the GTK+ libraries.</dd>
<dt><code>--prefix=PREFIX</code></dt>
<dd> If specified, use PREFIX instead of the installation prefix that <i>GIMP</i> was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options.</dd>
<dt><code>--exec-prefix=PREFIX</code></dt>
<dd> If specified, use PREFIX instead of the installation exec prefix that <i>GIMP</i> was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options. </dd>
</dl>
<h2>ENVIRONMENT</h2>
<dl>
<dt><code>CC</code></dt>
<dd> to get the name of the desired C compiler.</dd>
<dt><code>CFLAGS</code></dt>
<dd> to get the preferred flags to pass to the C compiler for plug-in building.</dd>
<dt><code>DESTDIR</code></dt>
<dd> to add a prefix to the install/uninstall path.</dd>
<dt><code>LDFLAGS</code></dt>
<dd> to get the preferred flags for passing to the linker.</dd>
<dt><code>LIBS</code></dt>
<dd> for passing extra libs that may be needed in the build process. For example, LIBS=-lintl .</dd>
<dt><code>PKG_CONFIG</code></dt>
<dd> to get the location of the <i>pkg-config</i> program that is used to determine details about your glib, pango, gtk+ and gimp installation. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-gimp/">gimp</a></code>(1), <code><a href="/docs/linux/man/5-gimprc/">gimprc</a></code>(5), <code><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></code>(1) </p>
<h2>AUTHORS</h2>
<p> gimptool was written by Manish Singh (yosh [at] gimp.org) and is based on gtk-config by Owen Taylor (owen [at] gtk.org). </p>
<p> This man page was written by Ben Gertzfield (che [at] debian.org), and tweaked by Manish Singh (yosh [at] gimp.org), Adrian Likins (adrian [at] gimp.org) and Marc Lehmann (pcg [at] goof.com&gt;). </p>
