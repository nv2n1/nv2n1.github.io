---
title: "library-combo(7)"
name: "library-combo"
section: "7"
letter: "l"
url: "/docs/linux/man/7-library-combo/"
description: "library-combo – GNUstep Make support for cross-compilation."
---

<p>library-combo – GNUstep Make support for cross-compilation.</p> <h2>DESCRIPTION</h2>
<p>This manual page is about cross-compilation and fat binaries. Fat binaries are packages that you can supply which contain more the one binary of your program (e.g. your application). So you can support multiple platforms with a single package.</p>
<p>To support this your system has to be built in a non-flattened way. Meaning that during the installation of <i>gnustep-make</i> you should have selected <b>--disable-flattened</b> and the types of library combinations you want to support, through the <b>--with-library-combo</b> option. With library combinations we mean the Objective-C runtime, the Foundation library and the Application library. For more details about this see the LIBRARY-COMBO section.</p>
<p>If you installed your <b>GNUstep</b> system in a non-flattened way all system dependent binaries are installed in subdirectories with <i>cpu/os/library-combo</i> information. That means for instance that the <i>gnustep-base</i> library will be installed in <i>Library/Libraries/ix86/linux/gnu-gnu-gnu/</i> when you are on an Intel x86 system, running linux with the <small>GNU</small> runtime for Objective-C and you installed <b>GNUstep</b>.</p>
<p>For each and every library-combo that you want to support you should create the environment through <i>gnustep-make</i>, because it installs a different <i>config.make</i> to support its own <b>CC</b>, <b>OPTFLAGS</b>, etc. flags.</p> <h3>LIBRARY-COMBO</h3>
<p>An important issue is to let to a package the ability to deal with various libraries and configurations available now:</p>
<dl> 
<dt><b>Objective-C runtimes</b></dt> 
<dd>In the Objective-C world there are three major runtimes: the GNUstep runtime, the Apple runtime and the <small>GNU</small> runtime. They are different in several respects and a program or library that works at the runtime level should be aware of them.</dd> 
<dt><b>Foundation libraries</b></dt> 
<dd>There are different Foundation libraries an application or tool can be written on top of: gnustep-base, libFoundation and Apple Cocoa system.</dd> 
<dt><b>Graphical interfaces</b></dt> 
<dd>Until now three libraries provide or try to provide OpenStep compliant systems: the AppKit from NeXT, gnustep-gui and Cocoa from Apple.</dd>
</dl>
<p>If a program wants to work with all the possible combinations it will have to provide different binaries for each combination because it's not possible to have a tool compiled for NeXT Foundation that runs with gnustep-base or vice-versa. To summarize, a program can be compiled for these combinations:</p>
<dl> 
<dt><b>Objective-C runtime</b></dt> 
<dd>ng (for GNUstep Next Generation with nonfragile API and ARC support etc), gnu (for <small>GNU</small> , or for GNUstep without latest language features), apple (for Apple), nx (for NeXT)</dd> 
<dt><b>Foundation library</b></dt> 
<dd>gnu (for gnustep-base), fd (for libFoundation), apple (for Apple Cocoa), nx (for NeXT Foundation)</dd> 
<dt><b>GUI library</b></dt> 
<dd>gnu (for gnustep-gui), apple (for Apple Cocoa), nx (for NeXT GUI)</dd>
</dl>
<p>We'll denote the fact that an application was compiled for a certain combination of the above values by using the abbreviations of the different subsystems and placing dashes between them. For example an application compiled for NeXT Foundation using NeXT AppKit will have the compile attribute nx-nx-nx. An application compiled for Apple Cocoa with the <small>GNU</small> compiler for Objective-C gnu-apple-apple and another one compiled for <i>gnustep-base</i> using <i>gnustep-gui</i> under Unix will be denoted by gnu-gnu-gnu. Here is a list of some of the possible combinations:</p>

<p><br/> Runtime	Foundation	GUI</p><p><br/> nx		 nx		nx</p><p><br/> nx		 fd		gnu</p><p><br/> gnu		 gnu		gnu</p><p><br/> ng		 gnu		gnu</p><p><br/> gnu		 fd		gnu</p><p><br/> apple		 apple		apple</p><p><br/> apple		 gnu		gnu</p> <p>Note that one can choose his/her own packages to build; it is not required to have all the packages installed on the system. Not having all of them installed limits only the ability to build and distribute binaries for those missing combinations.</p>
 <h3>DIRECTORY STRUCTURE</h3>
