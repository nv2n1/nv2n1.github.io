---
title: "local::lib(3)"
name: "local-lib"
section: "3"
letter: "l"
url: "/docs/linux/man/3-local-lib/"
description: "local::lib – create and use a local lib/ for perl modules with PERL5LIB"
---

<p>local::lib – create and use a local lib/ for perl modules with PERL5LIB</p> <h2>SYNOPSIS</h2>
<p>In code -</p><pre><code>  use local::lib; # sets up a local lib at ~/perl5
  use local::lib '~/foo'; # same, but ~/foo
  # Or...
  use FindBin;
  use local::lib "$FindBin::Bin/../support";  # app-local support library</code></pre><p>From the shell -</p><pre><code>  # Install LWP and its missing dependencies to the '~/perl5' directory
  perl -MCPAN -Mlocal::lib -e 'CPAN::install(LWP)'
  # Just print out useful shell commands
  $ perl -Mlocal::lib
  PERL_MB_OPT='--install_base /home/username/perl5'; export PERL_MB_OPT;
  PERL_MM_OPT='INSTALL_BASE=/home/username/perl5'; export PERL_MM_OPT;
  PERL5LIB="/home/username/perl5/lib/perl5"; export PERL5LIB;
  PATH="/home/username/perl5/bin:$PATH"; export PATH;
  PERL_LOCAL_LIB_ROOT="/home/usename/perl5:$PERL_LOCAL_LIB_ROOT"; export PERL_LOCAL_LIB_ROOT;</code></pre><p>From a .bash_profile or .bashrc file -</p><pre><code>  eval "$(perl -I$HOME/perl5/lib/perl5 -Mlocal::lib)"</code></pre><h3>The bootstrapping technique</h3><p>A typical way to install local::lib is using what is known as the "bootstrapping" technique. You would do this if your system administrator hasn't already installed local::lib. In this case, you'll need to install local::lib in your home directory.</p><p>Even if you do have administrative privileges, you will still want to set up your environment variables, as discussed in step 4. Without this, you would still install the modules into the system CPAN installation and also your Perl scripts will not use the lib/ path you bootstrapped with local::lib.</p><p>By default local::lib installs itself and the CPAN modules into ~/perl5.</p><p>Windows users must also see "Differences when using this module under Win32".</p><dl> 
<dt>1.</dt> 
<dd>Download and unpack the local::lib tarball from CPAN (search for &quot;Download&quot; on the CPAN page about local::lib). Do this as an ordinary user, not as root or administrator. Unpack the file in your home directory or in any other convenient location.</dd> 
<dt>2.</dt> 
<dd>Run this:  <pre>  perl Makefile.PL --bootstrap
    </pre> <p>If the system asks you whether it should automatically configure as much as possible, you would typically answer yes.</p> </dd> 
<dt>3.</dt> 
<dd>Run this: (local::lib assumes you have make installed on your system)  <pre>  make test &amp;&amp; make install
    </pre> </dd> 
<dt>4.</dt> 
<dd>Now we need to setup the appropriate environment variables, so that Perl starts using our newly generated lib/ directory. If you are using bash or any other Bourne shells, you can add this to your shell startup script this way:  <pre>  echo 'eval &quot;$(perl -I$HOME/perl5/lib/perl5 -Mlocal::lib)&quot;' &gt;&gt;~/.bashrc
    </pre> <p>If you are using C shell, you can do this as follows:</p>  <pre>  % echo $SHELL
  /bin/csh
  $ echo 'eval `perl -I$HOME/perl5/lib/perl5 -Mlocal::lib`' &gt;&gt; ~/.cshrc
    </pre> <p>After writing your shell configuration file, be sure to re-read it to get the changed settings into your current shell's environment. Bourne shells use &quot;. ~/.bashrc&quot; for this, whereas C shells use &quot;source ~/.cshrc&quot;.</p> </dd>
