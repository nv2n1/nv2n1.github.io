---
title: "App::Cpan(3)"
name: "app-cpan"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cpan/"
description: "App::Cpan – easily interact with CPAN from the command line"
---

<p>App::Cpan – easily interact with CPAN from the command line</p> <h2>SYNOPSIS</h2>
<pre><code>        # with arguments and no switches, installs specified modules
        cpan module_name [ module_name ... ]
        # with switches, installs modules with extra behavior
        cpan [-cfFimtTw] module_name [ module_name ... ]
        # use local::lib
        cpan -I module_name [ module_name ... ]
        # one time mirror override for faster mirrors
        cpan -p ...
        # with just the dot, install from the distribution in the
        # current directory
        cpan .
        # without arguments, starts CPAN.pm shell
        cpan
        # without arguments, but some switches
        cpan [-ahpruvACDLOPX]</code></pre><h2>DESCRIPTION</h2>
<p>This script provides a command interface (not a shell) to CPAN. At the moment it uses CPAN.pm to do the work, but it is not a one-shot command runner for CPAN.pm.</p> <h3>Options</h3>
<dl> 
<dt>-a</dt> 
<dd>Creates a CPAN.pm autobundle with CPAN::Shell-&gt;autobundle.</dd> 
<dt>-A module [ module ... ]</dt> 
<dd>Shows the primary maintainers for the specified modules.</dd> 
<dt>-c module</dt> 
<dd>Runs a `make clean` in the specified module's directories.</dd> 
<dt>-C module [ module ... ]</dt> 
<dd>Show the <i>Changes</i> files for the specified modules</dd> 
<dt>-D module [ module ... ]</dt> 
<dd>Show the module details. This prints one line for each out-of-date module (meaning, modules locally installed but have newer versions on CPAN). Each line has three columns: module name, local version, and CPAN version.</dd> 
<dt>-f</dt> 
<dd>Force the specified action, when it normally would have failed. Use this to install a module even if its tests fail. When you use this option, -i is not optional for installing a module when you need to force it:  <pre>        % cpan -f -i Module::Foo
    </pre> </dd> 
<dt>-F</dt> 
<dd>Turn off CPAN.pm's attempts to lock anything. You should be careful with this since you might end up with multiple scripts trying to muck in the same directory. This isn't so much of a concern if you're loading a special config with &quot;-j&quot;, and that config sets up its own work directories.</dd> 
<dt>-g module [ module ... ]</dt> 
<dd>Downloads to the current directory the latest distribution of the module.</dd> 
<dt>-G module [ module ... ]</dt> 
<dd>UNIMPLEMENTED <p>Download to the current directory the latest distribution of the modules, unpack each distribution, and create a git repository for each distribution.</p> <p>If you want this feature, check out Yanick Champoux's &quot;Git::CPAN::Patch&quot; distribution.</p> </dd> 
<dt>-h</dt> 
<dd>Print a help message and exit. When you specify &quot;-h&quot;, it ignores all of the other options and arguments.</dd> 
<dt>-i module [ module ... ]</dt> 
<dd>Install the specified modules. With no other switches, this switch is implied.</dd> 
<dt>-I</dt> 
<dd>Load &quot;local::lib&quot; (think like &quot;-I&quot; for loading lib paths). Too bad &quot;-l&quot; was already taken.</dd> 
<dt>-j Config.pm</dt> 
<dd>Load the file that has the CPAN configuration data. This should have the same format as the standard <i>CPAN/Config.pm</i> file, which defines $CPAN::Config as an anonymous hash. <p>If the file does not exist, &quot;cpan&quot; dies.</p> </dd> 
<dt>-J</dt> 
<dd>Dump the configuration in the same format that CPAN.pm uses. This is useful for checking the configuration as well as using the dump as a starting point for a new, custom configuration.</dd> 
<dt>-l</dt> 
<dd>List all installed modules with their versions</dd> 
<dt>-L author [ author ... ]</dt> 
<dd>List the modules by the specified authors.</dd> 
<dt>-m</dt> 
<dd>Make the specified modules.</dd> 
<dt>-M mirror1,mirror2,...</dt> 
<dd>A comma-separated list of mirrors to use for just this run. The &quot;-P&quot; option can find them for you automatically.</dd> 
<dt>-n</dt> 
<dd>Do a dry run, but don't actually install anything. (unimplemented)</dd> 
<dt>-O</dt> 
<dd>Show the out-of-date modules.</dd> 
<dt>-p</dt> 
<dd>Ping the configured mirrors and print a report</dd> 
<dt>-P</dt> 
<dd>Find the best mirrors you could be using and use them for the current session.</dd> 
<dt>-r</dt> 
<dd>Recompiles dynamically loaded modules with CPAN::Shell-&gt;recompile.</dd> 
<dt>-s</dt> 
<dd>Drop in the CPAN.pm shell. This command does this automatically if you don't specify any arguments.</dd> 
<dt>-t module [ module ... ]</dt> 
<dd>Run a `make test` on the specified modules.</dd> 
<dt>-T</dt> 
<dd>Do not test modules. Simply install them.</dd> 
<dt>-u</dt> 
<dd>Upgrade all installed modules. Blindly doing this can really break things, so keep a backup.</dd> 
<dt>-v</dt> 
<dd>Print the script version and CPAN.pm version then exit.</dd> 
<dt>-V</dt> 
<dd>Print detailed information about the cpan client.</dd> 
<dt>-w</dt> 
<dd>UNIMPLEMENTED <p>Turn on cpan warnings. This checks various things, like directory permissions, and tells you about problems you might have.</p> </dd> 
<dt>-x module [ module ... ]</dt> 
<dd>Find close matches to the named modules that you think you might have mistyped. This requires the optional installation of Text::Levenshtein or Text::Levenshtein::Damerau.</dd> 
<dt>-X</dt> 
<dd>Dump all the namespaces to standard output.</dd>
</dl> <h3>Examples</h3>
<pre>        # print a help message
        cpan -h
        # print the version numbers
        cpan -v
        # create an autobundle
        cpan -a
        # recompile modules
        cpan -r
        # upgrade all installed modules
        cpan -u
        # install modules ( sole -i is optional )
        cpan -i Netscape::Booksmarks Business::ISBN
        # force install modules ( must use -i )
        cpan -fi CGI::Minimal URI
        # install modules but without testing them
        cpan -Ti CGI::Minimal URI
