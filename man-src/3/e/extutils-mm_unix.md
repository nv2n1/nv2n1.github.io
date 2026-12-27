---
title: "ExtUtils::MM_Unix(3)"
name: "extutils-mm_unix"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_unix/"
description: "ExtUtils::MM_Unix – methods used by ExtUtils::MakeMaker"
---

<p>ExtUtils::MM_Unix – methods used by ExtUtils::MakeMaker</p> <h2>SYNOPSIS</h2>
<pre><code>  require ExtUtils::MM_Unix;</code></pre><h2>DESCRIPTION</h2>
<p>The methods provided by this package are designed to be used in conjunction with ExtUtils::MakeMaker. When MakeMaker writes a Makefile, it creates one or more objects that inherit their methods from a package MM. MM itself doesn't provide any methods, but it ISA ExtUtils::MM_Unix class. The inheritance tree of MM lets operating specific packages take the responsibility for all the methods provided by MM_Unix. We are trying to reduce the number of the necessary overrides by defining rather primitive operations within ExtUtils::MM_Unix.</p>
<p>If you are going to write a platform specific MM package, please try to limit the necessary overrides to primitive methods, and if it is not possible to do so, let's work out how to achieve that gain.</p>
<p>If you are overriding any of these methods in your Makefile.PL (in the MY class), please report that to the makemaker mailing list. We are trying to minimize the necessary method overrides and switch to data driven Makefile.PLs wherever possible. In the long run less methods will be overridable via the MY class.</p> <h2>METHODS</h2>
<p>The following description of methods is still under development. Please refer to the code for not suitably documented sections and complain loudly to the makemaker@perl.org mailing list. Better yet, provide a patch.</p>
<p>Not all of the methods below are overridable in a Makefile.PL. Overridable methods are marked as (o). All methods are overridable by a platform specific MM_*.pm file.</p>
<p>Cross-platform methods are being moved into MM_Any. If you can't find something that used to be in here, look in MM_Any.</p> <h3>Methods</h3>
<dl> 
<dt>os_flavor</dt> 
<dd>Simply says that we're Unix.</dd> 
<dt>c_o (o)</dt> 
<dd>Defines the suffix rules to compile different flavors of C files to object files.</dd> 
<dt>xs_obj_opt</dt> 
<dd>Takes the object file as an argument, and returns the portion of compile command-line that will output to the specified object file.</dd> 
<dt>dbgoutflag</dt> 
<dd>Returns a CC flag that tells the CC to emit a separate debugging symbol file when compiling an object file.</dd> 
<dt>cflags (o)</dt> 
<dd>Does very much the same as the cflags script in the perl distribution. It doesn't return the whole compiler command line, but initializes all of its parts. The const_cccmd method then actually returns the definition of the CCCMD macro which uses these parts.</dd> 
<dt>const_cccmd (o)</dt> 
<dd>Returns the full compiler call for C programs and stores the definition in CONST_CCCMD.</dd> 
<dt>const_config (o)</dt> 
<dd>Sets SHELL if needed, then defines a couple of constants in the Makefile that are imported from %Config.</dd> 
<dt>const_loadlibs (o)</dt> 
<dd>Defines EXTRALIBS, LDLOADLIBS, BSLOADLIBS, LD_RUN_PATH. See ExtUtils::Liblist for details.</dd> 
<dt>constants (o)</dt> 
<dd> <pre>  my $make_frag = $mm-&gt;constants;
    </pre> <p>Prints out macros for lots of constants.</p> </dd> 
<dt>dep_constants (o)</dt> 
<dd> <pre>  my $make_frag = $mm-&gt;dep_constants;
    </pre> <p>Prints out macros for dependency constants.</p> </dd> 
<dt>depend (o)</dt> 
<dd>Same as macro for the depend attribute.</dd> 
<dt>init_DEST</dt> 
<dd> <pre>  $mm-&gt;init_DEST
    </pre> <p>Defines the DESTDIR and DEST* variables paralleling the INSTALL*.</p> </dd> 
