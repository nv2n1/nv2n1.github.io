---
title: "Module::Build::Cookbook(3)"
name: "module-build-cookbook"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build-cookbook/"
description: "Module::Build::Cookbook – Examples of Module::Build Usage"
---

<p>Module::Build::Cookbook – Examples of Module::Build Usage</p> <h2>DESCRIPTION</h2>
<p>&quot;Module::Build&quot; isn't conceptually very complicated, but examples are always helpful. The following recipes should help developers and/or installers put together the pieces from the other parts of the documentation.</p> <h2>BASIC RECIPES</h2> <h3>Installing modules that use Module::Build</h3>
<p>In most cases, you can just issue the following commands:</p>

<pre>  perl Build.PL
  ./Build
  ./Build test
  ./Build install
</pre>
<p>There's nothing complicated here - first you're running a script called <i>Build.PL</i>, then you're running a (newly-generated) script called <i>Build</i> and passing it various arguments.</p>
<p>The exact commands may vary a bit depending on how you invoke perl scripts on your system. For instance, if you have multiple versions of perl installed, you can install to one particular perl's library directories like so:</p>

<pre>  /usr/bin/perl5.8.1 Build.PL
  ./Build
  ./Build test
  ./Build install
</pre>
<p>If you're on Windows where the current directory is always searched first for scripts, you'll probably do something like this:</p>

<pre>  perl Build.PL
  Build
  Build test
  Build install
</pre>
<p>On the old Mac OS (version 9 or lower) using MacPerl, you can double-click on the <i>Build.PL</i> script to create the <i>Build</i> script, then double-click on the <i>Build</i> script to run its &quot;build&quot;, &quot;test&quot;, and &quot;install&quot; actions.</p>
<p>The <i>Build</i> script knows what perl was used to run <i>Build.PL</i>, so you don't need to re-invoke the <i>Build</i> script with the complete perl path each time. If you invoke it with the <i>wrong</i> perl path, you'll get a warning or a fatal error.</p> <h3>Modifying Config.pm values</h3>
<p>&quot;Module::Build&quot; relies heavily on various values from perl's &quot;Config.pm&quot; to do its work. For example, default installation paths are given by &quot;installsitelib&quot; and &quot;installvendorman3dir&quot; and friends, C linker &amp; compiler settings are given by &quot;ld&quot;, &quot;lddlflags&quot;, &quot;cc&quot;, &quot;ccflags&quot;, and so on. <i>If you're pretty sure</i> <i>you know what you're doing</i>, you can tell &quot;Module::Build&quot; to pretend there are different values in <i>Config.pm</i> than what's really there, by passing arguments for the &quot;--config&quot; parameter on the command line:</p>

<pre>  perl Build.PL --config cc=gcc --config ld=gcc
</pre>
<p>Inside the &quot;Build.PL&quot; script the same thing can be accomplished by passing values for the &quot;config&quot; parameter to new():</p>

<pre> my $build = Module::Build-&gt;new
   (
    ...
    config =&gt; { cc =&gt; 'gcc', ld =&gt; 'gcc' },
    ...
   );
</pre>
<p>In custom build code, the same thing can be accomplished by calling the &quot;config&quot; in Module::Build method:</p>

<pre> $build-&gt;config( cc =&gt; 'gcc' );     # Set
 $build-&gt;config( ld =&gt; 'gcc' );     # Set
 ...
 my $linker = $build-&gt;config('ld'); # Get
</pre> <h3>Installing modules using the programmatic interface</h3>
<p>If you need to build, test, and/or install modules from within some other perl code (as opposed to having the user type installation commands at the shell), you can use the programmatic interface. Create a Module::Build object (or an object of a custom Module::Build subclass) and then invoke its dispatch() method to run various actions.</p>

