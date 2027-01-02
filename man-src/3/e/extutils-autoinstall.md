---
title: "ExtUtils::AutoInstall(3)"
name: "extutils-autoinstall"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-autoinstall/"
description: "ExtUtils::AutoInstall – Automatic install of dependencies via CPAN"
---

<p>ExtUtils::AutoInstall – Automatic install of dependencies via CPAN</p> <h2>VERSION</h2>
<p>This document describes version 0.63 of <b>ExtUtils::AutoInstall</b>, released September 12, 2005.</p> <h2>SYNOPSIS</h2>
<p>In Makefile.PL, with Module::Install available on the author's system:</p><pre><code>    use inc::Module::Install;
    name        ('Joe-Hacker');
    abstract    ('Perl Interface to Joe Hacker');
    author      ('Joe Hacker &lt;joe@hacker.org&gt;');
    include     ('ExtUtils::AutoInstall');
    requires    ('Module0');            # mandatory modules
    features    (
        -config         =&gt; {
            make_args   =&gt; '--hello',   # option(s) for CPAN::Config
            force       =&gt; 1,           # pseudo-option to force install
            do_once     =&gt; 1,           # skip previously failed modules
        },
        'Feature1' =&gt; [
            'Module2'   =&gt; '0.1',
        ],
        'Feature2' =&gt; [
            'Module3'   =&gt; '1.0',
        ],
    );
    auto_install();
    &amp;WriteAll;</code></pre><p>Invoking the resulting Makefile.PL:</p><pre><code>    % perl Makefile.PL                  # interactive behaviour
    % perl Makefile.PL --defaultdeps    # accept default value on prompts
    % perl Makefile.PL --checkdeps      # check only, no Makefile produced
    % perl Makefile.PL --skipdeps       # ignores all dependencies
    % perl Makefile.PL --testonly       # don't write installation targets</code></pre><p>Note that the trailing 'deps' of arguments may be omitted, too.</p><p>Using "--defaultdeps" will make Makefile.PL behave similarly to a regular Makefile.PL file with "PREREQ_PM" dependencies.</p><p>One can use environment variables (see "ENVIRONMENT") below to set a default behavior instead of specifying it in the command line for every invocation of Makefile.PL.</p><p>Using make (or nmake):</p><pre><code>    % make [all|test|install]           # install dependencies first
    % make checkdeps                    # same as the --checkdeps above
    % make installdeps                  # install dependencies only</code></pre><h2>DESCRIPTION</h2>
<p><b>ExtUtils::AutoInstall</b> lets module writers to specify a more sophisticated form of dependency information than the &quot;PREREQ_PM&quot; option offered by <b>ExtUtils::MakeMaker</b>.</p>
<p>This module works best with the <b>Module::Install</b> framework, a drop-in replacement for MakeMaker. However, this module also supports <i>Makefile.PL</i> files based on MakeMaker; see &quot;EXAMPLES&quot; for instructions.</p> <h3>Prerequisites and Features</h3>
<p>Prerequisites are grouped into <b>features</b>, and the user could choose yes/no on each one's dependencies; the module writer may also supply a boolean value via &quot;-default&quot; to specify the default choice.</p>
<p>The <b>Core Features</b> marked by the name &quot;-core&quot; will double-check with the user, if the user chooses not to install the mandatory modules. This differs from the pre-0.26 'silent install' behaviour.</p>
<p>Starting from version 0.27, if &quot;-core&quot; is set to the string &quot;all&quot; (case-insensitive), every feature will be considered mandatory.</p>
<p>The dependencies are expressed as pairs of &quot;Module&quot; =&gt; &quot;version&quot; inside an array reference. If the order does not matter, and there are no &quot;-default&quot;, &quot;-tests&quot; or &quot;-skiptests&quot; directives for that feature, you may also use a hash reference.</p> <h3>The Installation Process</h3>
<p>Once <b>ExtUtils::AutoInstall</b> has determined which module(s) are needed, it checks whether it's running under the <b>CPAN</b> shell and should therefore let <b>CPAN</b> handle the dependency.</p>
<p>Finally, the &quot;WriteMakefile()&quot; is overridden to perform some additional checks, as well as skips tests associated with disabled features by the &quot;-tests&quot; option.</p>
<p>The actual installation happens at the end of the &quot;make config&quot; target; both &quot;make test&quot; and &quot;make install&quot; will trigger the installation of required modules.</p>
<p>If it's not running under <b>CPAN</b>, the installer will probe for an active connection by trying to resolve the domain &quot;cpan.org&quot;, and check for the user's permission to use <b>CPAN</b>. If all went well, a separate <br/> <b>CPAN</b> instance is created to install the required modules.</p>
<p>If you have the <b>CPANPLUS</b> package installed in your system, it is preferred by default over <b>CPAN</b>; it also accepts some extra options (e.g. &quot;-target =&gt; 'skiptest', -skiptest =&gt; 1&quot; to skip testing).</p>
<p>All modules scheduled to be installed will be deleted from %INC first, so <b>ExtUtils::MakeMaker</b> will check the newly installed modules.</p>
<p>Additionally, you could use the &quot;make installdeps&quot; target to install the modules, and the &quot;make checkdeps&quot; target to check dependencies without actually installing them; the &quot;perl Makefile.PL --checkdeps&quot; command has an equivalent effect.</p>
<p>If the <i>Makefile.PL</i> itself needs to use an independent module (e.g. <b>Acme::KillarApp</b>, v1.21 or greater), then use something like below:</p>