<dt>init_dist</dt> 
<dd> <pre>  $mm-&gt;init_dist;
    </pre> <p>Defines a lot of macros for distribution support.</p>  <pre>  macro         description                     default
  TAR           tar command to use              tar
  TARFLAGS      flags to pass to TAR            cvf
  ZIP           zip command to use              zip
  ZIPFLAGS      flags to pass to ZIP            -r
  COMPRESS      compression command to          gzip --best
                use for tarfiles
  SUFFIX        suffix to put on                .gz
                compressed files
  SHAR          shar command to use             shar
  PREOP         extra commands to run before
                making the archive
  POSTOP        extra commands to run after
                making the archive
  TO_UNIX       a command to convert linefeeds
                to Unix style in your archive
  CI            command to checkin your         ci -u
                sources to version control
  RCS_LABEL     command to label your sources   rcs -Nv$(VERSION_SYM): -q
                just after CI is run
  DIST_CP       $how argument to manicopy()     best
                when the distdir is created
  DIST_DEFAULT  default target to use to        tardist
                create a distribution
  DISTVNAME     name of the resulting archive   $(DISTNAME)-$(VERSION)
                (minus suffixes)
    </pre> </dd> 
<dt>dist (o)</dt> 
<dd> <pre>  my $dist_macros = $mm-&gt;dist(%overrides);
    </pre> <p>Generates a make fragment defining all the macros initialized in init_dist.</p> <p>%overrides can be used to override any of the above.</p> </dd> 
<dt>dist_basics (o)</dt> 
<dd>Defines the targets distclean, distcheck, skipcheck, manifest, veryclean.</dd> 
<dt>dist_ci (o)</dt> 
<dd>Defines a check in target for RCS.</dd> 
<dt>dist_core (o)</dt> 
<dd> <pre>  my $dist_make_fragment = $MM-&gt;dist_core;
    </pre> <p>Puts the targets necessary for 'make dist' together into one make fragment.</p> </dd> 
<dt><b>dist_target</b></dt> 
<dd> <pre>  my $make_frag = $MM-&gt;dist_target;
    </pre> <p>Returns the 'dist' target to make an archive for distribution. This target simply checks to make sure the Makefile is up-to-date and depends on $(DIST_DEFAULT).</p> </dd> 
<dt><b>tardist_target</b></dt> 
<dd> <pre>  my $make_frag = $MM-&gt;tardist_target;
    </pre> <p>Returns the 'tardist' target which is simply so 'make tardist' works. The real work is done by the dynamically named <b>tardistfile_target()</b> method, tardist should have that as a dependency.</p> </dd> 
<dt><b>zipdist_target</b></dt> 
<dd> <pre>  my $make_frag = $MM-&gt;zipdist_target;
    </pre> <p>Returns the 'zipdist' target which is simply so 'make zipdist' works. The real work is done by the dynamically named <b>zipdistfile_target()</b> method, zipdist should have that as a dependency.</p> </dd> 
<dt><b>tarfile_target</b></dt> 
<dd> <pre>  my $make_frag = $MM-&gt;tarfile_target;
    </pre> <p>The name of this target is the name of the tarball generated by tardist. This target does the actual work of turning the distdir into a tarball.</p> </dd> 
<dt>zipfile_target</dt> 
<dd> <pre>  my $make_frag = $MM-&gt;zipfile_target;
    </pre> <p>The name of this target is the name of the zip file generated by zipdist. This target does the actual work of turning the distdir into a zip file.</p> </dd> 
<dt>uutardist_target</dt> 
<dd> <pre>  my $make_frag = $MM-&gt;uutardist_target;
    </pre> <p>Converts the tarfile into a uuencoded file</p> </dd> 
<dt>shdist_target</dt> 
<dd> <pre>  my $make_frag = $MM-&gt;shdist_target;
    </pre> <p>Converts the distdir into a shell archive.</p> </dd> 
<dt>dlsyms (o)</dt> 
<dd>Used by some OS' to define DL_FUNCS and DL_VARS and write the *.exp files. <p>Normally just returns an empty string.</p> </dd> 
<dt>dynamic_bs (o)</dt> 
<dd>Defines targets for bootstrap files.</dd> 
<dt>dynamic_lib (o)</dt> 
<dd>Defines how to produce the *.so (or equivalent) files.</dd> 
<dt>xs_dynamic_lib_macros</dt> 
<dd>Defines the macros for the &quot;dynamic_lib&quot; section.</dd> 
<dt>xs_make_dynamic_lib</dt> 
<dd>Defines the recipes for the &quot;dynamic_lib&quot; section.</dd> 
<dt>exescan</dt> 
<dd>Deprecated method. Use libscan instead.</dd> 
<dt>extliblist</dt> 
<dd>Called by init_others, and calls ext ExtUtils::Liblist. See ExtUtils::Liblist for details.</dd> 
<dt>find_perl</dt> 
<dd>Finds the executables PERL and FULLPERL</dd> 
<dt>fixin</dt> 
<dd> <pre>  $mm-&gt;fixin(@files);
    </pre> <p>Inserts the sharpbang or equivalent magic number to a set of @files.</p> </dd> 