</dl><p>Bootstrapping into an alternate directory</p><p>In order to install local::lib into a directory other than the default, you need to specify the name of the directory when you call bootstrap. Then, when setting up the environment variables, both perl and local::lib must be told the location of the bootstrap directory. The setup process would look as follows:</p><pre><code>  perl Makefile.PL --bootstrap=~/foo
  make test &amp;&amp; make install
  echo 'eval "$(perl -I$HOME/foo/lib/perl5 -Mlocal::lib=$HOME/foo)"' &gt;&gt;~/.bashrc
  . ~/.bashrc</code></pre><p>Other bootstrapping options</p><p>If you're on a slower machine, or are operating under draconian disk space limitations, you can disable the automatic generation of manpages from POD when installing modules by using the "--no-manpages" argument when bootstrapping:</p><pre><code>  perl Makefile.PL --bootstrap --no-manpages</code></pre><p>To avoid doing several bootstrap for several Perl module environments on the same account, for example if you use it for several different deployed applications independently, you can use one bootstrapped local::lib installation to install modules in different directories directly this way:</p><pre><code>  cd ~/mydir1
  perl -Mlocal::lib=./
  eval $(perl -Mlocal::lib=./)  ### To set the environment for this shell alone
  printenv                      ### You will see that ~/mydir1 is in the PERL5LIB
  perl -MCPAN -e install ...    ### whatever modules you want
  cd ../mydir2
  ... REPEAT ...</code></pre><p>If you use .bashrc to activate a local::lib automatically, the local::lib will be re-enabled in any sub-shells used, overriding adjustments you may have made in the parent shell. To avoid this, you can initialize the local::lib in .bash_profile rather than .bashrc, or protect the local::lib invocation with a $SHLVL check:</p><pre><code>  [ $SHLVL -eq 1 ] &amp;&amp; eval "$(perl -I$HOME/perl5/lib/perl5 -Mlocal::lib)"</code></pre><p>If you are working with several "local::lib" environments, you may want to remove some of them from the current environment without disturbing the others. You can deactivate one environment like this (using bourne sh):</p><pre><code>  eval $(perl -Mlocal::lib=--deactivate,~/path)</code></pre><p>which will generate and run the commands needed to remove "~/path" from your various search paths. Whichever environment was activated most recently will remain the target for module installations. That is, if you activate "~/path_A" and then you activate "~/path_B", new modules you install will go in "~/path_B". If you deactivate "~/path_B" then modules will be installed into "~/pathA" -- but if you deactivate "~/path_A" then they will still be installed in "~/pathB" because pathB was activated later.</p><p>You can also ask "local::lib" to clean itself completely out of the current shell's environment with the "--deactivate-all" option. For multiple environments for multiple apps you may need to include a modified version of the "use FindBin" instructions in the "In code" sample above. If you did something like the above, you have a set of Perl modules at "~/mydir1/lib". If you have a script at "~/mydir1/scripts/myscript.pl", you need to tell it where to find the modules you installed for it at "~/mydir1/lib".</p><p>In "~/mydir1/scripts/myscript.pl":</p><pre><code>  use strict;
  use warnings;
  use local::lib "$FindBin::Bin/..";  ### points to ~/mydir1 and local::lib finds lib
  use lib "$FindBin::Bin/../lib";     ### points to ~/mydir1/lib</code></pre><p>Put this before any BEGIN { ... } blocks that require the modules you installed.</p><h3>Differences when using this module under Win32</h3><p>To set up the proper environment variables for your current session of "CMD.exe", you can use this:</p><pre><code>  C:\&gt;perl -Mlocal::lib
  set PERL_MB_OPT=--install_base C:\DOCUME~1\ADMINI~1\perl5
  set PERL_MM_OPT=INSTALL_BASE=C:\DOCUME~1\ADMINI~1\perl5
  set PERL5LIB=C:\DOCUME~1\ADMINI~1\perl5\lib\perl5
  set PATH=C:\DOCUME~1\ADMINI~1\perl5\bin;%PATH%
  ### To set the environment for this shell alone
  C:\&gt;perl -Mlocal::lib &gt; %TEMP%\tmp.bat &amp;&amp; %TEMP%\tmp.bat &amp;&amp; del %TEMP%\tmp.bat
  ### instead of $(perl -Mlocal::lib=./)</code></pre><p>If you want the environment entries to persist, you'll need to add them to the Control Panel's System applet yourself or use App::local::lib::Win32Helper.</p><p>The "~" is translated to the user's profile directory (the directory named for the user under "Documents and Settings" (Windows XP or earlier) or "Users" (Windows Vista or later)) unless $ENV{HOME} exists. After that, the home directory is translated to a short name (which means the directory must exist) and the subdirectories are created.</p><p>PowerShell</p><p>local::lib also supports PowerShell, and can be used with the "Invoke-Expression" cmdlet.</p><pre><code>  Invoke-Expression "$(perl -Mlocal::lib)"</code></pre><h2>RATIONALE</h2>
