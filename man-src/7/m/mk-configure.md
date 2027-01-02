---
title: "mk-configure(7)"
name: "mk-configure"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mk-configure/"
description: "mk-configure – lightweight replacement for GNU autotools"
---

<p>mk-configure – lightweight replacement for GNU autotools</p> <h2>DESCRIPTION</h2>
<p><b>mk-configure</b> is a collection of include files for bmake (portable version of NetBSD make) and a number of executables. It is intended to simplify crossplatform development and software building.</p>
<p>There are only a few top-level makefiles: <b>mkc.init.mk</b>, <b>mkc.mk</b>, <b>mkc.configure.mk</b>, <b>mkc.minitest.mk</b>. Everything else (<b>mkc_imp.*.mk</b> files) is included implicitely. Do not use <b>mkc_imp.*.mk</b> files directly! If you do, I cannot guarantee backward compatibility. <b>mkc.configure.mk</b> is included automatically by <b>mkc.mk</b>, but can be included explicitely. <b>mkc.minitest.mk</b> provides a trivial support for regression tests and should be included explicitely. Usually mk-c makefiles consist of variables assignments and inclusion of <b>mkc.mk</b> in the and. One can also use <b>mkc.prog.mk</b>, <b>mkc.lib.mk</b>, <b>mkc.files.mk</b>, <b>mkc.subdir.mk</b> and <b>mkc.subprj.mk</b> instead of <b>mkc.mk</b>. The latter activates <b>mkc.lib.mk</b> if variable LIB is set, <b>mkc.prog.mk</b> if variables PROG or PROGS are set, <b>mkc.subprj.mk</b> if variable SUBPRJ is set, <b>mkc.subdir.mk</b> if variable SUBDIR is set, and <b>mkc.files.mk</b> otherwise.</p>
<p>To get system-wide configuration parameters, <b>mkc.init.mk</b> loads &quot;${MAKECONF}&quot; file if it exists. Otherwise, it loads /etc/mkcmake.conf if it exists. If neither ${MAKECONF} nor /etc/mkcmake.conf exist, it tries to load /etc/mk.conf file. If &quot;${SRCTOP}/Makefile.common&quot; file exists it is also included by all subprojects. Unless SRCTOP variable is set, &quot;../Makefile.inc&quot; is also included if exists. These files may define any of the variables described below. Compiler-specific defaults are also loaded from &quot;~/.mkcmake&quot; or system directories. This compiler-specific defaults are determined at build time or with the help of <b>mkc_compiler_settings</b> utility.</p>
<p>Below in square brackets the default value for variables are specified. In triangle brackets -- typical way of use, where <i>I</i> means &quot;Initialized by mk-configure&quot;, <i>Iu</i> means &quot;Initialized by mk-configure but may be overriden by user&quot;, <i>Im</i> means &quot;Initialized by mk-configure but may be set in Makefile&quot;, <i>U</i> means &quot;Usually set by user&quot;, <i>M</i> means &quot;May be set or changed in project's Makefile&quot; and <i>Mu</i> means &quot;May be set in project's Makefile but may be initialized or overriden by user&quot;.</p> <h3>Targets</h3>
<p>Mk-configure provides the following targets:</p>
<dl> 
<dt>all</dt> 
<dd>build everything.</dd> 
<dt>clean</dt> 
<dd>clean temporary files and directories with the help of ${CLEANFILES_CMD} and ${CLEANDIRS_CMD} commands.</dd> 
<dt>cleandir</dt> 
<dd>remove all of the files removed by the target clean, as well as cache files created by <b>mkc.configure.mk</b>.</dd> 
<dt>installdirs</dt> 
<dd>create target directories.</dd> 
<dt>install</dt> 
<dd>install programs, libraries, files, include files, manual pages etc. to the target directories with the help of ${INSTALL} program.</dd> 
<dt>uninstall</dt> 
<dd>remove installed files with the help of ${UNINSTALL} command.</dd> 
<dt>configure</dt> 
<dd>check for MKC_ERR_MSG variable and fails if it set printing an error message</dd> 
<dt>depend</dt> 
<dd>create .depend_${.CURDIR:T} file containing list of dependencies (see <a href="/docs/linux/man/1-mkdep/">mkdep</a>(1)).</dd> 
<dt>filelist</dt> 
<dd>output a list of destination files of the project, one per line, e.g.  <pre>  /usr/local/bin/hello
  /usr/local/man/man1/hello.1
    </pre>  </dd> 
<dt>obj</dt> 
<dd>if MKOBJDIR is &quot;yes&quot;, creates object directories (${.OBJDIR}) according to MAKEOBJDIR and MAKEOBJPREFIX variables. Current umask is used for this.</dd> 
<dt>mkgen</dt> 
<dd>See<b> mkc_imp.foreign_autotools.mk</b>.</dd> 
<dt>bin_tar, bin_targz, bin_tarbz2, bin_zip, bin_deb</dt> 
<dd>build software, install it to a temporary directory (using DESTDIR) and create .tar/.tar.gz/.tar.bz2/.zip/.deb archive containing all installed files. The target <i>bin_deb</i> expects debian control files in DEBIAN subdirectory, see examples/files for the sample.</dd>
</dl>
<p><b>NOTE:</b> Commands associated with targets <i>all</i>, <i>install</i>, <i>clean</i>, <i>cleandir</i>, <i>depend</i>, <i>test</i>, <i>installdirs</i>, <i>uninstall</i>, <i>configure</i> and <i>filelist</i> in Makefile override the standard behaviour.</p>
<p><b>NOTE:</b> All targets in this list have <i>pre_*</i>, <i>do_*</i> and <i>post_*</i> counterparts. See ALLTARGETS for details.</p> <h3>mkc.init.mk</h3>
<p>This file is included by <b>mkc.mk</b> and <b>mkc.configure.mk</b> automatically but can be used by users directly. <b>mkc.init.mk</b> uses the following variables.</p>
<dl> 
<dt>AFLAGS</dt> 
<dd>Options to ${CC} when compiling or linking .s or .S assembly source files. []</dd> 
<dt>AR</dt> 
<dd>Create, modify, and extract from archives. &lt;<i>Iu</i>&gt; [<i>ar</i>]</dd> 
<dt>ARFLAGS</dt> 
<dd>Options to ${AR}. &lt;<i>Iu</i>&gt; [<i>rl</i>]</dd> 
<dt>AS</dt> 
<dd>Assembler. &lt;<i>Iu</i>&gt; [<i>as</i>]</dd> 
<dt>BINDIR</dt> 
<dd>Target directory for utilities. &lt;<i>Iu Mu</i>&gt; [<i>${PREFIX}/bin</i>]</dd> 
<dt>BMAKE_REQD</dt> 
<dd>Minimal required version of <b>bmake</b>. If it is older, <b>mkcmake</b> exits with error. &lt;<i>Im</i>&gt;</dd> 
<dt>BZIP2</dt> 
<dd>bzip2 copression tool. &lt;<i>Iu</i>&gt; [<i>bzip2</i>]</dd> 
<dt>CC</dt> 
<dd>C compiler. &lt;<i>Iu</i>&gt; [<i>cc</i>]</dd> 
<dt>CC_PREFIX</dt> 
<dd>Prefix command for ${CC}, for example, distcc or ccache. &lt;<i>Iu</i>&gt; [<i></i>]</dd> 
<dt>CC_TYPE</dt> 
<dd>C compiler type. This variable is set by <b>mk-configure</b> and can be overriden by user. It can get the following values:  <pre>Value     Description
----------------------
gcc       GNU C/C++ compiler
pcc       Portable C compiler
icc       Intel C/C++ compiler
msc       Microsoft C/C++ compiler
armcc     ARM C/C++ compiler
hpc       HP-UX C/C++ compiler
sunpro    SUNWspro C/C++ compiler
ibmc      IBM C/C++ compiler (Visual Age for C/C++?)
bcc       Borland C/C++ compiler
watcom    Watcom C/C++ compiler
como      COMO C/C++ compiler
decc      DEC C
mipspro   MIPSpro C compiler
    </pre> <p>&lt;<i>Iu</i>&gt; [<i>no</i>]</p> </dd> 
<dt>CC_VERSION</dt> 
<dd>C compiler version. &lt;<i>I</i>&gt;</dd> 
<dt>CCSTD</dt> 
<dd>Add C language standard command line option to the compiler. Supported options: <i>c89</i>, <i>gnu89</i> (C89 with GNU extensions), <i>c99</i>, <i>gnu99</i> (C99 with GNU extensions), <i>c11</i>, <i>gnu11</i> (C89 with GNU extensions), <i>c17</i>, <i>gnu17</i> (C17 with GNU extensions). If compiler is not known for mk-configure or does not support appropriate option, no additional options are applied. &lt;<i>M</i>&gt; [<i></i>]</dd> 
<dt>CFLAGS</dt> 
<dd>Additional flags to the compiler when creating C objects. &lt;<i>IM</i>&gt;</dd> 
<dt>CFLAGS0</dt> 
<dd>The same as CFLAGS but CFLAGS0 is passed to the compiler before CFLAGS. Normally, CFLAGS0 should be modified in makefiles and should not be set from environment by user. &lt;<i>M</i>&gt;</dd> 
<dt>CFLAGS.check</dt> 
<dd>Same as CFLAGS but every option is checked whether it is a valid one for C compiler. Double underline in the flag is considered as a single space character. &lt;<i>M</i>&gt; [<i>unset</i>]</dd> 
<dt>CFLAGS.dflt.&lt;cctype&gt;, CXXFLAGS.dflt.&lt;cxxtype&gt;</dt> 
<dd>Additional flags passed to C or C++ compilers according to their types (CC_TYPE and CXX_TYPE). &lt;<i>Iu</i>&gt;</dd> 
<dt>CFLAGS.pic, CXXFLAGS.pic</dt> 
<dd>Options for C and C++ compilers for generating position independent code. On some platforms it makes sense to override these variables (initialized by mk-configure) for better performance, for example, one may use -fpic instead of -fPIC with GNU C/C++ compilers. See SHLIB_MAJOR, MKPIE etc. variables for more information. &lt;<i>Iu</i>&gt;</dd> 
<dt>CFLAGS.pie, CXXFLAGS.pie</dt> 
<dd>Options for C and C++ compilers for generating position independent executables. On some platforms it makes sense to override these variables (initialized by mk-configure) for better performance, for example, one may use -fpic instead of -fPIC with GNU C/C++ compilers. See MKPIE variable for more information. &lt;<i>Iu</i>&gt;</dd> 
<dt>CFLAGS.ssp, CXXFLAGS.ssp</dt> 
<dd>Options for C and C++ compilers for generating stack protection code. See USE_SSP variable for more information. &lt;<i>Iu</i>&gt;</dd> 
<dt>CFLAGS.warns.&lt;cctype&gt;.&lt;warn-level&gt;, CXXFLAGS.warns.&lt;cxxtype&gt;.&lt;warn-level&gt;</dt> 
<dd>These variables are set by mk-configure and enable warning messages for C or C++ compilers according to their types (CC_TYPE and CXX_TYPE) and warning level (WARNS). &lt;<i>Iu</i>&gt;</dd> 
<dt>CFLAGS_&lt;project&gt;</dt> 
<dd>Similar to CFLAGS but for project ${PROJECTNAME}. &lt;<i>U</i>&gt;</dd> 
<dt>CFLAGS_&lt;source&gt;</dt> 
<dd>Similar to CFLAGS but for the specified source file. Basename of the source file is used. &lt;<i>Mu</i>&gt;</dd> 
<dt>CLEANDIRS_CMD</dt> 
<dd>Command for removing directories used by targets &quot;clean&quot; and &quot;cleandir&quot;. &lt;<i>Iu</i>&gt; [<i>${RM} -rf</i>]</dd> 
<dt>CLEANFILES_CMD</dt> 
<dd>Command for removing files used by targets &quot;clean&quot; and &quot;cleandir&quot;. &lt;<i>Iu</i>&gt; [<i>${RM} -f</i>]</dd> 
<dt>COPTS</dt> 
<dd>Additional flags to the compiler when creating C objects. &lt;<i>U</i>&gt;</dd> 
<dt>COPTS_&lt;project&gt;</dt> 
<dd>Similar to COPTS but for project ${PROJECTNAME}. &lt;<i>U</i>&gt;</dd> 
<dt>CPP</dt> 
<dd>C Pre-Processor. &lt;<i>Iu</i>&gt; [<i>cpp</i>]</dd> 
<dt>CPPFLAGS</dt> 
<dd>Additional flags to the C/C++ pre-processor. &lt;<i>Iu</i>&gt;</dd> 
<dt>CPPFLAGS0</dt> 
<dd>The same as CPPFLAGS but CPPFLAGS0 is passed to the compiler before CPPFLAGS. Normally, CPPFLAGS0 should be modified in makefiles and should not be set from environment by user. &lt;<i>M</i>&gt;</dd> 
<dt>CPPFLAGS_&lt;project&gt;</dt> 
<dd>Similar to CPPFLAGS but for project ${PROJECTNAME}. &lt;<i>U</i>&gt;</dd> 
<dt>CPPFLAGS_&lt;source&gt;</dt> 
<dd>Similar to CPPFLAGS but for the specified source file. Basename of the source file is used. &lt;<i>Mu</i>&gt;</dd> 
<dt>CXX</dt> 
<dd>C++ compiler. &lt;<i>Iu</i>&gt; [<i>c++</i>]</dd> 
<dt>CXX_PREFIX</dt> 
<dd>Prefix command for ${CXX}, for example, distcc or ccache. &lt;<i>Iu</i>&gt; [<i></i>]</dd> 
<dt>CXX_TYPE</dt> 
<dd>C++ compiler type. This variable is set by <b>mk-configure</b> and can be overriden by user. It can get the same values as CC_TYPE variable. &lt;<i>Iu</i>&gt;</dd> 
<dt>CXX_VERSION</dt> 
<dd>C++ compiler version. &lt;<i>I</i>&gt;</dd> 
<dt>CXXFLAGS</dt> 
<dd>Additional flags to the compiler when creating C++ objects. &lt;<i>Iu</i>&gt; [<i></i>]</dd> 
<dt>CXXFLAGS0</dt> 
<dd>The same as CXXFLAGS but CXXFLAGS0 is passed to the compiler before CXXFLAGS. Normally, CXXFLAGS0 should be modified in makefiles and should not be set from environment by user. &lt;<i>M</i>&gt;</dd> 
<dt>CXXFLAGS.check</dt> 
<dd>Same as CXXFLAGS but every option is checked whether it is a valid one for C++ compiler. &lt;<i>M</i>&gt; [<i>unset</i>]</dd> 
<dt>CXXFLAGS_&lt;project&gt;</dt> 
<dd>Similar to CXXFLAGS but for project ${PROJECTNAME}. &lt;<i>U</i>&gt;</dd> 
<dt>CXXFLAGS_&lt;source&gt;</dt> 
<dd>Similar to CXXFLAGS but for the specified source file. Basename of the source file is used. &lt;<i>Mu</i>&gt;</dd> 
<dt>CXXOPTS</dt> 
<dd>Additional flags to the compiler when creating C++ objects. &lt;<i>U</i>&gt;</dd> 
<dt>CXXOPTS_&lt;project&gt;</dt> 
<dd>Similar to CXXOPTS but for project ${PROJECTNAME}. &lt;<i>U</i>&gt;</dd> 
<dt>CXXSTD</dt> 
<dd>Add C++ language standard command line option to the compiler and linker. Supported options: <i>c++98</i>, <i>gnu++98</i> (C++98 with GNU extensions), <i>c++11</i>, <i>gnu++11</i> (C++11 with GNU extensions), <i>c++14</i>, <i>gnu++14</i> (C++14 with GNU extensions), <i>c++17</i>, <i>gnu++17</i> (C++17 with GNU extensions) If compiler is not known for mk-configure or does not support appropriate option, no additional options are applied. &lt;<i>M</i>&gt; [<i></i>]</dd> 
<dt>DATADIR</dt> 
<dd>Target directory for architecture-independent text files. &lt;<i>Iu</i>&gt; [<i>${PREFIX}/share</i>]</dd> 
<dt>DESTDIR</dt> 
<dd>Installation prefix. &lt;<i>U</i>&gt; [<i></i>]</dd> 
<dt>GZIP</dt> 
<dd>gzip copression tool. &lt;<i>Iu</i>&gt; [<i>gzip</i>]</dd> 
<dt>INCSDIR</dt> 
<dd>Target directory for header files. &lt;<i>Iu</i>&gt; [<i>${PREFIX}/include</i>]</dd> 
<dt>INFODIR</dt> 
<dd>Target directory for .info files. &lt;<i>Iu</i>&gt; [<i>${PREFIX}/info</i>]</dd> 
<dt>INSTALL</dt> 
<dd><a href="/docs/linux/man/1-install/">install</a>(1) command. &lt;<i>Iu</i>&gt; [<i>install</i> or <i>mkc_install</i>]</dd> 
<dt>INSTALL_FLAGS</dt> 
<dd>Flags passed to ${INSTALL} program. &lt;<i>Iu</i>&gt; [<i>-c</i>]</dd> 
<dt>LD</dt> 
<dd>Linker. &lt;<i>Iu</i>&gt; [<i>ld</i>]</dd> 
<dt>LD_TYPE</dt> 
<dd>Linker type. This variable is set by <b>mk-configure</b> and can be overriden by user. It can get the following values:  <pre>Value        Description
----------------------
aixld        AIX linker
darwinld     Darwin linker (MacOS-X)
gnuld        GNU linker
hpld         HP-UX linker
interixld    Interix linker
scold        SCO linker
sunld        SunOS linker
osf1ld       OSF1 linker (Tru64)
irixld       IRIX linker
    </pre> <p>&lt;<i>Iu</i>&gt;</p> </dd> 