<dt>force (o)</dt> 
<dd>Writes an empty FORCE: target.</dd> 
<dt>guess_name</dt> 
<dd>Guess the name of this package by examining the working directory's name. MakeMaker calls this only if the developer has not supplied a NAME attribute.</dd> 
<dt>has_link_code</dt> 
<dd>Returns true if C, XS, MYEXTLIB or similar objects exist within this object that need a compiler. Does not descend into subdirectories as <b>needs_linking()</b> does.</dd> 
<dt>init_dirscan</dt> 
<dd>Scans the directory structure and initializes DIR, XS, XS_FILES, C, C_FILES, O_FILES, H, H_FILES, PL_FILES, EXE_FILES. <p>Called by init_main.</p> </dd> 
<dt>init_MANPODS</dt> 
<dd>Determines if man pages should be generated and initializes MAN1PODS and MAN3PODS as appropriate.</dd> 
<dt>init_MAN1PODS</dt> 
<dd>Initializes MAN1PODS from the list of EXE_FILES.</dd> 
<dt>init_MAN3PODS</dt> 
<dd>Initializes MAN3PODS from the list of PM files.</dd> 
<dt>init_PM</dt> 
<dd>Initializes PMLIBDIRS and PM from PMLIBDIRS.</dd> 
<dt>init_DIRFILESEP</dt> 
<dd>Using / for Unix. Called by init_main.</dd> 
<dt>init_main</dt> 
<dd>Initializes AR, AR_STATIC_ARGS, BASEEXT, CONFIG, DISTNAME, DLBASE, EXE_EXT, FULLEXT, FULLPERL, FULLPERLRUN, FULLPERLRUNINST, INST_*, INSTALL*, INSTALLDIRS, LIB_EXT, LIBPERL_A, MAP_TARGET, NAME, OBJ_EXT, PARENT_NAME, PERL, PERL_ARCHLIB, PERL_INC, PERL_LIB, PERL_SRC, PERLRUN, PERLRUNINST, PREFIX, VERSION, VERSION_SYM, XS_VERSION.</dd> 
<dt>init_tools</dt> 
<dd>Initializes tools to use their common (and faster) Unix commands.</dd> 
<dt>init_linker</dt> 
<dd>Unix has no need of special linker flags.</dd> 
<dt>init_PERL</dt> 
<dd> <pre>    $mm-&gt;init_PERL;
    </pre> <p>Called by init_main. Sets up ABSPERL, PERL, FULLPERL and all the *PERLRUN* permutations.</p>  <pre>    PERL is allowed to be miniperl
    FULLPERL must be a complete perl
    ABSPERL is PERL converted to an absolute path
    *PERLRUN contains everything necessary to run perl, find it's
         libraries, etc...
    *PERLRUNINST is *PERLRUN + everything necessary to find the
         modules being built.
    </pre> </dd> 
<dt>init_platform</dt> 
 
<dt>platform_constants</dt> 
<dd>Add MM_Unix_VERSION.</dd> 
<dt>init_PERM</dt> 
<dd> <pre>  $mm-&gt;init_PERM
    </pre> <p>Called by init_main. Initializes PERL_*</p> </dd> 
<dt>init_xs</dt> 
<dd> <pre>    $mm-&gt;init_xs
    </pre> <p>Sets up macros having to do with XS code. Currently just INST_STATIC, INST_DYNAMIC and INST_BOOT.</p> </dd> 
