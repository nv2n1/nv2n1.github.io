---
title: "ExtUtils::MM_Any(3)"
name: "extutils-mm_any"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_any/"
description: "ExtUtils::MM_Any – Platform-agnostic MM methods"
---

<p>ExtUtils::MM_Any – Platform-agnostic MM methods</p> <h2>SYNOPSIS</h2>
<pre><code>  FOR INTERNAL USE ONLY!
  package ExtUtils::MM_SomeOS;
  # Temporarily, you have to subclass both.  Put MM_Any first.
  require ExtUtils::MM_Any;
  require ExtUtils::MM_Unix;
  @ISA = qw(ExtUtils::MM_Any ExtUtils::Unix);</code></pre><h2>DESCRIPTION</h2>
<p><b>FOR INTERNAL USE ONLY!</b></p>
<p>ExtUtils::MM_Any is a superclass for the ExtUtils::MM_* set of modules. It contains methods which are either inherently cross-platform or are written in a cross-platform manner.</p>
<p>Subclass off of ExtUtils::MM_Any <i>and</i> ExtUtils::MM_Unix. This is a temporary solution.</p>
<p><b>THIS MAY BE TEMPORARY!</b></p> <h2>METHODS</h2>
<p>Any methods marked <i>Abstract</i> must be implemented by subclasses.</p> <h3>Cross-platform helper methods</h3>
<p>These are methods which help writing cross-platform code.</p>
<p><i>os_flavor Abstract</i></p>

<pre>    my @os_flavor = $mm-&gt;os_flavor;
</pre>
<p>@os_flavor is the style of operating system this is, usually corresponding to the MM_*.pm file we're using.</p>
<p>The first element of @os_flavor is the major family (ie. Unix, Windows, VMS, OS/2, etc...) and the rest are sub families.</p>
<p>Some examples:</p>

<pre>    Cygwin98       ('Unix',  'Cygwin', 'Cygwin9x')
    Windows        ('Win32')
    Win98          ('Win32', 'Win9x')
    Linux          ('Unix',  'Linux')
    MacOS X        ('Unix',  'Darwin', 'MacOS', 'MacOS X')
    OS/2           ('OS/2')
</pre>
<p>This is used to write code for styles of operating system. See <b>os_flavor_is()</b> for use.</p>
<p><i>os_flavor_is</i></p>

<pre>    my $is_this_flavor = $mm-&gt;os_flavor_is($this_flavor);
    my $is_this_flavor = $mm-&gt;os_flavor_is(@one_of_these_flavors);
</pre>
<p>Checks to see if the current operating system is one of the given flavors.</p>
<p>This is useful for code like:</p>

<pre>    if( $mm-&gt;os_flavor_is('Unix') ) {
        $out = `foo 2&gt;&amp;1`;
    }
    else {
        $out = `foo`;
    }
</pre>
<p><i>can_load_xs</i></p>

<pre>    my $can_load_xs = $self-&gt;can_load_xs;
</pre>
<p>Returns true if we have the ability to load XS.</p>
<p>This is important because miniperl, used to build XS modules in the core, can not load XS.</p>
<p><i>can_run</i></p>

<pre>  use ExtUtils::MM;
  my $runnable = MM-&gt;can_run($Config{make});
</pre>
<p>If called in a scalar context it will return the full path to the binary you asked for if it was found, or &quot;undef&quot; if it was not.</p>
<p>If called in a list context, it will return a list of the full paths to instances of the binary where found in &quot;PATH&quot;, or an empty list if it was not found.</p>
<p>Copied from IPC::Cmd, but modified into a method (and removed $INSTANCES capability).</p>
<p><i>can_redirect_error</i></p>

<pre>  $useredirect = MM-&gt;can_redirect_error;
</pre>
<p>True if on an OS where qx operator (or backticks) can redirect &quot;STDERR&quot; onto &quot;STDOUT&quot;.</p>
<p><i>is_make_type</i></p>

<pre>    my $is_dmake = $self-&gt;is_make_type('dmake');
</pre>
<p>Returns true if &quot;$self-&gt;make&quot; is the given type; possibilities are:</p>