<dt>LEX</dt> 
<dd>Lexical analyzer. &lt;<i>Iu</i>&gt; [<i>lex</i>]</dd> 
<dt>LEXLIB</dt> 
<dd>Object file for lex. &lt;<i>Iu</i>&gt; [<i>-ll</i>]</dd> 
<dt>LFLAGS</dt> 
<dd>Options to ${LEX}. &lt;<i>Iu</i>&gt; [<i></i>]</dd> 
<dt>LIBDIR</dt> 
<dd>Target directory for libraries. &lt;<i>Iu</i>&gt; [<i>${PREFIX}/lib</i>]</dd> 
<dt>LIBEXECDIR</dt> 
<dd>Target directory for system utilities. &lt;<i>Iu</i>&gt; [<i>${PREFIX}/libexec</i>]</dd> 
<dt>LN</dt> 
<dd><a href="/docs/linux/man/1-ln/">ln</a>(1) tool. &lt;<i>Iu</i>&gt; [<i>ln</i>]</dd> 
<dt>LN_S</dt> 
<dd>Tool equivalent to ln -s. &lt;<i>Iu</i>&gt; [<i>${LN} -s</i>]</dd> 
<dt>LORDER</dt> 
<dd>List dependencies for object files. &lt;<i>Iu</i>&gt; [<i>lorder</i>]</dd> 
<dt>LPREFIX</dt> 
<dd>Symbol prefix for ${LEX} (see -P option in <a href="/docs/linux/man/1-lex/">lex</a>(1)). &lt;<i>Iu</i>&gt; [<i>yy</i>] &lt;<i>Iu</i>&gt; [<i>yy</i>]</dd> 
<dt>MAKE</dt> 
<dd><a href="/docs/linux/man/1-bmake/">bmake</a>(1). [<i>bmake</i> or <i>make</i> on NetBSD]</dd> 
<dt>MAKEDEPEND</dt> 
<dd><a href="/docs/linux/man/1-makedepend/">makedepend</a>(1) tool. &lt;<i>Iu</i>&gt;</dd> 
<dt>MKC_ERR_MSG</dt> 
<dd>If set, keep an error message. &lt;<i>I M</i>&gt; [<i></i>]</dd> 
<dt>MKC_REQD</dt> 
<dd>Minimal required version of <b>mk-configure</b>. If required version is not found, <i>mkcmake</i> fails. This variable should be set before <b>mkc.init.mk</b> is included, directly or indirectly. &lt;<i>M</i>&gt;</dd> 
<dt>MKC_VERSION</dt> 
<dd>Version of <i>mk-configure</i>. This variable is always set to non-empty value when mkc.*.mk include files are used, so you can use it to initialize mk-c variables in mk.conf. For example:  <pre>/etc/mk.conf:
   ...
   .ifdef MKC_VERSION
   COPTS?=      -O2 -Werror
   SHRTOUT=    yes
   .endif # MKC_VERSION
    </pre> <p>&lt;<i>I</i>&gt;</p> </dd> 
<dt>MKCOMPILERSETTINGS</dt> 
<dd>At build time mk-configure detects some compilers capabilities and saves them to system-wide <i>mkc_imp.cc_${CC_TYPE}-${CC_VERSION}.mk</i> (for C compiler) and <i>mkc_imp.cxx_${CXX_TYPE}-${CXX_VERSION}.mk</i> (for C++ compiler) files. At run time mk-configure loads these files if necessary. If they are absent, that is, if you use compilers unknown to mk-configure, it exits with error. If order to fix this, you have to run <b>mkc_compiler_setting(1)</b> utility manually. This utility generates similar files in <i>${HOME}/.mkcmake</i> directory. However, if <b>MKCOMPILERSETTINGS</b> variable is set to <i>yes</i>, <b>mkc_compiler_setting(1)</b> is run automaticlly and mk-configure loads the generated files. &lt;<i>Iu</i>&gt; [<i>no</i>]</dd> 
<dt>MKDEP</dt> 
<dd><a href="/docs/linux/man/1-mkdep/">mkdep</a>(1) tool. &lt;<i>Iu</i>&gt;</dd> 
<dt>MKDIR</dt> 
<dd><a href="/docs/linux/man/1-mkdir/">mkdir</a>(1) tool. &lt;<i>Iu</i>&gt; [<i>mkdir</i>]</dd> 
<dt>MKINSTALL</dt> 
<dd>If not &quot;yes&quot;, build everything but do not install. This option is useful for e.g. internal libraries. &lt;<i>Mu</i>&gt; [<i>yes</i>]</dd> 
<dt>MKINSTALLDIRS</dt> 
<dd>If &quot;yes&quot;, install target directories (target <i>installdirs</i>) before installing files (target <i>install</i>). &lt;<i>Iu</i>&gt; [<i>yes</i>]</dd> 
<dt>MKOBJDIR</dt> 
<dd>If &quot;yes&quot;, the target &quot;obj&quot; creates object directories, if &quot;auto&quot;, object directories are created automatically. Otherwise object directories are not created. &lt;<i>Iu</i>&gt; [<i>auto</i>]</dd> 
<dt>NM</dt> 
<dd>List symbols from object files. &lt;<i>Iu</i>&gt; [<i>nm</i>]</dd> 
<dt>OBJCOPY</dt> 
<dd>Copy and translate object files. &lt;<i>Iu</i>&gt; [<i>objcopy</i>]</dd> 
<dt>OBJDUMP</dt> 
<dd>Display information from object files. &lt;<i>Iu</i>&gt; [<i>objdump</i>]</dd> 
<dt>OBJTOP</dt> 
<dd>Top-level object directory which defaults to ${.OBJDIR} if ${.MAKE.LEVEL} is 0. &lt;<i>I</i>&gt;</dd> 
<dt>PREFIX</dt> 
<dd>Target directory. &lt;<i>U</i>&gt; [<i>/usr/local</i>]</dd> 
<dt>PROJECTNAME</dt> 
<dd>The name of a project. By default it is set to ${PROG}, ${LIB} or ${.CURDIR:T}. For a top-level project using either mkc.subdir.mk or mkc.subprj.mk it makes sense to set this variable explicitely in project's Makefile. This variable is initialized before including mk.conf, so you can use it to change build options, e.g. during development process.  <pre>/etc/mk.conf:
   ...
   .ifdef MKC_VERSION
   ...
   .if ${PROJECTNAME} == &quot;foo&quot;
   SHRTOUT=    yes
   PROG.gcc=   /usr/bin/gcc
   CC_TYPE=    gcc
   COPTS=      -O0 -g
   .endif
   .endif # MKC_VERSION
    </pre> <p>&lt;<i>Im</i>&gt;</p> </dd> 
<dt>RANLIB</dt> 
<dd>Generate index to archive. &lt;<i>Iu</i>&gt; [<i>ranlib</i>]</dd> 
<dt>RM</dt> 
<dd><a href="/docs/linux/man/1-rm/">rm</a>(1) tool. &lt;<i>Iu</i>&gt; [<i>rm</i>]</dd> 
<dt>SBINDIR</dt> 
<dd>Target directory for administration utilities. &lt;<i>Iu</i>&gt; [<i>${PREFIX}/sbin</i>]</dd> 
<dt>SHAREDSTATEDIR</dt> 
<dd>Target directory for modifiable architecture-independent data files. &lt;<i>Iu</i>&gt; [<i>${PREFIX}/com</i>]</dd> 
<dt>SHRTOUT</dt> 
<dd>If not &quot;no&quot;, output messages about compiling, linking and creating libraries are shortened and formatted. &lt;<i>Iu</i>&gt; [<i>no</i>]</dd> 
<dt>SIZE</dt> 
<dd>List section sizes and total size. &lt;<i>Iu</i>&gt; [<i>size</i>]</dd> 
<dt>SRC_PATHADD</dt> 
<dd>List of directories added to <i>.PATH</i>. &lt;<i>Im</i>&gt; [<i></i>]</dd> 
<dt>SRCTOP</dt> 
<dd>Top-level project's directory which defaults to ${.CURDIR} if ${.MAKE.LEVEL} is 0. If set, &quot;../Makefile.inc&quot; is not included. Also, the following command <br/> mkcmake -C subproject target <br/> will be translated to <br/> cd ${SRCTOP}; mkcmake target-subproject &lt;<i>Iu</i>&gt;</dd> 
<dt>STRIP</dt> 
<dd>Discard symbols from object files. &lt;<i>Iu</i>&gt; [<i>strip</i>]</dd> 
<dt>STRIPFLAG</dt> 
<dd>The flag passed to the install program to cause the binary to be stripped. &lt;<i>Iu</i>&gt;</dd> 
<dt>SYSCONFDIR</dt> 
<dd>Target directory for configuration files. &lt;<i>Iu</i>&gt; [<i>${PREFIX}/etc</i>]</dd> 
<dt>TAR</dt> 
<dd>tar archiver. &lt;<i>Iu</i>&gt; [<i>tar</i>]</dd> 
<dt>TSORT</dt> 
<dd>Topological sort of a directed graph. &lt;<i>Iu</i>&gt; [<i>tsort -q</i>]</dd> 
<dt>UNINSTALL</dt> 
<dd>Command for removing files used by target &quot;uninstall&quot;. &lt;<i>Iu</i>&gt; [<i>${RM} -f</i>]</dd> 
<dt>USE_SSP</dt> 
<dd>If &quot;yes&quot;, enables stack protection code, which detects stack overflows and aborts the program. This enhances security but imposes some performance penalty. &lt;<i>U</i>&gt;</dd> 
<dt>VARDIR</dt> 
<dd>Target directory for modifiable single-machine data files. &lt;<i>Iu</i>&gt; [<i>${PREFIX}/var</i>]</dd> 
<dt>WARNERR</dt> 
<dd>If &quot;yes&quot;, force warnings to be reported as errors. At the moment this is supported for GCC, clang, Intel C/C++ and Sun's C/C++ compilers. &lt;<i>Iu</i>&gt; [<i>yes</i> if WARNS=4, <i>no</i> otherwise ]</dd> 
<dt>WARNS</dt> 
<dd>Crank up warning options; the distinct levels are (the higher the more strict):  <pre>    WARNS=0
    WARNS=1
    WARNS=2
    WARNS=3
    WARNS=4
    </pre> <p>At the moment WARNS is supported for GCC and HP-UX C/C++ only. WARNS=0 means disabling all warnings if such feature is provided by compiler and mk-configure. &lt;<i>Mu</i>&gt; [<i>0</i>]</p> </dd> 
