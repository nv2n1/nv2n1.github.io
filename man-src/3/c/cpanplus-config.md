---
title: "CPANPLUS::Config(3)"
name: "cpanplus-config"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-config/"
description: "CPANPLUS::Config – configuration defaults and heuristics for CPANPLUS"
---

<p>CPANPLUS::Config – configuration defaults and heuristics for CPANPLUS</p> <h2>SYNOPSIS</h2>
<pre><code>    ### conf object via CPANPLUS::Backend;
    $cb   = CPANPLUS::Backend-&gt;new;
    $conf = $cb-&gt;configure_object;
    ### or as a standalone object
    $conf = CPANPLUS::Configure-&gt;new;
    ### values in 'conf' section
    $verbose = $conf-&gt;get_conf( 'verbose' );
    $conf-&gt;set_conf( verbose =&gt; 1 );
    ### values in 'program' section
    $editor = $conf-&gt;get_program( 'editor' );
    $conf-&gt;set_program( editor =&gt; '/bin/vi' );</code></pre><h2>DESCRIPTION</h2>
<p>This module contains defaults and heuristics for configuration information for CPANPLUS. To change any of these values, please see the documentation in &quot;CPANPLUS::Configure&quot;.</p>
<p>Below you'll find a list of configuration types and keys, and their meaning.</p> <h2>CONFIGURATION</h2> <h3>Section 'conf'</h3>
<dl> 
<dt>hosts</dt> 
<dd>An array ref containing hosts entries to be queried for packages. <p>An example entry would like this:</p>  <pre>    {   'scheme' =&gt; 'ftp',
        'path' =&gt; '/pub/CPAN/',
        'host' =&gt; 'ftp.cpan.org'
    },
    </pre> </dd> 
<dt>allow_build_interactivity</dt> 
<dd>Boolean flag to indicate whether 'perl Makefile.PL' and similar are run interactively or not. Defaults to 'true'.</dd> 
<dt>allow_unknown_prereqs</dt> 
<dd>Boolean flag to indicate that unresolvable prereqs are acceptable. If &quot;true&quot; then only warnings will be issued (the behaviour before 0.9114) when a module is unresolvable from any our sources (CPAN and/or &quot;custom_sources&quot;). If &quot;false&quot; then an unresolvable prereq will fail during the &quot;prepare&quot; stage of distribution installation. Defaults to &quot;true&quot;.</dd> 
<dt>base</dt> 
<dd>The directory CPANPLUS keeps all its build and state information in. Defaults to ~/.cpanplus. If File::HomeDir is available, that will be used to work out your &quot;HOME&quot; directory. This may be overridden by setting the &quot;PERL5_CPANPLUS_HOME&quot; environment variable, see CPANPLUS::Config::HomeEnv for more details.</dd> 
<dt>buildflags</dt> 
<dd>Any flags to be passed to 'perl Build.PL'. See &quot;perldoc Module::Build&quot; for details. Defaults to an empty string.</dd> 
<dt>cpantest</dt> 
<dd>Boolean flag to indicate whether or not to mail test results of module installations to &quot;http://testers.cpan.org&quot;. Defaults to 'false'.</dd> 
<dt>cpantest_mx</dt> 
<dd>String holding an explicit mailserver to use when sending out emails for &quot;http://testers.cpan.org&quot;. An empty string will use your system settings. Defaults to an empty string.</dd> 
<dt>debug</dt> 
<dd>Boolean flag to enable or disable extensive debugging information. Defaults to 'false'.</dd> 
<dt>dist_type</dt> 
<dd>Default distribution type to use when building packages. See &quot;cpan2dist&quot; or &quot;CPANPLUS::Dist&quot; for details. An empty string will not use any package building software. Defaults to an empty string.</dd> 
<dt>email</dt> 
<dd>Email address to use for anonymous ftp access and as &quot;from&quot; address when sending emails. Defaults to an &quot;example.com&quot; address.</dd> 
<dt>enable_custom_sources</dt> 
<dd>Boolean flag indicating whether custom sources should be enabled or not. See the &quot;CUSTOM MODULE SOURCES&quot; in &quot;CPANPLUS::Backend&quot; for details on how to use them. <p>Defaults to &quot;true&quot;</p> </dd> 
<dt>extractdir</dt> 
<dd>String containing the directory where fetched archives should be extracted. An empty string will use a directory under your &quot;base&quot; directory. Defaults to an empty string.</dd> 
<dt>fetchdir</dt> 
<dd>String containing the directory where fetched archives should be stored. An empty string will use a directory under your &quot;base&quot; directory. Defaults to an empty string.</dd> 
<dt>flush</dt> 
<dd>Boolean indicating whether build failures, cache dirs etc should be flushed after every operation or not. Defaults to 'true'.</dd> 
<dt>force</dt> 
<dd>Boolean indicating whether files should be forcefully overwritten if they exist, modules should be installed when they fail tests, etc. Defaults to 'false'.</dd> 
<dt>histfile</dt> 
<dd>A string containing the history filename of the CPANPLUS readline instance.</dd> 
<dt>lib</dt> 
<dd>An array ref holding directories to be added to @INC when CPANPLUS starts up. Defaults to an empty array reference.</dd> 
<dt>makeflags</dt> 
<dd>A string holding flags that will be passed to the &quot;make&quot; program when invoked. Defaults to an empty string.</dd> 
<dt>makemakerflags</dt> 
<dd>A string holding flags that will be passed to &quot;perl Makefile.PL&quot; when invoked. Defaults to an empty string.</dd> 
<dt>md5</dt> 
<dd>A boolean indicating whether or not sha256 checks should be done when an archive is fetched. Defaults to 'true' if you have &quot;Digest::SHA&quot; installed, 'false' otherwise.</dd> 
<dt>no_update</dt> 
<dd>A boolean indicating whether or not &quot;CPANPLUS&quot;' source files should be updated or not. Defaults to 'false'.</dd> 
<dt>passive</dt> 
<dd>A boolean indicating whether or not to use passive ftp connections. Defaults to 'true'.</dd> 
<dt>prefer_bin</dt> 
<dd>A boolean indicating whether or not to prefer command line programs over perl modules. Defaults to 'false' unless you do not have &quot;Compress::Zlib&quot; installed (as that would mean we could not extract &quot;.tar.gz&quot; files)</dd> 
<dt>prefer_makefile</dt> 
<dd>A boolean indicating whether or not prefer a &quot;Makefile.PL&quot; over a &quot;Build.PL&quot; file if both are present. Defaults to 'true', unless the perl version is at least 5.10.1 or appropriate versions of Module::Build and CPANPLUS::Dist::Build are available.</dd> 
<dt>prereqs</dt> 
<dd>A digit indicating what to do when a package you are installing has a prerequisite. Options are:  <pre>    0   Do not install
    1   Install
    2   Ask
    3   Ignore  (dangerous, install will probably fail!)
    </pre> <p>The default is to ask.</p> </dd> 
