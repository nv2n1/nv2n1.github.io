---
title: "practcl(3)"
name: "practcl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-practcl/"
description: "practcl – The Practcl Module"
---

<p>practcl – The Practcl Module</p> <h2>SYNOPSIS</h2>
<p>package require TclOO 1.0</p><p>proc practcl::cat fname</p><p>proc practcl::docstrip text</p><p>proc putb ?map? text</p><p>proc Proc name arglist body</p><p>proc noop ?args?</p><p>proc practcl::debug ?args?</p><p>proc practcl::doexec ?args?</p><p>proc practcl::doexec_in path ?args?</p><p>proc practcl::dotclexec ?args?</p><p>proc practcl::domake path ?args?</p><p>proc practcl::domake.tcl path ?args?</p><p>proc practcl::fossil path ?args?</p><p>proc practcl::fossil_status dir</p><p>proc practcl::os</p><p>proc practcl::mkzip exename barekit vfspath</p><p>proc practcl::sort_dict list</p><p>proc practcl::local_os</p><p>proc practcl::config.tcl path</p><p>proc practcl::read_configuration path</p><p>proc practcl::tcllib_require pkg ?args?</p><p>proc practcl::platform::tcl_core_options os</p><p>proc practcl::platform::tk_core_options os</p><p>proc practcl::read_rc_file filename ?localdat ?</p><p>proc practcl::read_sh_subst line info</p><p>proc practcl::read_sh_file filename ?localdat ?</p><p>proc practcl::read_Config.sh filename</p><p>proc practcl::read_Makefile filename</p><p>proc practcl::cputs varname ?args?</p><p>proc practcl::tcl_to_c body</p><p>proc practcl::_tagblock text ?style tcl? ?note ?</p><p>proc practcl::de_shell data</p><p>proc practcl::grep pattern ?files ?</p><p>proc practcl::file_lexnormalize sp</p><p>proc practcl::file_relative base dst</p><p>proc practcl::findByPattern basedir patterns</p><p>proc practcl::log fname comment</p><p>proc practcl::_pkgindex_simpleIndex path</p><p>proc practcl::_pkgindex_directory path</p><p>proc practcl::_pkgindex_path_subdir path</p><p>proc practcl::pkgindex_path ?args?</p><p>proc practcl::installDir d1 d2</p><p>proc practcl::copyDir d1 d2 ?toplevel 1?</p><p>proc practcl::buildModule modpath</p><p>proc practcl::installModule modpath DEST</p><p>proc practcl::trigger ?args?</p><p>proc practcl::depends ?args?</p><p>proc practcl::target name info ?action ?</p><p>method constructor</p><p>method argspec argspec</p><p>method comment block</p><p>method keyword.Annotation resultvar commentblock type name body</p><p>method keyword.Class resultvar commentblock name body</p><p>method keyword.class resultvar commentblock name body</p><p>method keyword.Class_Method resultvar commentblock name ?args?</p><p>method keyword.method resultvar commentblock name ?args?</p><p>method keyword.proc commentblock name argspec</p><p>method reset</p><p>method Main</p><p>method section.method keyword method minfo</p><p>method section.annotation type name iinfo</p><p>method section.class class_name class_info</p><p>method section.command procinfo</p><p>method manpage ?header value? ?footer value? ?authors list?</p><p>method scan_text text</p><p>method scan_file filename</p><p>method _MorphPatterns</p><p>method define submethod ?args?</p><p>method graft ?args?</p><p>method initialize</p><p>method link command ?args?</p><p>method morph classname</p><p>method script script</p><p>method select</p><p>method source filename</p><p>classmethod select object</p><p>method config.sh</p><p>method BuildDir PWD</p><p>method MakeDir srcdir</p><p>method read_configuration</p><p>method build-cflags PROJECT DEFS namevar versionvar defsvar</p><p>method critcl ?args?</p><p>method Autoconf</p><p>method BuildDir PWD</p><p>method ConfigureOpts</p><p>method MakeDir srcdir</p><p>method make {} autodetect</p><p>method make {} clean</p><p>method make {} compile</p><p>method make {} install DEST</p><p>method build-compile-sources PROJECT COMPILE CPPCOMPILE INCLUDES</p><p>method build-Makefile path PROJECT</p><p>method build-library outfile PROJECT</p><p>method build-tclsh outfile PROJECT ?path auto?</p><p>method BuildDir PWD</p><p>method make {} autodetect</p><p>method make {} clean</p><p>method make {} compile</p><p>method make {} install DEST</p><p>method MakeDir srcdir</p><p>method NmakeOpts</p><p>method constructor module_object name info ?action_body ?</p><p>method do</p><p>method check</p><p>method output</p><p>method reset</p><p>method triggers</p><p>method constructor parent ?args?</p><p>method child method</p><p>method go</p><p>method cstructure name definition ?argdat ?</p><p>method include header</p><p>method include_dir ?args?</p><p>method include_directory ?args?</p><p>method c_header body</p><p>method c_code body</p><p>method c_function header body ?info ?</p><p>method c_tcloomethod name body ?arginfo ?</p><p>method cmethod name body ?arginfo ?</p><p>method c_tclproc_nspace nspace</p><p>method c_tclcmd name body ?arginfo ?</p><p>method c_tclproc_raw name body ?arginfo ?</p><p>method tcltype name argdat</p><p>method project-compile-products</p><p>method implement path</p><p>method initialize</p><p>method linktype</p><p>method generate-cfile-constant</p><p>method generate-cfile-header</p><p>method generate-cfile-tclapi</p><p>method generate-loader-module</p><p>method Collate_Source CWD</p><p>method select</p><p>classmethod select object</p><p>method code section body</p><p>method Collate_Source CWD</p><p>method project-compile-products</p><p>method generate-debug ?spaces ?</p><p>method generate-cfile-constant</p><p>method generate-cfile-public-structure</p><p>method generate-cfile-header</p><p>method generate-cfile-global</p><pre><code>method generate-cfile-private-typedef</code></pre><p>method generate-cfile-private-structure</p><p>method generate-cfile-functions</p><p>method generate-cfile-tclapi</p><p>method generate-hfile-public-define</p><p>method generate-hfile-public-macro</p><pre><code>method generate-hfile-public-typedef</code></pre><p>method generate-hfile-public-structure</p><p>method generate-hfile-public-headers</p><p>method generate-hfile-public-function</p><p>method generate-hfile-public-includes</p><p>method generate-hfile-public-verbatim</p><p>method generate-loader-external</p><p>method generate-loader-module</p><p>method generate-stub-function</p><p>method IncludeAdd headervar ?args?</p><p>method generate-tcl-loader</p><p>method generate-tcl-pre</p><p>method generate-tcl-post</p><p>method linktype</p><p>method Ofile filename</p><p>method project-static-packages</p><p>method toolset-include-directory</p><p>method target method ?args?</p><p>method project-compile-products</p><p>method generate-loader-module</p><p>method project-compile-products</p><p>method linker-products configdict</p><p>method initialize</p><p>variable make_object</p><p>method _MorphPatterns</p><p>method add ?args?</p><p>method install-headers ?args?</p><p>method make {} _preamble</p><p>method make {} pkginfo</p><p>method make {} objects</p><p>method make {} object name</p><p>method make {} reset</p><p>method make {} trigger ?args?</p><p>method make {} depends ?args?</p><p>method make {} filename name</p><p>method make {} target name Info body</p><p>method make {} todo</p><p>method make {} do</p><p>method child which</p><p>method generate-c</p><p>method generate-h</p><p>method generate-loader</p><p>method initialize</p><p>method implement path</p><p>method linktype</p><p>method _MorphPatterns</p><p>method constructor ?args?</p><p>method add_object object</p><p>method add_project pkg info ?oodefine ?</p><p>method add_tool pkg info ?oodefine ?</p><p>method build-tclcore</p><p>method child which</p><p>method linktype</p><p>method project pkg ?args?</p><p>method tclcore</p><p>method tkcore</p><p>method tool pkg ?args?</p><p>method clean PATH</p><p>method project-compile-products</p><p>method go</p><p>method generate-decls pkgname path</p><p>method implement path</p><p>method generate-make path</p><p>method linktype</p><p>method package-ifneeded ?args?</p><p>method shared_library ?filename ?</p><p>method static_library ?filename ?</p><p>method build-tclkit_main PROJECT PKG_OBJS</p><p>method Collate_Source CWD</p><p>method wrap PWD exename vfspath ?args?</p><p>classmethod Sandbox object</p><p>classmethod select object</p><p>classmethod claim_option</p><p>classmethod claim_object object</p><p>classmethod claim_path path</p><p>method scm_info</p><p>method DistroMixIn</p><p>method Sandbox</p><p>method SrcDir</p><p>method ScmTag</p><p>method ScmClone</p><p>method ScmUnpack</p><p>method ScmUpdate</p><p>method Unpack</p><p>classmethod claim_object object</p><p>classmethod claim_option</p><p>classmethod claim_path path</p><p>method ScmUnpack</p><p>classmethod claim_object obj</p><p>classmethod claim_option</p><p>classmethod claim_path path</p><p>method scm_info</p><p>method ScmClone</p><p>method ScmTag</p><p>method ScmUnpack</p><p>method ScmUpdate</p><p>classmethod claim_object obj</p><p>classmethod claim_option</p><p>classmethod claim_path path</p><p>method ScmTag</p><p>method ScmUnpack</p><p>method ScmUpdate</p><p>method _MorphPatterns</p><p>method BuildDir PWD</p><p>method child which</p><p>method compile</p><p>method go</p><p>method install ?args?</p><p>method linktype</p><p>method linker-products configdict</p><p>method linker-external configdict</p><p>method linker-extra configdict</p><p>method env-bootstrap</p><p>method env-exec</p><p>method env-install</p><p>method env-load</p><p>method env-present</p><p>method sources</p><p>method update</p><p>method unpack</p><p>method env-bootstrap</p><p>method env-present</p><p>method linktype</p><p>method env-bootstrap</p><p>method env-install</p><p>method env-present</p><p>method install DEST</p><p>method kettle path ?args?</p><p>method install DEST</p><p>method install DEST</p><p>method env-bootstrap</p><p>method env-install</p><p>method env-present</p><p>method install DEST</p><p>method install-module DEST ?args?</p><p>method env-bootstrap</p><p>method env-install</p><p>method install DEST</p><p>method install-module DEST ?args?</p><p>method clean</p><p>method env-install</p><p>method project-compile-products</p><p>method ComputeInstall</p><p>method go</p><p>method linker-products configdict</p><p>method project-static-packages</p><p>method BuildDir PWD</p><p>method compile</p><p>method Configure</p><p>method install DEST</p><p>method install DEST</p><p>method install DEST</p><p>method env-bootstrap</p><p>method env-present</p><p>method env-install</p><p>method go</p><p>method linktype</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The Practcl module is a tool for integrating large modules for C API Tcl code that requires custom Tcl types and TclOO objects.</p>
<p>The concept with Practcl is that is a single file package that can assist any tcl based project with distribution, compilation, linking, VFS preparation, executable assembly, and installation. Practcl also allows one project to invoke the build system from another project, allowing complex projects such as a statically linked basekit to be assembled with relative ease.</p>
<p>Practcl ships as a single file, and aside from a Tcl 8.6 interpreter, has no external dependencies.</p>
<p>Making a practcl project</p> <h2>COMMANDS</h2>
<dl> 
<dt>proc <b>practcl::cat</b> <i>fname</i></dt> 
<dd>Concatenate a file</dd> 
<dt>proc <b>practcl::docstrip</b> <i>text</i></dt> 
<dd>Strip the global comments from tcl code. Used to prevent the documentation markup comments from clogging up files intended for distribution in machine readable format.</dd> 
<dt>proc <b>putb</b> ?<i>map</i>? <i>text</i></dt> 
<dd>Append a line of text to a variable. Optionally apply a string mapping.</dd> 
<dt>proc <b>Proc</b> <i>name</i> <i>arglist</i> <i>body</i></dt> 
<dd>Generate a proc if no command already exists by that name</dd> 
<dt>proc <b>noop</b> ?<i>args</i>?</dt> 
<dd>A command to do nothing. A handy way of negating an instruction without having to comment it completely out. It's also a handy attachment point for an object to be named later</dd> 
<dt>proc <b>practcl::debug</b> ?<i>args</i>?</dt> 
 