<p>The version of a Perl package on your machine is not always the version you need. Obviously, the best thing to do would be to update to the version you need. However, you might be in a situation where you're prevented from doing this. Perhaps you don't have system administrator privileges; or perhaps you are using a package management system such as Debian, and nobody has yet gotten around to packaging up the version you need.</p>
<p>local::lib solves this problem by allowing you to create your own directory of Perl packages downloaded from CPAN (in a multi-user system, this would typically be within your own home directory). The existing system Perl installation is not affected; you simply invoke Perl with special options so that Perl uses the packages in your own local package directory rather than the system packages. local::lib arranges things so that your locally installed version of the Perl packages takes precedence over the system installation.</p>
<p>If you are using a package management system (such as Debian), you don't need to worry about Debian and CPAN stepping on each other's toes. Your local version of the packages will be written to an entirely separate directory from those installed by Debian.</p> <h2>DESCRIPTION</h2>
<p>This module provides a quick, convenient way of bootstrapping a user-local Perl module library located within the user's home directory. It also constructs and prints out for the user the list of environment variables using the syntax appropriate for the user's current shell (as specified by the &quot;SHELL&quot; environment variable), suitable for directly adding to one's shell configuration file.</p>
<p>More generally, local::lib allows for the bootstrapping and usage of a directory containing Perl modules outside of Perl's @INC. This makes it easier to ship an application with an app-specific copy of a Perl module, or collection of modules. Useful in cases like when an upstream maintainer hasn't applied a patch to a module of theirs that you need for your application.</p>
<p>On import, local::lib sets the following environment variables to appropriate values:</p>
<dl> 
<dt>PERL_MB_OPT</dt> 
 
<dt>PERL_MM_OPT</dt> 
 
<dt>PERL5LIB</dt> 
 
<dt>PATH</dt> 
 
<dt>PERL_LOCAL_LIB_ROOT</dt> 

</dl>
<p>When possible, these will be appended to instead of overwritten entirely.</p>
<p>These values are then available for reference by any code after import.</p> <h2>CREATING A SELF-CONTAINED SET OF MODULES</h2>
<p>See lib::core::only for one way to do this - but note that there are a number of caveats, and the best approach is always to perform a build against a clean perl (i.e. site and vendor as close to empty as possible).</p> <h2>IMPORT OPTIONS</h2>
<p>Options are values that can be passed to the &quot;local::lib&quot; import besides the directory to use. They are specified as &quot;use local::lib '--option'[, path];&quot; or &quot;perl -Mlocal::lib=--option[,path]&quot;.</p> <h3>--deactivate</h3>
<p>Remove the chosen path (or the default path) from the module search paths if it was added by &quot;local::lib&quot;, instead of adding it.</p> <h3>--deactivate-all</h3>
<p>Remove all directories that were added to search paths by &quot;local::lib&quot; from the search paths.</p> <h3>--quiet</h3>
<p>Don't output any messages about directories being created.</p> <h3>--always</h3>
<p>Always add directories to environment variables, ignoring if they are already included.</p> <h3>--shelltype</h3>
<p>Specify the shell type to use for output. By default, the shell will be detected based on the environment. Should be one of: &quot;bourne&quot;, &quot;csh&quot;, &quot;cmd&quot;, or &quot;powershell&quot;.</p> <h3>--no-create</h3>
<p>Prevents &quot;local::lib&quot; from creating directories when activating dirs. This is likely to cause issues on Win32 systems.</p> <h2>CLASS METHODS</h2> <h3>ensure_dir_structure_for</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: None</dt> 

