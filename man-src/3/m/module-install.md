---
title: "Module::Install(3)"
name: "module-install"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install/"
description: "Module::Install – Standalone, extensible Perl module installer"
---

<p>Module::Install – Standalone, extensible Perl module installer</p> <h2>SYNOPSIS</h2>
<pre><code>In your Makefile.PL: (Recommended Usage)
  use inc::Module::Install;
  # Define metadata
  name           'Your-Module';
  all_from       'lib/Your/Module.pm';
  # Specific dependencies
  requires       'File::Spec'  =&gt; '0.80';
  test_requires  'Test::More'  =&gt; '0.42';
  recommends     'Text::CSV_XS'=&gt; '0.50';
  no_index       'directory'   =&gt; 'demos';
  install_script 'myscript';
  WriteAll;</code></pre><p>Quickly upgrade a legacy ExtUtil::MakeMaker installer:</p><pre><code>  use inc::Module::Install;
  WriteMakefile( ... );</code></pre><h2>WARNING</h2>
<p>Please note that while <b>Module::Install</b> pioneered many great ideas in its time, its primary benefits have been better achieved by the authoring tool Dist::Zilla, and its spinoffs Dist::Milla and Minilla. These tools allow the author to build and maintain distributions with DWIM convenience, while the distribution is installed directly by ExtUtils::MakeMaker or similar installation tools, avoiding the complexity of bundling the installer. Dist::Zilla additionally has a more robust plugin system which makes it easier to keep up with changes to the CPAN::Meta::Spec and add other new functionality. Use of <b>Module::Install</b> for new distributions is therefore discouraged by the maintainers.</p> <h2>DESCRIPTION</h2>
<p><b>Module::Install</b> is a package for writing installers for CPAN (or CPAN-like) distributions that are clean, simple, minimalist, act in a strictly correct manner with ExtUtils::MakeMaker, and will run on any Perl installation version 5.005 or newer.</p>
<p>The intent is to make it as easy as possible for CPAN authors (and especially for first-time CPAN authors) to have installers that follow all the best practices for distribution installation, but involve as much DWIM (Do What I Mean) as possible when writing them.</p> <h3>Writing Module::Install Installers</h3>
<p>The quickest way to get started with Module::Install is to copy the &quot;SYNOPSIS&quot; from above and save it as your own <i>Makefile.PL</i>. Then modify the file to suit your own particular case, using the list of commands documented in &quot;COMMON COMMANDS&quot; below.</p>
<p>If all you want to do is write an installer, go and do that now. You don't really need the rest of this description unless you are interested in the details.</p> <h2>How it Works</h2>
<p>The motivation behind <b>Module::Install</b> is that distributions need to interact with a large number of different versions of perl and module installers infrastructure, primarily CPAN.pm, CPANPLUS.pm, ExtUtils::MakeMaker and Module::Build.</p>
<p>These have accumulated <b>greatly</b> varying feature and bug profiles over the years, and it is now very difficult to write an installer that will work properly using only the installed versions of these modules,</p>
<p>For example, the CPAN.pm version shipped with Perl 5.005 is now 5+ years old and considered highly buggy, yet it still exists on quite a number of legacy machines.</p>
<p>Rather than try to target one specific installer and/or make you add twisty workaround expressions to every piece of install code you write, <b>Module::Install</b> will copy part of itself into each module distribution it creates.</p>
<p>This allows new improvements to be used in your installers regardless of the age of the system a distribution is being installed on, at the cost of a small increase in the size of your distribution.</p> <h3>History</h3>
<p>This module was originally written by Brian Ingerson as a smart drop-in replacement for ExtUtils::MakeMaker.</p>
<p>For more information, see Brian's <i>Creating Module Distributions with</i> <i>Module::Install</i> in June 2003 issue of The Perl Journal (&lt;http://www.drdobbs.com/web-development/creating-module-distributions-with-modul/184416018&gt;)</p>
<p>For a <b>lot</b> more information, and some personal opinions on the module and its creation, see Module::Install::Philosophy.</p> <h2>COMMON COMMANDS</h2>
<p>The following are the most common commands generally used in installers.</p>
<p>It is far from an exhaustive list, as many of the plugins provide commands to work in more details that you would normally need.</p> <h3>name</h3>
<pre>  name 'My-Module';
</pre>
<p>The <b>name</b> command is compulsory command, generally the first.</p>
<p>It provides the name of your distribution, which for a module like <b>Your::Module</b> would normally be &quot;Your-Module&quot;.</p>
<p>This naming scheme is not hard and fast and you should note that distributions are actually a separate naming scheme from modules.</p>
<p>For example the LWP modules come in a distribution called &quot;libwww-perl&quot;.</p> <h3>all_from</h3>
<pre>  all_from 'lib/My/Module.pm';
</pre>
<p>For most simple Perl distributions that feature one dominant module or class as the base, you can get the most Do What I Mean functionality by using the <b>all_from</b> command, which will try to extract as much metadata as possible from the Perl code and POD in that primary module.</p>
<p>Functionally, &quot;all_from&quot; is equivalent to &quot;abstract_from&quot; + &quot;author_from&quot; + &quot;version_from&quot; + &quot;license_from&quot; + &quot;perl_version_from&quot;. See below for details.</p>
<p>If any of these values are set already <b>before</b> &quot;all_from&quot; is used, they will kept and <b>not</b> be overwritten.</p> <h3>abstract</h3>
<pre>  abstract 'This distribution does something';
</pre>
<p>All distributions have an abstract, a short description of the distribution as a whole. It is usually around 30-70 characters long.</p>
<p>The &quot;abstract&quot; command is used to explicitly set the abstract for the distribution, at least as far as the metadata file for the distribution is concerned.</p> <h3>abstract_from</h3>
<pre>  abstract_from 'lib/My/Module.pm';
</pre>
<p>The &quot;abstract_from&quot; command retrieves the abstract from a particular file contained in the distribution package. Most often this is done from the main module, where &quot;Module::Install&quot; will read the POD and use whatever is in the &quot;=head1 NAME&quot; section (with module name stripped if needed)</p>
<p>&quot;abstract_from&quot; is set as part of &quot;all_from&quot;.</p> <h3>author</h3>
<pre>  author 'Adam Kennedy &lt;adamk@cpan.org&gt;';
</pre>
<p>The distribution metadata contains information on the primary author or the distribution, or the primary maintainer if the original author is no longer involved. It should generally be specified in the form of an email address.</p>
<p>It you don't want to give away a real email address, you should use the &quot;CPANID@cpan.org&quot; address you receive automatically when you got your PAUSE account.</p>
<p>The &quot;author&quot; command is used to explicitly set this value.</p> <h3>author_from</h3>
<pre>  author_from 'lib/My/Module.pm';
</pre>
<p>The &quot;author_from&quot; command retrieves the author from a particular file contained in the distribution package. Most often this is done using the main module, where Module::Install will read the POD and use whatever it can find in the &quot;=head1 AUTHOR&quot; section.</p> <h3>version</h3>
<pre>  version '0.01';
</pre>
<p>The &quot;version&quot; command is used to specify the version of the distribution, as distinct from the version of any single module within the distribution.</p>
<p>Of course, in almost all cases you want it to match the version of the primary module within the distribution, which you can do using &quot;version_from&quot;.</p> <h3>version_from</h3>
<pre>  version_from 'lib/My/Module.pm';
</pre>
<p>The &quot;version_from&quot; command retrieves the distribution version from a particular file contained in the distribution package. Most often this is done from the main module.</p>
<p>&quot;version_from&quot; will look for the first time you set $VERSION and use the same value, using a technique consistent with various other module version scanning tools.</p> <h3>license</h3>
<pre>  license 'perl';
</pre>
<p>The &quot;license&quot; command specifies the license for the distribution.</p>
<p>Most often this value will be 'perl', meaning <i>&quot;the same as for Perl</i> <i>itself&quot;</i>. Other allowed values include 'gpl', 'lgpl', 'bsd', 'MIT', and 'artistic'.</p>
<p>This value is always considered a summary, and it is normal for authors to include a <i>LICENSE</i> file in the distribution, containing the full license for the distribution.</p>
<p>You are also reminded that if the distribution is intended to be uploaded to the CPAN, it <b>must</b> be an OSI-approved open source license. Commercial software is not permitted on the CPAN.</p> <h3>license_from</h3>
<pre>  license_from 'lib/My/Module.pm';
</pre>
<p>The &quot;license_from&quot; command retrieves the distribution license from a particular file contained in the distribution package. Most often this is done from the main module.</p>
<p>&quot;license_from&quot; will look inside the POD within the indicated file for a licensing or copyright-related section and scan for a variety of strings that identify the general class of license.</p>
<p>At this time it supports only the 6 values mentioned above in the &quot;license&quot; command summary.</p> <h3>perl_version</h3>
<pre>  perl_version '5.006';
</pre>
<p>The &quot;perl_version&quot; command is used to specify the minimum version of the perl interpreter your distribution requires.</p>
<p>When specifying the version, you should try to use the normalized version string. Perl version segments are 3 digits long, so a dependency on Perl 5.6 will become '5.006' and Perl 5.10.2 will become '5.010002'.</p> <h3>perl_version_from</h3>
<pre>  perl_version_from 'lib/My/Module.pm'
</pre>
<p>The &quot;perl_version_from&quot; command retrieves the minimum <i>perl</i> interpreter version from a particular file contained in the distribution package. Most often this is done from the main module.</p>
<p>The minimum version is detected by scanning the file for &quot;use 5.xxx&quot; pragma calls in the module file.</p> <h3>recommends</h3>
<pre>  recommends 'Text::CSV_XS' =&gt; '0.50'
</pre>
<p>The &quot;recommends&quot; command indicates an optional run-time module that provides extra functionality. Recommended dependencies are not needed to build or test your distribution, but are considered &quot;nice to have&quot;.</p>
<p>As with &quot;requires&quot;, the dependency is on a <b>module</b> and not a distribution. A version of zero indicates that any version of the module is recommended.</p> <h3>requires</h3>
<pre>  requires 'List::Util' =&gt; 0;
  requires 'LWP'        =&gt; '5.69';