<dt>YACC</dt> 
<dd>LALR(1) parser generator. &lt;<i>Iu</i>&gt; [<i>yacc</i>]</dd> 
<dt>YFLAGS</dt> 
<dd>Options to ${YACC}. &lt;<i>Iu</i>&gt; [<i></i>]</dd> 
<dt>YHEADER</dt> 
<dd>If defined, add &quot;-d&quot; to YFLAGS, and add dependencies from &lt;file&gt;.y to &lt;file&gt;.h and &lt;file&gt;.c, and add &lt;foo&gt;.h to CLEANFILES.</dd> 
<dt>YPREFIX</dt> 
<dd>If defined, add &quot;-p ${YPREFIX}&quot; to YFLAGS.</dd> 
<dt>ZIP</dt> 
<dd>zip copression tool. &lt;<i>Iu</i>&gt; [<i>zip</i>]</dd>
</dl> <h3>mkc.files.mk</h3>
<p>The include file <b>mkc.files.mk</b> handles the FILES variable and is included from <b>mkc.lib.mk</b> and <b>mkc.prog.mk</b>. List of supported variables:</p>
<dl> 
<dt>CLEANDIRDIRS</dt> 
<dd>Additional directories to remove (recursively) for the <i>cleandir</i> target. &lt;<i>I M</i>&gt;</dd> 
<dt>CLEANDIRFILES</dt> 
<dd>Additional files to remove for the <i>cleandir</i> target. &lt;<i>I M</i>&gt;</dd> 
<dt>CLEANDIRS</dt> 
<dd>Additional directories to remove (recursively) for the <i>clean</i> and <i>cleandir</i> targets. &lt;<i>I M</i>&gt;</dd> 
<dt>CLEANFILES</dt> 
<dd>Additional files to remove for the <i>clean</i> and <i>cleandir</i> targets. &lt;<i>I M</i>&gt;</dd> 
<dt>FILES</dt> 
<dd>The list of files to install. &lt;<i>M</i>&gt;</dd> 
<dt>FILESDIR</dt> 
<dd>The location to install the files. &lt;<i>Mu</i>&gt; [<i>${PREFIX}/bin</i>]</dd> 
<dt>FILESDIR_&lt;fn&gt;</dt> 
<dd>The location to install the specific file &lt;fn&gt;. &lt;<i>Mu</i>&gt;</dd> 
<dt>FILESGRP</dt> 
<dd>File group. If <b>bmake</b> is run with root privileges, it defaults to &lt;<i>Mu</i>&gt;</dd> 
<dt>FILESGRP_&lt;fn&gt;</dt> 
<dd>File group of the specific file &lt;fn&gt;. &lt;<i>Mu</i>&gt; <i>${BINGRP}</i> or to <i>`id -g`</i> otherwise. &lt;<i>Mu</i>&gt;</dd> 
<dt>FILESMODE</dt> 
<dd>File mode. &lt;<i>Mu</i>&gt; [<i>${NONBINMODE}</i>]</dd> 
<dt>FILESMODE_&lt;fn&gt;</dt> 
<dd>File mode of the specific file &lt;fn&gt;. &lt;<i>Mu</i>&gt;</dd> 
<dt>FILESNAME</dt> 
<dd>Optional name to install each file as. &lt;<i>Mu</i>&gt;</dd> 
<dt>FILESNAME_&lt;fn&gt;</dt> 
<dd>Optional name to install &lt;fn&gt; as. &lt;<i>Mu</i>&gt;</dd> 
<dt>FILESOWN</dt> 
<dd>File owner. If <b>bmake</b> is run with root privileges, it defaults to <i>${BINOWN}</i> or to <i>`id -u`</i> otherwise. &lt;<i>Mu</i>&gt;</dd> 
<dt>FILESOWN_&lt;fn&gt;</dt> 
<dd>File owner of the specific file &lt;fn&gt;. &lt;<i>Mu</i>&gt;</dd>
</dl> <h3>mkc.prog.mk</h3>
<p>The include file <b>mkc.prog.mk</b> handles building program from one or more source files, along with their manual pages. It has a limited number of suffixes. List of supported variables:</p>
<dl> 
<dt>DPINCDIRS</dt> 
<dd>See LIBDEPS in section <b>mk.subprj.mk</b>.</dd> 
<dt>DPLDADD</dt> 
<dd>See LIBDEPS in section <b>mk.subprj.mk</b>.</dd> 
<dt>DPLIBDIRS</dt> 
<dd>See LIBDEPS in section <b>mk.subprj.mk</b>.</dd> 
<dt>EXPORT_DYNAMIC</dt> 
<dd>If &quot;yes&quot;, add all symbols to the dynamic symbol table, that is make all symbols visible from dynamic objects at run time (e.g. dlopen-ed objects), otherwise only symbols referenced by some object file will be exported. &lt;<i>M</i>&gt; [<i>no</i>]</dd> 
<dt>LDADD</dt> 
<dd>Additional objects. Usually used for libraries. For example, to link with the compatibility and utility libraries, use:  <pre>    LDADD+=  -lutil -lcompat
    </pre> <p>&lt;<i>U</i>&gt;</p> </dd> 
<dt>LDADD0</dt> 
<dd>The same as LDADD but LDFLAGS0 and LDADD0 are passed to the linker before LDFLAGS and LDADD. &lt;<i>M</i>&gt;</dd> 
<dt>LDADD_&lt;project&gt;</dt> 
<dd>Similar to LDADD but for project ${PROJECTNAME}.</dd> 
<dt>LDFLAGS</dt> 
<dd>Additional linker flags. Often used for specifying library directories.  <pre>    LDFLAGS+=  -L/opt/company/software/lib
    </pre> <p>&lt;<i>Mu I</i>&gt;</p> </dd> 