<pre>  gmake    GNU make
  dmake
  nmake
  bsdmake  BSD pmake-derived
</pre>
<p><i>can_dep_space</i></p>

<pre>    my $can_dep_space = $self-&gt;can_dep_space;
</pre>
<p>Returns true if &quot;make&quot; can handle (probably by quoting) dependencies that contain a space. Currently known true for GNU make, false for BSD pmake derivative.</p>
<p><i>quote_dep</i></p>

<pre>  $text = $mm-&gt;quote_dep($text);
</pre>
<p>Method that protects Makefile single-value constants (mainly filenames), so that make will still treat them as single values even if they inconveniently have spaces in. If the make program being used cannot achieve such protection and the given text would need it, throws an exception.</p>
<p><i>split_command</i></p>

<pre>    my @cmds = $MM-&gt;split_command($cmd, @args);
</pre>
<p>Most OS have a maximum command length they can execute at once. Large modules can easily generate commands well past that limit. Its necessary to split long commands up into a series of shorter commands.</p>
<p>&quot;split_command&quot; will return a series of @cmds each processing part of the args. Collectively they will process all the arguments. Each individual line in @cmds will not be longer than the $self-&gt;max_exec_len being careful to take into account macro expansion.</p>
<p>$cmd should include any switches and repeated initial arguments. If it has newlines, they should be already escaped.</p>
<p>If no @args are given, no @cmds will be returned.</p>
<p>Pairs of arguments will always be preserved in a single command, this is a heuristic for things like pm_to_blib and pod2man which work on pairs of arguments. This makes things like this safe:</p>

<pre>    $self-&gt;split_command($cmd, %pod2man);
</pre>
<p><i>make_type</i></p>
<p>Returns a suitable string describing the type of makefile being written.</p>
<p><i>stashmeta</i></p>

<pre>    my @recipelines = $MM-&gt;stashmeta($text, $file);
</pre>
<p>Generates a set of @recipelines which will result in the literal $text ending up in literal $file when the recipe is executed. Call it once, with all the text you want in $file. Make macros will not be expanded, so the locations will be fixed at configure-time, not at build-time.</p>
<p><i>echo</i></p>

<pre>    my @commands = $MM-&gt;echo($text);
    my @commands = $MM-&gt;echo($text, $file);
    my @commands = $MM-&gt;echo($text, $file, \%opts);
</pre>
<p>Generates a set of @commands which print the $text to a $file.</p>
<p>If $file is not given, output goes to STDOUT.</p>
<p>If $opts{append} is true the $file will be appended to rather than overwritten. Default is to overwrite.</p>
<p>If $opts{allow_variables} is true, make variables of the form &quot;$(...)&quot; will not be escaped. Other &quot;$&quot; will. Default is to escape all &quot;$&quot;.</p>
<p>Example of use:</p>

<pre>    my $make = join '', map &quot;\t$_\n&quot;, $MM-&gt;echo($text, $file);
</pre>
<p><i>wraplist</i></p>

<pre>  my $args = $mm-&gt;wraplist(@list);
</pre>
<p>Takes an array of items and turns them into a well-formatted list of arguments. In most cases this is simply something like:</p>

<pre>    FOO \
    BAR \
    BAZ
</pre>
<p><i>maketext_filter</i></p>

<pre>    my $filter_make_text = $mm-&gt;maketext_filter($make_text);
</pre>
<p>The text of the Makefile is run through this method before writing to disk. It allows systems a chance to make portability fixes to the Makefile.</p>
<p>By default it does nothing.</p>
<p>This method is protected and not intended to be called outside of MakeMaker.</p>
<p><i>cd Abstract</i></p>

<pre>  my $subdir_cmd = $MM-&gt;cd($subdir, @cmds);
</pre>
<p>This will generate a make fragment which runs the @cmds in the given $dir. The rough equivalent to this, except cross platform.</p>

<pre>  cd $subdir &amp;&amp; $cmd
</pre>
<p>Currently $dir can only go down one level. &quot;foo&quot; is fine. &quot;foo/bar&quot; is not. &quot;../foo&quot; is right out.</p>
<p>The resulting $subdir_cmd has no leading tab nor trailing newline. This makes it easier to embed in a make string. For example.</p>