</pre> <h3>Environment variables</h3>
<p>There are several components in CPAN.pm that use environment variables. The build tools, ExtUtils::MakeMaker and Module::Build use some, while others matter to the levels above them. Some of these are specified by the Perl Toolchain Gang:</p>
<p>Lancaster Consensus: &lt;https://github.com/Perl-Toolchain-Gang/toolchain-site/blob/master/lancaster-consensus.md&gt;</p>
<p>Oslo Consensus: &lt;https://github.com/Perl-Toolchain-Gang/toolchain-site/blob/master/oslo-consensus.md&gt;</p>
<dl> 
<dt>NONINTERACTIVE_TESTING</dt> 
<dd>Assume no one is paying attention and skips prompts for distributions that do that correctly. <a href="/docs/linux/man/1-cpan/">cpan</a>(1) sets this to 1 unless it already has a value (even if that value is false).</dd> 
<dt>PERL_MM_USE_DEFAULT</dt> 
<dd>Use the default answer for a prompted questions. <a href="/docs/linux/man/1-cpan/">cpan</a>(1) sets this to 1 unless it already has a value (even if that value is false).</dd> 
<dt>CPAN_OPTS</dt> 
<dd>As with &quot;PERL5OPT&quot;, a string of additional <a href="/docs/linux/man/1-cpan/">cpan</a>(1) options to add to those you specify on the command line.</dd> 
<dt>CPANSCRIPT_LOGLEVEL</dt> 
<dd>The log level to use, with either the embedded, minimal logger or Log::Log4perl if it is installed. Possible values are the same as the &quot;Log::Log4perl&quot; levels: &quot;TRACE&quot;, &quot;DEBUG&quot;, &quot;INFO&quot;, &quot;WARN&quot;, &quot;ERROR&quot;, and &quot;FATAL&quot;. The default is &quot;INFO&quot;.</dd> 
<dt>GIT_COMMAND</dt> 
<dd>The path to the &quot;git&quot; binary to use for the Git features. The default is &quot;/usr/local/bin/git&quot;.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>run( ARGS )</dt> 
<dd>Just do it. <p>The &quot;run&quot; method returns 0 on success and a positive number on failure. See the section on EXIT CODES for details on the values.</p> <p>CPAN.pm sends all the good stuff either to STDOUT, or to a temp file if $CPAN::Be_Silent is set. I have to intercept that output so I can find out what happened.</p> <p>Stolen from File::Path::Expand</p> </dd>
</dl> <h2>EXIT VALUES</h2>
<p>The script exits with zero if it thinks that everything worked, or a positive number if it thinks that something failed. Note, however, that in some cases it has to divine a failure by the output of things it does not control. For now, the exit codes are vague:</p>

<pre>        1       An unknown error
        2       The was an external problem
        4       There was an internal problem with the script
        8       A module failed to install
</pre> <h2>TO DO</h2>
<p>* There is initial support for Log4perl if it is available, but I haven't gone through everything to make the NullLogger work out correctly if Log4perl is not installed.</p>
<p>* When I capture CPAN.pm output, I need to check for errors and report them to the user.</p>
<p>* Warnings switch</p>
<p>* Check then exit</p> <h2>BUGS</h2>
<p>* none noted</p> <h2>SEE ALSO</h2>
<p>CPAN, App::cpanminus</p> <h2>SOURCE AVAILABILITY</h2>
<p>This code is in Github in the CPAN.pm repository:</p>

<pre>        https://github.com/andk/cpanpm
</pre>
<p>The source used to be tracked separately in another GitHub repo, but the canonical source is now in the above repo.</p> <h2>CREDITS</h2>
<p>Japheth Cleaver added the bits to allow a forced install (&quot;-f&quot;).</p>
<p>Jim Brandt suggested and provided the initial implementation for the up-to-date and Changes features.</p>
<p>Adam Kennedy pointed out that exit() causes problems on Windows where this script ends up with a .bat extension</p>
<p>David Golden helps integrate this into the &quot;CPAN.pm&quot; repos.</p>
<p>Jim Keenan fixed up various issues with _download</p> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;bdfoy@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-2021, brian d foy, All Rights Reserved.</p>
<p>You may redistribute this under the same terms as Perl itself.</p>