<pre>    BEGIN {
        require ExtUtils::AutoInstall;
        # the first argument is an arrayref of the -config flags
        ExtUtils::AutoInstall-&gt;install([], 'Acme::KillerApp' =&gt; 1.21);
    }
    use Acme::KillerApp 1.21;
    ExtUtils::AutoInstall-&gt;import(
        # ... arguments as usual ...
    );
</pre>
<p>Note the version test in the use clause; if you are so close to the cutting edge that <b>Acme::KillerApp</b> 1.20 is the latest version on CPAN, this will prevent your module from going awry.</p> <h3>User-Defined Hooks</h3>
<p>User-defined <i>pre-installation</i> and <i>post-installation</i> hooks are available via &quot;MY::preinstall&quot; and &quot;MY::postinstall&quot; subroutines, as shown below:</p>

<pre>    # pre-install handler; takes $module_name and $version
    sub MY::preinstall  { return 1; } # return false to skip install
    # post-install handler; takes $module_name, $version, $success
    sub MY::postinstall { return; }   # the return value doesn't matter
</pre>
<p>Note that since <b>ExtUtils::AutoInstall</b> performs installation at the time of &quot;use&quot; (i.e. before perl parses the remainder of <i>Makefile.PL</i>), you have to declare those two handlers <i>before</i> the &quot;use&quot; statement for them to take effect.</p>
<p>If the user did not choose to install a module or it already exists on the system, neither of the handlers is invoked. Both handlers are invoked exactly once for each module when installation is attempted.</p>
<p>&quot;MY::preinstall&quot; takes two arguments, $module_name and $version; if it returns a false value, installation for that module will be skipped, and &quot;MY::postinstall&quot; won't be called at all.</p>
<p>&quot;MY::postinstall&quot; takes three arguments, $module_name, $version and $success. The last one denotes whether the installation succeeded or not: 1 means installation completed successfully, 0 means failure during install, and &quot;undef&quot; means that the installation was not attempted at all, possibly due to connection problems, or that module does not exist on CPAN at all.</p> <h3>Customized &quot;MY::postamble&quot;</h3>
<p>Starting from version 0.43, <b>ExtUtils::AutoInstall</b> supports modules that require a &quot;MY::postamble&quot; subroutine in their <i>Makefile.PL</i>. The user-defined &quot;MY::postamble&quot;, if present, is responsible for calling &quot;ExtUtils::AutoInstall::postamble&quot; and include the output in its return value.</p>
<p>For example, the <b>DBD::*</b> (database driver) modules for the Perl DBI are required to include the postamble generated by the function &quot;dbd_postamble&quot;, so their <i>Makefile.PL</i> may contain lines like this:</p>

<pre>    sub MY::postamble {
        return &amp;ExtUtils::AutoInstall::postamble . &amp;dbd_postamble;
    }
</pre>
<p>Note that the <b>ExtUtils::AutoInstall</b> module does not export the &quot;postamble&quot; function, so the name should always be fully qualified.</p> <h2>CAVEATS</h2>
<p><b>ExtUtils::AutoInstall</b> will add &quot;UNINST=1&quot; to your <b>make install</b> flags if your effective uid is 0 (root), unless you explicitly disable it by setting <b>CPAN</b>'s &quot;make_install_arg&quot; configuration option (or the &quot;makeflags&quot; option of <b>CPANPLUS</b>) to include &quot;UNINST=0&quot;. This <i>may</i> cause dependency problems if you are using a fine-tuned directory structure for your site. Please consult &quot;FAQ&quot; in CPAN for an explanation in detail.</p>
<p>If either <b>version</b> or <b>Sort::Versions</b> is available, they will be used to compare the required version with the existing module's version and the CPAN module's. Otherwise it silently falls back to use <i>cmp</i>. This may cause inconsistent behaviours in pathetic situations.</p> <h2>NOTES</h2>
<p>Since this module is needed before writing <i>Makefile</i>, it makes little use as a CPAN module; hence each distribution must include it in full. The only alternative I'm aware of, namely prompting in <i>Makefile.PL</i> to force user install it (cf. the <b>Template Toolkit</b>'s dependency on <b>AppConfig</b>) is not very desirable either.</p>
<p>The current compromise is to add the bootstrap code listed in the &quot;SYNOPSIS&quot; before every script, but that does not look pretty, and will not work without an Internet connection.</p>
<p>Since we do not want all future options of <b>ExtUtils::AutoInstall</b> to be painfully detected manually like above, this module provides a <i>bootstrapping</i> mechanism via the &quot;-version&quot; flag. If a newer version is needed by the <i>Makefile.PL</i>, it will go ahead to fetch a new version, reload it into memory, and pass the arguments forward.</p>
<p>If you have any suggestions, please let me know. Thanks.</p> <h2>ENVIRONMENT</h2>
<p><b>ExtUtils::AutoInstall</b> uses a single environment variable, &quot;PERL_EXTUTILS_AUTOINSTALL&quot;. It is taken as the command line argument passed to <i>Makefile.PL</i>; you could set it to either &quot;--defaultdeps&quot; or &quot;--skipdeps&quot; to avoid interactive behaviour.</p> <h2>EXAMPLES</h2> <h3>Using MakeMaker with AutoInstall</h3>
<p>To use this module with ExtUtils::MakeMaker, first make a <i>inc/ExtUtils/</i> subdirectory in the directory containing your Makefile.PL, and put a copy this module under it as <i>inc/ExtUtils/AutoInstall.pm</i>. You can find out where this module has been installed by typing &quot;perldoc -l ExtUtils::AutoInstall&quot; in the command line.</p>
<p>Your <i>Makefile.PL</i> should look like this:</p>