</pre>
<p>The &quot;requires&quot; command indicates a normal run-time dependency of your distribution on another module. Most distributions will have one or more of these commands, indicating which CPAN (or otherwise) modules your distribution needs.</p>
<p>A &quot;requires&quot; dependency can be verbalised as <i>&quot;If you wish to install</i> <i>and use this distribution, you must first install these modules first&quot;</i>.</p>
<p>Note that the dependency is on a <b>module</b> and not a distribution. This is to ensure that your dependency stays correct, even if the module is moved or merged into a different distribution, as is occasionally the case.</p>
<p>A dependency on version zero indicates <b>any</b> version of module is sufficient. Versions should generally be quoted for clarity.</p> <h3>test_requires</h3>
<pre>  test_requires 'Test::More' =&gt; '0.47';
</pre>
<p>The &quot;test_requires&quot; command indicates a test script dependency for the distribution. The specification format is identical to that of the &quot;requires&quot; command.</p>
<p>The &quot;test_requires&quot; command is distinct from the &quot;requires&quot; command in that it indicates a module that is needed <b>only</b> during the testing of the distribution (often a period of only a few seconds) but will <b>not</b> be needed after the distribution is installed.</p>
<p>The &quot;testrequires&quot; command is used to allow the installer some flexibility in how it provides the module, and to allow downstream packagers (Debian, FreeBSD, ActivePerl etc) to retain only the dependencies needed for run-time operation.</p>
<p>The &quot;include&quot; command is sometimes used by some authors along with &quot;test_requires&quot; to bundle a small well-tested module into the distribution package itself rather than inflict yet another module installation on users installing from CPAN directly.</p> <h3>configure_requires</h3>
<pre>  configure_requires 'File::Spec' =&gt; '0.80';
</pre>
<p>The &quot;configure_requires&quot; command indicates a configure-time dependency for the distribution. The specification format is identical to that of the &quot;requires&quot; command.</p>
<p>The &quot;configure_requires&quot; command is used to get around the conundrum of how to use a CPAN module in your Makefile.PL, when you have to load Makefile.PL (and thus the CPAN module) in order to know that you need it.</p>
<p>Traditionally, this circular logic could not be broken and so Makefile.PL scripts needed to rely on lowest-common-denominator approaches, or to bundle those dependencies using something like the &quot;include&quot; command.</p>
<p>The &quot;configure_requires&quot; command creates an entry in the special configure_requires: key in the distribution's <i>META.yml</i> file.</p>
<p>Although most of <i>META.yml</i> is considered advisory only, a CPAN client will treat the contents of configure_requires: as authoritative, and install the listed modules <b>before</b> it executes the <i>Makefile.PL</i> (from which it then determines the other dependencies).</p>
<p>Please note that support for configure_requires: in CPAN clients is not 100% complete at time of writing, and still cannot be relied upon.</p>
<p>Because <b>Module::Install</b> itself only supports 5.005, it will silently add the equivalent of a &quot;configure_requires( perl =&gt; '5.005' );&quot; command to your distribution.</p> <h3>requires_external_bin</h3>
<pre>  requires_external_bin 'cvs';
</pre>
<p>As part of its role as the dominant &quot;glue&quot; language, a lot of Perl modules run commands or programs on the host system.</p>
<p>The &quot;requires_external_bin&quot; command is used to verify that a particular command is available on the host system.</p>
<p>Unlike a missing Perl module, a missing external binary is unresolvable at make-time, and so the <i>Makefile.PL</i> run will abort with a &quot;NA&quot; (Not Applicable) result.</p>
<p>In future, this command will also add additional information to the metadata for the dist, so that auto-packagers for particular operating system are more-easily able to auto-discover the appropriate non-Perl packages needed as a dependency.</p> <h3>install_script</h3>
<pre>  # The following are equivalent
  install_script 'script/scriptname'