<dt>proc <b>practcl::doexec</b> ?<i>args</i>?</dt> 
<dd>Drop in a static copy of Tcl</dd> 
<dt>proc <b>practcl::doexec_in</b> <i>path</i> ?<i>args</i>?</dt> 
 
<dt>proc <b>practcl::dotclexec</b> ?<i>args</i>?</dt> 
 
<dt>proc <b>practcl::domake</b> <i>path</i> ?<i>args</i>?</dt> 
 
<dt>proc <b>practcl::domake.tcl</b> <i>path</i> ?<i>args</i>?</dt> 
 
<dt>proc <b>practcl::fossil</b> <i>path</i> ?<i>args</i>?</dt> 
 
<dt>proc <b>practcl::fossil_status</b> <i>dir</i></dt> 
 
<dt>proc <b>practcl::os</b></dt> 
 
<dt>proc <b>practcl::mkzip</b> <i>exename</i> <i>barekit</i> <i>vfspath</i></dt> 
<dd>Build a zipfile. On tcl8.6 this invokes the native Zip implementation on older interpreters this invokes zip via exec</dd> 
<dt>proc <b>practcl::sort_dict</b> <i>list</i></dt> 
<dd>Dictionary sort a key/value list. Needed because pre tcl8.6 does not have <i>lsort -stride 2</i></dd> 
<dt>proc <b>practcl::local_os</b></dt> 
<dd>Returns a dictionary describing the local operating system. Fields return include:</dd>
</dl> <ul> <li>download - Filesystem path where fossil repositories and source tarballs are downloaded for the current user</li> <li>EXEEXT - The extension to give to executables. (i.e. .exe on windows)</li> <li>fossil_mirror - A URI for a local network web server who acts as a fossil repository mirror</li> <li>local_install - Filesystem path where packages for local consumption by the current user are installed</li> <li>prefix - The prefix as given to the Tcl core/TEA for installation to local_install in ./configure</li> <li>sandbox - The file location where this project unpacks external projects</li> <li>TEACUP_PROFILE - The ActiveState/Teacup canonical name for this platform (i.e. win32-ix86 macosx10.5-i386-x86_84)</li> <li>TEACUP_OS - The local operating system (windows, macosx, openbsd, etc). Gives the same answer as tcl.m4, except that macosx is given as macosx instead of Darwin.</li> <li>TEA_PLATFORM - The platform returned by uname -s-uname -r (on Unix), or &quot;windows&quot; on Windows</li> <li>TEACUP_ARCH - The processor architecture for the local os (i.e. ix86, x86_64)</li> <li>TEACUP_ARCH - The processor architecture for the local os (i.e. ix86, x86_64)</li> <li>teapot - Filesystem path where teapot package files are downloaded for the current user</li> <li>userhome - File path to store localized preferences, cache download files, etc for the current user</li>
</ul> <dl> 
 