<pre>      my $make = sprintf &lt;&lt;'CODE', $subdir_cmd;
  foo :
      $(ECHO) what
      %s
      $(ECHO) mouche
  CODE
</pre>
<p><i>oneliner Abstract</i></p>

<pre>  my $oneliner = $MM-&gt;oneliner($perl_code);
  my $oneliner = $MM-&gt;oneliner($perl_code, \@switches);
</pre>
<p>This will generate a perl one-liner safe for the particular platform you're on based on the given $perl_code and @switches (a -e is assumed) suitable for using in a make target. It will use the proper shell quoting and escapes.</p>
<p>$(PERLRUN) will be used as perl.</p>
<p>Any newlines in $perl_code will be escaped. Leading and trailing newlines will be stripped. Makes this idiom much easier:</p>

<pre>    my $code = $MM-&gt;oneliner(&lt;&lt;'CODE', [...switches...]);
some code here
another line here
CODE
</pre>
<p>Usage might be something like:</p>

<pre>    # an echo emulation
    $oneliner = $MM-&gt;oneliner('print &quot;Foo\n&quot;');
    $make = '$oneliner &gt; somefile';
</pre>
<p>Dollar signs in the $perl_code will be protected from make using the &quot;quote_literal&quot; method, unless they are recognised as being a make variable, &quot;$(varname)&quot;, in which case they will be left for make to expand. Remember to quote make macros else it might be used as a bareword. For example:</p>

<pre>    # Assign the value of the $(VERSION_FROM) make macro to $vf.
    $oneliner = $MM-&gt;oneliner('$vf = &quot;$(VERSION_FROM)&quot;');
</pre>
<p>It's currently very simple, and may be expanded sometime in the future to include more flexible code and switches.</p>
<p><i>quote_literal Abstract</i></p>

<pre>    my $safe_text = $MM-&gt;quote_literal($text);
    my $safe_text = $MM-&gt;quote_literal($text, \%options);
</pre>
<p>This will quote $text so it is interpreted literally in the shell.</p>
<p>For example, on Unix this would escape any single-quotes in $text and put single-quotes around the whole thing.</p>
<p>If $options{allow_variables} is true it will leave '$(FOO)' make variables untouched. If false they will be escaped like any other &quot;$&quot;. Defaults to true.</p>
<p><i>escape_dollarsigns</i></p>

<pre>    my $escaped_text = $MM-&gt;escape_dollarsigns($text);
</pre>
<p>Escapes stray &quot;$&quot; so they are not interpreted as make variables.</p>
<p>It lets by &quot;$(...)&quot;.</p>
<p><i>escape_all_dollarsigns</i></p>

<pre>    my $escaped_text = $MM-&gt;escape_all_dollarsigns($text);
</pre>
<p>Escapes all &quot;$&quot; so they are not interpreted as make variables.</p>
<p><i>escape_newlines Abstract</i></p>

<pre>    my $escaped_text = $MM-&gt;escape_newlines($text);
</pre>
<p>Shell escapes newlines in $text.</p>
<p><i>max_exec_len Abstract</i></p>

<pre>    my $max_exec_len = $MM-&gt;max_exec_len;
</pre>
<p>Calculates the maximum command size the OS can exec. Effectively, this is the max size of a shell command line.</p>
<p><i>make</i></p>

<pre>    my $make = $MM-&gt;make;
</pre>
<p>Returns the make variant we're generating the Makefile for. This attempts to do some normalization on the information from %Config or the user.</p> <h3>Targets</h3>
<p>These are methods which produce make targets.</p>
<p><i>all_target</i></p>
<p>Generate the default target 'all'.</p>
<p><i>blibdirs_target</i></p>

<pre>    my $make_frag = $mm-&gt;blibdirs_target;
</pre>
<p>Creates the blibdirs target which creates all the directories we use in blib/.</p>
<p>The blibdirs.ts target is deprecated. Depend on blibdirs instead.</p>
<p><i>clean (o)</i></p>
<p>Defines the clean target.</p>
<p><i>clean_subdirs_target</i></p>