</pre>
<p>The &quot;install_script&quot; command provides support for the installation of scripts that will become available at the console on both Unix and Windows (in the later case by wrapping it up as a .bat file).</p>
<p>Note that is it normal practice to <b>not</b> put a .pl on the end of such scripts, so that they feel more natural when being used.</p>
<p>In the example above, the <i>script/scriptname</i> program could be run after the installation just by doing the following.</p>

<pre>  &gt; scriptname
  Running scriptname 0.01...
  &gt;
</pre>
<p>By convention, scripts should be placed in a /script directory within your distribution. To support less typing, if a script is located in the script directory, you need refer to it by name only.</p>

<pre>  # The following are equivalent
  install_script 'foo';
  install_script 'script/foo';
</pre> <h3>no_index</h3>
<pre>  no_index directory =&gt; 'examples';
  no_index package   =&gt; 'DB';
</pre>
<p>Quite often a distribution will provide example scripts or testing modules (.pm files) as well as the actual library modules.</p>
<p>In almost all situations, you do <b>not</b> want these indexed in the CPAN index, the master Perl packages list, or displayed on &lt;https://metacpan.org/&gt; or &lt;http://search.cpan.org/&gt; websites, you just want them along for the ride.</p>
<p>The &quot;no_index&quot; command is used to indicate directories or files where there might be non-library .pm files or other files that the CPAN indexer and websites such as &lt;https://metacpan.org/&gt; or &lt;http://search.cpan.org/&gt; should explicitly ignore.</p>
<p>The most common situation is to ignore example or demo directories, but a variety of different situations may require a &quot;no_index&quot; entry.</p>
<p>Another common use for &quot;no_index&quot; is to prevent the PAUSE indexer complaining when your module makes changes inside a &quot;package DB&quot; block. This is used to interact with the debugger in some specific ways.</p>
<p>See the <i>META.yml</i> documentation for more details on what &quot;no_index&quot; values are allowed.</p>
<p>The <i>inc</i>, <i>t</i> and <i>share</i> (if &quot;install_share&quot; is used) directories are automatically &quot;no_index&quot;'ed for you if found and do not require an explicit command.</p>
<p>To summarize, if you can see it on &lt;https://metacpan.org/&gt; or &lt;http://search.cpan.org/&gt; and you shouldn't be able to, you need a &quot;no_index&quot; entry to remove it.</p> <h3>installdirs, install_as_*</h3>
<pre>  installdirs 'site'; # the default
  install_as_core;    # alias for installdirs 'perl'
  install_as_cpan;    # alias for installdirs 'site'
  install_as_site;    # alias for installdirs 'site'
  install_as_vendor;  # alias for installdirs 'vendor'