</dl>
<p>Attempts to create a local::lib directory, including subdirectories and all required parent directories. Throws an exception on failure.</p> <h3>print_environment_vars_for</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: None</dt> 

</dl>
<p>Prints to standard output the variables listed above, properly set to use the given path as the base directory.</p> <h3>build_environment_vars_for</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: %environment_vars</dt> 

</dl>
<p>Returns a hash with the variables listed above, properly set to use the given path as the base directory.</p> <h3>setup_env_hash_for</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: None</dt> 

</dl>
<p>Constructs the %ENV keys for the given path, by calling &quot;build_environment_vars_for&quot;.</p> <h3>active_paths</h3>
<dl> 
<dt>Arguments: None</dt> 
 
<dt>Return value: @paths</dt> 

</dl>
<p>Returns a list of active &quot;local::lib&quot; paths, according to the &quot;PERL_LOCAL_LIB_ROOT&quot; environment variable and verified against what is really in @INC.</p> <h3>install_base_perl_path</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: $install_base_perl_path</dt> 

</dl>
<p>Returns a path describing where to install the Perl modules for this local library installation. Appends the directories &quot;lib&quot; and &quot;perl5&quot; to the given path.</p> <h3>lib_paths_for</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: @lib_paths</dt> 

</dl>
<p>Returns the list of paths perl will search for libraries, given a base path. This includes the base path itself, the architecture specific subdirectory, and perl version specific subdirectories. These paths may not all exist.</p> <h3>install_base_bin_path</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: $install_base_bin_path</dt> 

</dl>
<p>Returns a path describing where to install the executable programs for this local library installation. Appends the directory &quot;bin&quot; to the given path.</p> <h3>installer_options_for</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: %installer_env_vars</dt> 

</dl>
<p>Returns a hash of environment variables that should be set to cause installation into the given path.</p> <h3>resolve_empty_path</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: $base_path</dt> 

</dl>
<p>Builds and returns the base path into which to set up the local module installation. Defaults to &quot;~/perl5&quot;.</p> <h3>resolve_home_path</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: $home_path</dt> 

</dl>
<p>Attempts to find the user's home directory. If no definite answer is available, throws an exception.</p> <h3>resolve_relative_path</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: $absolute_path</dt> 

</dl>
<p>Translates the given path into an absolute path.</p> <h3>resolve_path</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: $absolute_path</dt> 

</dl>
<p>Calls the following in a pipeline, passing the result from the previous to the next, in an attempt to find where to configure the environment for a local library installation: &quot;resolve_empty_path&quot;, &quot;resolve_home_path&quot;, &quot;resolve_relative_path&quot;. Passes the given path argument to &quot;resolve_empty_path&quot; which then returns a result that is passed to &quot;resolve_home_path&quot;, which then has its result passed to &quot;resolve_relative_path&quot;. The result of this final call is returned from &quot;resolve_path&quot;.</p> <h2>OBJECT INTERFACE</h2> <h3>new</h3>
<dl> 
<dt>Arguments: %attributes</dt> 
 
<dt>Return value: $local_lib</dt> 

</dl>
<p>Constructs a new &quot;local::lib&quot; object, representing the current state of @INC and the relevant environment variables.</p> <h2>ATTRIBUTES</h2> <h3>roots</h3>
<p>An arrayref representing active &quot;local::lib&quot; directories.</p> <h3>inc</h3>
<p>An arrayref representing @INC.</p> <h3>libs</h3>
<p>An arrayref representing the PERL5LIB environment variable.</p> <h3>bins</h3>
<p>An arrayref representing the PATH environment variable.</p> <h3>extra</h3>
<p>A hashref of extra environment variables (e.g. &quot;PERL_MM_OPT&quot; and &quot;PERL_MB_OPT&quot;)</p> <h3>no_create</h3>
<p>If set, &quot;local::lib&quot; will not try to create directories when activating them.</p> <h2>OBJECT METHODS</h2> <h3>clone</h3>
<dl> 
<dt>Arguments: %attributes</dt> 
 
