---
title: "install_tools(3)"
name: "install_tools"
section: "3"
letter: "i"
url: "/docs/linux/man/3-install_tools/"
description: "install_tools – Building and Installing the GNU Tool Chain"
---

<p>install_tools – Building and Installing the GNU Tool Chain</p>

<p>This chapter shows how to build and install, from source code, a complete development environment for the AVR processors using the GNU toolset. There are two main sections, one for Linux, FreeBSD, and other Unix-like operating systems, and another section for Windows.</p>

<ul> <li><b>Required AVR Tools</b></li> <li><b>Optional AVR Tools</b></li> <li><b>Building and Installing under Linux, FreeBSD, and Others</b></li>
</ul>
<dl> 
<dt> •</dt> 
<dd><b>Preparations</b></dd> 
<dt> •</dt> 
<dd><b>Install Location</b></dd> 
<dt> •</dt> 
<dd><b>Directory Layout</b></dd> 
<dt> •</dt> 
<dd><b>GNU Binutils</b></dd> 
<dt> •</dt> 
<dd><b>GCC</b></dd> 
<dt> •</dt> 
<dd><b>AVR-LibC</b></dd> 
<dt> •</dt> 
<dd><b>AVRDUDE</b></dd> 
<dt> •</dt> 
<dd><b>SimulAVR</b></dd> 
<dt> •</dt> 
<dd><b>AVaRICE</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>Building and Installing under Windows</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd><b>Required Tools</b></dd> 
<dt> •</dt> 
<dd><b>Building</b></dd>
</dl>
<ul> <li><b>Canadian Cross Builds</b></li> <li><b>Using Git</b></li>
</ul> <h2>Required AVR Tools</h2>
<dl> 
<dt><b>GNU Binutils </b></dt> 
 
 
<dd>Project Home: https://sourceware.org/binutils <br/> Source Downloads: https://sourceware.org/pub/binutils/releases <br/> FTP: anonymous@ftp.gnu.org/gnu/binutils <br/> Git: git://sourceware.org/git/binutils-gdb.git <br/> GitHub Mirror: https://github.com/bminor/binutils-gdb <br/> <b>Installation</b>  </dd> 
<dt><b>GCC </b></dt> 
 
 
<dd>Project Home https://gcc.gnu.org <br/> Mirrors Site: https://gcc.gnu.org/mirrors.html <br/> FTP: anonymous@ftp.gnu.org/gnu/gcc <br/> Git: git://gcc.gnu.org/git/gcc.git <br/> GitHub Mirror: https://github.com/gcc-mirror/gcc <br/> Installation: https://gcc.gnu.org/install <br/> <b>Installation</b>  </dd> 
<dt><b>AVR-LibC </b></dt> 
 
 
<dd>Project Home: http://savannah.gnu.org/projects/avr-libc <br/> Source Downloads: https://download-mirror.savannah.gnu.org/releases/avr-libc <br/> Git: https://github.com/avrdudes/avr-libc.git <br/> GitHub: https://github.com/avrdudes/avr-libc <br/> <b>Installation</b>  </dd>
</dl> <h2>Optional AVR Tools</h2>
<p>You can develop programs for AVR devices without the following tools. They may or may not be of use for you.</p>

<dl> 
<dt><b>AVRDUDE </b></dt> 
 
 
<dd>Project Home: http://savannah.nongnu.org/projects/avrdude <br/> Git: https://github.com/avrdudes/avrdude.git <br/> GitHub: https://github.com/avrdudes/avrdude <br/> <b>Installation</b> <br/> <b>Usage Notes</b>  </dd> 
<dt><b>GDB </b></dt> 
 
 
<dd>The GNU Debugger GDB is hosted together with GNU Binutils. When you don't want or need GDB, you can configure Binutils with --disable-gdb.  </dd> 
<dt><b>SimulAVR </b></dt> 
 
 
<dd>http://savannah.gnu.org/projects/simulavr <br/> <b>Installation</b>  </dd> 
<dt><b>AVaRICE </b></dt> 
 
 
<dd>GitHub: https://github.com/avrdudes/avarice <br/> <b>Installation</b>   </dd>
</dl> <h2>Building and Installing under Linux, FreeBSD, and Others</h2>
<p>The default behaviour for most of these tools is to install every thing under the /usr/local directory. In order to keep the AVR tools separate from the base system, it is usually better to install everything into /usr/local/avr. If the /usr/local/avr directory does not exist, you should create it before trying to install anything. You will need root access to install there. If you don't have or want root access to the system, you can alternatively install in your home directory, for example, in $HOME/local/avr. Where you install is a completely arbitrary decision, but should be consistent for all the tools.</p>