<dd>This command uses a combination of local checks with Exec, any tclConfig.sh file that is resident, autoconf data where already computed, and data gleaned from a file named practcl.rc in userhome. The location for userhome varies by platform and operating system:</dd>
</dl> <ul> <li>Windows: ::env(LOCALAPPDATA)/Tcl</li> <li>Macos: ~/Library/Application Support/Tcl</li> <li>Other: ~/tcl</li>
</ul> <dl> 
<dt>proc <b>practcl::config.tcl</b> <i>path</i></dt> 
<dd>A transparent call to ::practcl::read_configuration to preserve backward compadibility with older copies of Practcl</dd> 
<dt>proc <b>practcl::read_configuration</b> <i>path</i></dt> 
<dd>Detect local platform. This command looks for data gleaned by autoconf or autosetup in the path specified, or perform its own logic tests if neither has been run. A file named config.site present in the location indicates that this project is cross compiling, and the data stored in that file is used for the compiler and linker. <p>This command looks for information from the following files, in the following order:</p> </dd>
</dl> <ul> <li>config.tcl - A file generated by autoconf/configure in newer editions of TEA, encoded as a Tcl script.</li> <li>config.site - A file containing cross compiler information, encoded as a SH script</li> <li>::env(VisualStudioVersion) - On Windows, and environmental value that indicates MS Visual Studio is installed</li>
</ul> <p>This command returns a dictionary containing all of the data cleaned from the sources above. In the absence of any guidance this command returns the same output as ::practcl::local_os. In this mode, if the environmental variable VisualStudioVersion exists, this command will provide a template of fields that are appropriate for compiling on Windows under Microsoft Visual Studio. The USEMSVC flag in the dictionary is a boolean flag to indicate if this is indeed the case.</p>
<dl> 
<dt>proc <b>practcl::tcllib_require</b> <i>pkg</i> ?<i>args</i>?</dt> 
<dd>Try to load a package, and failing that retrieve tcllib</dd> 
<dt>proc <b>practcl::platform::tcl_core_options</b> <i>os</i></dt> 
<dd>Return the string to pass to ./configure to compile the Tcl core for the given OS.</dd>
</dl> <ul> <li>windows: --with-tzdata --with-encoding utf-8</li> <li>macosx: --enable-corefoundation=yes --enable-framework=no --with-tzdata --with-encoding utf-8</li> <li>other: --with-tzdata --with-encoding utf-8</li>
</ul> <dl> 
<dt>proc <b>practcl::platform::tk_core_options</b> <i>os</i></dt> 
 
<dt>proc <b>practcl::read_rc_file</b> <i>filename</i> ?<i>localdat</i> <b></b>?</dt> 
<dd>Read a stylized key/value list stored in a file</dd> 
<dt>proc <b>practcl::read_sh_subst</b> <i>line</i> <i>info</i></dt> 
<dd>Converts a XXX.sh file into a series of Tcl variables</dd> 
<dt>proc <b>practcl::read_sh_file</b> <i>filename</i> ?<i>localdat</i> <b></b>?</dt> 
 
<dt>proc <b>practcl::read_Config.sh</b> <i>filename</i></dt> 
<dd>A simpler form of read_sh_file tailored to pulling data from (tcl|tk)Config.sh</dd> 
<dt>proc <b>practcl::read_Makefile</b> <i>filename</i></dt> 
<dd>A simpler form of read_sh_file tailored to pulling data from a Makefile</dd> 
<dt>proc <b>practcl::cputs</b> <i>varname</i> ?<i>args</i>?</dt> 
<dd>Append arguments to a buffer The command works like puts in that each call will also insert a line feed. Unlike puts, blank links in the interstitial are suppressed</dd> 
<dt>proc <b>practcl::tcl_to_c</b> <i>body</i></dt> 
 
<dt>proc <b>practcl::_tagblock</b> <i>text</i> ?<i>style</i> <b>tcl</b>? ?<i>note</i> <b></b>?</dt> 
 
<dt>proc <b>practcl::de_shell</b> <i>data</i></dt> 
 
<dt>proc <b>practcl::grep</b> <i>pattern</i> ?<i>files</i> <b></b>?</dt> 
<dd>Search for the pattern <i>pattern</i> amongst $files</dd> 
<dt>proc <b>practcl::file_lexnormalize</b> <i>sp</i></dt> 
 
<dt>proc <b>practcl::file_relative</b> <i>base</i> <i>dst</i></dt> 
<dd>Calculate a relative path between base and dst <p>Example:</p> </dd>
</dl> <pre>  ::practcl::file_relative ~/build/tcl/unix ~/build/tcl/library
  &gt; ../library
</pre> <dl> 
<dt>proc <b>practcl::findByPattern</b> <i>basedir</i> <i>patterns</i></dt> 
 
<dt>proc <b>practcl::log</b> <i>fname</i> <i>comment</i></dt> 
<dd>Record an event in the practcl log</dd> 
<dt>proc <b>practcl::_pkgindex_simpleIndex</b> <i>path</i></dt> 
 
<dt>proc <b>practcl::_pkgindex_directory</b> <i>path</i></dt> 
<dd>Return true if the pkgindex file contains any statement other than &quot;package ifneeded&quot; and/or if any package ifneeded loads a DLL</dd> 
<dt>proc <b>practcl::_pkgindex_path_subdir</b> <i>path</i></dt> 
<dd>Helper function for ::practcl::pkgindex_path</dd> 
<dt>proc <b>practcl::pkgindex_path</b> ?<i>args</i>?</dt> 
<dd>Index all paths given as though they will end up in the same virtual file system</dd> 
<dt>proc <b>practcl::installDir</b> <i>d1</i> <i>d2</i></dt> 
<dd>Delete the contents of <i>d2</i>, and then recusively Ccopy the contents of <i>d1</i> to <i>d2</i>.</dd> 
<dt>proc <b>practcl::copyDir</b> <i>d1</i> <i>d2</i> ?<i>toplevel</i> <b>1</b>?</dt> 
<dd>Recursively copy the contents of <i>d1</i> to <i>d2</i></dd> 
<dt>proc <b>practcl::buildModule</b> <i>modpath</i></dt> 
 
