---
title: "overview(3)"
name: "overview"
section: "3"
letter: "o"
url: "/docs/linux/man/3-overview/"
description: "overview – Toolchain Overview"
---

<p>overview – Toolchain Overview</p> <h2>Introduction</h2>
<p>Welcome to the open source software development toolset for the Microchip (formerly Atmel) AVR!</p>

<p>There is not a single tool that provides everything needed to develop software for the AVR. It takes many tools working together. Collectively, the group of tools are called a toolset, or commonly a toolchain, as the tools are chained together to produce the final executable application for the AVR microcontroller.</p>

<p>The following sections provide an overview of all of these tools. You may be used to cross-compilers that provide everything with a GUI front-end, and not know what goes on &quot;underneath the hood&quot;. You may be coming from a desktop or server computer background and not used to embedded systems. Or you may be just learning about the most common software development toolchain available on Unix and Linux systems. Hopefully the following overview will be helpful in putting everything in perspective.</p> <h2>FSF and GNU</h2>
<p>According to its website, &quot;the Free Software Foundation (FSF), established in 1985, is dedicated to promoting computer users' rights to use, study, copy, modify, and redistribute computer programs. The FSF promotes the development and use of free software, particularly the GNU operating system, used widely in its GNU/Linux variant.&quot; The FSF remains the primary sponsor of the GNU project.</p>

<p>The GNU Project was launched in 1984 to develop a complete Unix-like operating system which is free software: the GNU system. GNU is a recursive acronym for &quot;GNU's Not Unix&quot;; it is pronounced guh-noo, approximately like canoe.</p>

<p>One of the main projects of the GNU system is the GNU Compiler Collection, or GCC, and its sister project, GNU Binutils. These two open source projects provide a foundation for a software development toolchain. Note that these projects were designed to originally run on Unix-like systems.</p> <h2>GCC</h2>
<p>GCC stands for GNU Compiler Collection. GCC is highly flexible compiler system. It has different compiler front-ends for different languages. It has many back-ends that generate assembly code for many different processors and host operating systems. All share a common &quot;middle-end&quot;, containing the generic parts of the compiler, including a lot of optimizations.</p>