<dt>LDFLAGS0</dt> 
<dd>The same as LDFLAGS but LDFLAGS0 and LDADD0 are passed to the linker before LDFLAGS and LDADD. Normally, LDFLAGS0 and LDADD0 should be modified in makefiles and should not be set from environment by user. &lt;<i>M</i>&gt;</dd> 
<dt>LDFLAGS_&lt;project&gt;</dt> 
<dd>Similar to LDFLAGS but for project ${PROJECTNAME}.</dd> 
<dt>MKPIE</dt> 
<dd>If &quot;yes&quot;, create Position Independent Executable (PIE), otherwise create a regular executable. &lt;<i>Mu</i>&gt; [<i>no</i>]</dd> 
<dt>MKSHARE</dt> 
<dd>If &quot;no&quot;, act as &quot;MKHTML=no MKINFO=no MKCATPAGES=no MKMAN=no&quot;. I.e, don't build catman pages, man pages, info documentation,... &lt;<i>Iu</i>&gt; [<i>yes</i>]</dd> 
<dt>PROG</dt> 
<dd>The name of the program to build.</dd> 
<dt>PROGNAME</dt> 
<dd>The name that the above program will be installed as, if different from ${PROG}. &lt;<i>M</i>&gt;</dd> 
<dt>PROGS</dt> 
<dd>The names of the programs to build. If neither PROG nor PROGS is not supplied, nothing is built. &lt;<i>M</i>&gt;</dd> 
<dt>SRCS</dt> 
<dd>List of source files to build the program. If SRCS is not <br/> defined, it's assumed to be ${PROG}.c. &lt;<i>M</i>&gt;</dd> 
<dt>SRCS.&lt;prog&gt;</dt> 
<dd>List of source files to build the program <i>prog</i> listed in <i>PROGS</i>. If SRCS.&lt;prog&gt; is not defined, it's assumed to be prog.c. &lt;<i>M</i>&gt;</dd> 
<dt>USE_RELRO</dt> 
<dd>If &quot;yes&quot;, enables a technique to harden the data sections of an ELF binary/process. For security reasons it makes sense to set it to YES, it may slow down application startup, though. &lt;<i>Iu</i>&gt; [<i>no</i>]</dd>
</dl>
<p><b>mkc.prog.mk</b> includes <b>mkc.files.mk</b> and therefore supports all variables supported by it.</p>
<p>The order of options passed to the C compiler: <b>CPPFLAGS0</b>, <b>CPPFLAGS</b>, <b>CPPFLAGS_&lt;project&gt;</b>, <b>CFLAGS.ssp</b>, <b>CFLAGS.pie</b>, <b>CFLAGS.warns</b>, <b>CFLAGS</b>, <b>CFLAGS_&lt;project&gt;</b>, <b>CFLAGS.pic</b> (for shared objects), <b>COPTS</b>, <b>COPTS_&lt;project&gt;</b></p>
<p>The order of options passed to the C++ compiler: <b>CPPFLAGS0</b>, <b>CPPFLAGS</b>, <b>CPPFLAGS_&lt;project&gt;</b>, <b>CXXFLAGS.ssp</b>, <b>CXXFLAGS.pie</b>, <b>CXXFLAGS.warns</b>, <b>CXXFLAGS</b>, <b>CXXFLAGS_&lt;project&gt;</b>, <b>CXXFLAGS.pic</b> (for shared objects), <b>COPTS</b>, <b>COPTS_&lt;project&gt;</b></p> <h3>mkc.lib.mk</h3>
<p>The include file <b>mkc.lib.mk</b> has support for building a static and dynanic library or DLL. <b>mkc.lib.mk</b> uses the following variables:</p>
<dl> 
<dt>DPINCDIRS</dt> 
<dd>See LIBDEPS in section <b>mk.subprj.mk</b>.</dd> 
<dt>DPLDADD</dt> 
<dd>See LIBDEPS in section <b>mk.subprj.mk</b>.</dd> 
<dt>DPLIBDIRS</dt> 
<dd>See LIBDEPS in section <b>mk.subprj.mk</b>.</dd> 
<dt>EXPORT_SYMBOLS</dt> 
<dd>Only symbols listed in a specified file (one symbol per line) are exported. Empty lines and comments started with # symbol are ignored. This variable has no effect on some platforms. By default all symbols are exported. &lt;<i>M</i>&gt; []</dd> 
<dt>LDADD LDADD_&lt;project&gt;</dt> 
<dd>Additional objects. See <b>mkc.prog.mk</b></dd> 
<dt>LDFLAGS LDFLAGS_&lt;project&gt;</dt> 
<dd>Additional linker flags. See <b>mkc.prog.mk</b></dd> 
<dt>LIB</dt> 
<dd>The name of the library to build. &lt;<i>M</i>&gt;</dd> 
<dt>LIBDIR</dt> 
<dd>See <i>Common variables </i>and<i> mkc.files.mk</i> sections.</dd> 
<dt>LIBGRP</dt> 
<dd>Library group. If <b>bmake</b> is run by an unprivileged user, it defaults to <i>`id -g`</i>. &lt;<i>Iu</i>&gt;</dd> 
<dt>LIBMODE</dt> 
<dd>Library mode. &lt;<i>Iu</i>&gt; [<i>${NONBINMODE}</i>]</dd> 
<dt>LIBOWN</dt> 
<dd>Library owner. If <b>bmake</b> is run by an unprivileged user, it defaults to <i>`id -u`</i>. &lt;<i>Iu</i>&gt;</dd> 
<dt>MAN</dt> 
<dd>The manual pages to be installed (use a .1 - .9 suffix). &lt;<i>M</i>&gt;</dd> 
<dt>MKDLL</dt> 
<dd>If &quot;yes&quot;, build and install the dynamically loaded library (&lt;lib&gt;.so) instead of shared library. If &quot;only&quot;, do not make static library. &lt;<i>M</i>&gt; [<i>no</i>]</dd> 
<dt>MKSHLIB</dt> 
<dd>If not &quot;no&quot;, build and install shared library provided that SHLIB_MAJOR is defined. &lt;<i>IMu</i>&gt; [<i>yes</i>] (for MACHINE_ARCHs that support it)</dd> 
<dt>MKSTATICLIB</dt> 
<dd>If not &quot;no&quot;, build and install static library. &lt;<i>IMu</i>&gt; [<i>yes</i>]</dd> 
<dt>MKPICLIB</dt> 
<dd>If not &quot;no&quot;, build and install *_pic.a library. &lt;<i>IMu</i>&gt; [<i>no</i>]</dd> 
<dt>MKPROFILELIB</dt> 
<dd>If &quot;no&quot;, don't build or install the profiling (*_p.a) libraries. &lt;<i>Iu</i>&gt; [<i>no</i>]</dd> 
<dt>SHLIBMODE</dt> 
<dd>Shared library mode. &lt;<i>Iu</i>&gt;</dd> 
<dt>SHLIB_MAJOR</dt> 
<dd>Major shared library number. If unset, shared library is not built. &lt;<i>M</i>&gt;</dd> 
<dt>SHLIB_MINOR</dt> 
<dd>Minor shared library number. &lt;<i>M</i>&gt; [<i>0</i>]</dd> 
<dt>SHLIB_TEENY</dt> 
<dd>Minor shared library number. &lt;<i>M</i>&gt; [<i></i>]</dd> 
<dt>SRCS</dt> 
<dd>List of source files to build the library. Suffix types <br/> .s, .c, and .f are supported. Note, .s files are preferred <br/> to .c files of the same name. &lt;<i>M</i>&gt;</dd>
</dl>
<p>Static libraries are <b>ranlib</b>'d when made. <b>mkc.lib.mk</b> includes <b>mkc.files.mk</b> and therefore supports all its variables as well. After creaion of libraries <i>${.CURDIR:T}.done</i> file is created and used for handling inter-project (See <b>LIBDEPS</b> variable) dependencies.</p>
<p>The order of options passed to the C and C++ compilers are the same as in <b>mkc.prog.mk</b>.</p> <h3>mkc.subprj.mk</h3>
<p>The include file <b>mkc.subprj.mk</b> handles subprojects (subdirectories) organized as a dependency graph. It provides all targets provided by <b>mkc.prog.mk</b>. Variable SUBPRJ contains a list of pairs <i>depdir:dir</i> which mean that subproject <i>dir</i> depends on <i>depdir.</i> <b>mkcmake all</b> command will build all subprojects listed in SUBPRJ in a correct order (starting with subprojects having no dependencies and so on). There is also a target which allows the command <i>bmake &lt;subdir&gt;</i> where &lt;subdir&gt; is any directory listed in the variable SUBPRJ. The following targets are also provided: &lt;target&gt;-&lt;subdir&gt; where &lt;target&gt; is either of the following: all, clean, cleandir, depend, installdirs, install, uninstall and filelist. Also provided are: targets nodeps-&lt;target&gt;-&lt;subdir&gt; and subdir-&lt;target&gt;-&lt;subdir&gt;. Difference between &lt;target&gt;-&lt;subdir&gt; and nodeps-&lt;target&gt;-&lt;subdir&gt; is that <b>mkcmake &lt;target&gt;-&lt;subdir&gt;</b> runs the specified &lt;target&gt; for &lt;subdir&gt; and all its dependencies while <b>mkcmake nodeps-&lt;target&gt;-&lt;subdir&gt;</b> -- only for &lt;subdir&gt;. A target subdir-&lt;target&gt;-&lt;subdir&gt; is a synonym for nodeps-&lt;target&gt;-&lt;subdir&gt; See <i>examples/hello_dictd</i> subdirectory for the sample of use.</p>
<p><b>mkc.subprj.mk</b> provides the following variables:</p>
<dl> 
<dt>ALLTARGETS</dt> 
<dd>A list of targets for which pre_*, do_* and post_* counterparts exist, for example, pre_all, do_all and post_all. pre_* target runs before do_* target which in turn runs before post_*. Unless action is provided for do_* targets they implement the standard behaviour of <b>mk-configure</b>. No action is provided for targets pre_* and post_*, so they are for user's extensions. The standard behaviour for ${ALLTARGETS} may also be extended by adding new prerequisites to targets do_*.</dd> 
<dt>COMPATLIB</dt> 
<dd>Subproject's basename for compatibility library. If this variable is set, MKC_SOURCE_FUNCLIBS and FEATURES do not change SRCS for subprojects other than ${COMPATLIB}. &lt;<i>M</i>&gt; [<i></i>]</dd> 
<dt>EXPORT_VARNAMES</dt> 
<dd>List of variables to export before running make for subdirectories. &lt;<i>Mu</i>&gt; [<i>MKC_CACHEDIR</i>SRCTOP<i>OBJTOP</i>STATICLIBS<i>COMPATLIB</i>]</dd> 
<dt>INTERNALLIBS</dt> 
<dd>A list of subprojects (basenames) with internal libraries. These libraries are static and not installed by target &quot;install&quot;. &lt;<i>M</i>&gt; [<i></i>]</dd> 
<dt>LIBDEPS</dt> 
<dd>A list of library dependencies. Each token is a colon-separated pair. Its first component is a library subproject (dependency), the second one is the subproject for library or executable. The value of this variable is automatically added to SUBPRJ. Library dependencies listed in LIBDEPS automatically change CPPFLAGS0, LDFLAGS0 and LDADD0 of approptiate subprojects. &lt;<i>M</i>&gt; Suppose, we have &lt;library:program&gt; pair in LIBDEPS, also suppose that variable <b>library</b> is set to &quot;library&quot; subdirectory and variable <b>program</b> is set to &quot;program&quot; subdirectory. ${SRCDIR_library}/linkme.mk file is automatically included from ${SRCDIR_program}/Makefile if it exists. In this file DPLDADD [<i>${library:T:S/^lib//}</i>], DPLIBDIRS [<i>${OBJDIR_${library:S,/,_,g}}</i>] and DPINCDIRS [<i>${SRCDIR_${library:S,/,_,g}} ${OBJDIR_${library:S,/,_,g}}</i>], may be set to non-default values. These three variables then changes LDADD0, LDFLAGS0 and CPPFLAGS0 respectively in subproject &quot;program&quot;. The dependency graph specified by variable LIBDEPS is available to all subproject via environment.</dd> 
<dt>MKRELOBJDIR</dt> 
<dd>If &quot;yes&quot;, object directories ${OBJTOP}/<i>dir</i> are used. Unlike MAKEOBJDIRPREFIX object directories do not contain top-level ${.CURDIR} in paths. &lt;<i>Iu</i>&gt; [<i>no</i>]</dd> 
<dt>NODEPS</dt> 
<dd>This variable specifies a list of patterns that describes edges from dependency graph in <i>targdep-prjdep</i>:<i>targ-prj</i> or <i>targ-prj</i>:<i>targ</i> formats to be excluded from dependency graph. &lt;<i>M</i>&gt; []</dd> 
<dt>NOEXPORT_VARNAMES</dt> 
<dd>List of variables excluded from EXPORT_VARNAMES. &lt;<i>Mu</i>&gt; [<i></i>]</dd> 
<dt>NOSUBDIR</dt> 
<dd>If for some reason you want to exclude some subdirectories from build, list them in this variable. &lt;<i>U</i>&gt; [<i></i>]</dd> 
<dt>OBJDIR_&lt;dir&gt;</dt> 
<dd>Value of ${.OBJDIR} inside <i>dir</i> subdirectory. Slash symbols inside &lt;dir&gt; are replaced with underlines. In addition, OBJDIR_&lt;dir:T&gt; variable is set to ${OBJDIR_&lt;dir&gt;} if ${SHORTPRJNAME} is &quot;yes&quot;.</dd> 
<dt>SHORTPRJNAME</dt> 
<dd>If &quot;yes&quot;, special targets with last component of the subprojects are provided. &lt;<i>Im</i>&gt; [<i>yes</i>]</dd> 
<dt>SRCDIR_&lt;dir&gt;</dt> 
<dd>Value of ${.CURDIR} inside <i>dir</i> subdirectory. Slash symbols inside &lt;dir&gt; are replaced with underlines. In addition, SRCDIR_&lt;dir:T&gt; variable is set to ${SRCDIR_&lt;dir&gt;} if ${SHORTPRJNAME} is &quot;yes&quot;.</dd> 
<dt>STATICLIBS</dt> 
<dd>A list of subprojects (basenames) with static libraries. If dependency is mentioned in this variable, the suffix _pic is automatically added for PIE-executables or shared libraries that depend on this library. This variable is automatically passed to subprojects via environment. &lt;<i>Mu</i>&gt; [<i></i>]</dd> 
<dt>SUBPRJ</dt> 
<dd>List of subprojects (subdirectories) and dependencies. If the subdirectory doesn't exist the subproject becomes &quot;virtual&quot; and may be used to group several subprojects into a new virtual one. &lt;<i>M</i>&gt;</dd> 
<dt>SUBPRJ_DFLT</dt> 
<dd>List of projects built and installed by default. The default is all projects listed in SUBPRJ. &lt;<i>IMu</i>&gt;</dd> 
<dt>SUBPRJSRCTOP</dt> 
<dd>This variables contains ${.CURDIR} directory and is passed to subprojects. &lt;<i>I</i>&gt; [<i>${.CURDIR}</i>]</dd> 
<dt>TARGETS</dt> 
<dd>A list of recursive targets. &quot;Recursive&quot; means that the target will be called for all subproject recursively (See <b>mkc.subprj.mk</b> and <b>mkc.subdir.mk</b>). &lt;<i>Im</i>&gt; [<i>all</i>, <i>install</i>, <i>installdirs</i>, <i>uninstall</i>, <i>clean</i>, <i>cleandir</i>, <i>depends</i>, <i>test</i>, <i>configure</i>, <i>filelist</i>, <i>obj</i>] By setting this variable in the Makefile one can add new targets for special purposes, for example, static code analysis, partial builds etc.</dd>
</dl>
<p><b>mkc.subprj.mk</b> provides the following targets:</p>
<dl> 
<dt>&lt;subdir&gt; and &lt;subdir:T&gt;</dt> 
<dd>&lt;subdir&gt; is a subdirectory listed in SUBDIR or SUBPRJ. This target is equivalent to all-&lt;subdir&gt;. &lt;subdir:T&gt; means the last component of the directory and is created if ${SHORTPRJNAME} is &quot;yes&quot;.</dd> 
<dt>&lt;target&gt;-&lt;subdir&gt;</dt> 
<dd>Runs the specified &lt;target&gt; for the specified &lt;subdir&gt;. The target &lt;target&gt;-&lt;subdir:T&gt; is provided if ${SHORTPRJNAME} is &quot;yes&quot;.</dd> 
<dt>subdir-&lt;target&gt;-&lt;subdir&gt; and nodeps-&lt;target&gt;-&lt;subdir&gt;</dt> 
<dd>Runs the specified &lt;target&gt; for the specified &lt;subdir&gt; without dependencies. Targets subdir-&lt;target&gt;-&lt;subdir:T&gt; and nodeps-&lt;target&gt;-&lt;subdir:T&gt; are provided if ${SHORTPRJNAME} is &quot;yes&quot;.</dd> 
<dt>print_deps</dt> 
<dd>Outputs the dependency graph on targets in <a href="/docs/linux/man/1-tsort/">tsort</a>(1) format taking NODEPS and NOSUBDIR variables into account.</dd>
</dl> <h3>mkc.subdir.mk</h3>
<p>The include file <b>mkc.subdir.mk</b> contains the default targets for building subdirectories. It provides the same targets as <b>mkc.prog.mk</b>. For all of the directories listed in the variable SUBDIR, the specified directory will be visited and the target made. There is also a default target which allows the command <i>bmake &lt;subdir&gt;</i> where <i>&lt;subdir&gt;</i> <br/> is any directory listed in the variable SUBDIR. As a special case, the use of a token .WAIT as an entry in SUBDIR acts as a synchronization barrier when multiple make jobs are run; subdirs before the .WAIT must complete before any subdirs after .WAIT are started. See <b><a href="/docs/linux/man/1-bmake/">bmake</a>(1)</b> for some caveats on use of .WAIT and other special sources. SUBDIR variable is provided as well as all variables provided by mkc.subprj.mk except SUBPRJ.</p>
<dl> 
<dt>SUBDIR</dt> 
<dd>List of subdirectories &lt;<i>M</i>&gt; <b>mkc.subprj.mk</b></dd>
</dl> <h3>mkc.configure.mk</h3>
<p><b>mkc.configure.mk</b> is an auxiliary include file for checking platform's features like headers, function or variable declarations, function implementation in a particular libraries, data types sizes etc. This include file is included by <b>mkc.prog.mk</b> and <b>mkc.lib.mk</b> automatically but in some cases it makes sense to include it explicitly. <b>mkc.configure.mk</b> itself includes <b>mkc.init.mk</b>, then <b>mkc.conf.mk</b> , and finally internal include file which updates <b>CPPFLAGS</b>, <b>CFLAGS</b>, <b>LDADD</b> and <b>SRCS</b>. <b>mkc.configure.mk</b> supports the following variables.</p>
<dl> 
<dt>MKCHECKS</dt> 
<dd>If &quot;no&quot;, none of the checks are performed. It is set to &quot;yes&quot; unless target is &quot;clean&quot; and &quot;cleandir&quot;.</dd> 
<dt>MKC_CACHEDIR</dt> 
<dd>Directory where intermediate and cache files are created. It defaults to ${.OBJDIR}. By default MKC_CACHEDIR variable is exported for subprojects. As a result cache files for subprojects are created in the top-level directory. If cache directory doesn't exist, it is created automatically.</dd> 
<dt>MKC_CHECK_BUILTINS</dt> 
<dd><b>mk-configure</b> provides a number of built-in custom checks, that is, source files to compile or scripts to run in order to check for something. Checks listed in MKC_CHECK_BUILTINS will be run.</dd>
</dl>
<p>Avalable values:</p><dl> 
<dt><b>prog_flex</b>, <b>prog_bison</b>, <b>prog_gawk</b>, <b>prog_gm4</b>, <b>prog_gmake</b></dt> 
<dd>Find flex, bison, GNU awk, GNU m4 or GNU make respectively by analysing program's help and/or version messages. If found, BUILTIN.prog_&lt;progname&gt; is set to the path, otherwise it is set to empty string. Note that <i>gawk</i> may be found as <i>awk</i>, <i>bison</i> as <i>yacc</i>, <i>gm4</i> as <i>m4</i>, <i>flex</i> as <i>lex</i> and <i>gmake</i> as <i>make</i>.</dd> 
<dt><b>prog_mkdep</b>, <b>prog_nbmkdep</b></dt> 
<dd>Find traditional BSD <a href="/docs/linux/man/1-mkdep/">mkdep</a>(1) or recent NetBSD version of it respectively.</dd> 
<dt><b>endianness</b></dt> 
<dd>BUILTIN.endianness variable is set to either <i>little</i>, <i>big</i> or <i>unknown</i> depending on a hardware.</dd>
</dl> <dl> 
<dt>MKC_CHECK_CC_OPTS</dt> 
<dd>A list of C compiler options to check. If ${CC} -c support the specified option, variable HAVE_CC_OPT.&lt;option:S/=/_/g&gt; is set to 1 and 0 otherwise. Double underline in the option is considered as a single space character.  <pre>Ex.
  MKC_CHECK_CC_OPTS = -Wall -errwarn=%all --param__ssp-buffer-size=1
Res.
 HAVE_CC_OPT.-Wall=1
 HAVE_CC_OPT.-errwarn_%all=0
 HAVE_CC_OPT.--param__ssp-buffer-size_1=1
    </pre>  </dd> 
<dt>MKC_CHECK_CCLD_OPTS</dt> 
<dd>Same as MKC_CHECK_CC_OPTS except that option &quot;-c&quot; is not passed to the compiler, so, executable is created. As a result HAVE_CCLD_OPT.&lt;option:S/=/_/g&gt; is set to 1 or 0.</dd> 
<dt>MKC_CHECK_CUSTOM</dt> 
<dd>A list of custom checks (list of names). MKC_CUSTOM_FN.&lt;custom_check_name&gt; is a &quot;C&quot; or &quot;C++&quot; source filename or an executable program for your custom check, e.g., filename.c, filename.cc, subdir/filename.cxx, filename.C, filename.cpp or subdir/executable_script. <b>mk-configure</b> tries to compile or run the specified file and sets CUSTOM.&lt;custom_check_name&gt; variable to 1, 0 or other value. If MKC_CUSTOM_FN.&lt;custom_check_name&gt; is unset, it defaults to custom_check_name.c. Also -DCUSTOM_&lt;CUSTOM_CHECK_NAME&gt;=1 is added to CPPFLAGS if the specified check succeeded unless MKC_NOAUTO is set to 1 and MKC_CUSTOM_NOAUTO.&lt;custom_check_name&gt; is set to &quot;yes&quot;. Here &lt;CUSTOM_CHECK_NAME&gt; is uppercase for &lt;custom_check_name&gt;. If MKC_CUSTOM_LINK.&lt;custom_check_name&gt; is &quot;yes&quot;, then C or C++ source file is compiled and linked into executable. Also, CPPFLAGS, CFLAGS, CXXFLAGS, LDFLAGS, LDADD, MKC_CUSTOM_CPPFLAGS.&lt;custom_check_name&gt;, MKC_CUSTOM_CFLAGS.&lt;custom_check_name&gt;, MKC_CUSTOM_CXXFLAGS.&lt;custom_check_name&gt;, MKC_CUSTOM_LDFLAGS.&lt;custom_check_name&gt; and MKC_CUSTOM_LDADD.&lt;custom_check_name&gt; flags are passed to the compiler. Normally cache file name contains &lt;custom_check_name&gt; unless MKC_CUSTOM_CACHE.&lt;custom_check_name&gt; is set to something else.  <pre> Ex.  MKC_CHECK_CUSTOM+=               nested_funcs
      MKC_CUSTOM_FN.nested_funcs=      nested_funcs.c
      MKC_CUSTOM_FN.script_check=      checks/script_check
 Res. CUSTOM.nested_funcs=        1
      CUSTOM.script_check=        0
      CFLAGS+= -DCUSTOM_NESTED_FUNCS=1
    </pre> <p>Note that script for the check should be an executable file.</p> </dd> 
<dt>MKC_CHECK_CXX_OPTS</dt> 
<dd>Same as MKC_CHECK_CC_OPTS but for C++ compiler. As a result HAVE_CXX_OPT.&lt;option:S/=/_/g&gt; is set to 1 or 0.</dd> 
<dt>MKC_CHECK_CXXLD_OPTS</dt> 
<dd>Same as MKC_CHECK_CCLD_OPTS but for C++ compiler. As a result HAVE_CXXLD_OPT.&lt;option:S/=/_/g&gt; is set to 1 or 0.</dd> 
<dt>MKC_CHECK_DEFINES</dt> 
<dd>List of define:header to check. &lt;header&gt; part is optional. <p>As a result of the check bmake's variable HAVE_DEFINE.&lt;define&gt;.&lt;header&gt; (or HAVE_DEFINE.&lt;define&gt;) is set to either 0 or 1. <br/> &lt;header&gt;: tr|./|__|g <br/> Also -DHAVE_DEFINE_&lt;DEFINE&gt;_&lt;HEADER&gt;=1 or -DHAVE_DEFINE_&lt;DEFINE&gt;=1 is added to CPPFLAGS if the specified define was detected unless MKC_NOAUTO is set to 1. <br/> &lt;HEADER&gt;: tr|a-z./|A-Z__|g <br/> &lt;DEFINE&gt;: tr|a-z|A-Z|g</p>  <pre> Ex:  MKC_CHECK_DEFINES += RTLD_LAZY:dlfcn.h __GNUC__ _MSC_VER_
 Res: HAVE_DEFINE.RTLD_LAZY.dlfcn_h = 1
      HAVE_DEFINE.__GNUC__          = 1
      HAVE_DEFINE._MSC_VER_         = 0
      CFLAGS += -DHAVE_DEFINE_RTLD_LAZY_DLFCN_H=1 \
                -DHAVE_DEFINE___GNUC__=1
    </pre>  </dd> 
<dt>MKC_CHECK_FUNCLIBS</dt> 
<dd>List of &lt;function&gt;:&lt;library&gt; pairs to check, &lt;library&gt; part is optional. If &lt;library&gt; is present, presense of &lt;function&gt; in libc is also checked automatically. <p>As a result of the check bmake's variable HAVE_FUNCLIB.&lt;function&gt;.&lt;library&gt; (or HAVE_FUNCLIB.&lt;function&gt;) is set to either 0 or 1.</p> <p>If &lt;function&gt; is found in &lt;library&gt; but not in libc or &lt;function&gt; is &quot;main&quot; and is found in &lt;library&gt;, &quot;-l&lt;library&gt;&quot; is automatically added to LDADD unless &lt;function&gt;:&lt;library&gt; is listed in MKC_NOAUTO_FUNCLIBS or MKC_NOAUTO_FUNCLIBS is equal to 1 or MKC_NOAUTO is set to 1</p>  <pre> Ex:  MKC_CHECK_FUNCLIBS  += strlcat fgetln getline getopt_long
      MKC_CHECK_FUNCLIBS  += crypt:crypt dlopen:dl nanosleep:rt
      MKC_CHECK_FUNCLIBS  += ftime:compat gettimeofday
      MKC_NOAUTO_FUNCLIBS += ftime:compat
 Res: HAVE_FUNCLIB.strlcat      = 1
      HAVE_FUNCLIB.fgetln       = 1
      HAVE_FUNCLIB.getline      = 0
      HAVE_FUNCLIB.getopt_long  = 1
      HAVE_FUNCLIB.crypt        = 0
      HAVE_FUNCLIB.crypt.crypt  = 1
      HAVE_FUNCLIB.dlopen       = 1
      HAVE_FUNCLIB.dlopen.dl    = 0
      HAVE_FUNCLIB.nanosleep    = 1
      HAVE_FUNCLIB.nanosleep.rt = 1
      HAVE_FUNCLIB.ftime        = 0
      HAVE_FUNCLIB.ftime.compat = 1
      HAVE_FUNCLIB.gettimeofday = 1
      LDADD += -lcrypt
    </pre>  </dd> 
<dt>MKC_CHECK_FUNCS&lt;N&gt;</dt> 
<dd>List of &lt;func&gt;:&lt;header&gt; to check. &lt;header&gt; part is optional. Here &lt;N&gt; means the number of arguments. As a result of the check bmake's variable HAVE_FUNC&lt;N&gt;.&lt;func&gt;.&lt;header&gt; (or HAVE_FUNC&lt;N&gt;.&lt;func&gt;) is set to either 0 or 1. <br/> &lt;header&gt;: tr|./|__|g <br/> Also -DHAVE_FUNC&lt;N&gt;_&lt;FUNC&gt;_&lt;HEADER&gt;=(0 or 1) (or -DHAVE_FUNC&lt;N&gt;_&lt;FUNC&gt;=(0 or 1)) is added to CPPFLAGS if the specified function was detected unless MKC_NOAUTO is set to 1. If MKC_FUNC_OR_DEFINE.&lt;func&gt; is &quot;yes&quot;, equivalent define leads to the same results. <br/> &lt;HEADER&gt;: tr|a-z./|A-Z__|g  <pre> Ex:  MKC_CHECK_FUNCS2 += fgetln:stdio.h
      MKC_CHECK_FUNCS6 += pselect:sys/select.h
      MKC_CHECK_FUNCS1 += htobe32:sys/endian.h
      MKC_FUNC_OR_DEFINE.htobe32 += yes
 Res: HAVE_FUNC2.fgetln.stdio_h = 1
      HAVE_FUNC6.pselect.sys_select_h = 1
      HAVE_FUNC1.htobe32.sys_endian_h=1
      CFLAGS += -DHAVE_FUNC2_FGETLN_STDIO_H=1 \
             += -DHAVE_FUNC6_PSELECT_SYS_SELECT_H=1 \
	     += -DHAVE_FUNC1_HTOBE32_SYS_ENDIAN_H
    </pre>  </dd> 
<dt>MKC_CHECK_HEADER_FILES</dt> 
<dd>Same as <b>MKC_CHECK_HEADERS</b> but <i>$CC -E</i> is used for checking instead of <i>$CC -c</i>. Also, HAVE_HEADER_FILE.&lt;header&gt; variables and HAVE_HEADER_FILE&lt;HEADER&gt; defines are set.</dd> 
<dt>MKC_CHECK_HEADERS</dt> 
<dd>List of headers to check with the help of <i>$CC -c</i>. As a result of the check bmake's variable <b>HAVE_HEADER.&lt;header&gt;</b> is set to either 0 or 1. <br/> &lt;header&gt;: tr|./|__|g <br/> Also -DHAVE_HEADER_&lt;HEADER&gt;=(0 or 1) is added to CPPFLAGS unless MKC_NOAUTO is set to 1. <br/> &lt;HEADER&gt;: tr|a-z./|A-Z__|g  <pre> Ex:  MKC_CHECK_HEADERS += sys/time.h fcntl.h execinfo.h
 Res: HAVE_HEADER.sys_time_h = 1
      HAVE_HEADER.fcntl_h    = 1
      HAVE_HEADER.execinfo_h = 1
      CFLAGS += -DHAVE_HEADER_SYS_TIME_H=1 -DHAVE_HEADER_FCNTL=1
    </pre>  </dd> 
<dt>MKC_CHECK_MEMBERS</dt> 
<dd>List of &lt;type&gt;.&lt;member&gt;:&lt;header&gt; to check. &lt;header&gt; part is optional. <p>As a result of the check bmake's variable HAVE_MEMBER.&lt;type&gt;_&lt;member&gt;.&lt;header&gt; (or HAVE_MEMBER.&lt;type&gt;_&lt;member&gt;) is set to either 0 or 1 depending on the result. <br/> &lt;header&gt;: tr|./|__|g <br/> Also -DHAVE_MEMBER_&lt;TYPE&gt;_&lt;MEMBER&gt;_&lt;HEADER&gt;=1 (or -DHAVE_MEMBER_&lt;TYPE&gt;_&lt;MEMBER&gt;=1) is added to CPPFLAGS if the specified member was found in appropriate type unless MKC_NOAUTO is set to 1. <br/> &lt;HEADER&gt;: tr|a-z./|A-Z__|g <br/> &lt;TYPE&gt;: tr|a-z./|A-Z__|g <br/> &lt;MEMBER&gt;: tr|a-z./|A-Z__|g</p>  <pre>   Ex:  MKC_CHECK_VARS += struct-ifreq.ifr_ifrn.ifrn_name:net/if.h
        MKC_CHECK_VARS += struct-tm.tm_isdst:time.h
   Res: HAVE_MEMBER.struct_ifreq_ifr_ifrn_ifrn_name.net_if_h=1
        HAVE_MEMBER.struct_tm_tm_isdst.time_h=1
        CFLAGS += -DHAVE_MEMBER_STRUCT_IFREQ_IFR_IFRN_IFRN_NAME_NET_IF_H=1
        CFLAGS += -DHAVE_MEMBER_STRUCT_TM_TM_ISDST_TIME_H=1
    </pre>  </dd> 
<dt>MKC_CHECK_PROGS</dt> 
<dd>List of &lt;progname&gt;s to check. As a result of the check bmake's variable HAVE_PROG.&lt;progname&gt; is set to either 1 (true) or 0 (false). Also PROG.&lt;progname&gt; is set to a full path of a program or to an empty string.  <pre> Ex:  MKC_CHECK_PROGS += lua ruby gawk runawk
 Res: HAVE_PROG.lua             = 1
      PROG.lua                  = /usr/pkg/bin/lua
      HAVE_PROG.ruby            = 0
      HAVE_PROG.gawk            = 1
      PROG.gawk                 = /usr/bin/gawk
      HAVE_PROG.runawk          = 1
      PROG.runawk               = /usr/pkg/bin/runawk
    </pre> <p>If MKC_PROG.id.&lt;progname&gt; is set to, e.g, &lt;prog_id&gt;, then HAVE_PROG.&lt;prog_id&gt; and PROG.&lt;prog_id&gt; are set. MKC_PROG.id.&lt;progname&gt; also changes cache file names.</p> </dd> 
<dt>MKC_CHECK_PROTOTYPES</dt> 
<dd>A list of checks (list of names) for C function prototypes. MKC_PROTOTYPE_FUNC.&lt;name&gt; is a C function prototype. MKC_PROTOTYPE_HEADERS.&lt;name&gt; is a list of headers separated by space or comma. mk-configure verifies that the specified prototype is correct and if so, HAVE_PROTOTYPE.&lt;name&gt; bmake variable is set to 1 and -DHAVE_PROTOTYPE_&lt;NAME&gt;=1 is added to CPPFLAGS unless MKC_NOAUTO is set to 1. Otherwise, HAVE_PROTOTYPE.&lt;name&gt; variable is set to 0.  <pre>Ex.
  MKC_CHECK_PROTOTYPES = posix_iconv const_iconv
  MKC_PROTOTYPE_FUNC.posix_iconv =  
    size_t iconv(iconv_t,char**,size_t*,char**,size_t*)
  MKC_PROTOTYPE_FUNC.const_iconv =  
    size_t iconv(iconv_t,const char**,size_t*,char**,size_t*)
  MKC_PROTOTYPE_HEADERS.posix_iconv = iconv.h
  MKC_PROTOTYPE_HEADERS.const_iconv = iconv.h
Res.
 HAVE_PROTOTYPE.posix_iconv=0
 HAVE_PROTOTYPE.const_iconv=1
 CFLAGS += -DHAVE_PROTOTYPE_CONST_ICONV=1
    </pre>  </dd> 
<dt>MKC_CHECK_SIZEOF</dt> 
<dd>List of &lt;type&gt;:&lt;header&gt; to check. &lt;header&gt; part is optional. <p>As a result of the check bmake's variable SIZEOF.&lt;type&gt;.&lt;header&gt; (or SIZEOF.&lt;type&gt;) is set to the data type size or string &quot;failed&quot;. <br/> &lt;type&gt;: tr|*-|P_|g <br/> &lt;header&gt;: tr|/.|__|g <br/> Also -DSIZEOF_&lt;TYPE&gt;_&lt;HEADER&gt;=&lt;failed|1|2|...&gt; (or -DSIZEOF_&lt;TYPE&gt;=&lt;failed|1|2|...&gt;) is added to CPPFLAGS if sizeof() check was successful unless MKC_NOAUTO is set to 1 <br/> &lt;TYPE&gt;: tr|a-z*-|A-ZP_|g <br/> &lt;HEADER&gt;: tr|a-z/.|A-Z__|g</p>  <pre> Ex:  MKC_CHECK_SIZEOF += void*
      MKC_CHECK_SIZEOF += long-long off_t:sys/types.h
 Res: SIZEOF.voidP             = 4
      SIZEOF.long_long         = 4
      SIZEOF.off_t.sys_types_h = 8
      CFLAGS += -DSIZEOF_VOIDP=4 \
                -DSIZEOF_LONG_LONG=4 \
                -DSIZEOF_OFF_T_SYS_TYPES_H=8
    </pre>  </dd> 
<dt>MKC_CHECK_TYPES</dt> 
<dd>List of type:header to check. &lt;header&gt; part is optional. <p>As a result of the check bmake's variable HAVE_TYPE.&lt;type&gt;.&lt;header&gt; (or HAVE_TYPE.&lt;type&gt;) is set to either 0 or 1. <br/> &lt;header&gt;: tr|./|__|g</p> <p>Also -DHAVE_TYPE_&lt;TYPE&gt;_&lt;HEADER&gt;=1 (or -DHAVE_TYPE_&lt;TYPE&gt;=1) is added to CPPFLAGS if the specified type was detected unless MKC_NOAUTO is set to 1. <br/> &lt;HEADER&gt;: tr|a-z./|A-Z__|g <br/> &lt;TYPE&gt;: tr|a-z|A-Z|g</p>  <pre> Ex:  MKC_CHECK_TYPES += size_t:string.h
 Res: HAVE_TYPE.size_t.string_h = 1
      CFLAGS += -DHAVE_TYPE_SIZE_T_STRING_H=1
    </pre>  </dd> 
<dt>MKC_CHECK_VARS</dt> 
<dd>List of variable:header to check. &lt;header&gt; part is optional. <p>As a result of the check bmake's variable HAVE_DEFINE.&lt;variable&gt;.&lt;header&gt; (or HAVE_DEFINE.&lt;variable&gt;) is set to either 0 or 1 <br/> &lt;header&gt;: tr|./|__|g <br/> Also -DHAVE_DEFINE_&lt;VARIABLE&gt;_&lt;HEADER&gt;=1 (or -DHAVE_DEFINE_&lt;VARIABLE&gt;=1) is added to CPPFLAGS if the specified variable was detected unless MKC_NOAUTO is set to 1. <br/> &lt;HEADER&gt;: tr|a-z./|A-Z__|g</p>  <pre> Ex:  MKC_CHECK_VARS += sys_errlist:errno.h
 Res: HAVE_VAR.sys_errlist.errno_h = 1
      CFLAGS += -DHAVE_VAR_SYS_ERRLIST_ERRNO_H
    </pre>  </dd> 
<dt>MKC_COMMON_DEFINES</dt> 
<dd>List of defines always passed to compiler in MKC_CHECK_{DEFINES,VARS,FUNCS&lt;N&gt;,SIZEOF} checks.  <pre>   Ex: MKC_COMMON_DEFINES += -D_GNU_SOURCE -D_FILE_OFFSET_BITS=64 # Linux
       MKC_COMMON_DEFINES += -D_ALL_SOURCE # Interix
    </pre>  </dd> 
<dt>MKC_COMMON_DEFINES.&lt;OPSYS&gt;</dt> 
<dd>The same as MKC_COMMON_DEFINES but only for OPSYS (uname -s).  <pre>   Ex: MKC_COMMON_DEFINES.Linux   += -D_GNU_SOURCE -D_FILE_OFFSET_BITS=64
       MKC_COMMON_DEFINES.Interix += -D_ALL_SOURCE
    </pre>  </dd> 
<dt>MKC_COMMON_HEADERS</dt> 
<dd>List of header files always #include'd to the test .c file in MKC_CHECK_{DEFINES,VARS,FUNCS&lt;N&gt;,SIZEOF} checks. The default value is an empty list.  <pre>  Ex: MKC_COMMON_HEADERS += unistd.h stdlib stdio.h string.h
      MKC_CHECK_SIZEOF   += offs_t size_t ssize_t
    </pre>  </dd> 
<dt>MKC_CUSTOM_DIR</dt> 
<dd>Directory with custom checks source files. See MKC_CHECK_CUSTOM. It defaults to ${.CURDIR}.</dd> 
<dt>MKC_DELETE_TMPFILES</dt> 
<dd>If set to 1, temporary files are removed.</dd> 
<dt>MKC_FEATURES</dt> 
<dd>This is a list of &quot;features&quot; required by project. In general, a feature is something that has problems with portability. This may be a function name or header missing on some platforms, for example. What developer needs to do is to add FEATURENAME to MKC_FEATURES variable and add #include &lt;mkc_FEATURENAME.h&gt; where it is needed. Internally, system requiremets are checked in the automatically included mkc_imp.f_FEATURENAME.mk file and all required actions (includes, define checks etc.) are made in mkc_FEATURENAME.h header file. Currently the following features are provided:</dd>
</dl> <dl> 
<dt><b>arc4random</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-arc4random/">arc4random</a>(3), <a href="/docs/linux/man/3-arc4random_buf/">arc4random_buf</a>(3) and <a href="/docs/linux/man/3-arc4random_uniform/">arc4random_uniform</a>(3) functions available in BSDs. If these functions are absent on your system, install libbsd library.</dd> 
<dt><b>bswap</b></dt> 
<dd>This feature provides bswap16(3), bswap32(3) and bswap64(3) functions available in *BSD.</dd> 
<dt><b>dprintf</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-dprintf/">dprintf</a>(3).</dd> 
<dt><b>efun</b></dt> 
<dd>This feature provides esetfunc(3), efopen(3), <a href="/docs/linux/man/3-ecalloc/">ecalloc</a>(3), <a href="/docs/linux/man/3-emalloc/">emalloc</a>(3), <a href="/docs/linux/man/3-erealloc/">erealloc</a>(3), ereallocarr(3), <a href="/docs/linux/man/3-estrdup/">estrdup</a>(3), estrndup(3), estrlcpy(3), estrlcat(3), easprintf(3), estrtoi(3), estrtou(3) and evasprintf(3) functions from NetBSD.</dd> 
<dt><b>err</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-err/">err</a>(3), <a href="/docs/linux/man/3-errx/">errx</a>(3), <a href="/docs/linux/man/3-verr/">verr</a>(3) and <a href="/docs/linux/man/3-verrx/">verrx</a>(3) BSD-isms.</dd> 
<dt><b>errc</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-errc/">errc</a>(3) and <a href="/docs/linux/man/3-verrc/">verrc</a>(3) BSD-isms.</dd> 
<dt><b>fgetln</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-fgetln/">fgetln</a>(3) BSD-ism.</dd> 
<dt><b>fparseln</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-fparseln/">fparseln</a>(3) BSD-ism.</dd> 
<dt><b>fts</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-fts_open/">fts_open</a>(3), <a href="/docs/linux/man/3-fts_read/">fts_read</a>(3) etc. functions available on BSDs and Linux. If it is absent on your system, you have to install libfts (both headers and library). libfts is a part of musl project.</dd> 
<dt><b>getdelim</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-getdelim/">getdelim</a>(3) from POSIX.</dd> 
<dt><b>getline</b></dt> 
<dd>This feature corresponds to <a href="/docs/linux/man/3-getline/">getline</a>(3) function which is a part of POSIX2008 unavailable on some systems. mkc_imp.f_getline.mk checks whether getline declaration is available in stdio.h and implementation is available in libc. If not, getline.c provided by mk-configure is added to SRCS and declaration is provided in mkc_getline.h header.</dd> 
<dt><b>humanize_number</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-humanize_number/">humanize_number</a>(3) function from NetBSD.</dd> 
<dt><b>libdl</b></dt> 
<dd>This feature checks whether libdl library is available and <a href="/docs/linux/man/3-dlopen/">dlopen</a>(3) is declared in dlfcn.h. If yes, -ldl is added to LDADD. mkc_libdl.h provides declarations for <a href="/docs/linux/man/3-dlopen/">dlopen</a>(3), <a href="/docs/linux/man/3-dlsym/">dlsym</a>(3), <a href="/docs/linux/man/3-dlclose/">dlclose</a>(3) etc.</dd> 
<dt><b>libl</b></dt> 
<dd>Adds -ll or -lfl to LDADD depending on which one is available. One can use this feature instead of LIBLEX variable.</dd> 
<dt><b>libm</b></dt> 
<dd>This feature checks whether libm is available and if yes, adds -lm to LDADD. Most UNIX-like systems have libm but Haiku, for example, does not. mkc_imp.f_libm.mk checks whether libm library is available and if yes, -lm is added to LDADD.</dd> 
<dt><b>macro</b></dt> 
<dd>This feature provides the following macro stolen from NetBSD. <i>__aligned(x)</i> defined as <i>__attribute__((aligned(x)))</i> if supported by compiler, <i>__always_inline</i> defined as <i>__attribute__((always_inline))</i> if supported by compiler, <i>__arraycount(a)</i> defined as <i>(sizeof(__a)/sizeof(__a[0])) ,</i> <i>__constfunc</i> defined as <i>__attribute__((const))</i> if supported by compiler, <i>__dead</i> defined as <i>__attribute__((noreturn))</i> if supported by compiler, <i>MIN(a,b)</i> and <i>MAX(a,b),</i> <i>__pure</i> defined as <i>__attribute__((pure))</i> if supported by compiler, <i>__printflike(n,m)</i> defined as <i>__attribute__((format (printf, n, m)))</i> if supported by compiler.</dd> 
<dt><b>posix_getopt</b></dt> 
<dd>It is well-known that glibc <a href="/docs/linux/man/3-getopt/">getopt</a>(3) does not conform to POSIX by default. This feature provides POSIX-ly correct getopt.</dd> 
<dt><b>progname</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-getprogname/">getprogname</a>(3) and <a href="/docs/linux/man/3-setprogname/">setprogname</a>(3) functions available in *BSD.</dd> 
<dt><b>pwdgrp</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-user_from_uid/">user_from_uid</a>(3), <a href="/docs/linux/man/3-uid_from_user/">uid_from_user</a>(3), <a href="/docs/linux/man/3-group_from_gid/">group_from_gid</a>(3), <a href="/docs/linux/man/3-gid_from_group/">gid_from_group</a>(3) functions from *BSD.</dd> 
<dt><b>raise_default_signal</b></dt> 
<dd>This feature provides function raise_default_signal(3) from NetBSD.</dd> 
<dt><b>RB SPLAY</b></dt> 
<dd>BSD systems provide sys/tree.h header where RB_* and SPLAY_* macroses are defined for red-black tree and splay. These features check whether sys/tree.h and appropriate macroses are available. If yes, mkc_RB.h and mkc_SPLAY.h include system-wide sys/tree.h, otherwise NetBSD version of sys/tree.h provided by mk-configure is included.</dd> 
<dt><b>reallocarr</b></dt> 
<dd>This feature provides reallocarr(3) function from NetBSD.</dd> 
<dt><b>reallocarray</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-reallocarray/">reallocarray</a>(3) function from OpenBSD.</dd> 
<dt><b>shquote</b></dt> 
<dd>This feature provides shquote(3) function from NetBSD.</dd> 
<dt><b>SLIST SIMPLEQ STAILQ LIST TAILQ CIRCLEQ</b></dt> 
<dd>BSD systems provide sys/queue.h header where SLIST_* etc. macroses are defined for lists and queues. These features check whether sys/queue.h and appropriate macroses are available. If yes, mkc_SLIST.h and others include system-wide sys/queue.h, otherwise NetBSD version of sys/queue.h provided by mk-configure is included.</dd> 
<dt><b>strlcat</b></dt> 
<dd>This feature corresponds to <a href="/docs/linux/man/3-strlcat/">strlcat</a>(3) function available on almost all systems except glibc-based Linux-es. mkc_imp.f_strlcat.mk checks whether strlcat declaration is available in string.h and implementation is available in libc. If not, strlcat.c provided by mk-configure is added to SRCS and declaration is provided in mkc_strlcat.h header.</dd> 
<dt><b>strlcpy</b></dt> 
<dd>Similar to strlcat.</dd> 
<dt><b>strndup</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-strndup/">strndup</a>(3) from POSIX.</dd> 
<dt><b>strsep</b></dt> 
<dd>This features provides <a href="/docs/linux/man/3-strsep/">strsep</a>(3) and stresep(3) functions.</dd> 
<dt><b>strtoi</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-strtoi/">strtoi</a>(3) function introduced in NetBSD.</dd> 
<dt><b>strtou</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-strtoi/">strtoi</a>(3) function introduced in NetBSD.</dd> 
<dt><b>vis</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-vis/">vis</a>(3), nvis(3), svis(3), snvis(3), <a href="/docs/linux/man/3-strvis/">strvis</a>(3), <a href="/docs/linux/man/3-strnvis/">strnvis</a>(3), strsvis(3), strsnvis(3), <a href="/docs/linux/man/3-strvisx/">strvisx</a>(3), strnvisx(3), strenvisx(3), strsvisx(3), strsnvisx(3), strsenvisx(3), <a href="/docs/linux/man/3-strunvis/">strunvis</a>(3), <a href="/docs/linux/man/3-strnunvis/">strnunvis</a>(3), strunvisx(3), strnunvisx(3) and <a href="/docs/linux/man/3-unvis/">unvis</a>(3) from NetBSD.</dd> 
<dt><b>warn</b></dt> 
<dd>This feature provides <a href="/docs/linux/man/3-warn/">warn</a>(3), <a href="/docs/linux/man/3-warnx/">warnx</a>(3), <a href="/docs/linux/man/3-vwarn/">vwarn</a>(3) and <a href="/docs/linux/man/3-vwarnx/">vwarnx</a>(3) BSD-isms.</dd>
</dl> <dl> 
<dt>MKC_NOAUTO</dt> 
<dd>See MKC_CHECK_{HEADERS,FUNCLIBS,FUNCS,VARS,DEFINES,SIZEOF}.</dd> 
<dt>MKC_NOAUTO_FUNCLIBS</dt> 
<dd>See MKC_CHECK_FUNCLIBS</dd> 
<dt>MKC_NOCACHE</dt> 
<dd>All results are cached unless MKC_NOCACHE variable is set non-empty value</dd> 
<dt>MKC_REQUIRE_BUILTINS</dt> 
<dd>The same as MKC_CHECK_BUILTINS, but failure is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>MKC_REQUIRE_CUSTOM</dt> 
<dd>The same as MKC_CHECK_CUSTOM, but failure is treated as a fatal error (See <b>configure</b> target). 0 and empty value of CUSTOM.xxx means failure.</dd> 
<dt>MKC_REQUIRE_DEFINES</dt> 
<dd>The same as MKC_CHECK_DEFINES, but absense of the define is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>MKC_REQUIRE_FUNCLIBS</dt> 
<dd>The same as MKC_CHECK_FUNCLIBS, but absense of funclib is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>MKC_REQUIRE_FUNCS&lt;N&gt;</dt> 
<dd>The same as MKC_CHECK_FUNCS&lt;N&gt;, but absense of the function declaration is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>MKC_REQUIRE_HEADER_FILES</dt> 
<dd>The same as MKC_CHECK_HEADER_FILES, but absense of header is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>MKC_REQUIRE_HEADERS</dt> 
<dd>The same as MKC_CHECK_HEADERS, but absense of header is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>MKC_REQUIRE_MEMBERS</dt> 
<dd>The same as MKC_CHECK_MEMBERS, but absense of the member is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>MKC_REQUIRE_PROGS</dt> 
<dd>The same as MKC_CHECK_PROGS, but absense of program is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>MKC_REQUIRE_PROTOTYPES</dt> 
<dd>The same as MKC_CHECK_PROTOTYPES, but incorrect prototype is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>MKC_REQUIRE_TYPES</dt> 
<dd>The same as MKC_CHECK_TYPES, but absense of the type declaration is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>MKC_REQUIRE_VARS</dt> 
<dd>The same as MKC_CHECK_VARS, but absense of the variable declaration is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>MKC_SHOW_CACHED</dt> 
<dd>Setting it to 0 will hide  <pre>   Checking ... (cached) ...
    </pre> <p>messages, that is, messages about fetching results from cache files.</p> </dd> 
<dt>MKC_SOURCE_DIR, MKC_SOURCE_DIR.&lt;source&gt;</dt> 
<dd>Directory with sources for MKC_SOURCE_FUNCLIBS. If MKC_SOURCE_DIR.&lt;source&gt; is unset, MKC_SOURCE_DIR is used that defaults to ${.CURDIR}.  <pre> Ex:  MKC_SOURCE_FUNCLIBS += getline
      MKC_SOURCE_DIR.getline.c = ${.CURDIR}/../missing
 Res: SRCS+= ${.CURDIR}/../missing/getline.c
      HAVE_FUNCLIB.getline= 0
    </pre>  </dd> 
<dt>MKC_SOURCE_FUNCLIBS</dt> 
<dd>The same as MKC_CHECK_FUNCLIBS, but if &lt;function&gt; is absent both in the specified &lt;library&gt; and in libc, function.c is added to SRCS unless MKC_NOAUTO=1.  <pre> Ex:  MKC_SOURCE_FUNCLIBS+= getline
 Res: SRCS+= getline.c
      HAVE_FUNCLIB.getline= 0
    </pre>  </dd>
</dl> <h3>mkc.conf.mk</h3>
<p>The same as <b>mkc.configure.mk</b> but <b>mkc.init.mk</b> is not included by <b>mkc.conf.mk</b> in the beginning, and <b>CFLAGS</b>, <b>CPPFLAGS</b>, <b>LDADD</b> and <b>SRCS</b> varibales are not modified. Instead, internal variables <b>MKC_CFLAGS</b>, <b>MKC_CPPFLAGS</b>, <b>MKC_LDADD</b> and <b>MKC_SRCS</b> contain all changes and will be applied later. One can use this module for implementing your own &quot;features&quot; similar to <b>MKC_FEATURES</b>.</p> <h3>mkc_imp.scripts.mk</h3>
<p>It is internal include file which is included from <b>mkc.prog.mk</b>, <b>mkc.lib.mk</b> and <b>mkc.files.mk</b>. Do not use it directly! It provides installing and uninstalling the scripts. The following variables are provided:</p>
<dl> 
<dt>SCRIPTS</dt> 
<dd>A list of interpreter scripts (written in shell, awk, lua etc). These are installed like programs. &lt;<i>M</i>&gt;</dd> 
<dt>SCRIPTSDIR</dt> 
<dd>Target directory for scripts. &lt;<i>Iu</i>&gt; [<i>${BINDIR}</i>]</dd> 
<dt>SCRIPTSDIR_&lt;script&gt;</dt> 
<dd>Optional directory to install &lt;script&gt; to. If &lt;script&gt; has a form &lt;subdir&gt;/&lt;filename&gt;, SCRIPTSDIR_&lt;subdir&gt;_&lt;filename&gt; is used. &lt;<i>Mu</i>&gt;</dd> 
<dt>SCRIPTSGRP</dt> 
<dd>Script file group. &lt;<i>Iu</i>&gt; [<i>${BINGRP}</i>]</dd> 
<dt>SCRIPTSMODE</dt> 
<dd>Script file mode. &lt;<i>Iu</i>&gt; [<i>${BINMODE}</i>]</dd> 
<dt>SCRIPTSNAME</dt> 
<dd>The name that the above program will be installed as, if different from ${SCRIPTS}. &lt;<i>Mu</i>&gt;</dd> 
<dt>SCRIPTSNAME_&lt;script&gt;</dt> 
<dd>Optional name to install &lt;script&gt; as. If &lt;script&gt; has a form &lt;subdir&gt;/&lt;filename&gt;, SCRIPTSNAME_&lt;subdir&gt;_&lt;filename&gt; is used. &lt;<i>Mu</i>&gt;</dd> 
<dt>SCRIPTSOWN</dt> 
<dd>Script files owner. &lt;<i>Iu</i>&gt; [<i>${BINOWN}</i>]</dd>
</dl> <h3>mkc_imp.lua.mk</h3>
<p><b>mkc_imp.lua.mk</b> is internal include file which is included from <b>mkc.prog.mk</b> and <b>mkc.lib.mk</b>. Do not use it directly. It provides support for Lua programming language, i.e. building and installing Lua- and/or C-based modules. The following variables are provided:</p>
<dl> 
<dt>LUA_CMODDIR</dt> 
<dd>Directory for compiled Lua modules written in, e.g., C or C++. It is assigned with the help of <i>pkg-config --variable=INSTALL_CMOD lua</i> command and can be overriden by user. &lt;<i>Iu</i>&gt;</dd> 
<dt>LUA_CMODULE</dt> 
<dd>Compiled Lua module written in, e.g., C or C++. Dot in the module name separates a dirname from basename. That is, actual .c file names are made of LUA_MODULES with dots replaced with undeline symbol. At installation time dots are replaced with slash. For example, if LUA_CMODULES=socket.foo, then socket_foo.c will be used for compiling a module and will be installed to ${LUA_CMODDIR}/socket/foo.so. &lt;<i>M</i>&gt;</dd> 
<dt>LUA_LMODDIR</dt> 
<dd>Directory for Lua modules written in Lua. It is assigned with the help of <i>pkg-config --variable=INSTALL_LMOD lua</i> command and can be overriden by user. &lt;<i>Iu</i>&gt;</dd> 
<dt>LUA_LMODULES</dt> 
<dd>Deprecated. Filenames of Lua modules. Use <i>LUA_MODULES</i> instead. &lt;<i>M</i>&gt;</dd> 
<dt>LUA_MODULES</dt> 
<dd>List of Lua modules to build and install. Dot in the module name separates a dirname from basename. That is, actual .lua file names are made of LUA_MODULES with dots replaced with undeline symbol. At installation time dots are replaced with slash. For example, if LUA_MODULES=socket.foo, then socket_foo.lua will be installed to ${LUA_LMODDIR}/socket/foo.lua &lt;<i>M</i>&gt;</dd> 
<dt>SRCS</dt> 
<dd>List of source files to build the LUA_CMODULE. SRCS defaults to <i>${LUA_CMODULE:S|.|_|g}.c</i>. &lt;<i>M</i>&gt;</dd>
</dl> <h3>mkc_imp.intexts.mk</h3>
<p><b>mkc_imp.intexts.mk</b> is internal include file which is included from <b>mkc.prog.mk</b>, <b>mkc.lib.mk</b> and <b>mkc.files.mk</b>. Do not use it directly. It provides conversion of &lt;fn&gt;.in files to &lt;fn&gt; by expanding the following @@ patterns:</p>

<pre> Pattern       Result
----------------------
@<i></i>prefix@       ${PREFIX}
@<i></i>bindir@       ${BINDIR}
@<i></i>mandir@       ${MANDIR}
@<i></i>sbindir@      ${SBINDIR}
@<i></i>libdir@       ${LIBDIR}
@<i></i>libexecdir@   ${LIBEXECDIR}
@<i></i>datadir@      ${DATADIR}
@<i></i>sysconfdir@   ${SYSCONFDIR}
@<i></i>incsdir@      ${INCSDIR}
@<i></i>vardir@       ${VARDIR}
@<i></i>sharedstate@  ${SHAREDSTATEDIR}
</pre>
<p>The following variables are provided:</p>
<dl> 
<dt>INFILES</dt> 
<dd>List of files to generate. &lt;<i>M</i>&gt;</dd> 
<dt>INSCRIPTS</dt> 
<dd>List of scripts to generate. &lt;<i>M</i>&gt;</dd> 
<dt>INTEXTS_REPLS</dt> 
<dd>List of Pattern/Replacement pairs separated by space, e.g.  <pre>    INTEXTS_REPLS+=   version ${VERSION}
    INTEXTS_REPLS+=   author_email ${AUTHOR_EMAIL}
    </pre> <p>&lt;<i>M</i>&gt;</p> </dd> 
<dt>INTEXTS_SED</dt> 
<dd>List of additional <b><a href="/docs/linux/man/1-sed/">sed</a>(1)</b> expressions for expanding, e.g.  <pre>    INTEXTS_SED+=   -e 's,0.37.0,${VERSION},g'
    </pre> <p>&lt;<i>M</i>&gt;</p> </dd>
</dl> <h3>mkc_imp.info.mk</h3>
<p><b>mkc_imp.info.mk</b> is internal include file which is included from <b>mkc.prog.mk</b>, <b>mkc.lib.mk</b> and <b>mkc.files.mk</b>. Do not use it directly! This module provides creation of .info files from .txi, .texi and .texinfo sources and provides the following variables:</p>
<dl> 
<dt>INFOFLAGS</dt> 
<dd>Flags to pass to makeinfo. [] &lt;<i>Iu</i>&gt;</dd> 
<dt>MKINFO</dt> 
<dd>If &quot;no&quot;, don't build or install Info documentation from Texinfo source files. &lt;<i>Iu</i>&gt; [<i>yes</i>]</dd> 
<dt>TEXINFO</dt> 
<dd>List of Texinfo source files. Info documentation will consist of single files with the extension replaced by .info. &lt;<i>M</i>&gt;</dd>
</dl> <h3>mkc_imp.man.mk</h3>
<p><b>mkc_imp.man.mk</b> is internal include file which is included from <b>mkc.prog.mk</b>, <b>mkc.lib.mk</b> and <b>mkc.files.mk</b>. Do not use it directly! This module provides installation of manual pages and creation of catpages and HTML pages and provides the following variables:</p>
<dl> 
<dt>HTMLDIR</dt> 
<dd>Target directory for html pages generated from man pages. &lt;<i>Iu</i>&gt; [<i>${MANDIR}</i>]</dd> 
<dt>MAN</dt> 
<dd>Manual pages (usually end in .1 - .9). &lt;<i>M</i>&gt;</dd> 
<dt>MANDIR</dt> 
<dd>Target directory for man pages. &lt;<i>Iu</i>&gt; [<i>${PREFIX}/man</i>]</dd> 
<dt>MANZ</dt> 
<dd>If not &quot;no&quot;, compress manual pages at installation time. &lt;<i>Iu</i>&gt; [<i>no</i>]</dd> 
<dt>MKCATPAGES</dt> 
<dd>If &quot;no&quot;, don't build or install the catman pages. &lt;<i>Iu</i>&gt; [<i>no</i>]</dd> 
<dt>MKHTML</dt> 
<dd>If &quot;no&quot;, don't build or install the HTML man pages. &lt;<i>Iu</i>&gt; [<i>no</i>]</dd> 
<dt>MKMAN</dt> 
<dd>If &quot;no&quot;, don't build or install the man pages, and also acts as &quot;MKCATPAGES=no MKHTML=no&quot;. &lt;<i>Iu</i>&gt; [<i>yes</i>]</dd> 
<dt>MLINKS</dt> 
<dd>List of manual page links (using a .1 - .9 suffix). The linked-to file must come first, the linked file second, and there may be multiple pairs. The files are hard-linked. &lt;<i>M</i>&gt;</dd> 
<dt>USETBL</dt> 
<dd>If not &quot;no&quot;, preprocess man pages using <b><a href="/docs/linux/man/1-tbl/">tbl</a>(1)</b> while generating cat pages. &lt;<i>IM</i>&gt; [<i>no</i>]</dd>
</dl> <h3>mkc_imp.links.mk</h3>
<p><b>mkc_imp.links.mk</b> is internal include file which is included from <b>mkc.prog.mk</b>, <b>mkc.lib.mk</b> and <b>mkc.files.mk</b>. Do not use it directly! This module provides creation of hard and symbolic links and provides the following variables:</p>
<dl> 
<dt>LINKS</dt> 
<dd>The list of binary links; should be full pathnames, the linked-to file coming first, followed by the linked file. The files are hard-linked. For example, to link ${BINDIR}/gzip and ${BINDIR}/gunzip, use:  <pre>    LINKS=   ${BINDIR}/gzip ${BINDIR}/gunzip
    </pre> <p>&lt;<i>M</i>&gt;</p> </dd> 
<dt>SYMLINKS</dt> 
<dd>The list of symbolic links; should be full pathnames. Syntax is identical to LINKS. Note that DESTDIR is not automatically included in the link. &lt;<i>M</i>&gt;</dd>
</dl> <h3>mkc_imp.inc.mk</h3>
<p><b>mkc_imp.inc.mk</b> is internal include file which is included from <b>mkc.prog.mk</b>, <b>mkc.lib.mk</b> and <b>mkc.files.mk</b>. Do not use it directly! This module provides installation of header files and provides the following variables:</p>
<dl> 
<dt>INCS</dt> 
<dd>The list of include files. &lt;<i>M</i>&gt;</dd> 
<dt>INCSDIR</dt> 
<dd>See <b>mkc.init.mk</b>.</dd> 
<dt>INCSNAME</dt> 
<dd>Target name of the include file, if only one; same as FILESNAME, but for include files. &lt;<i>M</i>&gt;</dd> 
<dt>INCSNAME_&lt;file&gt;</dt> 
<dd>The name file &lt;file&gt; should be installed as, if not &lt;file&gt;, same as FILESNAME_&lt;file&gt;, but for include files. &lt;<i>Mu</i>&gt;</dd> 
<dt>INCSSRCDIR</dt> 
<dd>Source directory for include files. This variable have an influence on CPPFLAGS (-I${INCSSRCDIR} is added) and on an installation of include files (paths in ${INCS} are relative to ${INCSSRCDIR}). &lt;<i>M</i>&gt; [<i>.</i>]</dd>
</dl> <h3>mkc.minitest.mk</h3>
<p><b>mkc.minitest.mk</b> is an auxiliary include file that implement simple framework for unit tests. Idea: application provides the target test_output and expect.out file that contains ideal output. <b>mkcmake test</b> runs <b>mkcmake test_output</b> and compare generated output with <i>expect.out</i>.</p>
<dl> 
<dt>MKC_DIFF</dt> 
<dd><a href="/docs/linux/man/1-diff/">diff</a>(1) command for comparing expected and actual results. &lt;<i>Iu</i>&gt; [<i>diff</i>]</dd> 
<dt>TEST_PREREQS</dt> 
<dd>Prerequisites for target &quot;test&quot;. &lt;<i>Iu</i>&gt; [<i>all</i>]</dd>
</dl> <h3>mkc_imp.pkg-config.mk</h3>
<p><b>mkc_imp.pkg-config.mk</b> is internal include file which is included from <b>mkc.prog.mk</b> and <b>mkc.lib.mk</b>. Do not use it directly! This module supports dependencies controlled by <b>pkg-config</b> program. As a result CPPFLAGS and LDADD variables are modified according to &quot;pkg-config --cflags ...&quot; and &quot;pkg-config --libs ...&quot;. The following variables are provided:</p>
<dl> 
<dt>MKC_CHECK_PKGCONFIG</dt> 
<dd>List of libraries to check, for example, glib-2.0&gt;=2.1. Spaces around &lt;=, &gt;=, =, &lt; and &gt; are not allowed. As a result of the check bmake's variable PKG_CONFIG.exists.&lt;lib&gt; is set to 1 for success or 0 for failure. Unless MKC_NOAUTO is set to 1 -DHAVE_PKGCONFIG_&lt;LIB&gt;=1 is also added to CPPFLAGS if &lt;lib&gt; was found. &lt;LIB&gt; is tr/a-z+.-/A-ZP__/ of &lt;lib&gt;. &lt;<i>M</i>&gt;</dd> 
<dt>MKC_REQUIRE_PKGCONFIG</dt> 
<dd>The same as MKC_REQUIRE_PKGCONFIG, but absense of library is treated as a fatal error (See <b>configure</b> target).</dd> 
<dt>PCNAME.&lt;lib&gt;</dt> 
<dd>On some systems several versions of the same library may be installed to differet directories (for example liblua for Lua 5.1 and 5.2). In order to avoid conflicts between them pc name is changed (for example, lua5.1 and lua5.2 instead of lua). This variable is a map from library name to pc name. &lt;<i>Iu</i>&gt; [<i>${lib}</i>]</dd> 
<dt>PKG_CONFIG.exists.&lt;lib&gt;</dt> 
<dd>If &quot;1&quot;, &lt;lib&gt; exists, &quot;0&quot; otherwise. Inside &lt;lib&gt; &lt;=, &gt;=, =, &lt; and &gt; and replaced with _le_, _ge_, _eq_, _lt_ and _gt_ respectively. &lt;<i>Iu</i>&gt;</dd> 
<dt>PKG_CONFIG.var.&lt;lib&gt;.&lt;var&gt;</dt> 
<dd>Variable value (pkg-config --variable=&lt;var&gt; &lt;lib&gt;). &lt;<i>Iu</i>&gt;</dd> 
<dt>PKG_CONFIG_VARS.&lt;lib&gt;</dt> 
<dd>List of variables to check for library &lt;lib&gt;. &lt;<i>M</i>&gt;</dd>
</dl> <h3>mkc_imp.pod.mk</h3>
<p><b>mkc_imp.pod.mk</b> is internal include file which is included from <b>mkc.prog.mk</b> and <b>mkc.lib.mk</b>. Do not use it directly! It provides support for POD (Plain Old Documentation) markup language, i.e. convertion of POD documents to MAN pages (suffix rules: .pod.1, ... , .pod.9) and HTMLs (.pod.html). The following variables are provided:</p>
<dl> 
<dt>POD2HTML</dt> 
<dd>Path to POD to HTML conversion utility &lt;<i>Iu</i>&gt; [<i>pod2html</i>].</dd> 
<dt>POD2HTML_FLAGS</dt> 
<dd>Flags passed to ${POD2HTML} &lt;<i>Iu</i>&gt; [<i></i>].</dd> 
<dt>POD2MAN</dt> 
<dd>Path to POD to MAN conversion utility &lt;<i>Iu</i>&gt; [<i>pod2man</i>].</dd> 
<dt>POD2MAN_FLAGS</dt> 
<dd>Flags passed to ${POD2MAN} &lt;<i>Iu</i>&gt; [<i>-r '' -n '${.TARGET:T:R}' -c ''</i>].</dd>
</dl> <h3>mkc_imp.dep.mk</h3>
<p><b>mkc_imp.dep.mk</b> is internal include file which is included from <b>mkc.prog.mk</b> and <b>mkc.lib.mk</b>. Do not use it directly! This include file contains the default targets for building .depend_${.CURDIR:T} files. It creates .d files from entries in SRCS and DPSRCS that are C, C++, or Objective C source files, and builds .depend_${PROJECTNAME} from the .d files. All other files in SRCS and all of DPSRCS will be used as dependencies for the .d files. The following variables are provided:</p>
<dl> 
<dt>DPSRCS</dt> 
<dd>List of source files which are needed for generating dependencies, but are not needed in ${SRCS}.</dd> 
<dt>MKDEP_CC</dt> 
<dd>Compiler passed to <a href="/docs/linux/man/1-mkdep/">mkdep</a>(1). &lt;<i>Iu</i>&gt; [<i>${CC}</i>].</dd> 
<dt>SRCS</dt> 
<dd>The same as in <b>mkc.prog.mk</b> and <b>mkc.lib.mk</b>.</dd>
</dl> <h3>mkc_imp.foreign_autotools.mk</h3>
<p>This module is activated if variable FOREIGN is set to &quot;autotools&quot; and provides support for building external projects using autotools. It also provides a recursive target <b>mkgen</b> for generating &quot;configure&quot; script, &quot;Makefile.in&quot; file etc. using <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a>(1)</b> utility. The following variables are provided:</p>
<dl> 
<dt>AT_AUTORECONF_ARGS</dt> 
<dd>Arguments passed to <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a>(1)</b>. &lt;<i>U</i>&gt; [<i>-sif</i>].</dd> 
<dt>AT_CONFIGURE_ARGS</dt> 
<dd>Extra arguments passed to &quot;configure&quot; script set in addition to standard ones (--prefix, --bindir etc.). &lt;<i>Mu</i>&gt; [<i></i>].</dd> 
<dt>AT_CONFIGURE_ENV</dt> 
<dd>Environment variables for &quot;configure&quot; script set in addition to standard ones (CC, CFLAGS etc.). &lt;<i>Mu</i>&gt; [<i></i>].</dd> 
<dt>AT_MAKE</dt> 
<dd><a href="/docs/linux/man/1-make/">Make</a>(1)-like utility for the project. &lt;<i>Imu</i>&gt; [<i>${MAKE}</i>].</dd> 
<dt>AT_USE_AUTOMAKE</dt> 
<dd>If &quot;yes&quot;, <b><a href="/docs/linux/man/1-automake/">automake</a>(1)</b> is used. &lt;<i>M</i>&gt; [<i>yes</i>].</dd> 
<dt>FSRCDIR</dt> 
<dd>Relative (to ${.CURDIR}) or absolute directory to autotools-based sources.</dd>
</dl> <h3>mkc_imp.help.mk</h3>
<p>This mk file implements targets <b>help</b>, <b>help_subprj</b> and <b>help_use.</b></p>
<dl> 
<dt>help_use</dt> 
<dd>Outputs the configuring options available for the project and descriptions for their values. Configuring options should be specified in USE_VARIABLES variable described below.</dd> 
<dt>help_subprj</dt> 
<dd>Outputs the list of subprojects (mkc.subprj.mk) and their descriptions. Subprojects are mentioned in SUBPRJ and SUBPRJ_DFLT variables. Description are specified in HELP_MSG.&lt;subproject&gt; variable.</dd> 
<dt>USE_VARIABLES</dt> 
<dd>A list of configuring variables. Let's assume that the only configuring variable is <i>USESOMETHING</i> and the valid values for it are: <i>no</i> (the default) and <i>yes</i>. Then developer may provide the following assignments in Makefile:  <pre>    USE_VARIABLES  += USESOMETHING
    USESOMETHING.descr  = &quot;Configuring parameter SOMETHING&quot;
    USESOMETHING.0  = &quot;no: disable feature SOMETHING&quot;
    USESOMETHING.1  = &quot;yes: enable feature SOMETHING&quot;
    </pre> <p>&lt;<i>M</i>&gt; [<i>unset</i>]</p> </dd> 
<dt>HELP_MSG.&lt;subproject&gt;</dt> 
<dd>Description for project &lt;subproject&gt;. &lt;<i>M</i>&gt; [<i>unset</i>]</dd>
</dl> <h2>CROSS COMPILATION</h2>
<p>The following variables are used for compiling software using cross-tools.</p>
<dl> 
<dt>MACHINE_GNU_PLATFORM</dt> 
<dd>See TOOLCHAIN_PREFIX.</dd> 
<dt>OPSYS_TARGET</dt> 
<dd>OPSYS for target OS.</dd> 
<dt>SYSROOT</dt> 
<dd>Root directory for headers and libraries. If set, the following variables are set to ${TOOLCHAIN_DIR}/${TOOLCHAIN_PREFIX}&lt;toolname&gt;: AR, AS, CXX, CPP, CC, INSTALL, LD, NM, OBJCOPY, OBJDUMP, RANLIB, SIZE and STRIP. &lt;<i>U</i>&gt; [<i></i>].</dd> 
<dt>TOOLDIR</dt> 
<dd>See TOOLCHAIN_DIR.</dd> 
<dt>TOOLCHAIN_DIR</dt> 
<dd>Directory that contains cross-toolchain. &lt;<i>U</i>&gt; [<i>${TOOLDIR}/bin</i>].</dd> 
<dt>TOOLCHAIN_PREFIX</dt> 
<dd>See SYSROOT. &lt;<i>U</i>&gt; [<i>${MACHINE_GNU_PLATFORM}-</i>].</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>MAKECONF</dt> 
<dd>Path to mk.conf file included by mkc.*.mk files</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/mkcmake.conf</dt> 
<dd>included by mkc.init.mk if exists</dd> 
<dt>/etc/mk.conf</dt> 
<dd>included by mkc.init.mk if exists</dd>
</dl> <h2>BUGS</h2>
<p>Target <i>configure</i> (<i>configure</i>) doesn't support parallel builds. In order to build project in parallel, run it like the following</p>

<pre>   mkcmake configure
   mkcmake -j4 all
</pre>
 <h2>SEE ALSO</h2>
<p><b>mkc_check_header</b>(1), <b>mkc_check_prog</b>(1), <b>mkc_check_decl</b>(1), <b>mkc_check_funclib</b>(1), <b>mkc_check_sizeof</b>(1), <b>mkc_check_custom</b>(1), <b><a href="/docs/linux/man/1-bmake/">bmake</a></b>(1), <b><a href="/docs/linux/man/1-mkdep/">mkdep</a></b>(1),</p> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>