<p><b>Warning</b></p>
<p>If you have CC set to anything other than avr-gcc in your environment, this will cause the configure script to fail. It is best to not have CC set at all.</p>
<p><b>Note</b></p>
<p>It is usually the best to use the latest released version of each of the tools.</p> <h3>Preparations</h3> <h3>Install Location</h3>
<p>You specify the installation directory by using the --prefix=dir option with the configure script. It is important to install all the AVR tools in the same directory or some of the tools will not work correctly. To ensure consistency and simplify the discussion, we will use $PREFIX to refer to whatever directory you wish to install in. You can set this as an environment variable if you wish as such (using a Bourne-like shell):</p>

<pre>$ PREFIX=$HOME/local/avr
$ export PREFIX
</pre>
<p><b>Note</b></p>
<p>Be sure that you have your PATH environment variable set to search the directory you install everything in <i>before</i> you start installing anything. For example, if you use --prefix=$PREFIX, you must have $PREFIX/bin in your exported PATH. As such:</p>

<pre>$ PATH=$PATH:$PREFIX/bin
$ export PATH</pre> <h3>Directory Layout</h3>
<p>The instructions below build Binutils, GCC and AVR-LibC <i>outside</i> of the source tree, because:</p>

<ul> <li>When something goes wrong, you can just remove the build directory and start all over again with a fresh build folder.</li> <li>You may want to build the tools with different configure options, e.g. build the tools for a Linux host and then build a <b>Canadian cross</b> to run on a Windows host.</li> <li>GCC does not support configuring anywhere in the source tree, so we'll have to use a separate build folder outside the source tree, anyway.</li>
</ul>
<p>The instructions below assume that you have set up a directory tree like</p>

<pre>+--source
+--build
</pre>
<p> <br/> in some place where you have write access, like in your home directory.</p>

<p>After successful downloads and builds, the tree will be something like:</p>

<pre>+--source
|   +--gcc-&lt;version&gt;
|   +--binutils-&lt;version&gt;
|   +--avr-libc-&lt;version&gt;
+-- build
    +--gcc-&lt;version&gt;-avr
    +--binutils-&lt;version&gt;-avr
    +--avr-libc-&lt;version&gt;
</pre> <h3>GNU Binutils for the AVR target</h3>
<p>The <b>Binutils</b> package provides all the low-level utilities needed in building and manipulating object files. Once installed, your environment will have an AVR assembler (<b>avr-as</b><b>), linker (</b><b>avr-ld</b><b>), and librarian (</b>avr-ar<b> and </b>avr-ranlib<b>). In addition, you get tools which extract data from object files (</b>avr-objcopy<b>), dissassemble object file information (</b>avr-objdump<b>), and strip information from object files (</b>avr-strip<b>). Before we can build the C compiler, these tools need to be in place.</b></p>

<p>Download and unpack the source files:</p>

<pre>$ # in ./source
$ tar xfj binutils-&lt;version&gt;.tar.bz2</pre>
<p>Replace &lt;version&gt; with the version of the package you downloaded.</p>

<p>If you obtained a gzip compressed file (.tar.gz or .tgz), use gunzip instead of bunzip2, or tar xfz <i>file</i>.tar.gz<i>.</i></p>

<p>The next step is to configure and build the tools. This is done by supplying arguments to the configure script that enable the AVR-specific options. When you also want GDB, just drop --disable-gdb.</p>

<pre>$ # in ./build
$ mkdir binutils-&lt;version&gt;-avr
$ cd binutils-&lt;version&gt;-avr
$ ../../source/binutils-&lt;version&gt;/configure --prefix=$PREFIX --target=avr \
    --disable-nls --disable-sim --disable-gdb --disable-werror</pre>
<p>When configure is run, it generates a lot of messages while it determines what is available on your operating system. When it finishes, it will have created several Makefiles that are custom tailored to your platform and that are run with the make command.</p>

<pre>$ make</pre>
<p><b>Note</b></p>
<p>BSD users should note that the project's Makefile uses GNU make syntax. This means FreeBSD users may need to build the tools by using gmake.</p>
<p>If the tools compiled cleanly, you're ready to install them. If you specified a destination that isn't owned by your account, you'll need root access to install them. To install:</p>

<pre>$ make install</pre>
<p>You should now have the programs from Binutils installed into $PREFIX/bin. Don't forget to <b>set your PATH</b> environment variable before going to build avr-gcc. To check that the correct assembler is found, run</p>