</pre>
<p>The &quot;installdirs&quot; and &quot;install_as&quot; commands specify the location where the module should be installed; this is the equivalent to ExtUtils::MakeMaker's &quot;INSTALLDIRS&quot; option. For almost all regular modules, the default is recommended, and need not be changed. Dual-life (core and CPAN) modules, as well as vendor-specific modules, may need to use the other options.</p>
<p>If unsure, do not use this option.</p> <h3>WriteAll</h3>
<p>The &quot;WriteAll&quot; command is generally the last command in the file; it writes out <i>META.yml</i> and <i>Makefile</i> so the user can run the &quot;make&quot;, &quot;make test&quot;, &quot;make install&quot; install sequence.</p> <h2>EXTENSIONS</h2>
<p>All extensions belong to the <b>Module::Install::*</b> namespace, and inherit from <b>Module::Install::Base</b>. There are three categories of extensions:</p> <h3>Standard Extensions</h3>
<p>Methods defined by a standard extension may be called as plain functions inside <i>Makefile.PL</i>; a corresponding singleton object will be spawned automatically. Other extensions may also invoke its methods just like their own methods:</p>

<pre>    # delegates to $other_extension_obj-&gt;method_name(@args)
    $self-&gt;method_name(@args);
</pre>
<p>At the first time an extension's method is invoked, a POD-stripped version of it will be included under the <i>inc/Module/Install/</i> directory, and becomes <i>fixed</i> -- i.e., even if the user had installed a different version of the same extension, the included one will still be used instead.</p>
<p>If the author wish to upgrade extensions in <i>inc/</i> with installed ones, simply run &quot;perl Makefile.PL&quot; again; <b>Module::Install</b> determines whether you are an author by the existence of the <i>inc/.author/</i> directory. End-users can reinitialize everything and become the author by typing &quot;make realclean&quot; and &quot;perl Makefile.PL&quot;.</p> <h3>Private Extensions</h3>
<p>Those extensions take the form of <b>Module::Install::PRIVATE</b> and <b>Module::Install::PRIVATE::*</b>.</p>
<p>Authors are encouraged to put all existing <i>Makefile.PL</i> magics into such extensions (e.g. <i>Module::Install::PRIVATE</i> for common bits; <i>Module::Install::PRIVATE::DISTNAME</i> for functions specific to a distribution).</p>
<p>Private extensions should not to be released on CPAN; simply put them somewhere in your @INC, under the &quot;Module/Install/&quot; directory, and start using their functions in <i>Makefile.PL</i>. Like standard extensions, they will never be installed on the end-user's machine, and therefore never conflict with other people's private extensions.</p> <h3>Administrative Extensions</h3>
<p>Extensions under the <b>Module::Install::Admin::*</b> namespace are never included with the distribution. Their methods are not directly accessible from <i>Makefile.PL</i> or other extensions; they are invoked like this:</p>

