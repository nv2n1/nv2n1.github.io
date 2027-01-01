---
title: "Module::Build(3)"
name: "module-build"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build/"
description: "Module::Build – Build and install Perl modules"
---

<p>Module::Build – Build and install Perl modules</p> <h2>SYNOPSIS</h2>
<p>Standard process for building &amp; installing modules:</p><pre><code>  perl Build.PL
  ./Build
  ./Build test
  ./Build install</code></pre><p>Or, if you're on a platform (like DOS or Windows) that doesn't require the "./" notation, you can do this:</p><pre><code>  perl Build.PL
  Build
  Build test
  Build install</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Module::Build&quot; is a system for building, testing, and installing Perl modules. It is meant to be an alternative to &quot;ExtUtils::MakeMaker&quot;. Developers may alter the behavior of the module through subclassing. It also does not require a &quot;make&quot; on your system - most of the &quot;Module::Build&quot; code is pure-perl and written in a very cross-platform way.</p>
<p>See &quot;COMPARISON&quot; for more comparisons between &quot;Module::Build&quot; and other installer tools.</p>
<p>To install &quot;Module::Build&quot;, and any other module that uses &quot;Module::Build&quot; for its installation process, do the following:</p>

<pre>  perl Build.PL       # 'Build.PL' script creates the 'Build' script
  ./Build             # Need ./ to ensure we're using this &quot;Build&quot; script
  ./Build test        # and not another one that happens to be in the PATH
  ./Build install
</pre>
<p>This illustrates initial configuration and the running of three 'actions'. In this case the actions run are 'build' (the default action), 'test', and 'install'. Other actions defined so far include:</p>

<pre>  build                          manifest
  clean                          manifest_skip
  code                           manpages
  config_data                    pardist
  diff                           ppd
  dist                           ppmdist
  distcheck                      prereq_data
  distclean                      prereq_report
  distdir                        pure_install
  distinstall                    realclean
  distmeta                       retest
  distsign                       skipcheck
  disttest                       test
  docs                           testall
  fakeinstall                    testcover
  help                           testdb
  html                           testpod
  install                        testpodcoverage
  installdeps                    versioninstall
</pre>
<p>You can run the 'help' action for a complete list of actions.</p> <h2>GUIDE TO DOCUMENTATION</h2>
<p>The documentation for &quot;Module::Build&quot; is broken up into sections:</p>
<dl> 
<dt>General Usage (Module::Build)</dt> 
<dd>This is the document you are currently reading. It describes basic usage and background information. Its main purpose is to assist the user who wants to learn how to invoke and control &quot;Module::Build&quot; scripts at the command line.</dd> 
<dt>Authoring Reference (Module::Build::Authoring)</dt> 
<dd>This document describes the structure and organization of &quot;Module::Build&quot;, and the relevant concepts needed by authors who are writing <i>Build.PL</i> scripts for a distribution or controlling &quot;Module::Build&quot; processes programmatically.</dd> 
<dt>API Reference (Module::Build::API)</dt> 
<dd>This is a reference to the &quot;Module::Build&quot; API.</dd> 
<dt>Cookbook (Module::Build::Cookbook)</dt> 
<dd>This document demonstrates how to accomplish many common tasks. It covers general command line usage and authoring of <i>Build.PL</i> scripts. Includes working examples.</dd>
</dl> <h2>ACTIONS</h2>
<p>There are some general principles at work here. First, each task when building a module is called an &quot;action&quot;. These actions are listed above; they correspond to the building, testing, installing, packaging, etc., tasks.</p>
<p>Second, arguments are processed in a very systematic way. Arguments are always key=value pairs. They may be specified at &quot;perl Build.PL&quot; time (i.e. &quot;perl Build.PL destdir=/my/secret/place&quot;), in which case their values last for the lifetime of the &quot;Build&quot; script. They may also be specified when executing a particular action (i.e. &quot;Build test verbose=1&quot;), in which case their values last only for the lifetime of that command. Per-action command line parameters take precedence over parameters specified at &quot;perl Build.PL&quot; time.</p>
<p>The build process also relies heavily on the &quot;Config.pm&quot; module. If the user wishes to override any of the values in &quot;Config.pm&quot;, she may specify them like so:</p>