<p>For cross-compilation in a non-flattened directory structure is recommended, so that you can store on the same directory structure binaries for different machines. The standard <b>GNUstep</b> filesystem layout is normally used when a non-flattened directory structure is being used; this is obtained with the <b>--with-layout=</b><i>gnustep</i> option when configuring <i>gnustep-make</i>. The entire <b>GNUstep</b> installation is then created inside <i>/usr/GNUstep</i> (or another directory if you use the <b>--prefix=...</b> option when configuring <i>gnustep-make</i>). Directories that contain binaries (such as the <i>Libraries</i> directory) inside <i>/usr/GNUstep</i> are then set up to support fat binaries as follows:</p>

<p>Libraries/</p><p><br/> ix86/</p><p><br/> linux-gnu/</p><p><br/> gnu-gnu-gnu/</p><p>libgnustep-base.so</p><p>libgnustep-gui.so</p><p><br/> gnu-fd-gnu/</p><p>libFoundation.so</p><p>libgnustep-gui.so</p><p>To allow the right libraries to be found, you need to source <i>GNUstep.sh</i> before using <b>GNUstep</b>, and you need to start up your application by using <b>openapp</b>, which will locate the right binary for your library combo.</p> <h3>BUILDING FOR A LIBRARY-COMBO</h3>
<p>The makefile package will allow the user to choose between different library combinations. To specify a combination you want to compile for just type:</p>

<p><br/> $ make library_combo=library-combo</p><p>For instance if you want to choose to compile using the GNUstep's Foundation implementation and use the GNUstep GUI library on a GNU/Linux machine you can do like this:</p>

<p><br/> $ make library_combo=gnu-gnu-gnu</p><p>If your project requires running configure before compiling there are two issues you have to keep in mind. 'configure' is used to determine the existence of particular header files and/or of some specific functionality in the system header files. This thing is usually done by creating a config.h file which contains a couple of defines like HAVE_... which say if the checked functionality is present or not.</p>
<p>Another usage of configure is to determine some specific libraries to link against to and/or some specific tools. A typical <b>GNUstep</b> program is not required to check for additional libraries because this step is done by the time the makefile package is installed. If the project still needs to check for additional libraries and/or tools, the recommended way is to output a <i>config.mak</i> file which is included by the main <i>GNUmakefile</i>, instead of using <i>Makefile.in</i> files which are modified by <i>configure</i>. The reason for not doing this is to avoid having the makefiles contain target dependencies like above, this way keeping only one makefile instead of several for each target machine.</p>
<p>The makefile package is written for <small>GNU</small> make because it provides some very powerful features that save time both in writing the package but also at runtime, when you compile a project.</p>
 <h3>BUILDING FOR AN ARCHITECTURE</h3>
<p>In order to build a project for multiple architectures you'll need the development environment for the target machine installed on your machine. This includes a cross-compiler together with all the additional tools like the assembler and linker, the target header files and all the libraries you need.</p>
<p>The <b>GNUstep</b> makefile package should be able to compile and link an application for another machine just by typing</p>

<p><br/> $ make target=target-triplet</p><p>where target-triplet is the canonical system name as reported by <i>config.guess</i>.</p>
 <h3>USING A LIBRARY-COMBO</h3>
<p>When you use library-combos, you must always source <i>GNUstep.sh</i>. That allows you to switch library paths on the fly. If you want to switch to a different library-combo in your shell, and if you are using <b>bash</b>, it's common to first source <i>GNUstep-reset.sh</i> to reset all shell variables, then to source <b>GNUstep.sh</b> again. Let's assume we use gnu-gnu-gnu as our current <b>LIBRARY_COMBO</b> and we want to switch to ng-gnu-gnu, then we would use:</p>

<p><br/> . /usr/GNUstep/System/Library/Makefiles/GNUstep-reset.sh</p><p><br/> export LIBRARY_COMBO=ng-gnu-gnu</p><p><br/> . /usr/GNUstep/System/Library/Makefiles/GNUstep.sh</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-debugapp/">debugapp</a>(1), <a href="/docs/linux/man/7-gnustep/">GNUstep</a>(7), <a href="/docs/linux/man/1-gnustep-config/">gnustep-config</a>(1), <a href="/docs/linux/man/1-openapp/">openapp</a>(1)</p>
 <h2>HISTORY</h2>
<p>Work on gnustep-make started in 1997 by Scott Christley &lt;scottc@net-community.com&gt;.</p>
<p>Version 2.0.0 of gnustep-make introduced many changes with previous releases, which was mainly the work of Nicola Pero &lt;nicola.pero@meta-innovation.com&gt;</p>
 <h2>AUTHORS</h2>
<p>This man-page was written by Dennis Leeuw &lt;dleeuw@made-it.com&gt; based on the DESIGN document from the gnustep-make source tree.</p>
 <h2>CREDITS</h2>
<p>The DESIGN document was written by Ovidiu Predescu.</p>
<p>This work could only be as is due to the notes and corrects from Nicola Pero &lt;nicola.pero@meta-innovation.com&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007 Free Software Foundation, Inc.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