<dt>install (o)</dt> 
<dd>Defines the install target.</dd> 
<dt>installbin (o)</dt> 
<dd>Defines targets to make and to install EXE_FILES.</dd> 
<dt>linkext (o)</dt> 
<dd>Defines the linkext target which in turn defines the LINKTYPE.</dd> 
<dt>lsdir</dt> 
<dd>Takes as arguments a directory name and a regular expression. Returns all entries in the directory that match the regular expression.</dd> 
<dt>macro (o)</dt> 
<dd>Simple subroutine to insert the macros defined by the macro attribute into the Makefile.</dd> 
<dt>makeaperl (o)</dt> 
<dd>Called by staticmake. Defines how to write the Makefile to produce a static new perl. <p>By default the Makefile produced includes all the static extensions in the perl library. (Purified versions of library files, e.g., DynaLoader_pure_p1_c0_032.a are automatically ignored to avoid link errors.)</p> </dd> 
<dt>xs_static_lib_is_xs (o)</dt> 
<dd>Called by a utility method of makeaperl. Checks whether a given file is an XS library by seeing whether it defines any symbols starting with &quot;boot_&quot; (with an optional leading underscore - needed on MacOS).</dd> 
<dt>makefile (o)</dt> 
<dd>Defines how to rewrite the Makefile.</dd> 
<dt>maybe_command</dt> 
<dd>Returns true, if the argument is likely to be a command.</dd> 
<dt>needs_linking (o)</dt> 
<dd>Does this module need linking? Looks into subdirectory objects (see also <b>has_link_code()</b>)</dd> 
<dt>parse_abstract</dt> 
<dd>parse a file and return what you think is the ABSTRACT</dd> 
<dt>parse_version</dt> 
<dd> <pre>    my $version = MM-&gt;parse_version($file);
    </pre> <p>Parse a $file and return what $VERSION is set to by the first assignment. It will return the string &quot;undef&quot; if it can't figure out what $VERSION is. $VERSION should be for all to see, so &quot;our $VERSION&quot; or plain $VERSION are okay, but &quot;my $VERSION&quot; is not.</p> <p>&quot;package Foo VERSION&quot; is also checked for. The first version declaration found is used, but this may change as it differs from how Perl does it.</p> <p><b>parse_version()</b> will try to &quot;use version&quot; before checking for $VERSION so the following will work.</p>  <pre>    $VERSION = qv(1.2.3);
    </pre> </dd> 
<dt>pasthru (o)</dt> 
<dd>Defines the string that is passed to recursive make calls in subdirectories. The variables like &quot;PASTHRU_DEFINE&quot; are used in each level, and passed downwards on the command-line with e.g. the value of that level's DEFINE. Example:  <pre>    # Level 0 has DEFINE = -Dfunky
    # This code will define level 0's PASTHRU=PASTHRU_DEFINE=&quot;$(DEFINE)
    #     $(PASTHRU_DEFINE)&quot;
    # Level 0's $(CCCMD) will include macros $(DEFINE) and $(PASTHRU_DEFINE)
    # So will level 1's, so when level 1 compiles, it will get right values
    # And so ad infinitum
    </pre> </dd> 
<dt>perl_script</dt> 
<dd>Takes one argument, a file name, and returns the file name, if the argument is likely to be a perl script. On MM_Unix this is true for any ordinary, readable file.</dd> 
<dt>perldepend (o)</dt> 
<dd>Defines the dependency from all *.h files that come with the perl distribution.</dd> 
<dt>pm_to_blib</dt> 
<dd>Defines target that copies all files in the hash PM to their destination and autosplits them. See &quot;DESCRIPTION&quot; in ExtUtils::Install</dd> 
<dt>ppd</dt> 
<dd>Defines target that creates a PPD (Perl Package Description) file for a binary distribution.</dd> 
<dt>prefixify</dt> 
<dd> <pre>  $MM-&gt;prefixify($var, $prefix, $new_prefix, $default);
    </pre> <p>Using either $MM-&gt;{uc $var} || $Config{lc $var}, it will attempt to replace it's $prefix with a $new_prefix.</p> <p>Should the $prefix fail to match <i>AND</i> a PREFIX was given as an argument to <b>WriteMakefile()</b> it will set it to the $new_prefix + $default. This is for systems whose file layouts don't neatly fit into our ideas of prefixes.</p> <p>This is for heuristics which attempt to create directory structures that mirror those of the installed perl.</p> <p>For example:</p>  <pre>    $MM-&gt;prefixify('installman1dir', '/usr', '/home/foo', 'man/man1');
    </pre> <p>this will attempt to remove '/usr' from the front of the $MM-&gt;{INSTALLMAN1DIR} path (initializing it to $Config{installman1dir} if necessary) and replace it with '/home/foo'. If this fails it will simply use '/home/foo/man/man1'.</p> </dd> 