<pre>$ avr-as --version
</pre>
<p> <br/> which should print the &lt;version&gt; of the used Binutils sources.</p> <h3>GCC for the AVR target</h3>
<p><b>Warning</b></p>
<p>You <b>must</b> install <b>avr-binutils</b> and make sure your <b>path is set</b> properly before installing avr-gcc.</p>
<p>Before we can configure the compiler, we have to prepare the sources. GCC depends on some external host libraries, namely GMP, MPFR, MPC and ISL. You can build and install the appropriate versions of the required prerequisites by hand and provide their location by means of --with-gmp= etc. Though in most situations it is easier to let GCC download and build these libraries as part of the configure and build process. All what's needed is an internet connection when running ./contrib/download_prerequisites:</p>

<pre>$ # in ./source
$ tar xfj gcc-&lt;version&gt;.tar.bz2
$ cd gcc-&lt;version&gt;
$ ./contrib/download_prerequisites
$ # in ./build
$ mkdir gcc-&lt;version&gt;-avr
$ cd gcc-&lt;version&gt;-avr
$ ../../source/gcc-&lt;version&gt;/configure --prefix=$PREFIX --target=avr --enable-languages=c,c++ \
    --disable-nls --disable-libssp --disable-libcc1 \
    --with-gnu-as --with-gnu-ld --with-dwarf2
$ make
$ make install # or make install-strip</pre>
<p>The GCC binaries may consume quite some disc space. In most cases, you don't need the debug information in the compiler proper, and installing with</p>

<pre>$ make install-strip
</pre>
<p> <br/> can save you some space.</p> <h3>AVR-LibC</h3>
<p><b>Warning</b></p>
<p>You <b>must</b> install <b>avr-binutils</b>, <b>avr-gcc</b> and make sure your <b>path is set</b> properly before installing AVR-LibC.</p>
<p><b>Note</b></p>
<p>If you have obtained the latest AVR-LibC from <b>git</b>, you will have to run the ./bootstrap script before using either of the build methods described below.</p>
<p>To build and install AVR-LibC:</p>

<pre>$ # in ./source
$ tar xfz avr-libc-&lt;version&gt;.tar.gz
$ # in ./build
$ mkdir avr-libc-&lt;version&gt;
$ cd avr-libc-&lt;version&gt;
$ ../../source/avr-libc-&lt;version&gt;/configure --prefix=$PREFIX \
    --build=x86_64-pc-linux-gnu --host=avr
$ make
$ make install</pre>
<p>Where the --build platform can be guessed by running</p>

<pre>$ ./source/avr-libc-&lt;version&gt;/config.guess
</pre> <h3>AVRDUDE</h3>
<p><b>Note</b></p>
<p>It has been ported to windows (via MinGW or cygwin), Linux and Solaris. Other Unix systems should be trivial to port to.</p>
<p><b>avrdude</b><b> is part of the FreeBSD ports system. To install it, simply do the following:</b></p>

<pre># cd /usr/ports/devel/avrdude
# make install</pre>
<p><b>Note</b></p>
<p>Installation into the default location usually requires root permissions. However, running the program only requires access permissions to the appropriate ppi(4) device.</p>
<p>Building and installing on other systems should use the configure system, as such:</p>

<pre>$ gunzip -c avrdude-&lt;version&gt;.tar.gz | tar xf -
$ cd avrdude-&lt;version&gt;
$ mkdir obj-avr
$ cd obj-avr
$ ../configure --prefix=$PREFIX
$ make
$ make install</pre> <h3>SimulAVR</h3>
<p>SimulAVR also uses the configure system, so to build and install:</p>

<pre>$ gunzip -c simulavr-&lt;version&gt;.tar.gz | tar xf -
$ cd simulavr-&lt;version&gt;
$ mkdir obj-avr
$ cd obj-avr
$ ../configure --prefix=$PREFIX
$ make
$ make install</pre>
<p><b>Note</b></p>
<p>You might want to have already installed <b>avr-binutils</b>, <b>avr-gcc</b> and <b>AVR-LibC</b> if you want to have the test programs built in the simulavr source.</p> <h3>AVaRICE</h3>
<p><b>Note</b></p>
<p>These install notes are not applicable to avarice-1.5 or older. You probably don't want to use anything that old anyways since there have been many improvements and bug fixes since the 1.5 release.</p>
<p>AVaRICE also uses the configure system, so to build and install:</p>

<pre>$ gunzip -c avarice-&lt;version&gt;.tar.gz | tar xf -
$ cd avarice-&lt;version&gt;
$ mkdir obj-avr
$ cd obj-avr
$ ../configure --prefix=$PREFIX
$ make
$ make install</pre>
<p><b>Note</b></p>
<p>AVaRICE uses the BFD library for accessing various binary file formats. You may need to tell the configure script where to find the lib and headers for the link to work. This is usually done by invoking the configure script like this (Replace &lt;hdr_path&gt; with the path to the bfd.h file on your system. Replace &lt;lib_path&gt; with the path to libbfd.a on your system.):</p>