<pre>  my $build = Module::Build-&gt;new
    (
     module_name =&gt; 'Foo::Bar',
     license     =&gt; 'perl',
     requires    =&gt; { 'Some::Module'   =&gt; '1.23' },
    );
  $build-&gt;dispatch('build');
  $build-&gt;dispatch('test', verbose =&gt; 1);
  $build-&gt;dispatch('install');
</pre>
<p>The first argument to dispatch() is the name of the action, and any following arguments are named parameters.</p>
<p>This is the interface we use to test Module::Build itself in the regression tests.</p> <h3>Installing to a temporary directory</h3>
<p>To create packages for package managers like RedHat's &quot;rpm&quot; or Debian's &quot;deb&quot;, you may need to install to a temporary directory first and then create the package from that temporary installation. To do this, specify the &quot;destdir&quot; parameter to the &quot;install&quot; action:</p>

<pre>  ./Build install --destdir /tmp/my-package-1.003
</pre>
<p>This essentially just prepends all the installation paths with the <i>/tmp/my-package-1.003</i> directory.</p> <h3>Installing to a non-standard directory</h3>
<p>To install to a non-standard directory (for example, if you don't have permission to install in the system-wide directories), you can use the &quot;install_base&quot; or &quot;prefix&quot; parameters:</p>

<pre>  ./Build install --install_base /foo/bar
</pre>
<p>See &quot;INSTALL PATHS&quot; in Module::Build for a much more complete discussion of how installation paths are determined.</p> <h3>Installing in the same location as ExtUtils::MakeMaker</h3>
<p>With the introduction of &quot;--prefix&quot; in Module::Build 0.28 and &quot;INSTALL_BASE&quot; in &quot;ExtUtils::MakeMaker&quot; 6.31 its easy to get them both to install to the same locations.</p>
<p>First, ensure you have at least version 0.28 of Module::Build installed and 6.31 of &quot;ExtUtils::MakeMaker&quot;. Prior versions have differing (and in some cases quite strange) installation behaviors.</p>
<p>The following installation flags are equivalent between &quot;ExtUtils::MakeMaker&quot; and &quot;Module::Build&quot;.</p>

<pre>    MakeMaker             Module::Build
    PREFIX=...            --prefix ...
    INSTALL_BASE=...      --install_base ...
    DESTDIR=...           --destdir ...
    LIB=...               --install_path lib=...
    INSTALLDIRS=...       --installdirs ...
    INSTALLDIRS=perl      --installdirs core
    UNINST=...            --uninst ...
    INC=...               --extra_compiler_flags ...
    POLLUTE=1             --extra_compiler_flags -DPERL_POLLUTE
</pre>
<p>For example, if you are currently installing &quot;MakeMaker&quot; modules with this command:</p>

<pre>    perl Makefile.PL PREFIX=~
    make test
    make install UNINST=1
</pre>
<p>You can install into the same location with Module::Build using this:</p>

<pre>    perl Build.PL --prefix ~
    ./Build test
    ./Build install --uninst 1
</pre>
<p><i>&quot;prefix&quot;</i><i> vs </i><i>&quot;install_base&quot;</i><i></i></p>
<p>The behavior of &quot;prefix&quot; is complicated and depends on how your Perl is configured. The resulting installation locations will vary from machine to machine and even different installations of Perl on the same machine. Because of this, it's difficult to document where &quot;prefix&quot; will place your modules.</p>
<p>In contrast, &quot;install_base&quot; has predictable, easy to explain installation locations. Now that &quot;Module::Build&quot; and &quot;MakeMaker&quot; both have &quot;install_base&quot; there is little reason to use &quot;prefix&quot; other than to preserve your existing installation locations. If you are starting a fresh Perl installation we encourage you to use &quot;install_base&quot;. If you have an existing installation installed via &quot;prefix&quot;, consider moving it to an installation structure matching &quot;install_base&quot; and using that instead.</p> <h3>Running a single test file</h3>
<p>&quot;Module::Build&quot; supports running a single test, which enables you to track down errors more quickly. Use the following format:</p>

<pre>  ./Build test --test_files t/mytest.t
</pre>
<p>In addition, you may want to run the test in verbose mode to get more informative output:</p>

<pre>  ./Build test --test_files t/mytest.t --verbose 1
</pre>
<p>I run this so frequently that I define the following shell alias:</p>

<pre>  alias t './Build test --verbose 1 --test_files'
</pre>
<p>So then I can just execute &quot;t t/mytest.t&quot; to run a single test.</p> <h2>ADVANCED RECIPES</h2> <h3>Making a CPAN.pm-compatible distribution</h3>
<p>New versions of CPAN.pm understand how to use a <i>Build.PL</i> script, but old versions don't. If authors want to help users who have old versions, some form of <i>Makefile.PL</i> should be supplied. The easiest way to accomplish this is to use the &quot;create_makefile_pl&quot; parameter to &quot;Module::Build-&gt;new()&quot; in the &quot;Build.PL&quot; script, which can create various flavors of <i>Makefile.PL</i> during the &quot;dist&quot; action.</p>
<p>As a best practice, we recommend using the &quot;traditional&quot; style of <i>Makefile.PL</i> unless your distribution has needs that can't be accomplished that way.</p>
<p>The &quot;Module::Build::Compat&quot; module, which is part of &quot;Module::Build&quot;'s distribution, is responsible for creating these <i>Makefile.PL</i>s. Please see Module::Build::Compat for the details.</p> <h3>Changing the order of the build process</h3>
<p>The &quot;build_elements&quot; property specifies the steps &quot;Module::Build&quot; will take when building a distribution. To change the build order, change the order of the entries in that property:</p>

<pre>  # Process pod files first
  my @e = @{$build-&gt;build_elements};
  my ($i) = grep {$e[$_] eq 'pod'} 0..$#e;
  unshift @e, splice @e, $i, 1;
</pre>
<p>Currently, &quot;build_elements&quot; has the following default value:</p>

<pre>  [qw( PL support pm xs pod script )]
</pre>
<p>Do take care when altering this property, since there may be non-obvious (and non-documented!) ordering dependencies in the &quot;Module::Build&quot; code.</p> <h3>Adding new file types to the build process</h3>
<p>Sometimes you might have extra types of files that you want to install alongside the standard types like <i>.pm</i> and <i>.pod</i> files. For instance, you might have a <i>Bar.dat</i> file containing some data related to the &quot;Foo::Bar&quot; module and you'd like for it to end up as <i>Foo/Bar.dat</i> somewhere in perl's @INC path so &quot;Foo::Bar&quot; can access it easily at runtime. The following code from a sample &quot;Build.PL&quot; file demonstrates how to accomplish this:</p>

<pre>  use Module::Build;
  my $build = Module::Build-&gt;new
    (
     module_name =&gt; 'Foo::Bar',
     ...other stuff here...
    );
  $build-&gt;add_build_element('dat');
  $build-&gt;create_build_script;
</pre>
<p>This will find all <i>.dat</i> files in the <i>lib/</i> directory, copy them to the <i>blib/lib/</i> directory during the &quot;build&quot; action, and install them during the &quot;install&quot; action.</p>
<p>If your extra files aren't located in the &quot;lib/&quot; directory in your distribution, you can explicitly say where they are, just as you'd do with <i>.pm</i> or <i>.pod</i> files:</p>

<pre>  use Module::Build;
  my $build = new Module::Build
    (
     module_name =&gt; 'Foo::Bar',
     dat_files =&gt; {'some/dir/Bar.dat' =&gt; 'lib/Foo/Bar.dat'},
     ...other stuff here...
    );
  $build-&gt;add_build_element('dat');
  $build-&gt;create_build_script;
</pre>
<p>If your extra files actually need to be created on the user's machine, or if they need some other kind of special processing, you'll probably want to subclass &quot;Module::Build&quot; and create a special method to process them, named &quot;process_${kind}_files()&quot;:</p>

<pre>  use Module::Build;
  my $class = Module::Build-&gt;subclass(code =&gt; &lt;&lt;'EOF');
    sub process_dat_files {
      my $self = shift;
      ... locate and process *.dat files,
      ... and create something in blib/lib/
    }
  EOF
  my $build = $class-&gt;new
    (
     module_name =&gt; 'Foo::Bar',
     ...other stuff here...
    );
  $build-&gt;add_build_element('dat');
  $build-&gt;create_build_script;
</pre>
<p>If your extra files don't go in <i>lib/</i> but in some other place, see &quot;Adding new elements to the install process&quot; for how to actually get them installed.</p>
<p>Please note that these examples use some capabilities of Module::Build that first appeared in version 0.26. Before that it could still be done, but the simple cases took a bit more work.</p> <h3>Adding new elements to the install process</h3>
<p>By default, Module::Build creates seven subdirectories of the <i>blib</i> directory during the build process: <i>lib</i>, <i>arch</i>, <i>bin</i>, <i>script</i>, <i>bindoc</i>, <i>libdoc</i>, and <i>html</i> (some of these may be missing or empty if there's nothing to go in them). Anything copied to these directories during the build will eventually be installed during the &quot;install&quot; action (see &quot;INSTALL PATHS&quot; in Module::Build.</p>
<p>If you need to create a new custom type of installable element, e.g. &quot;conf&quot;, then you need to tell Module::Build where things in <i>blib/conf/</i> should be installed. To do this, use the &quot;install_path&quot; parameter to the new() method:</p>

<pre>  my $build = Module::Build-&gt;new
    (
     ...other stuff here...
     install_path =&gt; { conf =&gt; $installation_path }
    );
</pre>
<p>Or you can call the install_path() method later:</p>

<pre>  $build-&gt;install_path(conf =&gt; $installation_path);
</pre>
<p>The user may also specify the path on the command line:</p>

<pre>  perl Build.PL --install_path conf=/foo/path/etc
</pre>
<p>The important part, though, is that <i>somehow</i> the install path needs to be set, or else nothing in the <i>blib/conf/</i> directory will get installed, and a runtime error during the &quot;install&quot; action will result.</p>
<p>See also &quot;Adding new file types to the build process&quot; for how to create the stuff in <i>blib/conf/</i> in the first place.</p> <h2>EXAMPLES ON CPAN</h2>
<p>Several distributions on CPAN are making good use of various features of Module::Build. They can serve as real-world examples for others.</p> <h3>SVN-Notify-Mirror</h3>
<p>&lt;http://search.cpan.org/~jpeacock/SVN-Notify-Mirror/&gt;</p>
<p>John Peacock, author of the &quot;SVN-Notify-Mirror&quot; distribution, says:</p>
<dl> 
<dt>1. Using &quot;auto_features&quot;, I check to see whether two optional modules are available - SVN::Notify::Config and Net::SSH;</dt> 
 
<dt>2. If the S::N::Config module is loaded, I automatically generate test files for it during Build (using the &quot;PL_files&quot; property).</dt> 
 
<dt>3. If the &quot;ssh_feature&quot; is available, I ask if the user wishes to perform the ssh tests (since it requires a little preliminary setup);</dt> 
 
<dt>4. Only if the user has &quot;ssh_feature&quot; and answers yes to the testing, do I generate a test file.</dt> 
<dd>I'm sure I could not have handled this complexity with EU::MM, but it was very easy to do with M::B.</dd>
</dl> <h3>Modifying an action</h3>
<p>Sometimes you might need an to have an action, say &quot;./Build install&quot;, do something unusual. For instance, you might need to change the ownership of a file or do something else peculiar to your application.</p>
<p>You can subclass &quot;Module::Build&quot; on the fly using the subclass() method and override the methods that perform the actions. You may need to read through &quot;Module::Build::Authoring&quot; and &quot;Module::Build::API&quot; to find the methods you want to override. All &quot;action&quot; methods are implemented by a method called &quot;ACTION_&quot; followed by the action's name, so here's an example of how it would work for the &quot;install&quot; action:</p>

<pre>  # Build.PL
  use Module::Build;
  my $class = Module::Build-&gt;subclass(
      class =&gt; &quot;Module::Build::Custom&quot;,
      code =&gt; &lt;&lt;'SUBCLASS' );
  sub ACTION_install {
      my $self = shift;
      # YOUR CODE HERE
      $self-&gt;SUPER::ACTION_install;
  }
  SUBCLASS
  $class-&gt;new(
      module_name =&gt; 'Your::Module',
      # rest of the usual Module::Build parameters
  )-&gt;create_build_script;
</pre> <h3>Adding an action</h3>
<p>You can add a new &quot;./Build&quot; action simply by writing the method for it in your subclass. Use &quot;depends_on&quot; to declare that another action must have been run before your action.</p>
<p>For example, let's say you wanted to be able to write &quot;./Build commit&quot; to test your code and commit it to Subversion.</p>

<pre>  # Build.PL
  use Module::Build;
  my $class = Module::Build-&gt;subclass(
      class =&gt; &quot;Module::Build::Custom&quot;,
      code =&gt; &lt;&lt;'SUBCLASS' );
  sub ACTION_commit {
      my $self = shift;
      $self-&gt;depends_on(&quot;test&quot;);
      $self-&gt;do_system(qw(svn commit));
  }
  SUBCLASS
</pre> <h3>Bundling Module::Build</h3>
<p>Note: This section probably needs an update as the technology improves (see contrib/bundle.pl in the distribution).</p>
<p>Suppose you want to use some new-ish features of Module::Build, e.g. newer than the version of Module::Build your users are likely to already have installed on their systems. The first thing you should do is set &quot;configure_requires&quot; to your minimum version of Module::Build. See Module::Build::Authoring.</p>
<p>But not every build system honors &quot;configure_requires&quot; yet. Here's how you can ship a copy of Module::Build, but still use a newer installed version to take advantage of any bug fixes and upgrades.</p>
<p>First, install Module::Build into <i>Your-Project/inc/Module-Build</i>. CPAN will not index anything in the <i>inc</i> directory so this copy will not show up in CPAN searches.</p>

<pre>    cd Module-Build
    perl Build.PL --install_base /path/to/Your-Project/inc/Module-Build
    ./Build test
    ./Build install
</pre>
<p>You should now have all the Module::Build .pm files in <i>Your-Project/inc/Module-Build/lib/perl5</i>.</p>
<p>Next, add this to the top of your <i>Build.PL</i>.</p>

<pre>    my $Bundled_MB = 0.30;  # or whatever version it was.
    # Find out what version of Module::Build is installed or fail quietly.
    # This should be cross-platform.
    my $Installed_MB =
        `$^X -e &quot;eval q{require Module::Build; print Module::Build-&gt;VERSION} or exit 1&quot;`;
    # some operating systems put a newline at the end of every print.
    chomp $Installed_MB;
    $Installed_MB = 0 if $?;
    # Use our bundled copy of Module::Build if it's newer than the installed.
    unshift @INC, &quot;inc/Module-Build/lib/perl5&quot; if $Bundled_MB &gt; $Installed_MB;
    require Module::Build;
</pre>
<p>And write the rest of your <i>Build.PL</i> normally. Module::Build will remember your change to @INC and use it when you run <i>./Build</i>.</p>
<p>In the future, we hope to provide a more automated solution for this scenario; see &quot;inc/latest.pm&quot; in the Module::Build distribution for one indication of the direction we're moving.</p> <h2>AUTHOR</h2>
<p>Ken Williams &lt;kwilliams@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2008 Ken Williams. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Module::Build(3), Module::Build::Authoring(3), Module::Build::API(3)</p>