<dt>processPL (o)</dt> 
<dd>Defines targets to run *.PL files.</dd> 
<dt>specify_shell</dt> 
<dd>Specify SHELL if needed - not done on Unix.</dd> 
<dt>quote_paren</dt> 
<dd>Backslashes parentheses &quot;()&quot; in command line arguments. Doesn't handle recursive Makefile &quot;$(...)&quot; constructs, but handles simple ones.</dd> 
<dt>replace_manpage_separator</dt> 
<dd> <pre>  my $man_name = $MM-&gt;replace_manpage_separator($file_path);
    </pre> <p>Takes the name of a package, which may be a nested package, in the form 'Foo/Bar.pm' and replaces the slash with &quot;::&quot; or something else safe for a man page file name. Returns the replacement.</p> </dd> 
<dt>cd</dt> 
<dd>On BSD make, will add a countervailing &quot;cd ..&quot; on each command since parallel builds run all the commands in a recipe in the same shell.</dd> 
<dt>oneliner</dt> 
 
<dt>quote_literal</dt> 
<dd>Quotes macro literal value suitable for being used on a command line so that when expanded by make, will be received by command as given to this method:  <pre>  my $quoted = $mm-&gt;quote_literal(q{it isn't});
  # returns:
  #   'it isn'\''t'
  print MAKEFILE &quot;target:\n\techo $quoted\n&quot;;
  # when run &quot;make target&quot;, will output:
  #   it isn't
    </pre> </dd> 
<dt>escape_newlines</dt> 
 
<dt>max_exec_len</dt> 
<dd>Using POSIX::ARG_MAX. Otherwise falling back to 4096.</dd> 
<dt>static (o)</dt> 
<dd>Defines the static target.</dd> 
<dt>xs_make_static_lib</dt> 
<dd>Defines the recipes for the &quot;static_lib&quot; section.</dd> 
<dt>static_lib_closures</dt> 
<dd>Records &quot;$(EXTRALIBS)&quot; in <i>extralibs.ld</i> and <i>$(PERL_SRC)/ext.libs</i>.</dd> 
<dt>static_lib_fixtures</dt> 
<dd>Handles copying &quot;$(MYEXTLIB)&quot; as starter for final static library that then gets added to.</dd> 
<dt>static_lib_pure_cmd</dt> 
<dd>Defines how to run the archive utility.</dd> 
<dt>staticmake (o)</dt> 
<dd>Calls makeaperl.</dd> 
<dt>subdir_x (o)</dt> 
<dd>Helper subroutine for subdirs</dd> 
<dt>subdirs (o)</dt> 
<dd>Defines targets to process subdirectories.</dd> 
<dt>test (o)</dt> 
<dd>Defines the test targets.</dd> 
<dt>test_via_harness (override)</dt> 
<dd>For some reason which I forget, Unix machines like to have PERL_DL_NONLAZY set for tests.</dd> 
<dt>test_via_script (override)</dt> 
<dd>Again, the PERL_DL_NONLAZY thing.</dd> 
<dt>tool_xsubpp (o)</dt> 
<dd>Determines typemaps, xsubpp version, prototype behaviour.</dd> 
<dt>all_target</dt> 
<dd>Build man pages, too</dd> 
<dt>top_targets (o)</dt> 
<dd>Defines the targets all, subdirs, config, and O_FILES</dd> 
<dt>writedoc</dt> 
<dd>Obsolete, deprecated method. Not used since Version 5.21.</dd> 
<dt>xs_c (o)</dt> 
<dd>Defines the suffix rules to compile XS files to C.</dd> 
<dt>xs_cpp (o)</dt> 
<dd>Defines the suffix rules to compile XS files to C++.</dd> 
<dt>xs_o (o)</dt> 
<dd>Defines suffix rules to go from XS to object files directly. This was originally only intended for broken make implementations, but is now necessary for per-XS file under &quot;XSMULTI&quot;, since each XS file might have an individual &quot;$(VERSION)&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ExtUtils::MakeMaker</p>