<pre>  perl Build.PL --config cc=gcc --config ld=gcc
</pre>
<p>The following build actions are provided by default.</p>
<dl> 
<dt>build</dt> 
<dd>[version 0.01] <p>If you run the &quot;Build&quot; script without any arguments, it runs the &quot;build&quot; action, which in turn runs the &quot;code&quot; and &quot;docs&quot; actions.</p> <p>This is analogous to the &quot;MakeMaker&quot; <i>make all</i> target.</p> </dd> 
<dt>clean</dt> 
<dd>[version 0.01] <p>This action will clean up any files that the build process may have created, including the &quot;blib/&quot; directory (but not including the &quot;_build/&quot; directory and the &quot;Build&quot; script itself).</p> </dd> 
<dt>code</dt> 
<dd>[version 0.20] <p>This action builds your code base.</p> <p>By default it just creates a &quot;blib/&quot; directory and copies any &quot;.pm&quot; and &quot;.pod&quot; files from your &quot;lib/&quot; directory into the &quot;blib/&quot; directory. It also compiles any &quot;.xs&quot; files from &quot;lib/&quot; and places them in &quot;blib/&quot;. Of course, you need a working C compiler (probably the same one that built perl itself) for the compilation to work properly.</p> <p>The &quot;code&quot; action also runs any &quot;.PL&quot; files in your <i>lib/</i> directory. Typically these create other files, named the same but without the &quot;.PL&quot; ending. For example, a file <i>lib/Foo/Bar.pm.PL</i> could create the file <i>lib/Foo/Bar.pm</i>. The &quot;.PL&quot; files are processed first, so any &quot;.pm&quot; files (or other kinds that we deal with) will get copied correctly.</p> </dd> 
<dt>config_data</dt> 
<dd>[version 0.26] <p>...</p> </dd> 
<dt>diff</dt> 
<dd>[version 0.14] <p>This action will compare the files about to be installed with their installed counterparts. For .pm and .pod files, a diff will be shown (this currently requires a 'diff' program to be in your PATH). For other files like compiled binary files, we simply report whether they differ.</p> <p>A &quot;flags&quot; parameter may be passed to the action, which will be passed to the 'diff' program. Consult your 'diff' documentation for the parameters it will accept - a good one is &quot;-u&quot;:</p>  <pre>  ./Build diff flags=-u
    </pre> </dd> 
<dt>dist</dt> 
<dd>[version 0.02] <p>This action is helpful for module authors who want to package up their module for source distribution through a medium like CPAN. It will create a tarball of the files listed in <i>MANIFEST</i> and compress the tarball using GZIP compression.</p> <p>By default, this action will use the &quot;Archive::Tar&quot; module. However, you can force it to use binary &quot;tar&quot; and &quot;gzip&quot; executables by supplying an explicit &quot;tar&quot; (and optional &quot;gzip&quot;) parameter:</p>  <pre>  ./Build dist --tar C:\path\to\tar.exe --gzip C:\path\to\zip.exe
    </pre> </dd> 
