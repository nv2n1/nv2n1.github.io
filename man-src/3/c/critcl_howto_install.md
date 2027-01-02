---
title: "critcl_howto_install(3)"
name: "critcl_howto_install"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_howto_install/"
description: "critcl_howto_install – How To Install CriTcl"
---

<p>critcl_howto_install – How To Install CriTcl</p> <h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p><i>CriTcl</i> is installed in four major steps:</p>
<dl> 
<dt>[1]</dt> 
<dd><b>Install The Requisites</b></dd> 
<dt>[2]</dt> 
<dd>Follow the instructions on <i>How To Get The CriTcl Sources</i></dd> 
<dt>[3]</dt> 
<dd><b>Install The CriTcl Packages</b></dd> 
<dt>[4]</dt> 
<dd><b>Test The Installation</b></dd>
</dl>
<p>It is now possible to follow the instructions on <i>How To Use CriTcl</i>.</p> <h2>INSTALL THE REQUISITES</h2>
<p>This major step breaks down into three minor steps:</p>
<dl> 
<dt>[1]</dt> 
<dd><b>Install A Working C Compiler</b> and development environment.</dd> 
<dt>[2]</dt> 
<dd><b>Install A Working Tcl Shell</b></dd> 
<dt>[3]</dt> 
<dd><b>Install Supporting Tcl Packages</b></dd>
</dl> <h3>INSTALL A WORKING C COMPILER</h3>
<p>While <i>CriTcl</i> requires a working C compiler to both install itself, and to process <i>CriTcl</i>-based packages installing such is very much out of scope for this document.</p>
<p>Please follow the instructions for the platform and system <i>CriTcl</i> is to be installed on.</p>
<p>The important pieces of information are this:</p>
<dl> 
<dt>[1]</dt> 
<dd>The path to the directory containing the C compiler binary has to be listed in the environment variable <b>PATH</b>, for <i>CriTcl</i> to find it.</dd> 
<dt>[2]</dt> 
<dd>On Windows(tm) the environment variable <b>LIB</b> has to be present and contain the paths of the directories holding Microsoft's libraries. The standard <i>CriTcl</i> configuration for this platform searches these paths to fine-tune its settings based on available libraries and compiler version.</dd>
</dl>
<p>Links of interest:</p>
<dl> 
<dt><i>http://www.tldp.org/HOWTO/HOWTO-INDEX/programming.html</i></dt> 