<p>In GCC, a <i>host</i> system is the system (processor/OS) that the compiler runs on. A <i>target</i> system is the system that the compiler compiles code for. And, a <i>build</i> system is the system that the compiler is built (from source code) on. If a compiler has the same system for <i>host</i> and for <i>target</i>, it is known as a <i>native</i> compiler. If a compiler has different systems for <i>host</i> and <i>target</i>, it is known as a cross-compiler. (And if all three, <i>build</i>, <i>host</i>, and <i>target</i> systems are different, it is known as a Canadian cross compiler, but we won't discuss that here.) When GCC is built to execute on a <i>host</i> system such as FreeBSD, Linux, or Windows, and it is built to generate code for the AVR microcontroller <i>target</i>, then it is a cross compiler, and this version of GCC is commonly known as &quot;AVR GCC&quot;. In documentation, or discussion, AVR GCC is used when referring to GCC targeting specifically the AVR, or something that is AVR specific about GCC. The term &quot;GCC&quot; is usually used to refer to something generic about GCC, or about GCC as a whole.</p>

<p>GCC is different from most other compilers. GCC focuses on translating a high-level language to the target assembly only. AVR GCC has three available compilers for the AVR: C language, C++, and Ada. The compiler itself does not assemble or link the final code.</p>

<p>GCC is also known as a &quot;driver&quot; program, in that it knows about, and drives other programs seamlessly to create the final output. The assembler, and the linker are part of another open source project called GNU Binutils. GCC knows how to drive the GNU assembler (gas) to assemble the output of the compiler. GCC knows how to drive the GNU linker (ld) to link all of the object modules into a final executable.</p>

<p>The two projects, GCC and Binutils, are very much interrelated and many of the same volunteers work on both open source projects.</p>

<p>When GCC is built for the AVR target, the actual program names are prefixed with &quot;avr-&quot;. So the actual executable name for AVR GCC is: avr-gcc. The name &quot;avr-gcc&quot; is used in documentation and discussion when referring to the program itself and not just the whole AVR GCC system.</p>

<p>See the GCC Web Site and GCC User Manual for more information about GCC.</p> <h2>GNU Binutils</h2>
<p>The name GNU Binutils stands for &quot;Binary Utilities&quot;. It contains the GNU assembler (gas), and the GNU linker (ld), but also contains many other utilities that work with binary files that are created as part of the software development toolchain.</p>

<p>Again, when these tools are built for the AVR target, the actual program names are prefixed with &quot;avr-&quot;. For example, the assembler program name, for a native assembler is &quot;as&quot; (even though in documentation the GNU assembler is commonly referred to as &quot;gas&quot;). But when built for an AVR target, it becomes &quot;avr-as&quot;. Below is a list of the programs that are included in Binutils:</p>

<p><b>avr-as</b></p>
<p>The Assembler.</p>
<p><b>avr-ld</b></p>
<p>The Linker.</p>
<p><b>avr-ar</b></p>
<p>Create, modify, and extract from libraries (archives).</p>
<p><b>avr-ranlib</b></p>
<p>Generate index to library (archive) contents.</p>
<p><b>avr-objcopy</b></p>
<p>Copy and translate object files to different formats.</p>
<p><b>avr-objdump</b></p>
<p>Display information from object files including disassembly.</p>
<p><b>avr-size</b></p>
<p>List section sizes and total size.</p>
<p><b>avr-nm</b></p>
<p>List symbols from object files.</p>
<p><b>avr-strings</b></p>
<p>List printable strings from files.</p>
<p><b>avr-strip</b></p>
<p>Discard symbols from files.</p>
<p><b>avr-readelf</b></p>
<p>Display the contents of ELF format files.</p>
<p><b>avr-addr2line</b></p>
<p>Convert addresses to file and line.</p>
<p><b>avr-c++filt</b></p>
<p>Filter to demangle encoded C++ symbols.</p> <h2>AVR-LibC</h2>
<p>GCC and Binutils provides a lot of the tools to develop software, but there is one critical component that they do not provide: a Standard C Library.</p>

<p>There are different open source projects that provide a Standard C Library depending upon your system time, whether for a native compiler (GNU Libc), for some other embedded system (Newlib), or for some versions of Linux (uCLibc). The open source AVR toolchain has its own Standard C Library project: AVR-LibC.</p>

<p>AVR-LibC provides many of the same functions found in a regular Standard C Library and many additional library functions that is specific to an AVR. Some of the Standard C Library functions that are commonly used on a PC environment have limitations or additional issues that a user needs to be aware of when used on an embedded system.</p>

<p>AVR-LibC also contains the most documentation about the whole AVR toolchain.</p> <h2>Building Software</h2>
<p>Even though GCC, Binutils, and AVR-LibC are the core projects that are used to build software for the AVR, there is another piece of software that ties it all together: Make. GNU Make is a program that makes things, and mainly software. Make interprets and executes a Makefile that is written for a project. A Makefile contains dependency rules, showing which output files are dependent upon which input files, and instructions on how to build output files from input files.</p>

<p>Some distributions of the toolchains, and other AVR tools such as MFile, contain a Makefile template written for the AVR toolchain and AVR applications that you can copy and modify for your application.</p>

<p>See the GNU Make User Manual for more information.</p> <h2>AVRDUDE</h2>
<p>After creating your software, you'll want to program your device. You can do this by using the program AVRDUDE which can interface with various hardware devices to program your processor.</p>

<p>AVRDUDE is a very flexible package. All the information about AVR processors and various hardware programmers is stored in a text database. This database can be modified by any user to add new hardware or to add an AVR processor if it is not already listed.</p> <h2>GDB / Insight / DDD</h2>
<p>The GNU Debugger (GDB) is a command-line debugger that can be used with the rest of the AVR toolchain. Insight is GDB plus a GUI written in Tcl/Tk. Both GDB and Insight are configured for the AVR and the main executables are prefixed with the target name: avr-gdb, and avr-insight. There is also a &quot;text mode&quot; GUI for GDB: avr-gdbtui. DDD (Data Display Debugger) is another popular GUI front end to GDB, available on Unix and Linux systems.</p> <h2>AVaRICE</h2>
<p>AVaRICE is a back-end program to AVR GDB and interfaces to the AVR JTAG In-Circuit Emulator (ICE), to provide emulation capabilities.</p> <h2>SimulAVR</h2>
<p>SimulAVR is an AVR simulator used as a back-end with AVR GDB.</p> <h2>Utilities</h2>
<p>There are also other optional utilities available that may be useful to add to your toolset.</p>

<p>SRecord is a collection of powerful tools for manipulating EPROM load files. It reads and writes numerous EPROM file formats, and can perform many different manipulations.</p>

<p>MFile is a simple Makefile generator is meant as an aid to quickly customize a Makefile to use for your AVR application.</p> <h2>Toolchain Distributions (Distros)</h2>
<p>All of the various open source projects that comprise the entire toolchain are normally distributed as source code. It is left up to the user to build the tool application from its source code. This can be a very daunting task to any potential user of these tools.</p>

<p>Luckily there are people who help out in this area. Volunteers take the time to build the application from source code on particular host platforms and sometimes packaging the tools for convenient installation by the end user. These packages contain the binary executables of the tools, pre-made and ready to use. These packages are known as &quot;distributions&quot; of the AVR toolchain, or by a more shortened name, &quot;distros&quot;.</p>

<p>AVR toolchain distros are available on FreeBSD, Windows, Mac OS X, and certain flavors of Linux.</p> <h2>Open Source</h2>
<p>All of these tools, from the original source code in the multitude of projects, to the various distros, are put together by many, many volunteers. All of these projects could always use more help from other people who are willing to volunteer some of their time. There are many different ways to help, for people with varying skill levels, abilities, and available time.</p>

<p>You can help to answer questions in mailing lists such as the avr-gcc-list, or on forums at the AVR Freaks website. This helps many people new to the open source AVR tools.</p>

<p>If you think you found a bug in any of the tools, it is always a big help to submit a good bug report to the proper project. A good bug report always helps other volunteers to analyze the problem and to get it fixed for future versions of the software.</p>

<p>You can also help to fix bugs in various software projects, or to add desirable new features.</p>

<p>Volunteers are always welcome! :-)</p>