<dt>proc <b>practcl::installModule</b> <i>modpath</i> <i>DEST</i></dt> 
<dd>Install a module from MODPATH to the directory specified. <i>dpath</i> is assumed to be the fully qualified path where module is to be placed. Any existing files will be deleted at that path. If the path is symlink the process will return with no error and no action. If the module has contents in the build/ directory that are newer than the .tcl files in the module source directory, and a build/build.tcl file exists, the build/build.tcl file is run. If the source directory includes a file named index.tcl, the directory is assumed to be in the tao style of modules, and the entire directory (and all subdirectories) are copied verbatim. If no index.tcl file is present, all .tcl files are copied from the module source directory, and a pkgIndex.tcl file is generated if non yet exists. I a folder named htdocs exists in the source directory, that directory is copied verbatim to the destination.</dd> 
<dt>proc <b>practcl::trigger</b> ?<i>args</i>?</dt> 
<dd>Trigger build targets, and recompute dependencies <p>Internals:</p> </dd>
</dl> <pre>  ::practcl::LOCAL make trigger {*}$args
  foreach {name obj} [::practcl::LOCAL make objects] {
    set ::make($name) [$obj do]
  }
</pre> <dl> 
<dt>proc <b>practcl::depends</b> ?<i>args</i>?</dt> 
<dd>Calculate if a dependency for any of the arguments needs to be fulfilled or rebuilt. <p>Internals:</p> </dd>
</dl> <pre>  ::practcl::LOCAL make depends {*}$args
</pre> <dl> 
<dt>proc <b>practcl::target</b> <i>name</i> <i>info</i> ?<i>action</i> <b></b>?</dt> 
<dd>Declare a build product. This proc is just a shorthand for <i>::practcl::LOCAL make task $name $info $action</i> <p>Registering a build product with this command will create an entry in the global array, and populate a value in the global array.</p> <p>Internals:</p> </dd>
</dl> <pre>  set obj [::practcl::LOCAL make task $name $info $action]
  set ::make($name) 0
  set filename [$obj define get filename]
  if {$filename ne {}} {
    set ::target($name) $filename
  }
</pre> <h2>CLASSES</h2> <h3>CLASS PRACTCL::DOCTOOL</h3> <pre>{ set authors {
   {John Doe} {jdoe@illustrious.edu}
   {Tom RichardHarry} {tomdickharry@illustrius.edu}
 }
 # Create the object
 ::practcl::doctool create AutoDoc
 set fout [open [file join $moddir module.tcl] w]
 foreach file [glob [file join $srcdir *.tcl]] {
   set content [::practcl::cat [file join $srcdir $file]]
    # Scan the file
    AutoDoc scan_text $content
    # Strip the comments from the distribution
    puts $fout [::practcl::docstrip $content]
 }
 # Write out the manual page
 set manout [open [file join $moddir module.man] w]
 dict set args header [string map $modmap [::practcl::cat [file join $srcdir manual.txt]]]
 dict set args footer [string map $modmap [::practcl::cat [file join $srcdir footer.txt]]]
 dict set args authors $authors
 puts $manout [AutoDoc manpage {*}$args]
 close $manout
}</pre> <p>Tool for build scripts to dynamically generate manual files from comments in source code files</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>constructor</b></dt> 
 
<dt>method <b>argspec</b> <i>argspec</i></dt> 
<dd>Process an argument list into an informational dict. This method also understands non-positional arguments expressed in the notation of Tip 471 <i>https://core.tcl-lang.org/tips/doc/trunk/tip/479.md</i>. <p>The output will be a dictionary of all of the fields and whether the fields are <b>positional</b>, <b>mandatory</b>, and whether they have a <b>default</b> value.</p>  <p>Example:</p> </dd>
</dl> <pre>   my argspec {a b {c 10}}
   &gt; a {positional 1 mandatory 1} b {positional 1 mandatory 1} c {positional 1 mandatory 0 default 10}
</pre> <dl> 
<dt>method <b>comment</b> <i>block</i></dt> 
<dd>Convert a block of comments into an informational dictionary. If lines in the comment start with a single word ending in a colon, all subsequent lines are appended to a dictionary field of that name. If no fields are given, all of the text is appended to the <b>description</b> field. <p>Example:</p> </dd>
</dl> <pre> my comment {Does something cool}
 &gt; description {Does something cool}
 my comment {
 title : Something really cool
 author : Sean Woods
 author : John Doe
 description :
 This does something really cool!
 }
 &gt; description {This does something really cool!}
   title {Something really cool}
   author {Sean Woods
   John Doe}
</pre> <dl> 
<dt>method <b>keyword.Annotation</b> <i>resultvar</i> <i>commentblock</i> <i>type</i> <i>name</i> <i>body</i></dt> 
 
<dt>method <b>keyword.Class</b> <i>resultvar</i> <i>commentblock</i> <i>name</i> <i>body</i></dt> 
<dd>Process an oo::objdefine call that modifies the class object itself</dd> 
<dt>method <b>keyword.class</b> <i>resultvar</i> <i>commentblock</i> <i>name</i> <i>body</i></dt> 
<dd>Process an oo::define, clay::define, etc statement.</dd> 
<dt>method <b>keyword.Class_Method</b> <i>resultvar</i> <i>commentblock</i> <i>name</i> ?<i>args</i>?</dt> 
<dd>Process a statement for a clay style class method</dd> 
<dt>method <b>keyword.method</b> <i>resultvar</i> <i>commentblock</i> <i>name</i> ?<i>args</i>?</dt> 
<dd>Process a statement for a tcloo style object method</dd> 
<dt>method <b>keyword.proc</b> <i>commentblock</i> <i>name</i> <i>argspec</i></dt> 
<dd>Process a proc statement</dd> 
<dt>method <b>reset</b></dt> 
<dd>Reset the state of the object and its embedded coroutine</dd> 
<dt>method <b>Main</b></dt> 
<dd>Main body of the embedded coroutine for the object</dd> 
<dt>method <b>section.method</b> <i>keyword</i> <i>method</i> <i>minfo</i></dt> 
<dd>Generate the manual page text for a method or proc</dd> 
<dt>method <b>section.annotation</b> <i>type</i> <i>name</i> <i>iinfo</i></dt> 
 
