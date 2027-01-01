---
title: "Module::Install::API(3)"
name: "module-install-api"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-api/"
description: "Module::Install::API – Command Reference for Module::Install"
---

<p>Module::Install::API – Command Reference for Module::Install</p> <h2>DESCRIPTION</h2>
<p>Module::Install has lots of commands scattered in the extensions. Several common commands are described in the main Module::Install's pod, but you usually need to know more to do what you want.</p>
<p>This API document lists and describes all the public <i>supported</i> commands, grouped by the nature or importance of them.</p>
<p>If you are a module author and want to use Module::Install in your distributions, this is the document you should consult.</p>
<p>If you are a user (or a contributor) of distributions that use Module::Install, you may also want to check Module::Install::FAQ where you'll find some common glitches you may encounter.</p>
<p>Note that commands not listed here should be deemed private utility commands for the Module::Install developers, or <i>unsupported</i> commands with various reasons (some are experimental and half-baked, some are broken (by design or by implementation), some are simply deprecated, and so on). You may find some of them are used rather widely, but their use is discouraged. You have been warned.</p> <h2>COMMANDS TO PROVIDE BASIC META DATA</h2>
<p>Most of these are also described in the main Module::Install's pod. Basically, (almost) all you have to know is the <b>all_from</b> command that tries to extract all the necessary basic meta data from a module file, but you can also specify one by one what is not written in the module and can't be extracted (you usually want to write these specific commands before all_from() not to be warned by the lack of information).</p> <h3>all_from (Module::Install::Metadata)</h3>
<pre>  all_from 'lib/Foo/Bar.pm';
</pre>
<p><b>all_from</b> command takes a module file path, and will try to extract meta data from the module including a distribution name, a module version, the minimum required perl version for the module, authors information, a license, a short description of the module. See the following commands for the extraction detail.</p> <h3>name, name_from, module_name (Module::Install::Metadata)</h3>
<pre>  name 'Foo-Bar';
  name_from 'lib/Foo/Bar.pm';
</pre>
<p><b>name</b> command takes a distribution name. It usually differs slightly from a module name (a module name is separated by double colons; a distribution name is separated by hyphens). Just replacing all the double colons of your main module with hyphens would be enough for you.</p>
<p><b>name_from</b> takes a module file path, and looks for the topmost &quot;package&quot; declaration to extract a module name, and then converts it to a distribution name.</p>
<p>You may optionally set <b>module_name</b> to specify a main module name (if you choose other naming scheme for your distribution). This value is directly passed to ExtUtils::MakeMaker in the backend as a &quot;NAME&quot; attribute (Module::Install usually creates this from the distribution name set by <b>name</b> or <b>name_from</b>).</p> <h3>abstract, abstract_from (Module::Install::Metadata)</h3>
<pre>  abstract 'a short description of the distribution';
  abstract_from 'lib/Foo/Bar.pm';
</pre>
<p><b>abstract</b> command takes a string to describe what that module/distribution is for. <b>abstract_from</b> takes a module file path and looks for a string that follows the module's name and a hyphen to separate in the &quot;NAME&quot; section of the pod.</p>
<p>The value set by <b>abstract</b> or <b>abstract_from</b> is passed to ExtUtils::MakeMaker as an &quot;ABSTRACT&quot; attribute.</p> <h3>version, version_from (Module::Install::Metadata)</h3>
<pre>  version '0.01';
  version_from 'lib/Foo/Bar.pm';
</pre>
<p><b>version</b> command takes a version string for the distribution. <b>version_from</b> takes a module file path, and looks for the $VERSION of the module.</p>
<p>The value set by <b>version</b> or <b>version_from</b> is passed to ExtUtils::MakeMaker as a &quot;VERSION&quot; attribute. <b>version_from</b> (and <b>all_from</b>) also sets a &quot;VERSION_FROM&quot; attribute to check version integrity of the distribution.</p> <h3>perl_version, perl_version_from (Module::Install::Metadata)</h3>
<pre>  perl_version '5.008';
  perl_version_from 'lib/Foo/Bar.pm';