<pre>    # pull in ExtUtils/AutoInstall.pm from 'inc'
    use lib 'inc';
    use ExtUtils::AutoInstall (
        -core           =&gt; [            # mandatory modules
            'Module0'   =&gt; '',          # any version would suffice
        ],
        'Feature1'      =&gt; [
            # do we want to install this feature by default?
            -default    =&gt; ( system('feature1 --version') == 0 ),
            Module1     =&gt; '0.01',
        ],
        'Feature2'      =&gt; [
            # associate tests to be disabled if this feature is missing
            -tests      =&gt; [ &lt;t/feature2*.t&gt; ],
            # associate tests to be disabled if this feature is present
            -skiptests  =&gt; [ &lt;t/nofeature2*.t&gt; ],
            Module2     =&gt; '0.02',
        ],
        'Feature3'      =&gt; {            # hash reference works, too
            # force installation even if tests fail
            Module2     =&gt; '0.03',
        }
    );
    WriteMakefile(
        AUTHOR          =&gt; 'Joe Hacker &lt;joe@hacker.org&gt;',
        ABSTRACT        =&gt; 'Perl Interface to Joe Hacker',
        NAME            =&gt; 'Joe::Hacker',
        VERSION_FROM    =&gt; 'Hacker.pm',
        DISTNAME        =&gt; 'Joe-Hacker',
    );
</pre> <h3>Self-Download Code</h3>
<p>If you do not wish to put a copy of ExtUtils::AutoInstall under <i>inc/</i>, and are confident that users will have internet access, you may replace the &quot;use lib 'inc';&quot; line with this block of code:</p>

<pre>    # ExtUtils::AutoInstall Bootstrap Code, version 7.
    BEGIN{my$p='ExtUtils::AutoInstall';my$v=0.45;$p-&gt;VERSION||0&gt;=$v
    or+eval&quot;use $p $v;1&quot;or+do{my$e=$ENV{PERL_EXTUTILS_AUTOINSTALL};
    (!defined($e)||$e!~m/--(?:default|skip|testonly)/and-t STDIN or
    eval&quot;use ExtUtils::MakeMaker;WriteMakefile(PREREQ_PM=&gt;{'$p',$v}
    );1&quot;and exit)and print&quot;==&gt; $p $v required. Install it from CP&quot;.
    &quot;AN? [Y/n] &quot;and&lt;STDIN&gt;!~/^n/i and print&quot;*** Installing $p\n&quot;and
    do{if (eval '$&gt;' and lc(`sudo -V`) =~ /version/){system('sudo',
    $^X,&quot;-MCPANPLUS&quot;,&quot;-e&quot;,&quot;CPANPLUS::install $p&quot;);eval&quot;use $p $v;1&quot;
    ||system('sudo', $^X, &quot;-MCPAN&quot;, &quot;-e&quot;, &quot;CPAN::install $p&quot;)}eval{
    require CPANPLUS;CPANPLUS::install$p};eval&quot;use $p $v;1&quot;or eval{
    require CPAN;CPAN::install$p};eval&quot;use $p $v;1&quot;||die&quot;*** Please
    manually install $p $v from cpan.org first...\n&quot;}}}
</pre>
<p>If the user did not have ExtUtils::AutoInstall installed, the block of code above will automatically download and install it.</p>
<p>However, due to its space-compressed (and obfuscated) nature, you should think twice before employing this block of code; it is usually much more desirable to just use Module::Install instead.</p> <h2>SEE ALSO</h2>
<p>perlmodlib, ExtUtils::MakeMaker, Sort::Versions, CPAN, CPANPLUS, Module::Install</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The test script included in the <b>ExtUtils::AutoInstall</b> distribution contains code adapted from Michael Schwern's <b>Test::More</b> under the <i>Perl License</i>. Please consult to <i>t/AutoInstall.t</i> for details.</p>
<p>See the <i>AUTHORS</i> file in this module's source distribution for the list of contributors.</p> <h2>AUTHORS</h2>
<p>Autrijus Tang &lt;autrijus@autrijus.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001, 2002, 2003, 2004, 2005, 2016 by Autrijus Tang &lt;autrijus@autrijus.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