<dt>method <b>section.class</b> <i>class_name</i> <i>class_info</i></dt> 
<dd>Generate the manual page text for a class</dd> 
<dt>method <b>section.command</b> <i>procinfo</i></dt> 
<dd>Generate the manual page text for the commands section</dd> 
<dt>method <b>manpage</b> ?<b>header </b><i>value</i>? ?<b>footer </b><i>value</i>? ?<b>authors </b><i>list</i>?</dt> 
<dd>Generate the manual page. Returns the completed text suitable for saving in .man file. The header argument is a block of doctools text to go in before the machine generated section. footer is a block of doctools text to go in after the machine generated section. authors is a list of individual authors and emails in the form of AUTHOR EMAIL ?AUTHOR EMAIL?...</dd> 
<dt>method <b>scan_text</b> <i>text</i></dt> 
<dd>Scan a block of text</dd> 
<dt>method <b>scan_file</b> <i>filename</i></dt> 
<dd>Scan a file of text</dd>
</dl> <h3>CLASS PRACTCL::METACLASS</h3>
<p>The metaclass for all practcl objects</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>_MorphPatterns</b></dt> 
 
<dt>method <b>define</b> <i>submethod</i> ?<i>args</i>?</dt> 
 
<dt>method <b>graft</b> ?<i>args</i>?</dt> 
 
<dt>method <b>initialize</b></dt> 
 
<dt>method <b>link</b> <i>command</i> ?<i>args</i>?</dt> 
 
<dt>method <b>morph</b> <i>classname</i></dt> 
 
<dt>method <b>script</b> <i>script</i></dt> 
 
<dt>method <b>select</b></dt> 
 
<dt>method <b>source</b> <i>filename</i></dt> 

</dl> <h3>CLASS PRACTCL::TOOLSET</h3>
<p>Ancestor-less class intended to be a mixin which defines a family of build related behaviors that are modified when targetting either gcc or msvc</p>
<p><b>Class Methods</b></p>
<dl> 
<dt>classmethod <b>select</b> <i>object</i></dt> 
<dd>Perform the selection for the toolset mixin</dd>
</dl>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>config.sh</b></dt> 
<dd>find or fake a key/value list describing this project</dd> 
<dt>method <b>BuildDir</b> <i>PWD</i></dt> 
<dd>Compute the location where the product will be built</dd> 
<dt>method <b>MakeDir</b> <i>srcdir</i></dt> 
<dd>Return where the Makefile is located relative to <i>srcdir</i>. For this implementation the MakeDir is always srcdir.</dd> 
<dt>method <b>read_configuration</b></dt> 
<dd>Read information about the build process for this package. For this implementation, data is sought in the following locations in the following order: config.tcl (generated by practcl.) PKGConfig.sh. The Makefile <p>If the Makefile needs to be consulted, but does not exist, the Configure method is invoked</p> </dd> 
<dt>method <b>build-cflags</b> <i>PROJECT</i> <i>DEFS</i> <i>namevar</i> <i>versionvar</i> <i>defsvar</i></dt> 
<dd>method DEFS This method populates 4 variables: name - The name of the package version - The version of the package defs - C flags passed to the compiler includedir - A list of paths to feed to the compiler for finding headers</dd> 
<dt>method <b>critcl</b> ?<i>args</i>?</dt> 
<dd>Invoke critcl in an external process</dd>
</dl> <h3>CLASS PRACTCL::TOOLSET.GCC</h3>
<p><i>ancestors</i>: <b>practcl::toolset</b></p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>Autoconf</b></dt> 
 
<dt>method <b>BuildDir</b> <i>PWD</i></dt> 
 
<dt>method <b>ConfigureOpts</b></dt> 
 
<dt>method <b>MakeDir</b> <i>srcdir</i></dt> 
<dd>Detect what directory contains the Makefile template</dd> 
<dt>method <b>make {} autodetect</b></dt> 
 
<dt>method <b>make {} clean</b></dt> 
 
<dt>method <b>make {} compile</b></dt> 
 
<dt>method <b>make {} install</b> <i>DEST</i></dt> 
 
<dt>method <b>build-compile-sources</b> <i>PROJECT</i> <i>COMPILE</i> <i>CPPCOMPILE</i> <i>INCLUDES</i></dt> 
 
<dt>method <b>build-Makefile</b> <i>path</i> <i>PROJECT</i></dt> 
 
<dt>method <b>build-library</b> <i>outfile</i> <i>PROJECT</i></dt> 
<dd>Produce a static or dynamic library</dd> 
<dt>method <b>build-tclsh</b> <i>outfile</i> <i>PROJECT</i> ?<i>path</i> <b>auto</b>?</dt> 
<dd>Produce a static executable</dd>
</dl> <h3>CLASS PRACTCL::TOOLSET.MSVC</h3>
<p><i>ancestors</i>: <b>practcl::toolset</b></p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>BuildDir</b> <i>PWD</i></dt> 
<dd>MSVC always builds in the source directory</dd> 
<dt>method <b>make {} autodetect</b></dt> 
<dd>Do nothing</dd> 
<dt>method <b>make {} clean</b></dt> 
 
<dt>method <b>make {} compile</b></dt> 
 
<dt>method <b>make {} install</b> <i>DEST</i></dt> 
 
<dt>method <b>MakeDir</b> <i>srcdir</i></dt> 
<dd>Detect what directory contains the Makefile template</dd> 
<dt>method <b>NmakeOpts</b></dt> 

</dl> <h3>CLASS PRACTCL::MAKE_OBJ</h3>
<p><i>ancestors</i>: <b>practcl::metaclass</b></p>
<p>A build deliverable object. Normally an object file, header, or tcl script which must be compiled or generated in some way</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>constructor</b> <i>module_object</i> <i>name</i> <i>info</i> ?<i>action_body</i> <b></b>?</dt> 
 
<dt>method <b>do</b></dt> 
 
<dt>method <b>check</b></dt> 
 
<dt>method <b>output</b></dt> 
 
<dt>method <b>reset</b></dt> 
 
<dt>method <b>triggers</b></dt> 

</dl> <h3>CLASS PRACTCL::OBJECT</h3>
<p><i>ancestors</i>: <b>practcl::metaclass</b></p>
<p>A generic Practcl object</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>constructor</b> <i>parent</i> ?<i>args</i>?</dt> 
 
<dt>method <b>child</b> <i>method</i></dt> 
 
<dt>method <b>go</b></dt> 

</dl> <h3>CLASS PRACTCL::DYNAMIC</h3>
<p>Dynamic blocks do not generate their own .c files, instead the contribute to the amalgamation of the main library file</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>cstructure</b> <i>name</i> <i>definition</i> ?<i>argdat</i> <b></b>?</dt> 
<dd>Parser functions</dd> 
<dt>method <b>include</b> <i>header</i></dt> 
 
<dt>method <b>include_dir</b> ?<i>args</i>?</dt> 
 
<dt>method <b>include_directory</b> ?<i>args</i>?</dt> 
 
<dt>method <b>c_header</b> <i>body</i></dt> 
 
<dt>method <b>c_code</b> <i>body</i></dt> 
 
<dt>method <b>c_function</b> <i>header</i> <i>body</i> ?<i>info</i> <b></b>?</dt> 
 