</pre>
<p><b>perl_version</b> command takes a minimum required perl version for the distribution. <b>perl_version_from</b> takes a module file path, and looks for a &quot;use &lt;perl_version&gt;&quot; (or &quot;require &lt;perl_version&gt;&quot;) statement (note that now Module::Install only supports perl 5.005 and newer).</p>
<p>The value set by <b>perl_version</b> or <b>perl_version_from</b> is passed to ExtUtils::MakeMaker as a &quot;MIN_PERL_VERSION&quot; attribute (if applicable).</p> <h3>author, author_from (Module::Install::Metadata)</h3>
<pre>  author 'John Doe &lt;john.doe at cpan.org&gt;';
  author_from 'lib/Foo/Bar.pm';
</pre>
<p><b>author</b> command takes a string to describe author(s). You can set multiple authors with one <b>author</b> command, or with multiple <b>author</b>s (you can also use <b>authors</b> alias if you prefer).</p>
<p><b>author_from</b> takes a module file path, and looks for an &quot;AUTHOR&quot; (or &quot;AUTHORS&quot;) section in the pod (and also license/copyright sections if it can't find any author(s) section) to extract an author.</p>
<p>The value set by <b>author</b> or <b>author_from</b> is concatenated and passed to ExtUtils::MakeMaker as an &quot;AUTHOR&quot; attribute.</p> <h3>license, license_from (Module::Install::Metadata)</h3>
<pre>  license 'perl';
  license_from 'lib/Foo/Bar.pm';
</pre>
<p><b>license</b> command takes an abbreviated license name including &quot;perl&quot;, &quot;artistic&quot;, &quot;apache&quot;, &quot;(l)gpl&quot;, &quot;bsd&quot;, &quot;mit&quot;, &quot;mozilla&quot;, &quot;open_source&quot;, and so on. If you don't (want to) specify a particular license, it will be &quot;unknown&quot;.</p>
<p><b>license_from</b> takes a module file path, and looks for a &quot;LICENSE&quot; (or &quot;LICENCE&quot;) section in the pod (and also &quot;COPYRIGHT&quot; section if it can't find any) to extract a license.</p>
<p>The value set by <b>license</b> or <b>license_from</b> is passed to ExtUtils::MakeMaker as an &quot;LICENSE&quot; attribute (if applicable).</p>
<p>You are also reminded that if the distribution is intended to be uploaded to the CPAN, it <b>must</b> be an OSI-approved open source license. Commercial software is not permitted on the CPAN.</p> <h2>COMMANDS TO PROVIDE DEPENDENCIES</h2>
<p>Most of these are described in the main pod, too.</p> <h3>requires (Module::Install::Metadata)</h3>
<pre>  requires 'Foo::Bar';
  requires 'Foo::Baz' =&gt; '1.00';
</pre>
<p><b>requires</b> command takes a module name on which your distribution depends, and its minimum required version if any. You may add arbitrary numbers of &quot;requires&quot;. You even can add multiple numbers of dependencies on the same module with different required versions (which will be sorted out later, though). Note that this dependency is on the basis of a module, not of a distribution. This usually doesn't matter, and you just need to call for a module you really need (then you'll get the whole distribution it belongs to), but sometimes you may need to call for all the modules that the required module implicitly requires.</p>
<p>The values set by <b>requires</b> are passed to ExtUtils::MakeMaker as a &quot;PREREQ_PM&quot; attribute.</p> <h3>build_requires, test_requires (Module::Install::Metadata)</h3>
<pre>  build_requires 'ExtUtils::Foo::Bar';
  build_requires 'ExtUtils::Foo::Baz' =&gt; '1.00';
  test_requires  'Test::Foo::Bar';
  test_requires  'Test::Foo::Baz' =&gt; '1.00';
</pre>
<p><b>build_requires</b> command also takes a module name and a minimum required version if any. The difference from the &quot;requires&quot; command is that <b>build_requires</b> is to call for modules you'll require while building the distribution, or in the tests, and that in theory are not required at run-time. This distinction is more for other system package managers than for the CPAN, from where you usually want to install everything for future reuse (unless you are too lazy to test distributions).</p>
<p>As of this writing, &quot;test_requires&quot; is just an alias for &quot;build_requires&quot;, but this may change in the future.</p>
<p>The values set by <b>build_requires</b> and <b>test_requires</b> are passed to ExtUtils::MakeMaker as a &quot;BUILD_REQUIRES&quot; attribute, which may fall back to &quot;PREREQ_PM&quot; if your ExtUtils::MakeMaker is not new enough.</p> <h3>configure_requires (Module::Install::Metadata)</h3>
<pre>  configure_requires 'ExtUtils::Foo::Bar';
  configure_requires 'ExtUtils::Foo::Baz' =&gt; '1.00';
</pre>
<p><b>configure_requires</b> command also takes a module name and a minimum required version if any. The difference from the &quot;requires&quot; command is that <b>configure_requires</b> is to call for modules you'll require to run &quot;perl Makefile.PL&quot;. This attribute only makes sense for the latest CPAN toolchains that parse &quot;META.yml&quot; before running &quot;perl Makefile.PL&quot;.</p>
<p>The values set by <b>configure_requires</b> are passed to ExtUtils::MakeMaker as a &quot;CONFIGURE_REQUIRES&quot; attribute, which may fall back to &quot;PREREQ_PM&quot; if your ExtUtils::MakeMaker is not new enough.</p> <h3>recommends (Module::Install::Metadata)</h3>
<pre>  recommends 'ExtUtils::Foo::Bar';
  recommends 'ExtUtils::Foo::Baz' =&gt; '1.00';
</pre>
<p><b>recommends</b> command also takes a module name and a minimum required version if any. As of this writing, &quot;recommends&quot; is purely advisory, only written in the &quot;META.yml&quot;. Recommended modules will <b>not</b> usually be installed by the current CPAN toolchains (other system package managers may possibly prompt you to install them).</p> <h3>features, feature (Module::Install::Metadata)</h3>
<pre>  feature( 'share directory support',
    -default =&gt; 1,
    'File::ShareDir' =&gt; '1.00',
  );
  features(
    'JSON support', [
      -default =&gt; 0,
      'JSON::MaybeXS' =&gt; '1.003003',
    ],
    'YAML support', [
      'YAML' =&gt; '0',
    ],
  );
</pre>
<p><b>feature</b> command takes a string to describe what the feature is for, and an array of (optional) modules and their recommended versions if any. <b>features</b> command takes an array of a description and an array of modules.</p>
<p>As of this writing, both &quot;feature&quot; and &quot;features&quot; work only when <b>auto_install</b> (see below) is set. These are used to allow distribution users to choose what they install along with the distribution. This may be useful if the distribution has lots of optional features that may not work on all the platforms, or that require too many modules for average users.</p>
<p>However, prompting users also hinders automated installation or smoke testing, and is considered a bad practice (giving sane default values is much preferred).</p>
<p>Though &quot;feature&quot;d modules are optional and can be chosen during the installation, the chosen modules are treated the same as the ones set by &quot;requires&quot; command. (They are not listed in the &quot;recommends&quot; section in the &quot;META.yml&quot;). This may change in the future.</p>
<p>You can add &quot;-default =&gt; [01]&quot; in an array of required modules in the feature(s), to set a default value for the prompt.</p> <h2>COMMANDS TO WRITE METADATA</h2>
<p>These are the commands to write actual meta files.</p> <h3>WriteAll (Module::Install::WriteAll)</h3>
<pre>  use inc::Module::Install;
  
  all_from 'lib/Foo/Bar.pm';
  
  WriteAll;
</pre>
<p><b>WriteAll</b> command is usually the last command in the &quot;Makefile.PL&quot;. It can take several attributes, but you usually don't need to care unless you want to write a Makefile for an Inline-based module. This writes &quot;Makefile&quot;, &quot;META.yml&quot;, and &quot;MYMETA.yml&quot; (or &quot;MYMETA.json&quot;) if you set an experimental environmental variable &quot;X_MYMETA&quot;.</p> <h3>WriteMakefile (Module::Install::MakeMaker)</h3>
<pre>  use inc::Module::Install;
  
  requires 'Foo::Baz';  # a la Module::Install
  
  WriteMakefile(        # a la ExtUtils::MakeMaker
    NAME =&gt; 'Foo::Bar',
    VERSION_FROM =&gt; 'lib/Foo/Bar.pm',
  );
</pre>
<p>If you're familiar with ExtUtils::MakeMaker and generally want to stick to its way, you can. Use as much Module::Install's magic as you want, and then fall back to the good and old way. It just works.</p> <h3>write_mymeta_yaml, write_mymeta_json (Module::Install::Metadata)</h3>
<pre>  write_mymeta_yaml;
  write_mymeta_json;
</pre>
<p><b>write_mymeta_yaml</b> command and <b>write_mymeta_json</b> command are to write &quot;MYMETA.yml&quot; and &quot;MYMETA.json&quot; respectively, which are new enhancement for the CPAN toolchains that eventually will allow toolchain modules to know what modules are required without parsing Makefile etc. These are mainly for internal use (in the &quot;WriteAll&quot; command) but you can explicitly write these commands in your Makefile.PL.</p> <h2>COMMANDS TO TWEAK MAKEFILE</h2> <h3>makemaker_args (Module::Install::Makefile)</h3>
<pre>  makemaker_args(
    PREREQ_FATAL =&gt; 1,
    dist =&gt; { PREOP =&gt; 'pod2text lib/Foo/Bar.pm &gt; README' },
  );
</pre>
<p><b>makemaker_args</b> command is used in &quot;WriteMakefile&quot; command, and takes any attributes ExtUtils::MakeMaker understands. See ExtUtils::MakeMaker for the available attributes.</p> <h3>preamble, postamble (Module::Install::Makefile)</h3>
<pre>  preamble &quot;# my preamble\n&quot;;
  postamble qq{my_done ::\n\t\$(PERL) -e &quot;print qq/done\\n/&quot;\n};
</pre>
<p><b>preamble</b> and <b>postamble</b> commands take a string to be embedded in the &quot;Makefile&quot;. You can add custom targets with this. See appropriate manuals to learn how to write Makefile.</p> <h2>COMMANDS FOR TESTS</h2>
<p>These are to set test files.</p> <h3>tests (Module::Install::Metadata)</h3>
<pre>  tests 't/*.t t/*/*.t';
</pre>
<p><b>tests</b> command takes a string to specify test files. You can use wildcard characters, and if you want to run tests under several directories, concatenates the specs with white spaces.</p>
<p>If you haven't set &quot;tests&quot; by any means (with explicit &quot;tests&quot; command, or extensions like Module::Install::AuthorTests or Module::Install::ExtraTests), and if you have an &quot;xt&quot; directory, Module::Install silently adds those tests under the &quot;xt&quot; directory when you are in the author mode, or you are doing release testing (with &quot;RELEASE_TESTING&quot; environmental variable).</p>
<p>The value set by <b>tests</b> is passed to ExtUtils::MakeMaker as a &quot;test&quot; attribute.</p> <h3>tests_recurisve (Module::Install::Makefile)</h3>
<pre>  tests_recursive;
  tests_recursive('t');
</pre>
<p><b>tests_recursive</b> command may take a directory, and looks for test files under it recursively. As of this writing, you can't use this command with other test related commands.</p> <h2>COMMANDS TO TWEAK DIRECTORIES TO INSTALL</h2> <h3>installdirs (Module::Install::Metadata)</h3>
<pre>  installdirs 'site';
</pre>
<p><b>installdirs</b> command takes a directory type, and changes a directory to install modules and so on, though you usually don't need to use this. The value set by <b>installdirs</b> is passed to ExtUtils::MakeMaker as an &quot;INSTALLDIRS&quot; attribute.</p> <h3>install_as_core, install_as_cpan, install_as_site, install_as_vendor (Module::Install::Metadata)</h3>
<pre>  install_as_core;   # = installdirs 'perl';
  install_as_cpan;   # = installdirs 'site';
  install_as_site;   # = installdirs 'site';
  install_as_vendor; # = installdirs 'vendor';
</pre>
<p><b>install_as_*</b> commands are aliases of the corresponding commands shown in the comments above.</p> <h2>COMMANDS TO INSTALL SUBORDINATE FILES</h2>
<p>These are to install files other than the ones under the &quot;lib&quot; directory.</p> <h3>install_script (Module::Install::Scripts)</h3>
<pre>  install_script('foo');
  install_script('script/foo');
</pre>
<p><b>install_script</b> command takes a script file name, and installs it into a &quot;script&quot; directory for your Perl installation. If your script is in a &quot;script&quot; directory, you can omit the &quot;script/&quot; part.</p>
<p>The value set by <b>install_script</b> is passed to ExtUtils::MakeMaker as an &quot;EXE_FILES&quot; attribute.</p> <h3>install_share (Module::Install::Share)</h3>
<pre>  install_share;
  install_share('templates');
  install_share('dist', 'templates');
  install_share('module', 'My::WebApp', 'share');
</pre>
<p><b>install_share</b> command may take a directory type (either &quot;dist&quot; or &quot;module&quot;), a module name if necessary, and a directory (&quot;share&quot; by default), and installs files under the directory into a &quot;share&quot; directory for the type, which is usually in a directory your perl is installed in (but this may not be true if you're using local::lib and the likes).</p>
<p>You can access these shared files via File::ShareDir's &quot;dist_file&quot; or &quot;module_file&quot; according to the type. Note also that a shared directory is usually read-only. You can't use this as a private temporary directory.</p> <h2>COMMANDS FOR AUTO INSTALLATION</h2> <h3>auto_install (Module::Install::AutoInstall)</h3>
<pre>  auto_install;
</pre>
<p>The <b>auto_install</b> command is used to allow users to install dependencies of a local project when you run &quot;make&quot; after &quot;&lt;perl Makefile.PL&quot;&gt;. In the past this was the only sane way to pull extra dependencies without installing the actual module, although now there are some alternatives (which however do <b>not</b> completely replace &quot;auto_install&quot;). For example you can use &quot;cpan .&quot; (with newer CPAN) or &quot;cpanm --installdeps .&quot; (with App::cpanminus).</p>
<p>&quot;auto_install&quot; also enables feature(s) commands to choose what you install (keep in mind that using feature() in CPAN distributions is generally considered a bad practice).</p> <h2>COMMANDS TO SUBDIRECTORY INSTALLATION</h2>
<p>Module::Install 0.96 and above installs distributions in the subdirectories by default as ExtUtils::MakeMaker does. You also can specify what to install one by one.</p> <h3>build_subdirs (Module::Install::Makefile)</h3>
<pre>  build_subdirs 'win32' if $^O eq 'MSWin32';
</pre>
<p><b>build_subdirs</b> command takes subdirectories where projects you want to install are in. The values set by <b>build_subdirs</b> are passed to ExtUtils::MakeMaker as a &quot;DIR&quot; attribute.</p> <h2>COMMANDS TO PROVIDE OTHER OPTIONAL META DATA</h2>
<p>These are to provide optional meta data mainly used by the PAUSE indexer and the CPAN search site. See also the META-spec page (&lt;http://module-build.sourceforge.net/META-spec.html&gt;) for details.</p> <h3>no_index (Module::Install::Metadata)</h3>
<pre>  no_index file      =&gt; 'lib/My/Test/Module.pm';
  no_index directory =&gt; 'templates';
  no_index package   =&gt; 'Test::Foo::Bar';
  no_index namespace =&gt; 'Test::Foo::Bar';
</pre>
<p><b>no_index</b> command takes a hash to describe what should be excluded from the PAUSE index etc. Module::Install provides several &quot;no_index&quot; directories by default, including &quot;inc&quot;, &quot;share&quot;, &quot;(x)t&quot;, &quot;test&quot;, example(s), &quot;demo&quot;.</p> <h3>resources (Module::Install::Metadata)</h3>
<pre>  resources
    license     =&gt; &quot;http://dev.perl.org/licenses&quot;,
    homepage    =&gt; &quot;http://yourproject.host.org&quot;,
    bugtracker  =&gt; &quot;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Foo-Bar&quot;,
    repository  =&gt; &quot;http://yourhost.com/myscm&quot;,
    MailingList =&gt; &quot;http://yourhost.com/listinfo/foo-bar&quot;;
</pre>
<p><b>resources</b> command takes a hash that contains various URLs for the related resources. Keys in lower-case are reserved. These resources are written in the &quot;META.yml&quot;.</p> <h3>homepage, bugtracker, repository (Module::Install::Metadata)</h3>
<pre>  homepage   'http://example.com';
  bugtracker 'http://rt.cpan.org';
  repository 'http://github.com/foo/bar';
</pre>
<p><b>homepage</b>, <b>bugtracker</b>, and &quot;repository&quot; commands take a URL for the corresponding resource.</p> <h2>COMMANDS TO BUNDLE DISTRIBUTIONS</h2>
<p>There are several commands to bundle modules/distributions in your distribution, but they are still broken in general. Don't use them for now.</p> <h2>COMMANDS FOR XS SUPPORT</h2> <h3>libs (Module::Install::Makefile), cc_lib_paths, cc_lib_links (Module::Install::Compiler)</h3>
<pre>  libs '-lz';
  libs [qw/-lz -Llibs/];
  cc_lib_paths 'libs';
  cc_lib_links qw/z iconv/;
</pre>
<p><b>libs</b> command takes a string, or an array reference of strings to be passed to ExtUtils::MakeMaker as a &quot;LIBS&quot; attribute. <b>cc_lib_paths</b> and <b>cc_lib_links</b> are its alternatives, both of which take an array of strings. &quot;cc_lib_paths&quot; is for upper-cased &quot;-L&quot; (directories), and &quot;cc_lib_links&quot; is for lower-cased &quot;-l&quot; (libraries).</p> <h3>inc (Module::Install::Makefile), cc_inc_paths (Module::Install::Compiler)</h3>
<pre>  inc '-I. -Iinclude';
  cc_inc_paths qw/. include/;
</pre>
<p><b>inc</b> command takes a string to be passed to ExtUtils::MakeMaker as an &quot;INC&quot; attribute. <b>cc_inc_paths</b> is its alternative, and takes an array of directories.</p> <h3>cc_optimize_flags (Module::Install::Compiler)</h3>
<pre>  cc_optimize_flags '-O2';
</pre>
<p><b>cc_optimize_flags</b> takes a string to be passed to ExtUtils::MakeMaker as an &quot;OPTIMIZE&quot; attribute.</p> <h3>ppport (Module::Install::Compiler)</h3>
<pre>  ppport;
</pre>
<p><b>ppport</b> command is used to bundle &quot;ppport.h&quot; to a distribution.</p> <h3>requires_external_cc (Module::Install::External)</h3>
<pre>  requires_external_cc;
</pre>
<p><b>requires_external_cc</b> command checks if the user has a working compiler listed in the Config, and exits the &quot;Makefile.PL&quot; if none is found.</p> <h3>can_cc (Module::Install::Can)</h3>
<pre>  exit 0 unless can_cc;
</pre>
<p><b>can_cc</b> command tells if the use has a working compiler or not.</p> <h2>COMMANDS FOR CLEANUP</h2> <h3>clean_files, realclean_files (Module::Install::Makefile)</h3>
<pre>  clean_files '*.o Foo-*';
  realclean_files '*.o Foo-*';
</pre>
<p><b>clean_files</b> command takes a string or an array of strings, concatenates them with spaces, and passes the result to ExtUtils::MakeMaker as a &quot;clean&quot; attribute. <b>realclean_files</b> does the same for a &quot;realclean&quot; attribute.</p> <h2>UTILITY COMMANDS</h2> <h3>can_use (Module::Install::Can)</h3>
<pre>  if (can_use('Some::Module', '0.05')) {
    Some::Module::do_something();
  }
</pre>
<p><b>can_use</b> command takes a module name, and optionally a version, and checks if the module (with the version if appropriate) is installed or not.</p> <h3>can_run (Module::Install::Can)</h3>
<pre>  if (can_run('svn')) {
    # do something with the C&lt;svn&gt; binary
  }
</pre>
<p><b>can_run</b> command takes a executable path, and checks if the executable is available or not.</p> <h3>requires_external_bin (Module::Install::External)</h3>
<pre>  requires_external_bin 'svn';
</pre>
<p><b>requires_external_bin</b> command takes a executable path, and exits the &quot;Makefile.PL&quot; if none is available.</p> <h2>AUTHOR</h2>
<p>Kenichi Ishigaki &lt;ishigaki@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Kenichi Ishigaki.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
