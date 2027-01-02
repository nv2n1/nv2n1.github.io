---
title: "configure.acr(5)"
name: "configure-acr"
section: "5"
letter: "c"
url: "/docs/linux/man/5-configure-acr/"
description: "configure.acr – configuration script for ACR"
---

<p><code>configure.acr</code> – configuration script for ACR</p> <h2>DESCRIPTION</h2>
<p>configure.acr is the target file to be parsed by ACR to generate the final &quot;configure&quot; script for end-users.</p>
<p>Inside this file you must set some directives to indicate ACR what kind of languages are planning to be used in the package, libraries to be checked, variables to be exported, name for the package, version, vendor information, and other stuff.</p>
<p>The recommended order of checks and commands is:</p>
<ul> <li>check operating system</li> <li>check paths</li> <li>check required languages</li> <li>libraries/includes/modules checks, dies</li> <li>pkg-config checks: version/assignations</li> <li>final conditionals and dies</li> <li>generation of .acr files with SUBDIRS and SUBST_FILES</li>
</ul> <h2>SYNTAX</h2>
<p>The configure.acr file is a word-based configuration file for ACR.</p>
<p>This means that each word must be separated with space, tab or new-lines. The ';' separator to terminate strings must be also a separated word.</p>
<p>Each word is called &quot;keyword&quot;, there are these types:</p>
<dl> 
<dt>Miscelaneous-Keys:</dt> 
<dd>{ } ;</dd> 
<dt>Command:</dt> 
<dd>( Any active keyword )</dd> 
<dt>Conditionals</dt> 
<dd>[ IF IFEQ IFEQVAL IFAND IFOR ] [IFNOT-[EQ|EQVAL|AND|OR]</dd> 
<dt>Argument:</dt> 
<dd>( keywords after commands or conditionals )</dd> 
<dt>Comment:</dt> 
<dd>Block comments: /* */ Line commentsr: // Note that one-word comments has been deprecated. But you can use line comments //</dd> 
<dt>Definitions:</dt> 
<dd>( Global or local variable assignations. '=' '+=' '?=' ) From the version 0.4, acr supports the normal variable assignation syntax format. Now you can use things like that: VAR = VALUE ; <ul> <li>&quot;=&quot; resets the value of the target variable.</li> <li>&quot;+=&quot; appends the value to the target variable.</li> <li>&quot;?=&quot; checks if the target variable is yet defined, and does not overwrites its content.</li> <li>&quot;&lt;-&quot; the target value gets the content of the variable defined in the text content.</li> </ul> </dd> 
<dt>Substitutions:</dt> 
<dd>You can use SUBDIRS to define a list of directories to find Makefile.acr files to generate Makefile peers. You can also use this for files instead of directories by giving a name, it'll parse the 'filename.acr' to generate the 'filename' file. <p>You can use ##MARK## to define a range of code to show or hide depending on the value of the MARK variable (0 or 1). (This is available from acr 0.5)</p> </dd> 
<dt>Comments:</dt> 
<dd> <p>You can add comments to your configure.acr files by using:</p> <p>// comment \\ or ## comment ##</p> </dd>
</dl>
<p>Note that you can create multi-line comments using these tags, because everything in this file is word-based.</p>
<p>You are allowed to use one-word-comments, it's simple. Just prefix the desired word with a hash '#' sign. for example: #FOO PKGNAME FOO</p>
<p>Some keyword commands can be suffixed by '!'. This tells ACR to stop execution of the configure script when the condition fails, instead of adding one DIE for each check at the end of script.</p>
<p>For more information read acr(1) about the use of the '-d' flag.</p> <h2>PACKAGE INFORMATION</h2>
<dl> 
<dt>PKGNAME &lt;pkgname&gt;</dt> 
<dd>Sets the target package name to be used.</dd> 
<dt>VERSION &lt;version&gt;</dt> 
<dd>Sets the version number for the target package.</dd> 
<dt>CONTACT &lt;name&gt; ; &lt;email&gt;</dt> 
<dd>Sets the name of the developer and the contact mail to be used. This will export CONTANT_NAME and CONTACT_MAIL variables.</dd> 
<dt>DESCRIPTION &lt;text&gt; ;</dt> 
<dd>Give a description for the package, this text is shown with `./configure -r` and it's also used for the pkgconfig files</dd>
</dl> <h2>ACR DIRECTIVES</h2>
<p>This directives are used internally by ACR to work in a different way.</p>
<dl> 
<dt>USE_BACKUP</dt> 
<dd>This command has been deprecated for design purposes (good programmers doesn't need to use this command) in acr 0.5, and will no longer exist in 0.6. <p>The backup command allows you to ensure that no files will be lost by calling the ./configure script or make clean. This option interacts with SUBST_FILES and Makefile generation with -m. Read doc/backup for more info.</p> </dd> 
<dt>EXPORT_DEFINED|ED</dt> 
<dd>Tells ACR to only export defined variables. This causes OUTPUT_H to export only the variables with value != &quot;&quot; and != &quot;0&quot;. And OUTPUT_SH to export the != &quot;&quot; variables.</dd> 
<dt>INCLUDE &lt;module-name&gt;</dt> 
<dd>Includes an external acr file from ${datadir}/acr/modules/ or in the current directory. called 'module-name.acr'. No nested includes allowed.</dd> 
<dt>NOP</dt> 
<dd>No Operation Keyword. This keyword is only for debugging purposes and it's used internally by ACR. This command does nothing.</dd>
</dl> <h2>LANGUAGES</h2>
<p>All language keywords exports a HAVE_LANG_xxx variable with value 0 or 1. You can append '!' to the language keyword to specify that the target language is required, and script must die when the desired language is not supported on the target machine.</p>
<dl> 
<dt>LANG_C[!]</dt> 
<dd>ACR will look for a C compiler and sets CC, depends for implicit LANG_CPP.</dd> 
<dt>LANG_V[!]</dt> 
<dd>ACR will look for the V compiler and sets V and VFLAGS.</dd> 
<dt>LANG_CC[!] LANG_CXX[!]</dt> 
<dd>Adds C++ support and sets CXX environ.</dd> 
<dt>LANG_BASH[!]</dt> 
<dd>Tell acr to look for a bash on the target system.</dd> 
<dt>LANG_TCL[!]</dt> 
<dd>Looks for tcl version and libraries. Exports TCL_VERSION, TCL_CFLAGS and TCL_LDFLAGS to the environment. This will also adds the --with-tcl-basedir to allow end-user to set the basedir for the TCL installation.</dd> 
<dt>LANG_PERL[!]</dt> 
<dd>Looks for perl installed on current system</dd> 
<dt>LANG_JAVA[!]</dt> 
<dd>Looks for javac in the current system. Exports JAVAC environ and adds --with-jikes and --with-kjc flags.</dd> 
<dt>LANG_VALA[!]</dt> 
<dd>Looks for valac in PATH. Exports VALAC environ and adds --with-valac</dd> 
<dt>LANG_PYTHON[!]</dt> 
<dd>Finds a python executable on the current system. Exports PYTHON and HAVE_LANG_PYTHON.</dd> 
<dt>LANG_RUBY[!]</dt> 
<dd>Finds a ruby executable on the current system. Exports RUBY, HAVE_LANG_RUBY and RUBY_VERSION.</dd>
</dl> <h2>EXTERNAL SOFTWARE</h2>
<dl> 
<dt>USE_DL</dt> 
<dd>Sets LIBS_DL to -ldl or &quot;&quot; depending on the target system.</dd> 
<dt>USE_LIBTOOL</dt> 
<dd>Checks for the libtool command and exports LIBTOOL_CC, LIBTOOL_CXX and some useful commands for your makefiles: LIBTOOL_SHARED, LIBTOOL_STATIC and LIBTOOL_INSTALL.</dd> 
<dt>USE_PKGCONFIG | USE_PKGCONFIG!</dt> 
<dd>Check for pkg-config or pkgconf program in PATH. Required for the PKGCFG directive</dd> 
<dt>USE_ICONV</dt> 
<dd>Sets LIBS_ICONV to -liconv or &quot;&quot; depending if iconv functions are implemented into the LibC or not.</dd> 
<dt>USE_PTHREAD</dt> 
<dd>Checks for pthread on the current system and sets PTHREAD_LIBS to the proper value.</dd> 
<dt>USE_PERL_THREADS</dt> 
<dd>Checks if the target system have perl build with threads support.</dd> 
<dt>USE_X11</dt> 
<dd>Adds --with-x11base and --without-x flags and sets X11BASE to the proper value.</dd> 
<dt>USE_TK</dt> 
<dd>Add --with-tk-libdir flag and sets TK_CFLAGS, TK_VERSION</dd> 
<dt>USE_GMAKE</dt> 
<dd>Looks for a GNU make tool installed on the target system and sets MAKE properly.</dd> 
<dt>USE_JNI</dt> 
<dd>Uses JAVA_HOME to check and define the JCFLAGS for building java native interface programs.</dd>
</dl> <h2>CHECKS</h2>
<dl> 
<dt>REQUIRE_ACR_VERSION version</dt> 
<dd>Checks if acr version is greater or equal than the given version.</dd> 
<dt>CHECK varname &lt;&lt;EOF &lt;..src..&gt; &lt;&lt;EOF</dt> 
<dd>Executes the &lt;..code..&gt; delimited by the &lt;eof&gt; keyword and marks varname as the target variable to be defined by the script. (see examples/check.acr fmi)</dd> 
<dt>CHKEXE,CHECK_EXEC[!] varname program ;</dt> 
<dd>Execute program and set varname = !!!$?</dd> 
<dt>CHKPRG, CHECK_PROGRAM[!] varname program</dt> 
<dd>Finds the program in ${PATH} and sets variable environment to the properly path. Since 0.5 CHKPRG exports HAVE_varname variable and checks first if VARNAME is a valid executable file.</dd> 
<dt>CHKINC, CHECK_INCLUDE[!] include.h[+include2.h[+include3.h]]</dt> 
<dd>Checks if 'include.h' is found in the current system. Requires LANG_C and sets HAVE_include_H environment to 0 or 1 (for example: HAVE_STDIO_H)</dd> 
<dt>CHKFLG, CHECK_CFLAGS[!] varname cflags ;</dt> 
<dd>Checks if the selected C compiler supports the given CFLAGS (Useful for -std=c99 and such)</dd> 
<dt>CHKFNC, CHECK_FUNCTION[!] libname function</dt> 
<dd>Checks if the desired function exists in libname and sets HAVE_FUNCTION to 0 or 1 (for example: HAVE_PRINTF)</dd> 
<dt>CHKSYM, CHECK_SYMBOL[!] libname symbol</dt> 
<dd>Checks if the given symbol exists in libname and sets HAVE_SYMBOL to 0 or 1 (for example: HAVE_ENVIRON)</dd> 
<dt>CHKDECL, CHECK_DECLARATION[!] include constant</dt> 
<dd>Checks if the given constant is defined in the specified include file</dd> 
<dt>CHKLIB, CHECK_LIBRARY[!] libname</dt> 
<dd>Checks if the desired library exists on the system and sets HAVE_LIB_libname to 0 or 1 (for example: HAVE_LIB_SDL)</dd> 
<dt>ENDIAN|CHECK_ENDIAN</dt> 
<dd>Checks for the host endianness to be big or little. It'll export BYTEORDER=1234 on little endian hosts or 4321 for big endian ones. Also exports LIL_ENDIAN and BIG_ENDIAN with 0 xor 1 values.</dd> 
<dt>SIZEOF var ;</dt> 
<dd>Checks for the size of the desired variable and saves it into the variable SIZEOF_VARNAME. Requires LANG_C.</dd> 
<dt>CHECK_PERL_MODULE[!],CHK_PM[!] perl_module</dt> 
<dd>Checks if the target system have installed the selected perl module. and sets HAVE_PM_xxx to 0 or 1 (for example: HAVE_PM_NETDNS)</dd> 
<dt>CHECK_PYTHON_MODULE[!],CHK_PY[!] python_module</dt> 
<dd>Checks if the system have installed the desired python module and sets HAVE_PY_xxx to 0 or 1.</dd> 
<dt>CHECK_RUBY_EXTENSION[!],CHK_RU[] ruby_extension</dt> 
<dd>Checks if the system have installed the desired ruby extension and sets HAVE_RU_xxx to 0 or 1.</dd> 
<dt>CHECK_CLASSPATH[!],CHK_CP[!] java_package_name</dt> 
<dd>Checks if CLASSPATH contains the desired package (for example org.gnu.gtk). Exports the HAVE_CLASSPATH_(java-pkg-name) to 0 or 1.</dd> 
<dt>CHKUSR[!] username</dt> <dd style="width: auto;"> </dd> 
<dt>CHKGRP[!] group</dt> 
<dd>Checks the existence of the target user or group on the system.</dd>
</dl> <h2>DEFINITIONS</h2>
<p>Sets are processed at the beginning of the configure script.</p>
<dl> 
<dt>= varname value ;</dt> 
<dd>Sets the value of varname to value.</dd> 
<dt>+= varname value ;</dt> 
<dd>Appends the content of varname with value.</dd> 
<dt>?= varname value ;</dt> 
<dd>If the content of varname is empty then assign the value to it.</dd> 
<dt>EXEC[!] variable command to execute ;</dt> 
<dd>Sets variable to the output (stdout) of the desired command to be executed.</dd> 
<dt>CHECK_VERSION,CHKVER[!] pkgname version</dt> 
<dd>Checks if pkgname (software package registered into pkg-config database) is &lt;= version. And crashes execution if it fails. It exports the HAVE_(pkgname)_VERSION_(version) variable to 0 or 1.</dd> 
<dt>PKGCFG,PKGCONFIG[+] cflags_var ldflags_var pkg-config-name</dt> 
<dd>Use pkg-config to get the CFLAGS and LDFLAGS. If the '+' character is at the end of the command then ACR will concatenate the value of cflags_var and ldflags_var instead of overwrite the old value. This keyword exports also a variable called HAVE_PKGFG_{pkg-config-name|filtered} with 0 or 1 values.</dd> 
<dt>PKGCFG_DO pcfile libname requires ;</dt> 
<dd>Generate a pkg-config file for the given library name and make it depend on the word separated list of pkg-config requires. Optional overrides can be exported with PKGCFG_LIBS_DEFAULT, PKGCFG_LIBS_PRIVATE_DEFAULT, PKGCFG_CFLAGS_DEFAULT or the per-library PKGCFG_&lt;LIBNAME&gt;_{LIBS,LIBS_PRIVATE,CFLAGS} variables, where &lt;LIBNAME&gt; is the filtered upper-case form of libname.</dd> 
<dt>VALAPKG[!] pkgname</dt> 
<dd>Checks if a Vala package is available for VALAC</dd>
</dl> <h2>CONDITIONALS</h2>
<p>All conditionals require an 'op'(operation) argument that defines how to set the setvarname. Valid operations are: '=' '+=' '?='.</p>
<p>You can also nest conditionals inside other conditionals using the '{' '}' keywords. That allows you to concatenate a group of conditionals and definitions inside it. The nested conditionals support is available from acr 0.4.</p>
<dl> 
<dt>IF|IFNOT varname { ..code.. }</dt> 
<dd>If the value of varname is equal to '1'(IF) or '0'(IFNOT) then ACR will set the 'setvarname' to the 'value'.</dd> 
<dt>IFNULL|IFNOTNULL varname { ..code.. }</dt> 
<dd>If the value of varname is equal to null (IFNULL) or not (IFNOTNULL)' then ACR will set the 'setvarname' to the 'value'.</dd> 
<dt>IFEQ|IFNOTEQ varname value; { ..code.. }</dt> 
<dd>If the content of varname is equal(IFEQ) or different(IFNOTEQ) to value then setvarname to the value setvalue.</dd> 
<dt>IFEQVAL|IFNOTEQVAL varname varname2 { ..code.. }</dt> 
<dd>DEPRECATED: This keyword has been deprecated in 0.5 and will disappear in 0.6. Use IFEQ FOO $FOO ; instead. If the content of varname is equal(IFEQ) or different(IFNOTEQ) to the content of varname2 and finally sets setvarname to the value setvalue.</dd> 
<dt>IFAND|IFNOTAND var1 var2 { ..code.. }</dt> 
<dd>If var1 and var2 are equal to 1(IFAND) or 0(IFNOTAND) then setvar to setvalue.</dd> 
<dt>IFAND|IFNOTAND var1 var2 { ..code.. }</dt> 
<dd>If var1 and var2 are equal to 1(IFAND) or 0(IFNOTAND) then setvar to setvalue.</dd> 
<dt>IFOR|IFNOTOR var1 var2 { ..code.. }</dt> 
<dd>If var1 and var2 are equal to 1(IFAND) or 0(IFNOTAND) then setvar to setvalue.</dd> 
<dt>ECHO string ;</dt> 
<dd>Prints a string to stderr.</dd> 
<dt>DIEIF|DIE variable die_message ;</dt> <dd style="width: auto;"> </dd> 
<dt>DIEIFNOT|DIENOT variable die_message ;</dt> <dd style="width: auto;"> </dd> 
<dt>DIENOW die_message ;</dt> 
<dd>If the value of variable is equal to 1(DIE) or 0(DIENOT) then stop processing the ./configure script and shows the die message. Short keyword names (DIE, DIENOT) are going to be deprecated.</dd>
</dl> <h2>FLAGS</h2>
<dl> 
<dt>ARG_IGNORE flagname</dt> 
<dd>Ignore specific configure arg (do nothing)</dd> 
<dt>ARG_[WITH|WITHOUT|ENABLE|DISABLE] varname[=value] flagname description ;</dt> 
<dd>Adds a with/without/enable/disable flag to the final configure script. For example: <p>ARG_WITH MPLAYER=/usr/bin/mplayer mplayer Sets path for the mplayer ;</p> <p>If no =value given, ARG_* will act as a boolean variable (0 for WITH and ENABLE, and 1 for WITHOUT and DISABLE). If the =value is given ACR will allow the user to construct flags like --with-foo=bar.</p> <p>The 'value' argument must be:</p> <ul> <li>&quot;&quot; (empty) : if you want to create a true/false flag (ex: --without-x, --enable-ssl)</li> <li>&quot;=&quot; : if you want that the user adds his own value. (ex: --with-x11base=/usr/pkg/XFree86/ )</li> <li>&quot;something&quot; : if you want to set the value to &quot;something&quot; when the flag is passed. (ex: --with-kjc -&gt; sets JAVAC to kjc)</li> </ul> </dd>
</dl> <h2>OUTPUT GENERATION</h2>
<dl> 
<dt>OUTPUT_H file1 file2 ;</dt> 
<dd>Generates the file1 file2 with C-like syntax defining all exported variables with #defines.</dd> 
<dt>OUTPUT_SH file1 file2 ;</dt> 
<dd>Generates the selected files like OUTPUT_H does but using a shellscript syntax.</dd> 
<dt>SUBST|SUBST_FILES file1 file2 ;</dt> 
<dd>Replaces all @ENVWORDS@ with the exported variable proper value. Before doing the changes ACR copies the original file to file.orig. Remember to mv file.orig file on make clean target. This option is not recommended to use, because the problem you may experience by using acr+vcs systems. I recommend you to use SUBDIRS instead. (acr&gt;=0.4)</dd> 
<dt>SUBDIRS dir1 dir2 file1 file2 ;</dt> 
<dd>Finds Makefile.acr files in requested directories to generate the proper Makefile. acr&gt;=0.4 allows one to use SUBDIRS against files or directories, without difference. It's backward compatible. If the target name is a directory then acr will look for 'Makefile.acr', if not, it will get the filename.acr and will generate a new file keeping the name, but chopping the end '.acr'. You can also use the '%' keyword to match all Makefile.acr files under the current directory. This could be useful in case of changes on the directory structure of your project.</dd> 
<dt>SUBCONF dir1 dir2 ;</dt> 
<dd>Calls recursively other ./configure scripts found in dir1, dir2 passing the root ./configure flag arguments.</dd> 
<dt>REPORT var1 var2 ;</dt> 
<dd>Shows the varname and varvalue of the desired variables at the end of the final ./configure script. (useful for debugging)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Simple example:</dt> 
<dd> <pre>PKGNAME helloworld

CONTACT my real name ; my@email.com

VERSION 1.0

LANG_C!

SUBDIRS . src ;</pre> </dd> 
<dt>Some more checks</dt> 
<dd> <pre>PKGNAME gtkapp

VERSION 1.0

LANG_C!

PKGCFG+ CFLAGS LDFLAGS gtk+-2.0

SUBDIRS . src ;

REPORT HAVE_PKGCFG_GTK_2_0 CFLAGS LDFLAGS ;</pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>acr(1) amr(1) acr-cat(1) configure.amr(5)</p> <h2>AUTHOR</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
<p>http://nopcode.org/wk.php/Acr</p>