<pre>  my $make_frag = $MM-&gt;clean_subdirs_target;
</pre>
<p>Returns the clean_subdirs target. This is used by the clean target to call clean on any subdirectories which contain Makefiles.</p>
<p><i>dir_target</i></p>

<pre>    my $make_frag = $mm-&gt;dir_target(@directories);
</pre>
<p>Generates targets to create the specified directories and set its permission to PERM_DIR.</p>
<p>Because depending on a directory to just ensure it exists doesn't work too well (the modified time changes too often) <b>dir_target()</b> creates a .exists file in the created directory. It is this you should depend on. For portability purposes you should use the $(DIRFILESEP) macro rather than a '/' to separate the directory from the file.</p>

<pre>    yourdirectory$(DIRFILESEP).exists
</pre>
<p><i>distdir</i></p>
<p>Defines the scratch directory target that will hold the distribution before tar-ing (or shar-ing).</p>
<p><i>dist_test</i></p>
<p>Defines a target that produces the distribution in the scratch directory, and runs 'perl Makefile.PL; make ;make test' in that subdirectory.</p>
<p><i>xs_dlsyms_arg</i></p>
<p>Returns command-line arg(s) to linker for file listing dlsyms to export. Defaults to returning empty string, can be overridden by e.g. AIX.</p>
<p><i>xs_dlsyms_ext</i></p>
<p>Returns file-extension for &quot;xs_make_dlsyms&quot; method's output file, including any &quot;.&quot; character.</p>
<p><i>xs_dlsyms_extra</i></p>
<p>Returns any extra text to be prepended to the $extra argument of &quot;xs_make_dlsyms&quot;.</p>
<p><i>xs_dlsyms_iterator</i></p>
<p>Iterates over necessary shared objects, calling &quot;xs_make_dlsyms&quot; method for each with appropriate arguments.</p>
<p><i>xs_make_dlsyms</i></p>

<pre>    $self-&gt;xs_make_dlsyms(
        \%attribs, # hashref from %attribs in caller
        &quot;$self-&gt;{BASEEXT}.def&quot;, # output file for Makefile target
        'Makefile.PL', # dependency
        $self-&gt;{NAME}, # shared object's &quot;name&quot;
        $self-&gt;{DLBASE}, # last ::-separated part of name
        $attribs{DL_FUNCS} || $self-&gt;{DL_FUNCS} || {}, # various params
        $attribs{FUNCLIST} || $self-&gt;{FUNCLIST} || [],
        $attribs{IMPORTS} || $self-&gt;{IMPORTS} || {},
        $attribs{DL_VARS} || $self-&gt;{DL_VARS} || [],
        # optional extra param that will be added as param to Mksymlists
    );
</pre>
<p>Utility method that returns Makefile snippet to call &quot;Mksymlists&quot;.</p>
<p><i>dynamic (o)</i></p>
<p>Defines the dynamic target.</p>
<p><i>makemakerdflt_target</i></p>

<pre>  my $make_frag = $mm-&gt;makemakerdflt_target
</pre>
<p>Returns a make fragment with the makemakerdeflt_target specified. This target is the first target in the Makefile, is the default target and simply points off to 'all' just in case any make variant gets confused or something gets snuck in before the real 'all' target.</p>
<p><i>manifypods_target</i></p>

<pre>  my $manifypods_target = $self-&gt;manifypods_target;
</pre>
<p>Generates the manifypods target. This target generates man pages from all POD files in MAN1PODS and MAN3PODS.</p>
<p><i>metafile_target</i></p>

<pre>    my $target = $mm-&gt;metafile_target;
</pre>
<p>Generate the metafile target.</p>
<p>Writes the file META.yml (YAML encoded meta-data) and META.json (JSON encoded meta-data) about the module in the distdir. The format follows Module::Build's as closely as possible.</p>
<p><i>metafile_data</i></p>

<pre>    my $metadata_hashref = $mm-&gt;metafile_data(\%meta_add, \%meta_merge);
</pre>
<p>Returns the data which MakeMaker turns into the META.yml file and the META.json file. It is always in version 2.0 of the format.</p>
<p>Values of %meta_add will overwrite any existing metadata in those keys. %meta_merge will be merged with them.</p>
<p><i>metafile_file</i></p>