<pre>$ CPPFLAGS=-I&lt;hdr_path&gt; LDFLAGS=-L&lt;lib_path&gt; ../configure --prefix=$PREFIX</pre> <h2>Building and Installing under Windows</h2>
<p>Building and installing the toolchain under Windows requires more effort because all of the tools required for building, and the programs themselves, are mainly designed for running under a POSIX environment such as Unix and Linux. Windows does not natively provide such an environment.</p>

<p>There are two projects available that provide such an environment, Cygwin and MinGW. There are advantages and disadvantages to both. Cygwin provides a very complete POSIX environment that allows one to build many Linux based tools from source with very little or no source modifications. However, POSIX functionality is provided in the form of a DLL that is linked to the application. This DLL has to be redistributed with your application and there are issues if the Cygwin DLL already exists on the installation system and different versions of the DLL. On the other hand, MinGW can compile code as native Win32 applications. However, this means that programs designed for Unix and Linux (i.e. that use POSIX functionality) will not compile as MinGW does not provide that POSIX layer for you. Therefore most programs that compile on both types of host systems, usually must provide some sort of abstraction layer to allow an application to be built cross-platform.</p>

<p>MinGW does provide somewhat of a POSIX environment, called MSYS, that allows you to build Unix and Linux applications as they would normally do, with a configure step and a make step. Cygwin also provides such an environment. This means that building the AVR toolchain is very similar to how it is built in Linux, described above. The main differences are in what the PATH environment variable gets set to, pathname differences, and the tools that are required to build the projects under Windows. We'll take a look at the tools next.</p> <h3>Tools Required for Building the Toolchain for Windows</h3>
<p>These are the tools that are currently used to build an AVR tool chain. This list may change, either the version of the tools, or the tools themselves, as improvements are made.</p>

<dl> 
<dt><b>MinGW </b></dt> 
 
 
<dd>Download the MinGW Automated Installer, 2013-10-04 (or later) https://sourceforge.net/projects/mingw/files</dd> 
<dt> •</dt> 
<dd>Run mingw-get-setup.exe</dd> 
<dt> •</dt> 
<dd>In the installation wizard, keep the default values and press the &quot;Next&quot; button for all installer pages except for the pages explicitly listed below.</dd> 
<dt> •</dt> 
<dd>In the installer page &quot;Repository Catalogues&quot;, select the &quot;Download latest repository catalogues&quot; radio button, and press the &quot;Next&quot; button</dd> 
<dt> •</dt> 
<dd>In the installer page &quot;License Agreement&quot;, select the &quot;I accept the agreement&quot; radio button, and press the &quot;Next&quot; button</dd> 
<dt> •</dt> 
<dd>In the installer page &quot;Select Components&quot;, be sure to select these items:</dd> 
<dt> •</dt> 
<dd>C compiler (default checked)</dd> 
<dt> •</dt> 
<dd>C++ compiler</dd> 
<dt> •</dt> 
<dd>Ada compiler</dd> 
<dt> •</dt> 
<dd>MinGW Developer Toolkit (which includes &quot;MSYS Basic System&quot;).</dd> 
<dt> •</dt> 
<dd>Install.</dd> 
<dt><b>Install Cygwin </b></dt> 
 
 
<dd>Install everything, all users, UNIX line endings. This will take a <i>long</i> time. A fat internet pipe is highly recommended. It is also recommended that you download all to a directory first, and then install from that directory to your machine.  </dd>
</dl>
<p><b>Note</b></p>
<p>GMP, MPFR, MPC and ISL are required to build GCC. By far the easiest way to use them is by letting GCC download the sources locally by means of running the ./contrib/download_prewrequisites script from the GCC top source. GCC will configure and build these libs during configure and make.</p>
<p>Doxygen is required to build AVR-LibC documentation.</p>
<dl> 
<dt>•</dt> 
<dd><b>Install Doxygen</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Version 1.7.2</dd> 
<dt> •</dt> 
<dd>https://www.doxygen.nl</dd> 
<dt> •</dt> 
<dd>Download and install.</dd>
</dl>
<p>NetPBM is required to build graphics in the AVR-LibC documentation.</p>
<dl> 
<dt>•</dt> 
<dd><b>Install NetPBM</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Version 10.27.0</dd> 
<dt> •</dt> 
<dd>From the GNUWin32 project: http://gnuwin32.sourceforge.net/packages.html</dd> 
<dt> •</dt> 
<dd>Download and install.</dd>
</dl>
<p>fig2dev is required to build graphics in the AVR-LibC documentation.</p>
<dl> 
<dt>•</dt> 
<dd><b>Install fig2dev</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Version 3.2 patchlevel 5c</dd> 
<dt> •</dt> 
<dd>From WinFig 4.62: http://winfig.com/downloads</dd> 
<dt> •</dt> 
<dd>Download the zip file version of WinFig</dd> 
<dt> •</dt> 
<dd>Unzip the download file and install fig2dev.exe in a location of your choice, somewhere in the PATH.</dd> 
<dt> •</dt> 
<dd>You may have to unzip and install related DLL files for fig2dev. In the version above, you have to install QtCore4.dll and QtGui4.dll.</dd>
</dl>
<p>MikTeX is required to build various documentation.</p>
<dl> 
<dt>•</dt> 
<dd><b>Install MiKTeX</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Version 2.9</dd> 
<dt> •</dt> 
<dd>https://miktex.org</dd> 
<dt> •</dt> 
<dd>Download and install.</dd>
</dl>
<p>Ghostscript is required to build various documentation.</p>
<dl> 
<dt>•</dt> 
<dd><b>Install Ghostscript</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Version 9.00</dd> 
<dt> •</dt> 
<dd>https://www.ghostscript.com</dd> 
<dt> •</dt> 
<dd>Download and install.</dd> 
<dt> •</dt> 
<dd>In the \bin subdirectory of the installaion, copy gswin32c.exe to gs.exe.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Set the TEMP and TMP environment variables to <b></b>c:\\temp<b></b> or to the short filename version. This helps to avoid NTVDM errors during building.</dd>
</dl> <h3>Building the Toolchain for Windows</h3>
<p>All directories in the PATH environment variable should be specified using their short filename (8.3) version. This will also help to avoid NTVDM errors during building. These short filenames can be specific to each machine.</p>