<dt>Return value: $local_lib</dt> 

</dl>
<p>Constructs a new &quot;local::lib&quot; object based on the existing one, overriding the specified attributes.</p> <h3>activate</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: $new_local_lib</dt> 

</dl>
<p>Constructs a new instance with the specified path active.</p> <h3>deactivate</h3>
<dl> 
<dt>Arguments: $path</dt> 
 
<dt>Return value: $new_local_lib</dt> 

</dl>
<p>Constructs a new instance with the specified path deactivated.</p> <h3>deactivate_all</h3>
<dl> 
<dt>Arguments: None</dt> 
 
<dt>Return value: $new_local_lib</dt> 

</dl>
<p>Constructs a new instance with all &quot;local::lib&quot; directories deactivated.</p> <h3>environment_vars_string</h3>
<dl> 
<dt>Arguments: [ $shelltype ]</dt> 
 
<dt>Return value: $shell_env_string</dt> 

</dl>
<p>Returns a string to set up the &quot;local::lib&quot;, meant to be run by a shell.</p> <h3>build_environment_vars</h3>
<dl> 
<dt>Arguments: None</dt> 
 
<dt>Return value: %environment_vars</dt> 

</dl>
<p>Returns a hash with the variables listed above, properly set to use the given path as the base directory.</p> <h3>setup_env_hash</h3>
<dl> 
<dt>Arguments: None</dt> 
 
<dt>Return value: None</dt> 

</dl>
<p>Constructs the %ENV keys for the given path, by calling &quot;build_environment_vars&quot;.</p> <h3>setup_local_lib</h3>
<p>Constructs the %ENV hash using &quot;setup_env_hash&quot;, and set up @INC.</p> <h2>A WARNING ABOUT UNINST=1</h2>
<p>Be careful about using local::lib in combination with &quot;make install UNINST=1&quot;. The idea of this feature is that will uninstall an old version of a module before installing a new one. However it lacks a safety check that the old version and the new version will go in the same directory. Used in combination with local::lib, you can potentially delete a globally accessible version of a module while installing the new version in a local place. Only combine &quot;make install UNINST=1&quot; and local::lib if you understand these possible consequences.</p> <h2>LIMITATIONS</h2>
<ul> <li>Directory names with spaces in them are not well supported by the perl toolchain and the programs it uses. Pure-perl distributions should support spaces, but problems are more likely with dists that require compilation. A workaround you can do is moving your local::lib to a directory with spaces <b>after</b> you installed all modules inside your local::lib bootstrap. But be aware that you can't update or install CPAN modules after the move.</li> <li>Rather basic shell detection. Right now anything with csh in its name is assumed to be a C shell or something compatible, and everything else is assumed to be Bourne, except on Win32 systems. If the &quot;SHELL&quot; environment variable is not set, a Bourne-compatible shell is assumed.</li> <li>Kills any existing PERL_MM_OPT or PERL_MB_OPT.</li> <li>Should probably auto-fixup CPAN config if not already done.</li> <li>On VMS and MacOS Classic (pre-OS X), local::lib loads File::Spec. This means any File::Spec version installed in the local::lib will be ignored by scripts using local::lib. A workaround for this is using &quot;use lib &quot;$local_lib/lib/perl5&quot;;&quot; instead of using &quot;local::lib&quot; directly.</li> <li>Conflicts with ExtUtils::MakeMaker's &quot;PREFIX&quot; option. &quot;local::lib&quot; uses the &quot;INSTALL_BASE&quot; option, as it has more predictable and sane behavior. If something attempts to use the &quot;PREFIX&quot; option when running a <i>Makefile.PL</i>, ExtUtils::MakeMaker will refuse to run, as the two options conflict. This can be worked around by temporarily unsetting the &quot;PERL_MM_OPT&quot; environment variable.</li> <li>Conflicts with Module::Build's &quot;--prefix&quot; option. Similar to the previous limitation, but any &quot;--prefix&quot; option specified will be ignored. This can be worked around by temporarily unsetting the &quot;PERL_MB_OPT&quot; environment variable.</li>
</ul>
<p>Patches very much welcome for any of the above.</p>
<dl> 
<dt>•</dt> 
<dd>On Win32 systems, does not have a way to write the created environment variables to the registry, so that they can persist through a reboot.</dd>
</dl> <h2>TROUBLESHOOTING</h2>
<p>If you've configured local::lib to install CPAN modules somewhere in to your home directory, and at some point later you try to install a module with &quot;cpan -i Foo::Bar&quot;, but it fails with an error like: &quot;Warning: You do not have permissions to install into /usr/lib64/perl5/site_perl/5.8.8/x86_64-linux at /usr/lib64/perl5/5.8.8/Foo/Bar.pm&quot; and buried within the install log is an error saying &quot;'INSTALL_BASE' is not a known MakeMaker parameter name&quot;, then you've somehow lost your updated ExtUtils::MakeMaker module.</p>
<p>To remedy this situation, rerun the bootstrapping procedure documented above.</p>
<p>Then, run &quot;rm -r ~/.cpan/build/Foo-Bar*&quot;</p>
<p>Finally, re-run &quot;cpan -i Foo::Bar&quot; and it should install without problems.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SHELL</dt> 
 