<dt>method <b>c_tcloomethod</b> <i>name</i> <i>body</i> ?<i>arginfo</i> <b></b>?</dt> 
 
<dt>method <b>cmethod</b> <i>name</i> <i>body</i> ?<i>arginfo</i> <b></b>?</dt> 
<dd>Alias to classic name</dd> 
<dt>method <b>c_tclproc_nspace</b> <i>nspace</i></dt> 
 
<dt>method <b>c_tclcmd</b> <i>name</i> <i>body</i> ?<i>arginfo</i> <b></b>?</dt> 
 
<dt>method <b>c_tclproc_raw</b> <i>name</i> <i>body</i> ?<i>arginfo</i> <b></b>?</dt> 
<dd>Alias to classic name</dd> 
<dt>method <b>tcltype</b> <i>name</i> <i>argdat</i></dt> 
 
<dt>method <b>project-compile-products</b></dt> 
<dd>Module interactions</dd> 
<dt>method <b>implement</b> <i>path</i></dt> 
 
<dt>method <b>initialize</b></dt> 
<dd>Practcl internals</dd> 
<dt>method <b>linktype</b></dt> 
 
<dt>method <b>generate-cfile-constant</b></dt> 
 
<dt>method <b>generate-cfile-header</b></dt> 
 
<dt>method <b>generate-cfile-tclapi</b></dt> 
<dd>Generate code that provides implements Tcl API calls</dd> 
<dt>method <b>generate-loader-module</b></dt> 
<dd>Generate code that runs when the package/module is initialized into the interpreter</dd> 
<dt>method <b>Collate_Source</b> <i>CWD</i></dt> 
 
<dt>method <b>select</b></dt> 
<dd>Once an object marks itself as some flavor of dynamic, stop trying to morph it into something else</dd>
</dl> <h3>CLASS PRACTCL::PRODUCT</h3>
<p>A deliverable for the build system</p>
<p><b>Class Methods</b></p>
<dl> 
<dt>classmethod <b>select</b> <i>object</i></dt> 

</dl>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>code</b> <i>section</i> <i>body</i></dt> 
 
<dt>method <b>Collate_Source</b> <i>CWD</i></dt> 
 
<dt>method <b>project-compile-products</b></dt> 
 
<dt>method <b>generate-debug</b> ?<i>spaces</i> <b></b>?</dt> 
 
<dt>method <b>generate-cfile-constant</b></dt> 
 
<dt>method <b>generate-cfile-public-structure</b></dt> 
<dd>Populate const static data structures</dd> 
<dt>method <b>generate-cfile-header</b></dt> 
 
<dt>method <b>generate-cfile-global</b></dt> 
 
<dt>method <b>generate-cfile-private-typedef</b></dt> 
 
<dt>method <b>generate-cfile-private-structure</b></dt> 
 
<dt>method <b>generate-cfile-functions</b></dt> 
<dd>Generate code that provides subroutines called by Tcl API methods</dd> 
<dt>method <b>generate-cfile-tclapi</b></dt> 
<dd>Generate code that provides implements Tcl API calls</dd> 
<dt>method <b>generate-hfile-public-define</b></dt> 
 
<dt>method <b>generate-hfile-public-macro</b></dt> 
 
<dt>method <b>generate-hfile-public-typedef</b></dt> 
 
<dt>method <b>generate-hfile-public-structure</b></dt> 
 
<dt>method <b>generate-hfile-public-headers</b></dt> 
 
<dt>method <b>generate-hfile-public-function</b></dt> 
 
<dt>method <b>generate-hfile-public-includes</b></dt> 
 
<dt>method <b>generate-hfile-public-verbatim</b></dt> 
 
<dt>method <b>generate-loader-external</b></dt> 
 
<dt>method <b>generate-loader-module</b></dt> 
 
<dt>method <b>generate-stub-function</b></dt> 
 
<dt>method <b>IncludeAdd</b> <i>headervar</i> ?<i>args</i>?</dt> 
 
<dt>method <b>generate-tcl-loader</b></dt> 
 
<dt>method <b>generate-tcl-pre</b></dt> 
<dd>This methods generates any Tcl script file which is required to pre-initialize the C library</dd> 
<dt>method <b>generate-tcl-post</b></dt> 
 
<dt>method <b>linktype</b></dt> 
 
<dt>method <b>Ofile</b> <i>filename</i></dt> 
 
<dt>method <b>project-static-packages</b></dt> 
<dd>Methods called by the master project</dd> 
<dt>method <b>toolset-include-directory</b></dt> 
<dd>Methods called by the toolset</dd> 
<dt>method <b>target</b> <i>method</i> ?<i>args</i>?</dt> 

</dl> <h3>CLASS PRACTCL::PRODUCT.CHEADER</h3>
<p><i>ancestors</i>: <b>practcl::product</b></p>
<p>A product which generated from a C header file. Which is to say, nothing.</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>project-compile-products</b></dt> 
 
<dt>method <b>generate-loader-module</b></dt> 

</dl> <h3>CLASS PRACTCL::PRODUCT.CSOURCE</h3>
<p><i>ancestors</i>: <b>practcl::product</b></p>
<p>A product which generated from a C source file. Normally an object (.o) file.</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>project-compile-products</b></dt> 

</dl> <h3>CLASS PRACTCL::PRODUCT.CLIBRARY</h3>
<p><i>ancestors</i>: <b>practcl::product</b></p>
<p>A product which is generated from a compiled C library. Usually a .a or a .dylib file, but in complex cases may actually just be a conduit for one project to integrate the source code of another</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>linker-products</b> <i>configdict</i></dt> 

</dl> <h3>CLASS PRACTCL::PRODUCT.DYNAMIC</h3>
<p><i>ancestors</i>: <b>practcl::dynamic</b> <b>practcl::product</b></p>
<p>A product which is generated from C code that itself is generated by practcl or some other means. This C file may or may not produce its own .o file, depending on whether it is eligible to become part of an amalgamation</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>initialize</b></dt> 

</dl> <h3>CLASS PRACTCL::PRODUCT.CRITCL</h3>
<p><i>ancestors</i>: <b>practcl::dynamic</b> <b>practcl::product</b></p>
<p>A binary product produced by critcl. Note: The implementation is not written yet, this class does nothing.</p> <h3>CLASS PRACTCL::MODULE</h3>
<p><i>ancestors</i>: <b>practcl::object</b> <b>practcl::product.dynamic</b></p>
<p>In the end, all C code must be loaded into a module This will either be a dynamically loaded library implementing a tcl extension, or a compiled in segment of a custom shell/app</p>
<p><b>Variable</b></p>
<dl> 
<dt>variable <b>make_object</b></dt> 

</dl>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>_MorphPatterns</b></dt> 
 
<dt>method <b>add</b> ?<i>args</i>?</dt> 
 
<dt>method <b>install-headers</b> ?<i>args</i>?</dt> 
 
<dt>method <b>make {} _preamble</b></dt> 
 
<dt>method <b>make {} pkginfo</b></dt> 
 