<p>Build the tools below in MinGW/MSYS.</p>

<dl> 
<dt>•</dt> 
<dd><b>Binutils</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Open source code package and patch as necessary.</dd> 
<dt> •</dt> 
<dd>Configure and build in a directory outside of the source code tree.</dd> 
<dt> •</dt> 
<dd>Set PATH, in order:</dd> 
<dt> •</dt> 
<dd>&lt;MikTex executables&gt;</dd> 
<dt> •</dt> 
<dd>&lt;ghostscript executables&gt;</dd> 
<dt> •</dt> 
<dd>/usr/local/bin</dd> 
<dt> •</dt> 
<dd>/usr/bin</dd> 
<dt> •</dt> 
<dd>/bin</dd> 
<dt> •</dt> 
<dd>/mingw/bin</dd> 
<dt> •</dt> 
<dd>c:/cygwin/bin</dd> 
<dt> •</dt> 
<dd>&lt;install directory&gt;/bin</dd> 
<dt> •</dt> 
<dd>Configure</dd>
</dl>

<pre>CFLAGS=-D__USE_MINGW_ACCESS  \
../$archivedir/configure \
    --prefix=$installdir \
    --target=avr \
    --disable-nls \
    --enable-doc \
    --datadir=$installdir/doc/binutils \
    2&gt;&amp;1 | tee binutils-configure.log
</pre>
<dl> 
<dt> •</dt> 
<dd>Make</dd>
</dl>

<pre>make all html install install-html 2&gt;&amp;1 | tee binutils-make.log
</pre>
<dl> 
<dt> •</dt> 
<dd>Manually change documentation location.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>GCC</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Open source code pacakge and patch as necessary.</dd> 
<dt> •</dt> 
<dd>Configure and build in a directory outside of the source code tree.</dd> 
<dt> •</dt> 
<dd>Set PATH, in order:</dd> 
<dt> •</dt> 
<dd>&lt;MikTex executables&gt;</dd> 
<dt> •</dt> 
<dd>&lt;ghostscript executables&gt;</dd> 
<dt> •</dt> 
<dd>/usr/local/bin</dd> 
<dt> •</dt> 
<dd>/usr/bin</dd> 
<dt> •</dt> 
<dd>/bin</dd> 
<dt> •</dt> 
<dd>/mingw/bin</dd> 
<dt> •</dt> 
<dd>c:/cygwin/bin</dd> 
<dt> •</dt> 
<dd>&lt;install directory&gt;/bin</dd> 
<dt> •</dt> 
<dd>Configure</dd>
</dl>

<pre>LDFLAGS='-L /usr/local/lib -R /usr/local/lib' \
CFLAGS='-D__USE_MINGW_ACCESS'  \
../gcc-$version/configure \
    --prefix=$installdir \
    --target=$target \
    --enable-languages=c,c++ \
    --with-dwarf2 \
    --enable-doc \
    --with-docdir=$installdir/doc/$project \
    --disable-shared \
    --disable-libada \
    --disable-libssp \
    --disable-libcc1 \
    --disable-nls \
    2&gt;&amp;1 | tee $project-configure.log