<pre>    my $meta_yml = $mm-&gt;metafile_file(@metadata_pairs);
</pre>
<p>Turns the @metadata_pairs into YAML.</p>
<p>This method does not implement a complete YAML dumper, being limited to dump a hash with values which are strings, undef's or nested hashes and arrays of strings. No quoting/escaping is done.</p>
<p><i>distmeta_target</i></p>

<pre>    my $make_frag = $mm-&gt;distmeta_target;
</pre>
<p>Generates the distmeta target to add META.yml and META.json to the MANIFEST in the distdir.</p>
<p><i>mymeta</i></p>

<pre>    my $mymeta = $mm-&gt;mymeta;
</pre>
<p>Generate MYMETA information as a hash either from an existing CPAN Meta file (META.json or META.yml) or from internal data.</p>
<p><i>write_mymeta</i></p>

<pre>    $self-&gt;write_mymeta( $mymeta );
</pre>
<p>Write MYMETA information to MYMETA.json and MYMETA.yml.</p>
<p><i>realclean (o)</i></p>
<p>Defines the realclean target.</p>
<p><i>realclean_subdirs_target</i></p>

<pre>  my $make_frag = $MM-&gt;realclean_subdirs_target;
</pre>
<p>Returns the realclean_subdirs target. This is used by the realclean target to call realclean on any subdirectories which contain Makefiles.</p>
<p><i>signature_target</i></p>

<pre>    my $target = $mm-&gt;signature_target;
</pre>
<p>Generate the signature target.</p>
<p>Writes the file SIGNATURE with &quot;cpansign -s&quot;.</p>
<p><i>distsignature_target</i></p>

<pre>    my $make_frag = $mm-&gt;distsignature_target;
</pre>
<p>Generates the distsignature target to add SIGNATURE to the MANIFEST in the distdir.</p>
<p><i>special_targets</i></p>

<pre>  my $make_frag = $mm-&gt;special_targets
</pre>
<p>Returns a make fragment containing any targets which have special meaning to make. For example, .SUFFIXES and .PHONY.</p> <h3>Init methods</h3>
<p>Methods which help initialize the MakeMaker object and macros.</p>
<p><i>init_ABSTRACT</i></p>

<pre>    $mm-&gt;init_ABSTRACT
</pre>
<p><i>init_INST</i></p>

<pre>    $mm-&gt;init_INST;
</pre>
<p>Called by init_main. Sets up all INST_* variables except those related to XS code. Those are handled in init_xs.</p>
<p><i>init_INSTALL</i></p>

<pre>    $mm-&gt;init_INSTALL;
</pre>
<p>Called by init_main. Sets up all INSTALL_* variables (except INSTALLDIRS) and *PREFIX.</p>
<p><i>init_INSTALL_from_PREFIX</i></p>

<pre>  $mm-&gt;init_INSTALL_from_PREFIX;
</pre>
<p><i>init_from_INSTALL_BASE</i></p>

<pre>    $mm-&gt;init_from_INSTALL_BASE
</pre>
<p><i>init_VERSION Abstract</i></p>

<pre>    $mm-&gt;init_VERSION
</pre>
<p>Initialize macros representing versions of MakeMaker and other tools</p>
<p>MAKEMAKER: path to the MakeMaker module.</p>
<p>MM_VERSION: ExtUtils::MakeMaker Version</p>
<p>MM_REVISION: ExtUtils::MakeMaker version control revision (for backwards <br/> compat)</p>
<p>VERSION: version of your module</p>
<p>VERSION_MACRO: which macro represents the version (usually 'VERSION')</p>
<p>VERSION_SYM: like version but safe for use as an RCS revision number</p>
<p>DEFINE_VERSION: -D line to set the module version when compiling</p>
<p>XS_VERSION: version in your .xs file. Defaults to $(VERSION)</p>
<p>XS_VERSION_MACRO: which macro represents the XS version.</p>
<p>XS_DEFINE_VERSION: -D line to set the xs version when compiling.</p>
<p>Called by init_main.</p>
<p><i>init_tools</i></p>