<dt>distcheck</dt> 
<dd>[version 0.05] <p>Reports which files are in the build directory but not in the <i>MANIFEST</i> file, and vice versa. (See &quot;manifest&quot; for details.)</p> </dd> 
<dt>distclean</dt> 
<dd>[version 0.05] <p>Performs the 'realclean' action and then the 'distcheck' action.</p> </dd> 
<dt>distdir</dt> 
<dd>[version 0.05] <p>Creates a &quot;distribution directory&quot; named &quot;$dist_name-$dist_version&quot; (if that directory already exists, it will be removed first), then copies all the files listed in the <i>MANIFEST</i> file to that directory. This directory is what the distribution tarball is created from.</p> </dd> 
<dt>distinstall</dt> 
<dd>[version 0.37] <p>Performs the 'distdir' action, then switches into that directory and runs a &quot;perl Build.PL&quot;, followed by the 'build' and 'install' actions in that directory. Use PERL_MB_OPT or <i>.modulebuildrc</i> to set options that should be applied during subprocesses</p> </dd> 
<dt>distmeta</dt> 
<dd>[version 0.21] <p>Creates the <i>META.yml</i> file that describes the distribution.</p> <p><i>META.yml</i> is a file containing various bits of <i>metadata</i> about the distribution. The metadata includes the distribution name, version, abstract, prerequisites, license, and various other data about the distribution. This file is created as <i>META.yml</i> in a simplified YAML format.</p> <p><i>META.yml</i> file must also be listed in <i>MANIFEST</i> - if it's not, a warning will be issued.</p> <p>The current version of the <i>META.yml</i> specification can be found on CPAN as CPAN::Meta::Spec.</p> </dd> 
<dt>distsign</dt> 
<dd>[version 0.16] <p>Uses &quot;Module::Signature&quot; to create a SIGNATURE file for your distribution, and adds the SIGNATURE file to the distribution's MANIFEST.</p> </dd> 
<dt>disttest</dt> 
<dd>[version 0.05] <p>Performs the 'distdir' action, then switches into that directory and runs a &quot;perl Build.PL&quot;, followed by the 'build' and 'test' actions in that directory. Use PERL_MB_OPT or <i>.modulebuildrc</i> to set options that should be applied during subprocesses</p> </dd> 
<dt>docs</dt> 
<dd>[version 0.20] <p>This will generate documentation (e.g. Unix man pages and HTML documents) for any installable items under <b>blib/</b> that contain POD. If there are no &quot;bindoc&quot; or &quot;libdoc&quot; installation targets defined (as will be the case on systems that don't support Unix manpages) no action is taken for manpages. If there are no &quot;binhtml&quot; or &quot;libhtml&quot; installation targets defined no action is taken for HTML documents.</p> </dd> 
<dt>fakeinstall</dt> 
<dd>[version 0.02] <p>This is just like the &quot;install&quot; action, but it won't actually do anything, it will just report what it <i>would</i> have done if you had actually run the &quot;install&quot; action.</p> </dd> 
<dt>help</dt> 
<dd>[version 0.03] <p>This action will simply print out a message that is meant to help you use the build process. It will show you a list of available build actions too.</p> <p>With an optional argument specifying an action name (e.g. &quot;Build help test&quot;), the 'help' action will show you any POD documentation it can find for that action.</p> </dd> 
<dt>html</dt> 
<dd>[version 0.26] <p>This will generate HTML documentation for any binary or library files under <b>blib/</b> that contain POD. The HTML documentation will only be installed if the install paths can be determined from values in &quot;Config.pm&quot;. You can also supply or override install paths on the command line by specifying &quot;install_path&quot; values for the &quot;binhtml&quot; and/or &quot;libhtml&quot; installation targets.</p> <p>With an optional &quot;html_links&quot; argument set to a false value, you can skip the search for other documentation to link to, because that can waste a lot of time if there aren't any links to generate anyway:</p>  <pre>  ./Build html --html_links 0
    </pre> </dd> 
<dt>install</dt> 
<dd>[version 0.01] <p>This action will use &quot;ExtUtils::Install&quot; to install the files from &quot;blib/&quot; into the system. See &quot;INSTALL PATHS&quot; for details about how Module::Build determines where to install things, and how to influence this process.</p> <p>If you want the installation process to look around in @INC for other versions of the stuff you're installing and try to delete it, you can use the &quot;uninst&quot; parameter, which tells &quot;ExtUtils::Install&quot; to do so:</p>  <pre>  ./Build install uninst=1
    </pre> <p>This can be a good idea, as it helps prevent multiple versions of a module from being present on your system, which can be a confusing situation indeed.</p> </dd> 
<dt>installdeps</dt> 
<dd>[version 0.36] <p>This action will use the &quot;cpan_client&quot; parameter as a command to install missing prerequisites. You will be prompted whether to install optional dependencies.</p> <p>The &quot;cpan_client&quot; option defaults to 'cpan' but can be set as an option or in <i>.modulebuildrc</i>. It must be a shell command that takes a list of modules to install as arguments (e.g. 'cpanp -i' for CPANPLUS). If the program part is a relative path (e.g. 'cpan' or 'cpanp'), it will be located relative to the perl program that executed Build.PL.</p>  <pre>  /opt/perl/5.8.9/bin/perl Build.PL
  ./Build installdeps --cpan_client 'cpanp -i'
  # installs to 5.8.9
    </pre> </dd> 
<dt>manifest</dt> 
<dd>[version 0.05] <p>This is an action intended for use by module authors, not people installing modules. It will bring the <i>MANIFEST</i> up to date with the files currently present in the distribution. You may use a <i>MANIFEST.SKIP</i> file to exclude certain files or directories from inclusion in the <i>MANIFEST</i>. <i>MANIFEST.SKIP</i> should contain a bunch of regular expressions, one per line. If a file in the distribution directory matches any of the regular expressions, it won't be included in the <i>MANIFEST</i>.</p> <p>The following is a reasonable <i>MANIFEST.SKIP</i> starting point, you can add your own stuff to it:</p>  <pre>  ^_build
  ^Build$
  ^blib
  ~$
  \.bak$
  ^MANIFEST\.SKIP$
  CVS
    </pre> <p>See the &quot;distcheck&quot; and &quot;skipcheck&quot; actions if you want to find out what the &quot;manifest&quot; action would do, without actually doing anything.</p> </dd> 
<dt>manifest_skip</dt> 
<dd>[version 0.3608] <p>This is an action intended for use by module authors, not people installing modules. It will generate a boilerplate MANIFEST.SKIP file if one does not already exist.</p> </dd> 
<dt>manpages</dt> 
<dd>[version 0.28] <p>This will generate man pages for any binary or library files under <b>blib/</b> that contain POD. The man pages will only be installed if the install paths can be determined from values in &quot;Config.pm&quot;. You can also supply or override install paths by specifying there values on the command line with the &quot;bindoc&quot; and &quot;libdoc&quot; installation targets.</p> </dd> 
<dt>pardist</dt> 
<dd>[version 0.2806] <p>Generates a PAR binary distribution for use with PAR or PAR::Dist.</p> <p>It requires that the PAR::Dist module (version 0.17 and up) is installed on your system.</p> </dd> 
<dt>ppd</dt> 
<dd>[version 0.20] <p>Build a PPD file for your distribution.</p> <p>This action takes an optional argument &quot;codebase&quot; which is used in the generated PPD file to specify the (usually relative) URL of the distribution. By default, this value is the distribution name without any path information.</p> <p>Example:</p>  <pre>  ./Build ppd --codebase &quot;MSWin32-x86-multi-thread/Module-Build-0.21.tar.gz&quot;
    </pre> </dd> 
<dt>ppmdist</dt> 
<dd>[version 0.23] <p>Generates a PPM binary distribution and a PPD description file. This action also invokes the &quot;ppd&quot; action, so it can accept the same &quot;codebase&quot; argument described under that action.</p> <p>This uses the same mechanism as the &quot;dist&quot; action to tar &amp; zip its output, so you can supply &quot;tar&quot; and/or &quot;gzip&quot; parameters to affect the result.</p> </dd> 
<dt>prereq_data</dt> 
<dd>[version 0.32] <p>This action prints out a Perl data structure of all prerequisites and the versions required. The output can be loaded again using eval(). This can be useful for external tools that wish to query a Build script for prerequisites.</p> </dd> 
<dt>prereq_report</dt> 
<dd>[version 0.28] <p>This action prints out a list of all prerequisites, the versions required, and the versions actually installed. This can be useful for reviewing the configuration of your system prior to a build, or when compiling data to send for a bug report.</p> </dd> 
<dt>pure_install</dt> 
<dd>[version 0.28] <p>This action is identical to the &quot;install&quot; action. In the future, though, when &quot;install&quot; starts writing to the file <i>$(INSTALLARCHLIB)/perllocal.pod</i>, &quot;pure_install&quot; won't, and that will be the only difference between them.</p> </dd> 
<dt>realclean</dt> 
<dd>[version 0.01] <p>This action is just like the &quot;clean&quot; action, but also removes the &quot;_build&quot; directory and the &quot;Build&quot; script. If you run the &quot;realclean&quot; action, you are essentially starting over, so you will have to re-create the &quot;Build&quot; script again.</p> </dd> 
<dt>retest</dt> 
<dd>[version 0.2806] <p>This is just like the &quot;test&quot; action, but doesn't actually build the distribution first, and doesn't add <i>blib/</i> to the load path, and therefore will test against a <i>previously</i> installed version of the distribution. This can be used to verify that a certain installed distribution still works, or to see whether newer versions of a distribution still pass the old regression tests, and so on.</p> </dd> 
<dt>skipcheck</dt> 
<dd>[version 0.05] <p>Reports which files are skipped due to the entries in the <i>MANIFEST.SKIP</i> file (See &quot;manifest&quot; for details)</p> </dd> 
<dt>test</dt> 
<dd>[version 0.01] <p>This will use &quot;Test::Harness&quot; or &quot;TAP::Harness&quot; to run any regression tests and report their results. Tests can be defined in the standard places: a file called &quot;test.pl&quot; in the top-level directory, or several files ending with &quot;.t&quot; in a &quot;t/&quot; directory.</p> <p>If you want tests to be 'verbose', i.e. show details of test execution rather than just summary information, pass the argument &quot;verbose=1&quot;.</p> <p>If you want to run tests under the perl debugger, pass the argument &quot;debugger=1&quot;.</p> <p>If you want to have Module::Build find test files with different file name extensions, pass the &quot;test_file_exts&quot; argument with an array of extensions, such as &quot;[qw( .t .s .z )]&quot;.</p> <p>If you want test to be run by &quot;TAP::Harness&quot;, rather than &quot;Test::Harness&quot;, pass the argument &quot;tap_harness_args&quot; as an array reference of arguments to pass to the TAP::Harness constructor.</p> <p>In addition, if a file called &quot;visual.pl&quot; exists in the top-level directory, this file will be executed as a Perl script and its output will be shown to the user. This is a good place to put speed tests or other tests that don't use the &quot;Test::Harness&quot; format for output.</p> <p>To override the choice of tests to run, you may pass a &quot;test_files&quot; argument whose value is a whitespace-separated list of test scripts to run. This is especially useful in development, when you only want to run a single test to see whether you've squashed a certain bug yet:</p>  <pre>  ./Build test --test_files t/something_failing.t
    </pre> <p>You may also pass several &quot;test_files&quot; arguments separately:</p>  <pre>  ./Build test --test_files t/one.t --test_files t/two.t
    </pre> <p>or use a glob()-style pattern:</p>  <pre>  ./Build test --test_files 't/01-*.t'
    </pre> </dd> 
<dt>testall</dt> 
<dd>[version 0.2807] <p>[Note: the 'testall' action and the code snippets below are currently in alpha stage, see &lt;http://www.nntp.perl.org/group/perl.module.build/2007/03/msg584.html&gt; ]</p> <p>Runs the &quot;test&quot; action plus each of the &quot;test$type&quot; actions defined by the keys of the &quot;test_types&quot; parameter.</p> <p>Currently, you need to define the ACTION_test$type method yourself and enumerate them in the test_types parameter.</p>  <pre>  my $mb = Module::Build-&gt;subclass(
    code =&gt; q(
      sub ACTION_testspecial { shift-&gt;generic_test(type =&gt; 'special'); }
      sub ACTION_testauthor  { shift-&gt;generic_test(type =&gt; 'author'); }
    )
  )-&gt;new(
    ...
    test_types  =&gt; {
      special =&gt; '.st',
      author  =&gt; ['.at', '.pt' ],
    },
    ...
    </pre> </dd> 
<dt>testcover</dt> 
<dd>[version 0.26] <p>Runs the &quot;test&quot; action using &quot;Devel::Cover&quot;, generating a code-coverage report showing which parts of the code were actually exercised during the tests.</p> <p>To pass options to &quot;Devel::Cover&quot;, set the $DEVEL_COVER_OPTIONS environment variable:</p>  <pre>  DEVEL_COVER_OPTIONS=-ignore,Build ./Build testcover
    </pre> </dd> 
<dt>testdb</dt> 
<dd>[version 0.05] <p>This is a synonym for the 'test' action with the &quot;debugger=1&quot; argument.</p> </dd> 
<dt>testpod</dt> 
<dd>[version 0.25] <p>This checks all the files described in the &quot;docs&quot; action and produces &quot;Test::Harness&quot;-style output. If you are a module author, this is useful to run before creating a new release.</p> </dd> 
<dt>testpodcoverage</dt> 
<dd>[version 0.28] <p>This checks the pod coverage of the distribution and produces &quot;Test::Harness&quot;-style output. If you are a module author, this is useful to run before creating a new release.</p> </dd> 
<dt>versioninstall</dt> 
<dd>[version 0.16] <p>** Note: since &quot;only.pm&quot; is so new, and since we just recently added support for it here too, this feature is to be considered experimental. **</p> <p>If you have the &quot;only.pm&quot; module installed on your system, you can use this action to install a module into the version-specific library trees. This means that you can have several versions of the same module installed and &quot;use&quot; a specific one like this:</p>  <pre>  use only MyModule =&gt; 0.55;
    </pre> <p>To override the default installation libraries in &quot;only::config&quot;, specify the &quot;versionlib&quot; parameter when you run the &quot;Build.PL&quot; script:</p>  <pre>  perl Build.PL --versionlib /my/version/place/
    </pre> <p>To override which version the module is installed as, specify the &quot;version&quot; parameter when you run the &quot;Build.PL&quot; script:</p>  <pre>  perl Build.PL --version 0.50
    </pre> <p>See the &quot;only.pm&quot; documentation for more information on version-specific installs.</p> </dd>
</dl> <h2>OPTIONS</h2> <h3>Command Line Options</h3>
<p>The following options can be used during any invocation of &quot;Build.PL&quot; or the Build script, during any action. For information on other options specific to an action, see the documentation for the respective action.</p>
<p>NOTE: There is some preliminary support for options to use the more familiar long option style. Most options can be preceded with the &quot;--&quot; long option prefix, and the underscores changed to dashes (e.g. &quot;--use-rcfile&quot;). Additionally, the argument to boolean options is optional, and boolean options can be negated by prefixing them with &quot;no&quot; or &quot;no-&quot; (e.g. &quot;--noverbose&quot; or &quot;--no-verbose&quot;).</p>
<dl> 
<dt>quiet</dt> 
<dd>Suppress informative messages on output.</dd> 
<dt>verbose</dt> 
<dd>Display extra information about the Build on output. &quot;verbose&quot; will turn off &quot;quiet&quot;</dd> 
<dt>cpan_client</dt> 
<dd>Sets the &quot;cpan_client&quot; command for use with the &quot;installdeps&quot; action. See &quot;installdeps&quot; for more details.</dd> 
<dt>use_rcfile</dt> 
<dd>Load the <i>~/.modulebuildrc</i> option file. This option can be set to false to prevent the custom resource file from being loaded.</dd> 
<dt>allow_mb_mismatch</dt> 
<dd>Suppresses the check upon startup that the version of Module::Build we're now running under is the same version that was initially invoked when building the distribution (i.e. when the &quot;Build.PL&quot; script was first run). As of 0.3601, a mismatch results in a warning instead of a fatal error, so this option effectively just suppresses the warning.</dd> 
<dt>debug</dt> 
<dd>Prints Module::Build debugging information to STDOUT, such as a trace of executed build actions.</dd>
</dl> <h3>Default Options File (<i>.modulebuildrc</i>)</h3>
<p>[version 0.28]</p>
<p>When Module::Build starts up, it will look first for a file, <i>$ENV</i><i>{HOME}/.modulebuildrc</i>. If it's not found there, it will look in the <i>.modulebuildrc</i> file in the directories referred to by the environment variables &quot;HOMEDRIVE&quot; + &quot;HOMEDIR&quot;, &quot;USERPROFILE&quot;, &quot;APPDATA&quot;, &quot;WINDIR&quot;, &quot;SYS$LOGIN&quot;. If the file exists, the options specified there will be used as defaults, as if they were typed on the command line. The defaults can be overridden by specifying new values on the command line.</p>
<p>The action name must come at the beginning of the line, followed by any amount of whitespace and then the options. Options are given the same as they would be on the command line. They can be separated by any amount of whitespace, including newlines, as long there is whitespace at the beginning of each continued line. Anything following a hash mark (&quot;#&quot;) is considered a comment, and is stripped before parsing. If more than one line begins with the same action name, those lines are merged into one set of options.</p>
<p>Besides the regular actions, there are two special pseudo-actions: the key &quot;*&quot; (asterisk) denotes any global options that should be applied to all actions, and the key 'Build_PL' specifies options to be applied when you invoke &quot;perl Build.PL&quot;.</p>

<pre>  *           verbose=1   # global options
  diff        flags=-u
  install     --install_base /home/ken
              --install_path html=/home/ken/docs/html
  installdeps --cpan_client 'cpanp -i'
</pre>
<p>If you wish to locate your resource file in a different location, you can set the environment variable &quot;MODULEBUILDRC&quot; to the complete absolute path of the file containing your options.</p> <h3>Environment variables</h3>
<dl> 
<dt>MODULEBUILDRC</dt> 
<dd>[version 0.28] <p>Specifies an alternate location for a default options file as described above.</p> </dd> 
<dt>PERL_MB_OPT</dt> 
<dd>[version 0.36] <p>Command line options that are applied to Build.PL or any Build action. The string is split as the shell would (e.g. whitespace) and the result is prepended to any actual command-line arguments.</p> </dd>
</dl> <h2>INSTALL PATHS</h2>
<p>[version 0.19]</p>
<p>When you invoke Module::Build's &quot;build&quot; action, it needs to figure out where to install things. The nutshell version of how this works is that default installation locations are determined from <i>Config.pm</i>, and they may be overridden by using the &quot;install_path&quot; parameter. An &quot;install_base&quot; parameter lets you specify an alternative installation root like <i>/home/foo</i>, and a &quot;destdir&quot; lets you specify a temporary installation directory like <i>/tmp/install</i> in case you want to create bundled-up installable packages.</p>
<p>Natively, Module::Build provides default installation locations for the following types of installable items:</p>
<dl> 
<dt>lib</dt> 
<dd>Usually pure-Perl module files ending in <i>.pm</i>.</dd> 
<dt>arch</dt> 
<dd>&quot;Architecture-dependent&quot; module files, usually produced by compiling XS, Inline, or similar code.</dd> 
<dt>script</dt> 
<dd>Programs written in pure Perl. In order to improve reuse, try to make these as small as possible - put the code into modules whenever possible.</dd> 
<dt>bin</dt> 
<dd>&quot;Architecture-dependent&quot; executable programs, i.e. compiled C code or something. Pretty rare to see this in a perl distribution, but it happens.</dd> 
<dt>bindoc</dt> 
<dd>Documentation for the stuff in &quot;script&quot; and &quot;bin&quot;. Usually generated from the POD in those files. Under Unix, these are manual pages belonging to the 'man1' category.</dd> 
<dt>libdoc</dt> 
<dd>Documentation for the stuff in &quot;lib&quot; and &quot;arch&quot;. This is usually generated from the POD in <i>.pm</i> files. Under Unix, these are manual pages belonging to the 'man3' category.</dd> 
<dt>binhtml</dt> 
<dd>This is the same as &quot;bindoc&quot; above, but applies to HTML documents.</dd> 
<dt>libhtml</dt> 
<dd>This is the same as &quot;libdoc&quot; above, but applies to HTML documents.</dd>
</dl>
<p>Four other parameters let you control various aspects of how installation paths are determined:</p>
<dl> 
<dt>installdirs</dt> 
<dd>The default destinations for these installable things come from entries in your system's &quot;Config.pm&quot;. You can select from three different sets of default locations by setting the &quot;installdirs&quot; parameter as follows:  <pre>                          'installdirs' set to:
                   core          site                vendor
              uses the following defaults from Config.pm:
  lib     =&gt; installprivlib  installsitelib      installvendorlib
  arch    =&gt; installarchlib  installsitearch     installvendorarch
  script  =&gt; installscript   installsitescript   installvendorscript
  bin     =&gt; installbin      installsitebin      installvendorbin
  bindoc  =&gt; installman1dir  installsiteman1dir  installvendorman1dir
  libdoc  =&gt; installman3dir  installsiteman3dir  installvendorman3dir
  binhtml =&gt; installhtml1dir installsitehtml1dir installvendorhtml1dir [*]
  libhtml =&gt; installhtml3dir installsitehtml3dir installvendorhtml3dir [*]
  * Under some OS (eg. MSWin32) the destination for HTML documents is
    determined by the C&lt;Config.pm&gt; entry C&lt;installhtmldir&gt;.
    </pre> <p>The default value of &quot;installdirs&quot; is &quot;site&quot;. If you're creating vendor distributions of module packages, you may want to do something like this:</p>  <pre>  perl Build.PL --installdirs vendor
    </pre> <p>or</p>  <pre>  ./Build install --installdirs vendor
    </pre> <p>If you're installing an updated version of a module that was included with perl itself (i.e. a &quot;core module&quot;), then you may set &quot;installdirs&quot; to &quot;core&quot; to overwrite the module in its present location.</p> <p>(Note that the 'script' line is different from &quot;MakeMaker&quot; - unfortunately there's no such thing as &quot;installsitescript&quot; or &quot;installvendorscript&quot; entry in &quot;Config.pm&quot;, so we use the &quot;installsitebin&quot; and &quot;installvendorbin&quot; entries to at least get the general location right. In the future, if &quot;Config.pm&quot; adds some more appropriate entries, we'll start using those.)</p> </dd> 
<dt>install_path</dt> 
<dd>Once the defaults have been set, you can override them. <p>On the command line, that would look like this:</p>  <pre>  perl Build.PL --install_path lib=/foo/lib --install_path arch=/foo/lib/arch
    </pre> <p>or this:</p>  <pre>  ./Build install --install_path lib=/foo/lib --install_path arch=/foo/lib/arch
    </pre> </dd> 
<dt>install_base</dt> 
<dd>You can also set the whole bunch of installation paths by supplying the &quot;install_base&quot; parameter to point to a directory on your system. For instance, if you set &quot;install_base&quot; to &quot;/home/ken&quot; on a Linux system, you'll install as follows:  <pre>  lib     =&gt; /home/ken/lib/perl5
  arch    =&gt; /home/ken/lib/perl5/i386-linux
  script  =&gt; /home/ken/bin
  bin     =&gt; /home/ken/bin
  bindoc  =&gt; /home/ken/man/man1
  libdoc  =&gt; /home/ken/man/man3
  binhtml =&gt; /home/ken/html
  libhtml =&gt; /home/ken/html
    </pre> <p>Note that this is <i>different</i> from how &quot;MakeMaker&quot;'s &quot;PREFIX&quot; parameter works. &quot;install_base&quot; just gives you a default layout under the directory you specify, which may have little to do with the &quot;installdirs=site&quot; layout.</p> <p>The exact layout under the directory you specify may vary by system - we try to do the &quot;sensible&quot; thing on each platform.</p> </dd> 
<dt>destdir</dt> 
<dd>If you want to install everything into a temporary directory first (for instance, if you want to create a directory tree that a package manager like &quot;rpm&quot; or &quot;dpkg&quot; could create a package from), you can use the &quot;destdir&quot; parameter:  <pre>  perl Build.PL --destdir /tmp/foo
    </pre> <p>or</p>  <pre>  ./Build install --destdir /tmp/foo
    </pre> <p>This will effectively install to &quot;/tmp/foo/$sitelib&quot;, &quot;/tmp/foo/$sitearch&quot;, and the like, except that it will use &quot;File::Spec&quot; to make the pathnames work correctly on whatever platform you're installing on.</p> </dd> 
<dt>prefix</dt> 
<dd>Provided for compatibility with &quot;ExtUtils::MakeMaker&quot;'s PREFIX argument. &quot;prefix&quot; should be used when you want Module::Build to install your modules, documentation, and scripts in the same place as &quot;ExtUtils::MakeMaker&quot;'s PREFIX mechanism. <p>The following are equivalent.</p>  <pre>    perl Build.PL --prefix /tmp/foo
    perl Makefile.PL PREFIX=/tmp/foo
    </pre> <p>Because of the complex nature of the prefixification logic, the behavior of PREFIX in &quot;MakeMaker&quot; has changed subtly over time. Module::Build's --prefix logic is equivalent to the PREFIX logic found in &quot;ExtUtils::MakeMaker&quot; 6.30.</p> <p>The maintainers of &quot;MakeMaker&quot; do understand the troubles with the PREFIX mechanism, and added INSTALL_BASE support in version 6.31 of &quot;MakeMaker&quot;, which was released in 2006.</p> <p>If you don't need to retain compatibility with old versions (pre-6.31) of &quot;ExtUtils::MakeMaker&quot; or are starting a fresh Perl installation we recommend you use &quot;install_base&quot; instead (and &quot;INSTALL_BASE&quot; in &quot;ExtUtils::MakeMaker&quot;). See &quot;Installing in the same location as ExtUtils::MakeMaker&quot; in Module::Build::Cookbook for further information.</p> </dd>
</dl> <h2>COMPARISON</h2>
<p>A comparison between &quot;Module::Build&quot; and other CPAN distribution installers.</p>
<ul> <li>ExtUtils::MakeMaker requires &quot;make&quot; and use of a <i>Makefile</i>. &quot;Module::Build&quot; does not, nor do other pure-perl installers following the <i>Build.PL</i> spec such as Module::Build::Tiny. In practice, this is usually not an issue for the end user, as &quot;make&quot; is already required to install most CPAN modules, even on Windows.</li> <li>ExtUtils::MakeMaker has been a core module in every version of Perl 5, and must maintain compatibility to install the majority of CPAN modules. &quot;Module::Build&quot; was added to core in Perl 5.10 and removed from core in Perl 5.20, and (like ExtUtils::MakeMaker) is only updated to fix critical issues and maintain compatibility. &quot;Module::Build&quot; and other non-core installers like Module::Build::Tiny are installed from CPAN by declaring themselves as a &quot;configure&quot; phase prerequisite, and in this way any installer can be used in place of ExtUtils::MakeMaker.</li> <li>Customizing the build process with ExtUtils::MakeMaker involves overriding certain methods that form the <i>Makefile</i> by defining the subs in the &quot;MY::&quot; namespace, requiring in-depth knowledge of <i>Makefile</i>, but allowing targeted customization of the entire build. Customizing &quot;Module::Build&quot; involves subclassing &quot;Module::Build&quot; itself, adding or overriding pure-perl methods that represent build actions, which are invoked as arguments passed to the generated &quot;./Build&quot; script. This is a simpler concept but requires redefining the standard build actions to invoke your customizations. Module::Build::Tiny does not allow for customization.</li> <li>&quot;Module::Build&quot; provides more features and a better experience for distribution authors than ExtUtils::MakeMaker. However, tools designed specifically for authoring, such as Dist::Zilla and its spinoffs Dist::Milla and Minilla, provide these features and more, and generate a configure script (<i>Makefile.PL</i>/<i>Build.PL</i>) that will use any of the various installers separately on the end user side. App::ModuleBuildTiny is an alternative standalone authoring tool for distributions using Module::Build::Tiny, which requires only a simple two-line <i>Build.PL</i>.</li>
</ul> <h2>TO DO</h2>
<p>The current method of relying on time stamps to determine whether a derived file is out of date isn't likely to scale well, since it requires tracing all dependencies backward, it runs into problems on NFS, and it's just generally flimsy. It would be better to use an MD5 signature or the like, if available. See &quot;cons&quot; for an example.</p>

<pre> - append to perllocal.pod
 - add a 'plugin' functionality
</pre> <h2>AUTHOR</h2>
<p>Ken Williams &lt;kwilliams@cpan.org&gt;</p>
<p>Development questions, bug reports, and patches should be sent to the Module-Build mailing list at &lt;module-build@perl.org&gt;.</p>
<p>Bug reports are also welcome at &lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Module-Build&gt;.</p>
<p>The latest development version is available from the Git repository at &lt;https://github.com/Perl-Toolchain-Gang/Module-Build&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2006 Ken Williams. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Module::Build::Cookbook, Module::Build::Authoring, Module::Build::API, ExtUtils::MakeMaker</p>
<p><i>META.yml</i> Specification: CPAN::Meta::Spec</p>
<p>&lt;http://www.dsmit.com/cons/&gt;</p>
<p>&lt;http://search.cpan.org/dist/PerlBuildSystem/&gt;</p>