</pre>
<dl> 
<dt> •</dt> 
<dd>Make</dd>
</dl>

<pre>make all html install 2&gt;&amp;1 | tee $package-make.log
</pre>
<dl> 
<dt>•</dt> 
<dd><b>AVR-LibC</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Open source code package.</dd> 
<dt> •</dt> 
<dd>Configure and build at the top of the source code tree.</dd> 
<dt> •</dt> 
<dd>Set PATH, in order:</dd> 
<dt> •</dt> 
<dd>/usr/local/bin</dd> 
<dt> •</dt> 
<dd>/mingw/bin</dd> 
<dt> •</dt> 
<dd>/bin</dd> 
<dt> •</dt> 
<dd>&lt;MikTex executables&gt;</dd> 
<dt> •</dt> 
<dd>&lt;install directory&gt;/bin</dd> 
<dt> •</dt> 
<dd>&lt;Doxygen executables&gt;</dd> 
<dt> •</dt> 
<dd>&lt;NetPBM executables&gt;</dd> 
<dt> •</dt> 
<dd>&lt;fig2dev executable&gt;</dd> 
<dt> •</dt> 
<dd>&lt;Ghostscript executables&gt;</dd> 
<dt> •</dt> 
<dd>c:/cygwin/bin</dd> 
<dt> •</dt> 
<dd>Configure</dd>
</dl>

<pre>./configure \
    --host=avr \
    --prefix=$installdir \
    --enable-doc \
    --disable-versioned-doc \
    --enable-html-doc \
    --enable-pdf-doc \
    --enable-man-doc \
    --mandir=$installdir/man \
    --datadir=$installdir \
    2&gt;&amp;1 | tee $package-configure.log
</pre>
<dl> 
<dt> •</dt> 
<dd>Make</dd>
</dl>

<pre>make all install 2&gt;&amp;1 | tee $package-make.log
</pre>
<dl> 
<dt> •</dt> 
<dd>Manually change location of man page documentation.</dd> 
<dt> •</dt> 
<dd>Move the examples to the top level of the install tree.</dd> 
<dt> •</dt> 
<dd>Convert line endings in examples to Windows line endings.</dd> 
<dt> •</dt> 
<dd>Convert line endings in header files to Windows line endings.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>AVRDUDE</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Open source code package.</dd> 
<dt> •</dt> 
<dd>Configure and build at the top of the source code tree.</dd> 
<dt> •</dt> 
<dd>Set PATH, in order:</dd> 
<dt> •</dt> 
<dd>&lt;MikTex executables&gt;</dd> 
<dt> •</dt> 
<dd>/usr/local/bin</dd> 
<dt> •</dt> 
<dd>/usr/bin</dd> 
<dt> •</dt> 
<dd>/bin</dd> 
<dt> •</dt> 
<dd>/mingw/bin</dd> 
<dt> •</dt> 
<dd>c:/cygwin/bin</dd> 
<dt> •</dt> 
<dd>&lt;install directory&gt;/bin</dd> 
<dt> •</dt> 
<dd>Set location of LibUSB headers and libraries</dd>
</dl>

<pre>export CPPFLAGS=&quot;-I../../libusb-win32-device-bin-$libusb_version/include&quot;
export CFLAGS=&quot;-I../../libusb-win32-device-bin-$libusb_version/include&quot;
export LDFLAGS=&quot;-L../../libusb-win32-device-bin-$libusb_version/lib/gcc&quot;
</pre>
<dl> 
<dt> •</dt> 
<dd>Configure</dd>
</dl>

<pre>./configure \
    --prefix=$installdir \
    --datadir=$installdir \
    --sysconfdir=$installdir/bin \
    --enable-doc \
    --disable-versioned-doc \
    2&gt;&amp;1 | tee $package-configure.log
</pre>
<dl> 
<dt> •</dt> 
<dd>Make</dd>
</dl>