<dt>COMSPEC</dt> 
<dd>local::lib looks at the user's &quot;SHELL&quot; environment variable when printing out commands to add to the shell configuration file. <p>On Win32 systems, &quot;COMSPEC&quot; is also examined.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Perl Advent article, 2011 &lt;http://perladvent.org/2011/2011-12-01.html&gt;</dd>
</dl> <h2>SUPPORT</h2>
<p>IRC:</p>

<pre>    Join #toolchain on irc.perl.org.
</pre> <h2>AUTHOR</h2>
<p>Matt S Trout &lt;mst@shadowcat.co.uk&gt; http://www.shadowcat.co.uk/</p>
<p>auto_install fixes kindly sponsored by http://www.takkle.com/</p> <h2>CONTRIBUTORS</h2>
<p>Patches to correctly output commands for csh style shells, as well as some documentation additions, contributed by Christopher Nehren &lt;apeiron@cpan.org&gt;.</p>
<p>Doc patches for a custom local::lib directory, more cleanups in the english documentation and a german documentation contributed by Torsten Raudssus &lt;torsten@raudssus.de&gt;.</p>
<p>Hans Dieter Pearcey &lt;hdp@cpan.org&gt; sent in some additional tests for ensuring things will install properly, submitted a fix for the bug causing problems with writing Makefiles during bootstrapping, contributed an example program, and submitted yet another fix to ensure that local::lib can install and bootstrap properly. Many, many thanks!</p>
<p>pattern of Freenode IRC contributed the beginnings of the Troubleshooting section. Many thanks!</p>
<p>Patch to add Win32 support contributed by Curtis Jewell &lt;csjewell@cpan.org&gt;.</p>
<p>Warnings for missing PATH/PERL5LIB (as when not running interactively) silenced by a patch from Marco Emilio Poleggi.</p>
<p>Mark Stosberg &lt;mark@summersault.com&gt; provided the code for the now deleted '--self-contained' option.</p>
<p>Documentation patches to make win32 usage clearer by David Mertens &lt;dcmertens.perl@gmail.com&gt; (run4flat).</p>
<p>Brazilian portuguese translation and minor doc patches contributed by Breno G. de Oliveira &lt;garu@cpan.org&gt;.</p>
<p>Improvements to stacking multiple local::lib dirs and removing them from the environment later on contributed by Andrew Rodland &lt;arodland@cpan.org&gt;.</p>
<p>Patch for Carp version mismatch contributed by Hakim Cassimally &lt;osfameron@cpan.org&gt;.</p>
<p>Rewrite of internals and numerous bug fixes and added features contributed by Graham Knop &lt;haarg@haarg.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007 - 2013 the local::lib &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