<dt>shell</dt> 
<dd>A string holding the shell class you wish to start up when starting &quot;CPANPLUS&quot; in interactive mode. <p>Defaults to &quot;CPANPLUS::Shell::Default&quot;, the default CPANPLUS shell.</p> </dd> 
<dt>show_startup_tip</dt> 
<dd>A boolean indicating whether or not to show start up tips in the interactive shell. Defaults to 'true'.</dd> 
<dt>signature</dt> 
<dd>A boolean indicating whether or not check signatures if packages are signed. Defaults to 'true' if you have &quot;gpg&quot; or &quot;Crypt::OpenPGP&quot; installed, 'false' otherwise.</dd> 
<dt>skiptest</dt> 
<dd>A boolean indicating whether or not to skip tests when installing modules. Defaults to 'false'.</dd> 
<dt>storable</dt> 
<dd>A boolean indicating whether or not to use &quot;Storable&quot; to write compiled source file information to disk. This makes for faster startup and look up times, but takes extra diskspace. Defaults to 'true' if you have &quot;Storable&quot; installed and 'false' if you don't.</dd> 
<dt>timeout</dt> 
<dd>Digit indicating the time before a fetch request times out (in seconds). Defaults to 300.</dd> 
<dt>verbose</dt> 
<dd>A boolean indicating whether or not &quot;CPANPLUS&quot; runs in verbose mode. Defaults to 'true' if you have the environment variable &quot;PERL5_CPANPLUS_VERBOSE&quot; set to true, 'false' otherwise. <p>It is recommended you run with verbose enabled, but it is disabled for historical reasons.</p> </dd> 
<dt>write_install_log</dt> 
<dd>A boolean indicating whether or not to write install logs after installing a module using the interactive shell. Defaults to 'true'.</dd> 
<dt>source_engine</dt> 
<dd>Class to use as the source engine, which is generally a subclass of &quot;CPANPLUS::Internals::Source&quot;. Default to &quot;CPANPLUS::Internals::Source::Memory&quot;.</dd> 
<dt>cpantest_reporter_args</dt> 
<dd>A hashref of key =&gt; value pairs that are passed to the constructor of &quot;Test::Reporter&quot;. If you'd want to enable TLS for example, you'd set it to:  <pre>  { transport       =&gt; 'Net::SMTP::TLS',
    transport_args  =&gt; [ User =&gt; 'Joe', Password =&gt; '123' ],
  }
    </pre> </dd>
</dl> <h3>Section 'program'</h3>
<dl> 
<dt>editor</dt> 
<dd>A string holding the path to your editor of choice. Defaults to your $ENV{EDITOR}, $ENV{VISUAL}, 'vi' or 'pico' programs, in that order.</dd> 
<dt>make</dt> 
<dd>A string holding the path to your &quot;make&quot; binary. Looks for the &quot;make&quot; program used to build perl or failing that, a &quot;make&quot; in your path.</dd> 
<dt>pager</dt> 
<dd>A string holding the path to your pager of choice. Defaults to your $ENV{PAGER}, 'less' or 'more' programs, in that order.</dd> 
<dt>shell</dt> 
<dd>A string holding the path to your login shell of choice. Defaults to your $ENV{SHELL} setting, or $ENV{COMSPEC} on Windows.</dd> 
<dt>sudo</dt> 
<dd>A string holding the path to your &quot;sudo&quot; binary if your install path requires super user permissions. Looks for &quot;sudo&quot; in your path, or remains empty if you do not require super user permissions to install.</dd> 
<dt>perlwrapper</dt> 
<dd><b>DEPRECATED</b> <p>A string holding the path to the &quot;cpanp-run-perl&quot; utility bundled with CPANPLUS, which is used to enable autoflushing in spawned processes.</p> </dd>
</dl> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CPANPLUS::Backend, CPANPLUS::Configure::Setup, CPANPLUS::Configure</p>