<pre>make -k all install 2&gt;&amp;1 | tee $package-make.log
</pre>
<dl> 
<dt> •</dt> 
<dd>Convert line endings in avrdude config file to Windows line endings.</dd> 
<dt> •</dt> 
<dd>Delete backup copy of avrdude config file in install directory if exists.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>Insight/GDB</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Open source code pacakge and patch as necessary.</dd> 
<dt> •</dt> 
<dd>Configure and build in a directory outside of the source code tree.</dd> 
<dt> •</dt> 
<dd>Set PATH, in order:</dd> 
<dt> •</dt> 
<dd>&lt;MikTex executables&gt;</dd> 
<dt> •</dt> 
<dd>/usr/local/bin</dd> 
<dt> •</dt> 
<dd>/usr/bin</dd> 
<dt> •</dt> 
<dd>/bin</dd> 
<dt> •</dt> 
<dd>/mingw/bin</dd> 
<dt> •</dt> 
<dd>c:/cygwin/bin</dd> 
<dt> •</dt> 
<dd>&lt;install directory&gt;/bin</dd> 
<dt> •</dt> 
<dd>Configure</dd>
</dl>

<pre>CFLAGS=-D__USE_MINGW_ACCESS  \
LDFLAGS='-static' \
../$archivedir/configure \
    --prefix=$installdir \
    --target=avr \
     --with-gmp=/usr/local \
     --with-mpfr=/usr/local \
     --enable-doc \
     2&gt;&amp;1 | tee insight-configure.log
</pre>
<dl> 
<dt> •</dt> 
<dd>Make</dd>
</dl>

<pre>make all install 2&gt;&amp;1 | tee $package-make.log
</pre>
<dl> 
<dt>•</dt> 
<dd><b>SRecord</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Open source code package.</dd> 
<dt> •</dt> 
<dd>Configure and build at the top of the source code tree.</dd> 
<dt> •</dt> 
<dd>Set PATH, in order:</dd> 
<dt> •</dt> 
<dd>&lt;MikTex executables&gt;</dd> 
<dt> •</dt> 
<dd>/usr/local/bin</dd> 
<dt> •</dt> 
<dd>/usr/bin</dd> 
<dt> •</dt> 
<dd>/bin</dd> 
<dt> •</dt> 
<dd>/mingw/bin</dd> 
<dt> •</dt> 
<dd>c:/cygwin/bin</dd> 
<dt> •</dt> 
<dd>&lt;install directory&gt;/bin</dd> 
<dt> •</dt> 
<dd>Configure</dd>
</dl>

<pre>./configure \
    --prefix=$installdir \
    --infodir=$installdir/info \
    --mandir=$installdir/man \
    2&gt;&amp;1 | tee $package-configure.log
</pre>
<dl> 
<dt> •</dt> 
<dd>Make</dd>
</dl>

<pre>make all install 2&gt;&amp;1 | tee $package-make.log
</pre>
<p>Build the tools below in Cygwin.</p>

<dl> 
<dt>•</dt> 
<dd><b>AVaRICE</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Open source code package.</dd> 
<dt> •</dt> 
<dd>Configure and build in a directory outside of the source code tree.</dd> 
<dt> •</dt> 
<dd>Set PATH, in order:</dd> 
<dt> •</dt> 
<dd>&lt;MikTex executables&gt;</dd> 
<dt> •</dt> 
<dd>/usr/local/bin</dd> 
<dt> •</dt> 
<dd>/usr/bin</dd> 
<dt> •</dt> 
<dd>/bin</dd> 
<dt> •</dt> 
<dd>&lt;install directory&gt;/bin</dd> 
<dt> •</dt> 
<dd>Set location of LibUSB headers and libraries</dd>
</dl>

<pre>export CPPFLAGS=-I$startdir/libusb-win32-device-bin-$libusb_version/include
export CFLAGS=-I$startdir/libusb-win32-device-bin-$libusb_version/include
export LDFLAGS=&quot;-static -L$startdir/libusb-win32-device-bin-$libusb_version/lib/gcc &quot;
</pre>
<dl> 
<dt> •</dt> 
<dd>Configure</dd>
</dl>

<pre>../$archivedir/configure \
    --prefix=$installdir \
    --datadir=$installdir/doc \
    --mandir=$installdir/man \
    --infodir=$installdir/info \
    2&gt;&amp;1 | tee avarice-configure.log
</pre>
<dl> 
<dt> •</dt> 
<dd>Make</dd>
</dl>

<pre>make all install 2&gt;&amp;1 | tee avarice-make.log
</pre>
<dl> 
<dt>•</dt> 
<dd><b>SimulAVR</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>Open source code package.</dd> 
<dt> •</dt> 
<dd>Configure and build in a directory outside of the source code tree.</dd> 
<dt> •</dt> 
<dd>Set PATH, in order:</dd> 
<dt> •</dt> 
<dd>&lt;MikTex executables&gt;</dd> 
<dt> •</dt> 
<dd>/usr/local/bin</dd> 
<dt> •</dt> 
<dd>/usr/bin</dd> 
<dt> •</dt> 
<dd>/bin</dd> 
<dt> •</dt> 
<dd>&lt;install directory&gt;/bin</dd> 
<dt> •</dt> 
<dd>Configure</dd>
</dl>