<dt>method <b>make {} objects</b></dt> 
<dd>Return a dictionary of all handles and associated objects</dd> 
<dt>method <b>make {} object</b> <i>name</i></dt> 
<dd>Return the object associated with handle <i>name</i></dd> 
<dt>method <b>make {} reset</b></dt> 
<dd>Reset all deputy objects</dd> 
<dt>method <b>make {} trigger</b> ?<i>args</i>?</dt> 
<dd>Exercise the triggers method for all handles listed</dd> 
<dt>method <b>make {} depends</b> ?<i>args</i>?</dt> 
<dd>Exercise the check method for all handles listed</dd> 
<dt>method <b>make {} filename</b> <i>name</i></dt> 
<dd>Return the file name of the build product for the listed handle</dd> 
<dt>method <b>make {} target</b> <i>name</i> <i>Info</i> <i>body</i></dt> 
 
<dt>method <b>make {} todo</b></dt> 
<dd>Return a list of handles for object which return true for the do method</dd> 
<dt>method <b>make {} do</b></dt> 
<dd>For each target exercise the action specified in the <i>action</i> definition if the <i>do</i> method returns true</dd> 
<dt>method <b>child</b> <i>which</i></dt> 
 
<dt>method <b>generate-c</b></dt> 
<dd>This methods generates the contents of an amalgamated .c file which implements the loader for a batch of tools</dd> 
<dt>method <b>generate-h</b></dt> 
<dd>This methods generates the contents of an amalgamated .h file which describes the public API of this module</dd> 
<dt>method <b>generate-loader</b></dt> 
 
<dt>method <b>initialize</b></dt> 
 
<dt>method <b>implement</b> <i>path</i></dt> 
 
<dt>method <b>linktype</b></dt> 

</dl> <h3>CLASS PRACTCL::PROJECT</h3>
<p><i>ancestors</i>: <b>practcl::module</b></p>
<p>A toplevel project that is a collection of other projects</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>_MorphPatterns</b></dt> 
 
<dt>method <b>constructor</b> ?<i>args</i>?</dt> 
 
<dt>method <b>add_object</b> <i>object</i></dt> 
 
<dt>method <b>add_project</b> <i>pkg</i> <i>info</i> ?<i>oodefine</i> <b></b>?</dt> 
 
<dt>method <b>add_tool</b> <i>pkg</i> <i>info</i> ?<i>oodefine</i> <b></b>?</dt> 
 
<dt>method <b>build-tclcore</b></dt> 
<dd>Compile the Tcl core. If the define <i>tk</i> is true, compile the Tk core as well</dd> 
<dt>method <b>child</b> <i>which</i></dt> 
 
<dt>method <b>linktype</b></dt> 
 
<dt>method <b>project</b> <i>pkg</i> ?<i>args</i>?</dt> 
<dd>Exercise the methods of a sub-object</dd> 
<dt>method <b>tclcore</b></dt> 
 
<dt>method <b>tkcore</b></dt> 
 
<dt>method <b>tool</b> <i>pkg</i> ?<i>args</i>?</dt> 

</dl> <h3>CLASS PRACTCL::LIBRARY</h3>
<p><i>ancestors</i>: <b>practcl::project</b></p>
<p>A toplevel project that produces a library</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>clean</b> <i>PATH</i></dt> 
 
<dt>method <b>project-compile-products</b></dt> 
 
<dt>method <b>go</b></dt> 
 
<dt>method <b>generate-decls</b> <i>pkgname</i> <i>path</i></dt> 
 
<dt>method <b>implement</b> <i>path</i></dt> 
 
<dt>method <b>generate-make</b> <i>path</i></dt> 
<dd>Backward compadible call</dd> 
<dt>method <b>linktype</b></dt> 
 
<dt>method <b>package-ifneeded</b> ?<i>args</i>?</dt> 
<dd>Create a &quot;package ifneeded&quot; Args are a list of aliases for which this package will answer to</dd> 
<dt>method <b>shared_library</b> ?<i>filename</i> <b></b>?</dt> 
 
<dt>method <b>static_library</b> ?<i>filename</i> <b></b>?</dt> 

</dl> <h3>CLASS PRACTCL::TCLKIT</h3>
<p><i>ancestors</i>: <b>practcl::library</b></p>
<p>A toplevel project that produces a self-contained executable</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>build-tclkit_main</b> <i>PROJECT</i> <i>PKG_OBJS</i></dt> 
 
<dt>method <b>Collate_Source</b> <i>CWD</i></dt> 
 
<dt>method <b>wrap</b> <i>PWD</i> <i>exename</i> <i>vfspath</i> ?<i>args</i>?</dt> 
<dd>Wrap an executable</dd>
</dl> <h3>CLASS PRACTCL::DISTRIBUTION</h3>
<p>Standalone class to manage code distribution This class is intended to be mixed into another class (Thus the lack of ancestors)</p>
<p><b>Class Methods</b></p>
<dl> 
<dt>classmethod <b>Sandbox</b> <i>object</i></dt> 
 
<dt>classmethod <b>select</b> <i>object</i></dt> 
 
<dt>classmethod <b>claim_option</b></dt> 
 
<dt>classmethod <b>claim_object</b> <i>object</i></dt> 
 
<dt>classmethod <b>claim_path</b> <i>path</i></dt> 

</dl>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>scm_info</b></dt> 
 
<dt>method <b>DistroMixIn</b></dt> 
 
<dt>method <b>Sandbox</b></dt> 
 
<dt>method <b>SrcDir</b></dt> 
 
<dt>method <b>ScmTag</b></dt> 
 
<dt>method <b>ScmClone</b></dt> 
 
<dt>method <b>ScmUnpack</b></dt> 
 
<dt>method <b>ScmUpdate</b></dt> 
 
<dt>method <b>Unpack</b></dt> 

</dl> <h3>CLASS PRACTCL::DISTRIBUTION.SNAPSHOT</h3>
<p><i>ancestors</i>: <b>practcl::distribution</b></p>
<p>A file distribution from zip, tarball, or other non-scm archive format</p>
<p><b>Class Methods</b></p>
<dl> 
<dt>classmethod <b>claim_object</b> <i>object</i></dt> 
 
<dt>classmethod <b>claim_option</b></dt> 
 
<dt>classmethod <b>claim_path</b> <i>path</i></dt> 

</dl>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>ScmUnpack</b></dt> 

</dl> <h3>CLASS PRACTCL::DISTRIBUTION.FOSSIL</h3>
<p><i>ancestors</i>: <b>practcl::distribution</b></p>
<p>A file distribution based on fossil</p>
<p><b>Class Methods</b></p>
<dl> 
<dt>classmethod <b>claim_object</b> <i>obj</i></dt> 
<dd>Check for markers in the metadata</dd> 
<dt>classmethod <b>claim_option</b></dt> 
 
<dt>classmethod <b>claim_path</b> <i>path</i></dt> 
<dd>Check for markers in the source root</dd>
</dl>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>scm_info</b></dt> 
 