<pre>    $MM-&gt;init_tools();
</pre>
<p>Initializes the simple macro definitions used by <b>tools_other()</b> and places them in the $MM object. These use conservative cross platform versions and should be overridden with platform specific versions for performance.</p>
<p>Defines at least these macros.</p>

<pre>  Macro             Description
  NOOP              Do nothing
  NOECHO            Tell make not to display the command itself
  SHELL             Program used to run shell commands
  ECHO              Print text adding a newline on the end
  RM_F              Remove a file
  RM_RF             Remove a directory
  TOUCH             Update a file's timestamp
  TEST_F            Test for a file's existence
  TEST_S            Test the size of a file
  CP                Copy a file
  CP_NONEMPTY       Copy a file if it is not empty
  MV                Move a file
  CHMOD             Change permissions on a file
  FALSE             Exit with non-zero
  TRUE              Exit with zero
  UMASK_NULL        Nullify umask
  DEV_NULL          Suppress all command output
</pre>
<p><i>init_others</i></p>

<pre>    $MM-&gt;init_others();
</pre>
<p>Initializes the macro definitions having to do with compiling and linking used by <b>tools_other()</b> and places them in the $MM object.</p>
<p>If there is no description, its the same as the parameter to <b>WriteMakefile()</b> documented in ExtUtils::MakeMaker.</p>
<p><i>tools_other</i></p>

<pre>    my $make_frag = $MM-&gt;tools_other;
</pre>
<p>Returns a make fragment containing definitions for the macros <b>init_others()</b> initializes.</p>
<p><i>init_DIRFILESEP Abstract</i></p>

<pre>  $MM-&gt;init_DIRFILESEP;
  my $dirfilesep = $MM-&gt;{DIRFILESEP};
</pre>
<p>Initializes the DIRFILESEP macro which is the separator between the directory and filename in a filepath. ie. / on Unix, \ on Win32 and nothing on VMS.</p>
<p>For example:</p>

<pre>    # instead of $(INST_ARCHAUTODIR)/extralibs.ld
    $(INST_ARCHAUTODIR)$(DIRFILESEP)extralibs.ld
</pre>
<p>Something of a hack but it prevents a lot of code duplication between MM_* variants.</p>
<p>Do not use this as a separator between directories. Some operating systems use different separators between subdirectories as between directories and filenames (for example: VOLUME:[dir1.dir2]file on VMS).</p>
<p><i>init_linker Abstract</i></p>

<pre>    $mm-&gt;init_linker;
</pre>
<p>Initialize macros which have to do with linking.</p>
<p>PERL_ARCHIVE: path to libperl.a equivalent to be linked to dynamic extensions.</p>
<p>PERL_ARCHIVE_AFTER: path to a library which should be put on the linker command line <i>after</i> the external libraries to be linked to dynamic extensions. This may be needed if the linker is one-pass, and Perl includes some overrides for C RTL functions, such as <b>malloc()</b>.</p>
<p>EXPORT_LIST: name of a file that is passed to linker to define symbols to be exported.</p>
<p>Some OSes do not need these in which case leave it blank.</p>
<p><i>init_platform</i></p>

<pre>    $mm-&gt;init_platform
</pre>
<p>Initialize any macros which are for platform specific use only.</p>
<p>A typical one is the version number of your OS specific module. (ie. MM_Unix_VERSION or MM_VMS_VERSION).</p>
<p><i>init_MAKE</i></p>

<pre>    $mm-&gt;init_MAKE
</pre>
<p>Initialize MAKE from either a MAKE environment variable or $Config{make}.</p> <h3>Tools</h3>
<p>A grab bag of methods to generate specific macros and commands.</p>
<p><i>manifypods</i></p>
<p>Defines targets and routines to translate the pods into manpages and put them into the INST_* directories.</p>
<p><i>POD2MAN_macro</i></p>

<pre>  my $pod2man_macro = $self-&gt;POD2MAN_macro
</pre>
<p>Returns a definition for the POD2MAN macro. This is a program which emulates the pod2man utility. You can add more switches to the command by simply appending them on the macro.</p>
<p>Typical usage:</p>

<pre>    $(POD2MAN) --section=3 --perm_rw=$(PERM_RW) podfile1 man_page1 ...
</pre>
<p><i>test_via_harness</i></p>