<pre>    # delegates to $other_admin_extension_obj-&gt;method_name(@args)
    $self-&gt;admin-&gt;method_name(@args);
</pre>
<p>These methods only take effect during the <i>initialization</i> run, when <i>inc/</i> is being populated; they are ignored for end-users. Again, to re-initialize everything, just run &quot;perl Makefile.PL&quot; as the author.</p>
<p>Scripts (usually one-liners in <i>Makefile</i>) that wish to dispatch <b>AUTOLOAD</b> functions into administrative extensions (instead of standard extensions) should use the <b>Module::Install::Admin</b> module directly. See Module::Install::Admin for details.</p> <h2>EXTENSIONS</h2>
<p>Detailed information is provided for all (some) of the relevant modules via their own POD documentation.</p> <h3>Module::Install::AutoInstall</h3>
<p>Provides auto_install() to automatically fetch and install prerequisites.</p> <h3>Module::Install::Base</h3>
<p>The base class for all extensions</p> <h3>Module::Install::Bundle</h3>
<p>Provides the &quot;bundle&quot; family of commands, allowing you to bundle another CPAN distribution within your distribution.</p> <h3>Module::Install::Fetch</h3>
<p>Handles install-time fetching of files from remote servers via FTP and HTTP.</p> <h3>Module::Install::Include</h3>
<p>Provides the &quot;include&quot; family of commands for embedding modules that are only need at build-time in your distribution and won't be installed.</p> <h3>Module::Install::Inline</h3>
<p>Provides &quot;&amp;Inline-&gt;write&quot; to replace <b>Inline::MakeMaker</b>'s functionality for making <b>Inline</b>-based modules (and cleaning up).</p>
<p>However, you should invoke this with &quot;WriteAll( inline =&gt; 1 )&quot;.</p> <h3>Module::Install::Makefile</h3>
<p>Provides &quot;&amp;Makefile-&gt;write&quot; to generate a <i>Makefile</i> for you distribution.</p> <h3>Module::Install::Metadata</h3>
<p>Provides &quot;&amp;Meta-&gt;write&quot; to generate a <i>META.yml</i> file for your distribution.</p> <h3>Module::Install::PAR</h3>
<p>Makes pre-compiled module binary packages from the built <i>blib</i> directory, and download existing ones to save recompiling.</p> <h3>Module::Install::Run</h3>
<p>Determines if commands are available on the user's machine, and runs them via <b>IPC::Run3</b>.</p> <h3>Module::Install::Scripts</h3>
<p>Handles packaging and installation of scripts to various bin dirs.</p> <h3>Module::Install::Win32</h3>
<p>Functions for installing modules on Win32 and finding/installing <i>nmake.exe</i> for users that need it.</p> <h3>Module::Install::WriteAll</h3>
<p>Provides the &quot;WriteAll&quot;, which writes all the requires files, such as <i>META.yml</i> and <i>Makefile</i>.</p>
<p>&quot;WriteAll&quot; takes four optional named parameters:</p>
<dl> 
<dt>&quot;check_nmake&quot; (defaults to true)</dt> 
<dd>If true, invokes functions with the same name. <p><i>The use of this param is no longer recommended.</i></p> </dd> 
<dt>&quot;inline&quot; (defaults to false)</dt> 
<dd>If true, invokes &quot;&amp;Inline-&gt;write&quot; Inline modules.</dd> 
<dt>&quot;meta&quot; (defaults to true)</dt> 
<dd>If true, writes a &quot;META.yml&quot; file.</dd> 
<dt>&quot;sign&quot; (defaults to false)</dt> 
<dd>If true, invokes &quot;sign&quot; command to digitally sign erm... something.</dd>
</dl> <h3>Module::Install::Admin::Find</h3>
<p>Package-time functions for finding extensions, installed packages and files in subdirectories.</p> <h3>Module::Install::Admin::Manifest</h3>
<p>Package-time functions for manipulating and updating the <i>MANIFEST</i> file.</p> <h3>Module::Install::Admin::Metadata</h3>
<p>Package-time functions for manipulating and updating the <i>META.yml</i> file.</p> <h3>Module::Install::Admin::ScanDeps</h3>
<p>Package-time scanning for non-core dependencies via <b>Module::ScanDeps</b> and <b>Module::CoreList</b>.</p> <h2>FAQ</h2> <h3>What are the benefits of using <b>Module::Install</b>?</h3>
<p>Here is a brief overview of the reasons:</p>
<ul> <li>Extremely easy for beginners to learn</li> <li>Does everything ExtUtils::MakeMaker does.</li> <li>Does it with a dramatically simpler syntax.</li> <li>Automatically scans for metadata for you.</li> <li>Requires no installation for end-users.</li> <li>Guaranteed forward-compatibility.</li> <li>Automatically updates your MANIFEST.</li> <li>Distributing scripts is easy.</li> <li>Include prerequisite modules (less dependencies to install)</li> <li>Auto-installation of prerequisites.</li> <li>Support for Inline-based modules.</li> <li>Support for File::ShareDir shared data files</li> <li>Support for precompiled PAR binaries.</li> <li>Deals with Win32 install issues for you.</li>
</ul>
<p>By greatly shrinking and simplifying the syntax, <b>Module::Install</b> keeps the amount of work required to maintain your <i>Makefile.PL</i> files to an absolute minimum.</p>
<p>And if you maintain more than one module than needs to do unusual installation tricks, you can create a specific module to abstract away this complexity.</p> <h3>Module::Install isn't at 1.00 yet, is it safe to use yet?</h3>
<p>As long as you are going to periodically do incremental releases to get any bug fixes and new functionality, yes.</p>
<p>If you don't plan to do incremental releases, it might be a good idea to continue to wait for a while.</p> <h2>COOKBOOK / EXAMPLES</h2>
<p>The following are some real-life examples of <i>Makefile.PL</i> files using <b>Module::Install</b>.</p> <h3>Method::Alias</h3>
<p>Method::Alias is a trivially-small utility module, with almost the smallest possible <i>Makefile.PL</i>.</p>