<pre>export LDFLAGS=&quot;-static&quot;
../$archivedir/configure \
    --prefix=$installdir \
    --datadir=$installdir \
    --disable-tests \
    --disable-versioned-doc \
    2&gt;&amp;1 | tee simulavr-configure.log
</pre>
<dl> 
<dt> •</dt> 
<dd>Make</dd>
</dl>

<pre>make -k all install 2&gt;&amp;1 | tee simulavr-make.log
make pdf install-pdf 2&gt;&amp;1 | tee simulavr-pdf-make.log
</pre> <h2>Canadian Cross Builds</h2>
<p>It is also possible to build avr-gcc for host Windows on a Linux build system. Suppose you have installed a i686-w64-mingw32-gcc toolchain that can compile code to run on host=i686-w64-mingw32. Then the steps to build a toolchain for Windows are:</p>

<dl> 
<dt>1.</dt> 
<dd>Build and install the AVR toolchain for the Linux build machine as explained above. Make sure that running the command</dd>
</dl>

<pre>avr-gcc --version
</pre>
<p> <br/> prints the compiler version according to the used GCC sources. The native AVR cross compiler is required during configure and to build the AVR target libraries like libgcc. Similarly, the version of the found AVR Binutils programs must match the version of the used Binutils sources.</p>
<dl> 
<dt>2.</dt> 
<dd>Determine the name of the --build platform like x86_64-pc-linux-gnu, for example by running the config.guess script as shipped with the top level GCC sources (and also with Binutils sources, and AVR-LibC sources after ./bootstrap).</dd> 
<dt>3.</dt> 
<dd>Use different build and install directories, e.g. ./build/binutils-&lt;version&gt;-avr-mingw32 to build Binutils and --prefix=$PREFIX-mingw32 as install path.</dd> 
<dt>4.</dt> 
<dd>Configure, build and install <b>Binutils</b> and <b>GCC</b> like for the native build, but add the following configure options:</dd>
</dl>

<pre>--build=x86_64-pc-linux-gnu --host=i686-w64-mingw32
</pre>
<p> <br/> This assumes that the required host libraries like GMP are being built in one go with the compiler. This is accomplished by running the contrib/download_prerequisites script from the toplevel GCC sources, just like with the native build.</p>
<dl> 
<dt>5.</dt> 
<dd>There is no need to build <b>AVR-LibC</b> again because it is a pure target library. It can be installed by means of running</dd>
</dl>

<pre>$ # in ./build/avr-libc-&lt;version&gt;
$ make install prefix=$PREFIX-mingw32
</pre>
<p>In order to &quot;install&quot; the toolchain on Windows, the canadian cross installed in $PREFIX-mingw32 can be moved to the desired location on the Windows computer. The compiler can be used by calling it by its absolute path, or by adding the $PREFIX-mingw32/bin directory to the PATH environment variable.</p> <h2>Using Git</h2>
<p>Most of the sources of the projects above are now managed with the git distributed version-control tools. When you want to build from the newest development branch, you can clone the repo, like with</p>

<pre>$ git clone &lt;repo&gt; [dirname]
</pre>
<p> <br/> Replace &lt;repo&gt; with the URL of the Git repository, e.g. https://github.com/avrdudes/avr-libc.git for AVR-LibC. Notice that when building AVR-LibC from the repo source, you have to run ./bootstrap from the top level AVR-LibC sources prior to configure.</p>

<p>Useful options for git clone:</p>

<dl> 
<dt><b></b>dirname<b> </b></dt> 
 
 
<dd>Specify an optional directory name for the cloned repository, like:</dd>
</dl>

<pre>$ git clone https://github.com/avrdudes/avr-libc.git ./source/avr-libc-main
</pre>
<p> <br/> Without dirname, the name of the git file like avr-libc is used.</p>

<dl> 
<dt><b></b>--depth 1<b> </b></dt> 
 
 
<dd>An ordinary clone will clone the complete repository with all its branches and their history. To speed up the cloning and save some disc space, you can just clone the top of the history to some depth.  </dd> 
<dt><b></b>--branch <i>branch</i><i> </i></dt> 
 
 
<dd>The default branch is the head of the latest development, which is master for GCC and Binutils, and main for AVR-LibC.  </dd>
</dl>
<p>When you want a different ref, like GCC's releases/gcc-14 for the head of the GCC v14 branch, or releases/gcc-14.1.0 for the GCC v14.1 release tag, then you can specify that as <i>branch</i><i>. To see the available refs, you can use</i></p>

<pre>$ git ls-remote &lt;repo&gt;
</pre>