<pre>  my $command = $mm-&gt;test_via_harness($perl, $tests);
</pre>
<p>Returns a $command line which runs the given set of $tests with Test::Harness and the given $perl.</p>
<p>Used on the t/*.t files.</p>
<p><i>test_via_script</i></p>

<pre>  my $command = $mm-&gt;test_via_script($perl, $script);
</pre>
<p>Returns a $command line which just runs a single test without Test::Harness. No checks are done on the results, they're just printed.</p>
<p>Used for test.pl, since they don't always follow Test::Harness formatting.</p>
<p><i>tool_autosplit</i></p>
<p>Defines a simple perl call that runs autosplit. May be deprecated by pm_to_blib soon.</p>
<p><i>arch_check</i></p>

<pre>    my $arch_ok = $mm-&gt;arch_check(
        $INC{&quot;Config.pm&quot;},
        File::Spec-&gt;catfile($Config{archlibexp}, &quot;Config.pm&quot;)
    );
</pre>
<p>A sanity check that what Perl thinks the architecture is and what Config thinks the architecture is are the same. If they're not it will return false and show a diagnostic message.</p>
<p>When building Perl it will always return true, as nothing is installed yet.</p>
<p>The interface is a bit odd because this is the result of a quick refactoring. Don't rely on it.</p> <h3>File::Spec wrappers</h3>
<p>ExtUtils::MM_Any is a subclass of File::Spec. The methods noted here override File::Spec.</p>
<p><i>catfile</i></p>
<p>File::Spec &lt;= 0.83 has a bug where the file part of catfile is not canonicalized. This override fixes that bug.</p> <h3>Misc</h3>
<p>Methods I can't really figure out where they should go yet.</p>
<p><i>find_tests</i></p>

<pre>  my $test = $mm-&gt;find_tests;
</pre>
<p>Returns a string suitable for feeding to the shell to return all tests in t/*.t.</p>
<p><i>find_tests_recursive</i></p>

<pre>  my $tests = $mm-&gt;find_tests_recursive;
</pre>
<p>Returns a string suitable for feeding to the shell to return all tests in t/ but recursively. Equivalent to</p>

<pre>  my $tests = $mm-&gt;find_tests_recursive_in('t');
</pre>
<p><i>find_tests_recursive_in</i></p>

<pre>  my $tests = $mm-&gt;find_tests_recursive_in($dir);
</pre>
<p>Returns a string suitable for feeding to the shell to return all tests in $dir recursively.</p>
<p><i>extra_clean_files</i></p>

<pre>    my @files_to_clean = $MM-&gt;extra_clean_files;
</pre>
<p>Returns a list of OS specific files to be removed in the clean target in addition to the usual set.</p>
<p><i>installvars</i></p>

<pre>    my @installvars = $mm-&gt;installvars;
</pre>
<p>A list of all the INSTALL* variables without the INSTALL prefix. Useful for iteration or building related variable sets.</p>
<p><i>libscan</i></p>

<pre>  my $wanted = $self-&gt;libscan($path);
</pre>
<p>Takes a path to a file or dir and returns an empty string if we don't want to include this file in the library. Otherwise it returns the the $path unchanged.</p>
<p>Mainly used to exclude version control administrative directories and base-level <i>README.pod</i> from installation.</p>
<p><i>platform_constants</i></p>

<pre>    my $make_frag = $mm-&gt;platform_constants
</pre>
<p>Returns a make fragment defining all the macros initialized in <b>init_platform()</b> rather than put them in <b>constants()</b>.</p>
<p><i>post_constants (o)</i></p>
<p>Returns an empty string per default. Dedicated to overrides from within Makefile.PL after all constants have been defined.</p>
<p><i>post_initialize (o)</i></p>
<p>Returns an empty string per default. Used in Makefile.PLs to add some chunk of text to the Makefile after the object is initialized.</p>
<p><i>postamble (o)</i></p>
<p>Returns an empty string. Can be used in Makefile.PLs to write some text to the Makefile at the end.</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt; and the denizens of makemaker@perl.org with code from ExtUtils::MM_Unix and ExtUtils::MM_Win32.</p>