<dt>method <b>ScmClone</b></dt> 
<dd>Clone the source</dd> 
<dt>method <b>ScmTag</b></dt> 
 
<dt>method <b>ScmUnpack</b></dt> 
 
<dt>method <b>ScmUpdate</b></dt> 

</dl> <h3>CLASS PRACTCL::DISTRIBUTION.GIT</h3>
<p><i>ancestors</i>: <b>practcl::distribution</b></p>
<p>A file distribution based on git</p>
<p><b>Class Methods</b></p>
<dl> 
<dt>classmethod <b>claim_object</b> <i>obj</i></dt> 
 
<dt>classmethod <b>claim_option</b></dt> 
 
<dt>classmethod <b>claim_path</b> <i>path</i></dt> 

</dl>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>ScmTag</b></dt> 
 
<dt>method <b>ScmUnpack</b></dt> 
 
<dt>method <b>ScmUpdate</b></dt> 

</dl> <h3>CLASS PRACTCL::SUBPROJECT</h3>
<p><i>ancestors</i>: <b>practcl::module</b></p>
<p>A subordinate project</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>_MorphPatterns</b></dt> 
 
<dt>method <b>BuildDir</b> <i>PWD</i></dt> 
 
<dt>method <b>child</b> <i>which</i></dt> 
 
<dt>method <b>compile</b></dt> 
 
<dt>method <b>go</b></dt> 
 
<dt>method <b>install</b> ?<i>args</i>?</dt> 
<dd>Install project into the local build system</dd> 
<dt>method <b>linktype</b></dt> 
 
<dt>method <b>linker-products</b> <i>configdict</i></dt> 
 
<dt>method <b>linker-external</b> <i>configdict</i></dt> 
 
<dt>method <b>linker-extra</b> <i>configdict</i></dt> 
 
<dt>method <b>env-bootstrap</b></dt> 
<dd>Methods for packages/tools that can be downloaded possibly built and used internally by this Practcl process Load the facility into the interpreter</dd> 
<dt>method <b>env-exec</b></dt> 
<dd>Return a file path that exec can call</dd> 
<dt>method <b>env-install</b></dt> 
<dd>Install the tool into the local environment</dd> 
<dt>method <b>env-load</b></dt> 
<dd>Do whatever is necessary to get the tool into the local environment</dd> 
<dt>method <b>env-present</b></dt> 
<dd>Check if tool is available for load/already loaded</dd> 
<dt>method <b>sources</b></dt> 
 
<dt>method <b>update</b></dt> 
 
<dt>method <b>unpack</b></dt> 

</dl> <h3>CLASS PRACTCL::SUBPROJECT.SOURCE</h3>
<p><i>ancestors</i>: <b>practcl::subproject</b> <b>practcl::library</b></p>
<p>A project which the kit compiles and integrates the source for itself</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>env-bootstrap</b></dt> 
 
<dt>method <b>env-present</b></dt> 
 
<dt>method <b>linktype</b></dt> 

</dl> <h3>CLASS PRACTCL::SUBPROJECT.TEAPOT</h3>
<p><i>ancestors</i>: <b>practcl::subproject</b></p>
<p>a copy from the teapot</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>env-bootstrap</b></dt> 
 
<dt>method <b>env-install</b></dt> 
 
<dt>method <b>env-present</b></dt> 
 
<dt>method <b>install</b> <i>DEST</i></dt> 

</dl> <h3>CLASS PRACTCL::SUBPROJECT.KETTLE</h3>
<p><i>ancestors</i>: <b>practcl::subproject</b></p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>kettle</b> <i>path</i> ?<i>args</i>?</dt> 
 
<dt>method <b>install</b> <i>DEST</i></dt> 

</dl> <h3>CLASS PRACTCL::SUBPROJECT.CRITCL</h3>
<p><i>ancestors</i>: <b>practcl::subproject</b></p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>install</b> <i>DEST</i></dt> 

</dl> <h3>CLASS PRACTCL::SUBPROJECT.SAK</h3>
<p><i>ancestors</i>: <b>practcl::subproject</b></p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>env-bootstrap</b></dt> 
 
<dt>method <b>env-install</b></dt> 
 
<dt>method <b>env-present</b></dt> 
 
<dt>method <b>install</b> <i>DEST</i></dt> 
 
<dt>method <b>install-module</b> <i>DEST</i> ?<i>args</i>?</dt> 

</dl> <h3>CLASS PRACTCL::SUBPROJECT.PRACTCL</h3>
<p><i>ancestors</i>: <b>practcl::subproject</b></p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>env-bootstrap</b></dt> 
 
<dt>method <b>env-install</b></dt> 
 
<dt>method <b>install</b> <i>DEST</i></dt> 
 
<dt>method <b>install-module</b> <i>DEST</i> ?<i>args</i>?</dt> 

</dl> <h3>CLASS PRACTCL::SUBPROJECT.BINARY</h3>
<p><i>ancestors</i>: <b>practcl::subproject</b></p>
<p>A subordinate binary package</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>clean</b></dt> 
 
<dt>method <b>env-install</b></dt> 
 
<dt>method <b>project-compile-products</b></dt> 
 
<dt>method <b>ComputeInstall</b></dt> 
 
<dt>method <b>go</b></dt> 
 
<dt>method <b>linker-products</b> <i>configdict</i></dt> 
 
<dt>method <b>project-static-packages</b></dt> 
 
<dt>method <b>BuildDir</b> <i>PWD</i></dt> 
 
<dt>method <b>compile</b></dt> 
 
<dt>method <b>Configure</b></dt> 
 
<dt>method <b>install</b> <i>DEST</i></dt> 

</dl> <h3>CLASS PRACTCL::SUBPROJECT.TEA</h3>
<p><i>ancestors</i>: <b>practcl::subproject.binary</b></p>
<p>A subordinate TEA based binary package</p> <h3>CLASS PRACTCL::SUBPROJECT.LIBRARY</h3>
<p><i>ancestors</i>: <b>practcl::subproject.binary</b> <b>practcl::library</b></p>
<p>A subordinate C library built by this project</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>install</b> <i>DEST</i></dt> 

</dl> <h3>CLASS PRACTCL::SUBPROJECT.EXTERNAL</h3>
<p><i>ancestors</i>: <b>practcl::subproject.binary</b></p>
<p>A subordinate external C library</p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>install</b> <i>DEST</i></dt> 

</dl> <h3>CLASS PRACTCL::SUBPROJECT.CORE</h3>
<p><i>ancestors</i>: <b>practcl::subproject.binary</b></p>
<p><b>Methods</b></p>
<dl> 
<dt>method <b>env-bootstrap</b></dt> 
 
<dt>method <b>env-present</b></dt> 
 
<dt>method <b>env-install</b></dt> 
 
<dt>method <b>go</b></dt> 
 
<dt>method <b>linktype</b></dt> 

</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>practcl</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>practcl</p> <h2>CATEGORY</h2>
<p>TclOO</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2016-2018 Sean Woods &lt;yoda@etoyoc.com&gt;
</pre>