<pre>  use inc::Module::Install;
  name          'Method-Alias';
  all_from      'lib/Method/Alias.pm';
  test_requires 'Test::More' =&gt; '0.42';
</pre> <h3>File::HomeDir</h3>
<p>File::HomeDir locates your home directory on any platform. It needs an installer that can handle different dependencies on different platforms.</p>

<pre>  use inc::Module::Install;
  name          'File-HomeDir';
  all_from      'lib/File/HomeDir.pm';
  requires      'File::Spec' =&gt; '0.80';
  test_requires 'Test::More' =&gt; '0.47';
  if ( $MacPerl::Version ) {
      # Needed on legacy Mac OS 9
      requires 'Mac::Files' =&gt; 0;
  }
  if ( $^O eq 'MXWin32' ) {
      # Needed on Windows platforms
      requires 'Win32::TieRegistry' =&gt; 0;
  }
  WriteAll;
</pre> <h2>TO DO</h2>
<p>Implement Module::Install::Compiled and Module::Install::Admin::Compiled to integrate the Module::Compiled &quot;perl 6 to perl 5&quot; functionality with Module::Install. Because this would add SIGNIFICANT dependencies (i.e. pugs!) this should almost certainly be distributed as a separate distribution.</p>
<p>Go over POD docs in detail.</p>
<p>Test recursive Makefile directories</p>
<p>The test suite needs a great deal more test scripts.</p>
<p>Dependencies on shared libraries (libxml/libxml.dll etc) and binary files so that debian/Win32/etc autopackaging applications can create the appropriate package-level dependencies there.</p>
<p>EU::MM 6.06_03+ supports META.yml natively. Maybe probe for that?</p> <h2>SEE ALSO</h2>
<p>Module::Install::Philosophy</p>
<p>inc::Module::Install</p>
<p>Module::Install::AutoInstall</p>
<p>Module::Install::Base</p>
<p>Module::Install::Bundle</p>
<p>Module::Install::MakeMaker</p>
<p>Module::Install::Share</p>
<p>Module::Install::Admin</p>
<p>Module::Install::Admin::Include</p>
<p>Module::Install::Admin::Manifest</p>
<p>CPAN::MakeMaker, Inline::MakeMaker</p>
<p>ExtUtils::MakeMaker</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Module-Install&gt;</p>
<p>For other issues, contact the (topmost) author.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Audrey Tang &lt;autrijus@autrijus.org&gt;</p>
<p>Brian Ingerson &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002 - 2012 Brian Ingerson, Audrey Tang and Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