</dl> <h3>INSTALL A WORKING TCL SHELL</h3>
<p>That a working installation of <i>CriTcl</i> will require a working installation of <i>Tcl</i> [http://core.tcl-lang.org/tcl] should be obvious.</p>
<p>Installing Tcl however is out of scope here, same as for installing a working C compiler.</p>
<p>There are too many options, starting from <i>building it from scratch</i> [http://core.tcl-lang.org/tcl], installing what is provided by the platform's package manager (<i>zypper</i> [https://en.opensuse.org/Portal:Zypper], <i>yum</i> [https://access.redhat.com/solutions/9934], <i>apt-get</i> [https://help.ubuntu.com/community/AptGet/Howto], and more), to using some vendor's <i>distribution</i> [https://core.tcl-lang.org/dist.html].</p>
<p>A single piece of advice however.</p>
<p>While <i>CriTcl</i> currently supports running on Tcl 8.4 and higher, and the creation of packages for the same, the last release for this version was in 2013 (9 years ago at the time of writing). Similarly, the last release for Tcl 8.5 was in 2016 (6 years ago). Both are official end of life.</p>
<p>Given this I recommend to install and use Tcl 8.6.</p> <h3>INSTALL SUPPORTING TCL PACKAGES</h3>
<p>The implementation of <i>CriTcl</i> uses and depends on</p>
<dl> 
<dt>[1]</dt> 
<dd><b>cmdline</b></dd>
</dl>
<p>Depending on how Tcl was installed this package may be available already without action, or not. Invoke the command</p> <pre>    echo 'puts [package require cmdline]' | tclsh
</pre><p>to check if the package is present or not. If it is present then its version number will be printed, else the error message <b>can't find package cmdline</b> or similar.</p><p>If it is not present install the package as per the instructions for the chosen Tcl installation.</p>
<p><i>Note</i>, the package <b>cmdline</b> may not exist as its own installable package. In such a case check if the chosen Tcl installation provides a <b>tcllib</b> package and install that. This should install all the packages in the Tcllib bundle, including <b>cmdline</b>.</p>
<p>As a last fallback, go to <i>Tclib</i> [http://core.tcl-lang.org/tcllib] and follow the instructions to install the bundle from scratch.</p> <h2>INSTALL THE CRITCL PACKAGES</h2>
<p>Note that this step has different instructions dependent on the platform <i>CriTcl</i> is to be installed on. In other words, only one of the sub sections applies, the other can be ignored.</p> <h3>INSTALL ON UNIX</h3>
<p>This section offers instructions for installing <i>CriTcl</i> on various kinds of Unix and Unix-related systems, i.e. <i>Linux</i>, the various <i>BSD</i>s, etc. It especially covers <i>Mac OS X</i> as well.</p>
<p>Use the instructions in section <b>Install On Windows</b> when installing on a Windows platform and not using a unix-like environment as provided by tools like <i>MinGW</i> [https://www.mingw-w64.org], <i>CygWin</i> [https://www.cygwin.com/], <i>Git For Windows</i> [https://gitforwindows.org], <i>WSL</i> [https://docs.microsoft.com/en-us/windows/wsl/faq], etc.</p>
<dl> 
<dt>[1]</dt> 
<dd>Change the working directory to the top level directory of the <i>CriTcl</i> checkout obtained by following the instructions of <i>How To Get The CriTcl Sources</i>.</dd> 
<dt>[2]</dt> 
<dd>Verify that the file &quot;<i>build.tcl</i>&quot; is marked executable. Make it executable if it is not.</dd> 
<dt>[3]</dt> 
<dd>Invoke</dd>
</dl> <pre> ./build.tcl install</pre> <dl> 
<dt>to</dt> 
<dd> <p><i>Attention</i> This command uses default locations for the placement of the <b>critcl</b> application, the various packages, and header files.</p> </dd> 
<dt>[4]</dt> 
<dd>Invoke</dd>
</dl> <pre> ./build.tcl dirs</pre> <dl> 
<dt>to</dt> 
<dd>performing the installation.</dd> 
<dt>[5]</dt> 
<dd>Use the options listed below to change the paths used for installation as desired. This is the same method as with <b>configure</b> based packages.</dd>
</dl> <dl> 
<dt><b>--prefix</b> <i>path</i></dt> 
<dd>Base path for non-package files.</dd> 
<dt><b>--include-dir</b> <i>path</i></dt> 
<dd>Destination path for header files.</dd> 
<dt><b>--exec-prefix</b> <i>path</i></dt> 
<dd>Base path for applications and packages.</dd> 
<dt><b>--bin-dir</b> <i>path</i></dt> 
<dd>Destination path for applications.</dd> 
<dt><b>--lib-dir</b> <i>path</i></dt> 
<dd>Destination path for packages.</dd>
<dd>These options are especially necessary in all environments not using the semi-standard &quot;<i>bin</i>&quot;, &quot;<i>lib</i>&quot;, &quot;<i>include</i>&quot; locations from <b>configure</b>. <p>As an example of such environments, Ubuntu (and possibly Debian) expect Tcl packages to be installed into the &quot;<i>/usr/share/tcltk</i>&quot; directory, therefore requiring the use of</p> </dd></dl> <pre>--lib-dir /usr/share/tcltk</pre> <dl> 
<dt>for</dt> 

</dl>
<p><i>Note</i> that this guide neither covers the details of the <b>install</b> method, nor does it cover any of the other methods available through the <b>build.tcl</b> tool of <i>CriTcl</i>. These can be found in the <i>CriTcl build.tcl Tool Reference</i>.</p> <h3>INSTALL ON WINDOWS</h3>
<p>This section offers instructions for installing <i>CriTcl</i> on a Windows (tm) host. <i>Note</i> that environments as provided by tools like <i>MinGW</i> [https://www.mingw-w64.org], <i>CygWin</i> [https://www.cygwin.com/], <i>Git For Windows</i> [https://gitforwindows.org], <i>WSL</i> [https://docs.microsoft.com/en-us/windows/wsl/faq], etc. are classed as Unix-like, and the instructions in section <b>Install On Unix</b> apply.</p>
<dl> 
<dt>[1]</dt> 
<dd>In a DOS box, change the working directory to the top level directory of the <i>CriTcl</i> checkout obtained by following the instructions of <i>How To Get The CriTcl Sources</i>.</dd> 
<dt>[2]</dt> 
<dd>In the same DOS box, invoke</dd>
</dl> <pre> tclsh.exe ./build.tcl install</pre> <dl> 
<dt>to</dt> 
<dd>the installation. <p><i>Attention</i> This command uses default locations for the placement of the <b>critcl</b> application, the various packages, and header files.</p> </dd> 
<dt>[3]</dt> 
<dd>Invoke</dd>
</dl> <pre> tclsh.exe ./build.tcl dirs</pre> <dl> 
<dt>to</dt> 
<dd>actually performing the installation.</dd> 
<dt>[4]</dt> 
<dd>Use the options listed below to change the paths used for installation as desired. This is the same method as with <b>configure</b> based packages.</dd>
</dl> <dl> 
<dt><b>--prefix</b> <i>path</i></dt> 
<dd>Base path for non-package files.</dd> 
<dt><b>--include-dir</b> <i>path</i></dt> 
<dd>Destination path for header files.</dd> 
<dt><b>--exec-prefix</b> <i>path</i></dt> 
<dd>Base path for applications and packages.</dd> 
<dt><b>--bin-dir</b> <i>path</i></dt> 
<dd>Destination path for applications.</dd> 
<dt><b>--lib-dir</b> <i>path</i></dt> 
<dd>Destination path for packages.</dd>
</dl> <p><i>Attention!</i> The current installer does not put an extension on the <b>critcl</b> application. This forces users to either explicitly choose the <b>tclsh</b> to run the application, or manually rename the installed file to &quot;<i>critcl.tcl</i>&quot;. The latter assumes that an association for &quot;<i>.tcl</i>&quot; is available, to either <b>tclsh</b>, or <b>wish</b>.</p>
<p><i>Note</i> that this guide neither covers the details of the <b>install</b> method, nor does it cover any of the other methods available through the <b>build.tcl</b> tool of <i>CriTcl</i>. These can be found in the <i>CriTcl build.tcl Tool Reference</i>.</p> <h2>TEST THE INSTALLATION</h2>
<p>Installing <i>CriTcl</i> contains an implicit test of its functionality.</p>
<p>One of its operation modes uses the MD5 hash internally to generate unique ids for sources, as a means of detecting changes. To make generation of such hashes fast a <i>CriTcl</i>-based package for MD5 is installed as part of the main installation process.</p>
<p>In other words, after installing the core packages of <i>CriTcl</i> this partial installation is used to build the rest.</p>
<p>This is possible because building a package from <i>CriTcl</i>-based sources is the operation mode not using MD5, therefore there is no circular dependency.</p>
<p>For our purposes this however is also a self-test of the system, verifying that the core of <i>CriTcl</i> works, as well as the C compiler.</p>
<p>For additional testing simply move on to section <b>The First Package</b> of the guide on <i>How To Use CriTcl</i>.</p> <h2>AUTHORS</h2>
<p>Jean Claude Wippler, Steve Landers, Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report them at <i>https://github.com/andreas-kupries/critcl/issues</i>. Ideas for enhancements you may have for either package, application, and/or the documentation are also very welcome and should be reported at <i>https://github.com/andreas-kupries/critcl/issues</i> as well.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, calling C code from Tcl, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jean-Claude Wippler
Copyright (c) Steve Landers
Copyright (c) 2011-2024 Andreas Kupries
</pre>
