---
title: "App::Yath(3)"
name: "app-yath"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath/"
description: "App::Yath – Yet Another Test Harness (Test2-Harness) Command Line Interface (CLI)"
---

<p>App::Yath – Yet Another Test Harness (Test2-Harness) Command Line Interface (CLI)</p> <h2>DESCRIPTION</h2>
<p>This is the primary documentation for &quot;yath&quot;, App::Yath, Test2::Harness.</p>
<p>The canonical source of up-to-date command options are the help output when using &quot;$ yath help&quot; and &quot;$ yath help COMMAND&quot;.</p>
<p>This document is mainly an overview of &quot;yath&quot; usage and common recipes.</p>
<p>App::Yath is an alternative to App::Prove, and Test2::Harness is an alternative to Test::Harness. It is not designed to replace Test::Harness/prove. Test2::Harness is designed to take full advantage of the rich data Test2 can provide. Test2::Harness is also able to use non-core modules and provide more functionality than prove can achieve with its restrictions.</p> <h2>PLATFORM SUPPORT</h2>
<p>Test2::Harness/App::Yath is is focused on unix-like platforms. Most development happens on linux, but bsd, macos, etc should work fine as well.</p>
<p>Patches are welcome for any/all platforms, but the primary author (Chad 'Exodist' Granum) does not directly develop against non-unix platforms.</p> <h3>WINDOWS</h3>
<p>Currently windows is not supported, and it is known that the package will not install on windows. Patches are be welcome, and it would be great if someone wanted to take on the windows-support role, but it is not a primary goal for the project.</p> <h2>OVERVIEW</h2>
<p>To use Test2::Harness, you use the &quot;yath&quot; command. Yath will find the tests (or use the ones you specify) and run them. As it runs, it will output diagnostic information such as failures. At the end, yath will print a summary of the test run.</p>
<p>&quot;yath&quot; can be thought of as a more powerful alternative to &quot;prove&quot; (Test::Harness)</p> <h2>RECIPES</h2>
<p>These are common recipes for using &quot;yath&quot;.</p> <h3>RUN PROJECT TESTS</h3>
<pre>    $ yath
</pre>
<p>Simply running yath with no arguments means &quot;Run all tests for the current project&quot;. Yath will look for tests in &quot;./t&quot;, &quot;./t2&quot;, and &quot;./test.pl&quot; and run any which are found.</p>
<p>Normally this implies the &quot;test&quot; command but will instead imply the &quot;run&quot; command if a persistent test runner is detected.</p> <h3>PRELOAD MODULES</h3>
<p>Yath has the ability to preload modules. Yath normally forks to start new tests, so preloading can reduce the time spent loading modules over and over in each test.</p>
<p>Note that some tests may depend on certain modules not being loaded. In these cases you can add the &quot;# HARNESS-NO-PRELOAD&quot; directive to the top of the test files that cannot use preload.</p>
<p><i>SIMPLE PRELOAD</i></p>
<p>Any module can be preloaded:</p>

<pre>    $ yath -PMoose
</pre>
<p>You can preload as many modules as you want:</p>

<pre>    $ yath -PList::Util -PScalar::Util
</pre>
<p><i>COMPLEX PRELOAD</i></p>
<p>If your preload is a subclass of Test2::Harness::Runner::Preload then more complex preload behavior is possible. See those docs for more info.</p> <h3>LOGGING</h3>
<p><i>RECORDING A LOG</i></p>
<p>You can turn on logging with a flag. The filename of the log will be printed at the end.</p>

<pre>    $ yath -L
    ...
    Wrote log file: test-logs/2017-09-12~22:44:34~1505281474~25709.jsonl
</pre>
<p>The event log can be quite large. It can be compressed with bzip2.</p>

<pre>    $ yath -B
    ...
    Wrote log file: test-logs/2017-09-12~22:44:34~1505281474~25709.jsonl.bz2
</pre>
<p>gzip compression is also supported.</p>

<pre>    $ yath -G
    ...
    Wrote log file: test-logs/2017-09-12~22:44:34~1505281474~25709.jsonl.gz
</pre>
<p>&quot;-B&quot; and &quot;-G&quot; both imply &quot;-L&quot;.</p>
<p><i>REPLAYING FROM A LOG</i></p>
<p>You can replay a test run from a log file:</p>

<pre>    $ yath test-logs/2017-09-12~22:44:34~1505281474~25709.jsonl.bz2
</pre>
<p>This will be significantly faster than the initial run as no tests are actually being executed. All events are simply read from the log, and processed by the harness.</p>
<p>You can change display options and limit rendering/processing to specific test jobs from the run:</p>

<pre>    $ yath test-logs/2017-09-12~22:44:34~1505281474~25709.jsonl.bz2 -v [TEST UUID(S)]
</pre>
<p>Note: This is done using the &quot;$ yath replay ...&quot; command. The &quot;replay&quot; command is implied if the first argument is a log file.</p> <h3>PER-TEST TIMING DATA</h3>
<p>The &quot;-T&quot; option will cause each test file to report how long it took to run.</p>

<pre>    $ yath -T
    ( PASSED )  job  1    t/yath_script.t
    (  TIME  )  job  1    Startup: 0.07692s | Events: 0.01170s | Cleanup: 0.00190s | Total: 0.09052s
</pre> <h3>PERSISTENT RUNNER</h3>
<p>yath supports starting a yath session that waits for tests to run. This is very useful when combined with preload.</p>
<p><i>STARTING</i></p>
<p>This starts the server. Many options available to the 'test' command will work here but not all. See &quot;$ yath help start&quot; for more info.</p>

<pre>    $ yath start
</pre>
<p><i>RUNNING</i></p>
<p>This will run tests using the persistent runner. By default, it will search for tests just like the 'test' command. Many options available to the &quot;test&quot; command will work for this as well. See &quot;$ yath help run&quot; for more details.</p>

<pre>    $ yath run
</pre>
<p><i>STOPPING</i></p>
<p>Stopping a persistent runner is easy.</p>

<pre>    $ yath stop
</pre>
<p><i>INFORMATIONAL</i></p>
<p>The &quot;which&quot; command will tell you which persistent runner will be used. Yath searches for the persistent runner in the current directory, then searches in parent directories until it either hits the root directory, or finds the persistent runner tracking file.</p>

<pre>    $ yath which
</pre>
<p>The &quot;watch&quot; command will tail the runner's log files.</p>

<pre>    $ yath watch
</pre>
<p><i>PRELOAD + PERSISTENT RUNNER</i></p>
<p>You can use preloads with the &quot;yath start&quot; command. In this case, yath will track all the modules pulled in during preload. If any of them change, the server will reload itself to bring in the changes. Further, modified modules will be blacklisted so that they are not preloaded on subsequent reloads. This behavior is useful if you are actively working on a module that is normally preloaded.</p> <h3>MAKING YOUR PROJECT ALWAYS USE YATH</h3>
<pre>    $ yath init
</pre>
<p>The above command will create &quot;test.pl&quot;. &quot;test.pl&quot; is automatically run by most build utils, in which case only the exit value matters. The generated &quot;test.pl&quot; will run &quot;yath&quot; and execute all tests in the &quot;./t&quot; and/or &quot;./t2&quot; directories. Tests in &quot;./t&quot; will ALSO be run by prove but tests in &quot;./t2&quot; will only be run by yath.</p> <h3>PROJECT-SPECIFIC YATH CONFIG</h3>
<p>You can write a &quot;.yath.rc&quot; file. The file format is very simple. Create a &quot;[COMMAND]&quot; section to start the configuration for a command and then provide any options normally allowed by it. When &quot;yath&quot; is run inside your project, it will use the config specified in the rc file, unless overridden by command line options.</p>
<p><b>Note:</b> You can also add pre-command options by placing them at the top of your config file <i>BEFORE</i> any &quot;[cmd]&quot; markers.</p>
<p>Comments start with a semi-colon.</p>
<p>Example .yath.rc:</p>

<pre>    -pFoo ; Load the 'foo' plugin before dealing with commands.
    [test]
    -B ;Always write a bzip2-compressed log
    [start]
    -PMoose ;Always preload Moose with a persistent runner
</pre>
<p>This file is normally committed into the project's repo.</p>
<p><i>SPECIAL PATH PSEUDO-FUNCTIONS</i></p>
<p>Sometimes you want to specify files relative to the .yath.rc so that the config option works from any subdirectory of the project. Other times you may wish to use a shell expansion. Sometimes you want both!</p>
<dl> 
<dt>rel(path/to/file)</dt> 
<dd> <pre>    -I rel(path/to/extra_lib)
    -I=rel(path/to/extra_lib)
    </pre> <p>This will take the path to &quot;.yath.rc&quot; and prefix it to the path inside rel(...). If for example you have &quot;/project/.yath.rc&quot; then the path would become &quot;/project/path/to/extra_lib&quot;.</p> </dd> 
<dt>glob(path/*/file)</dt> 
<dd> <pre>    --default-search glob(subprojects/*/t)
    --default-search=glob(subprojects/*/t)
    </pre> <p>This will add a &quot;--default-search $_&quot; for every item found in the glob. This uses the perl builtin function glob() under the hood.</p> </dd> 
<dt>relglob(path/*/file)</dt> 
<dd> <pre>    --default-search relglob(subprojects/*/t)
    --default-search=relglob(subprojects/*/t)
    </pre> <p>Same as glob() except paths are relative to the &quot;.yath.rc&quot; file.</p> </dd>
</dl> <h3>PROJECT-SPECIFIC YATH CONFIG USER OVERRIDES</h3>
<p>You can add a &quot;.yath.user.rc&quot; file. Format is the same as the regular &quot;.yath.rc&quot; file. This file will be read in addition to the regular config file. Directives in this file will come AFTER the directives in the primary config so it may be used to override config.</p>
<p>This file should not normally be committed to the project repo.</p> <h3>HARNESS DIRECTIVES INSIDE TESTS</h3>
<p>&quot;yath&quot; will recognise a number of directive comments placed near the top of test files. These directives should be placed after the &quot;#!&quot; line but before any real code.</p>
<p>Real code is defined as any line that does not start with use, require, BEGIN, package, or #</p>
<dl> 
<dt>good example 1</dt> 
<dd> <pre>    #!/usr/bin/perl
    # HARNESS-NO-FORK
    ...
    </pre> </dd> 
<dt>good example 2</dt> 
<dd> <pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    # HARNESS-NO-FORK
    ...
    </pre> </dd> 
<dt>bad example 1</dt> 
<dd> <pre>    #!/usr/bin/perl
    # blah
    # HARNESS-NO-FORK
    ...
    </pre> </dd> 
<dt>bad example 2</dt> 
<dd> <pre>    #!/usr/bin/perl
    print &quot;hi\n&quot;;
    # HARNESS-NO-FORK
    ...
    </pre> </dd>
</dl>
<p><i>HARNESS-NO-PRELOAD</i></p>

<pre>    #!/usr/bin/perl
    # HARNESS-NO-PRELOAD
</pre>
<p>Use this if your test will fail when modules are preloaded. This will tell yath to start a new perl process to run the script instead of forking with preloaded modules.</p>
<p>Currently this implies HARNESS-NO-FORK, but that may not always be the case.</p>
<p><i>HARNESS-NO-FORK</i></p>

<pre>    #!/usr/bin/perl
    # HARNESS-NO-FORK
</pre>
<p>Use this if your test file cannot run in a forked process, but instead must be run directly with a new perl process.</p>
<p>This implies HARNESS-NO-PRELOAD.</p>
<p><i>HARNESS-NO-STREAM</i></p>
<p>&quot;yath&quot; usually uses the Test2::Formatter::Stream formatter instead of TAP. Some tests depend on using a TAP formatter. This option will make &quot;yath&quot; use Test2::Formatter::TAP or Test::Builder::Formatter.</p>
<p><i>HARNESS-NO-IO-EVENTS</i></p>
<p>&quot;yath&quot; can be configured to use the Test2::Plugin::IOEvents plugin. This plugin replaces STDERR and STDOUT in your test with tied handles that fire off proper Test2::Event's when they are printed to. Most of the time this is not an issue, but any fancy tests or modules which do anything with STDERR or STDOUT other than print may have really messy errors.</p>
<p><b>Note:</b> This plugin is disabled by default, so you only need this directive if you enable it globally but need to turn it back off for select tests.</p>
<p><i>HARNESS-NO-TIMEOUT</i></p>
<p>&quot;yath&quot; will usually kill a test if no events occur within a timeout (default 60 seconds). You can add this directive to tests that are expected to trip the timeout, but should be allowed to continue.</p>
<p>NOTE: you usually are doing the wrong thing if you need to set this. See: &quot;HARNESS-TIMEOUT-EVENT&quot;.</p>
<p><i>HARNESS-TIMEOUT-EVENT 60</i></p>
<p>&quot;yath&quot; can be told to alter the default event timeout from 60 seconds to another value. This is the recommended alternative to HARNESS-NO-TIMEOUT</p>
<p><i>HARNESS-TIMEOUT-POSTEXIT 15</i></p>
<p>&quot;yath&quot; can be told to alter the default POSTEXIT timeout from 15 seconds to another value.</p>
<p>Sometimes a test will fork producing output in the child while the parent is allowed to exit. In these cases we cannot rely on the original process exit to tell us when a test is complete. In cases where we have an exit, and partial output (assertions with no final plan, or a plan that has not been completed) we wait for a timeout period to see if any additional events come into</p>
<p><i>HARNESS-DURATION-LONG</i></p>
<p>This lets you tell &quot;yath&quot; that the test file is long-running. This is primarily used when concurrency is turned on in order to run longer tests earlier, and concurrently with shorter ones. There is also a &quot;yath&quot; option to skip all long tests.</p>
<p>This duration is set automatically if HARNESS-NO-TIMEOUT is set.</p>
<p><i>HARNESS-DURATION-MEDIUM</i></p>
<p>This lets you tell &quot;yath&quot; that the test is medium.</p>
<p>This is the default duration.</p>
<p><i>HARNESS-DURATION-SHORT</i></p>
<p>This lets you tell &quot;yath&quot; That the test is short.</p>
<p><i>HARNESS-CATEGORY-ISOLATION</i></p>
<p>This lets you tell &quot;yath&quot; that the test cannot be run concurrently with other tests. Yath will hold off and run these tests one at a time after all other tests.</p>
<p><i>HARNESS-CATEGORY-IMMISCIBLE</i></p>
<p>This lets you tell &quot;yath&quot; that the test cannot be run concurrently with other tests of this class. This is helpful when you have multiple tests which would otherwise have to be run sequentially at the end of the run.</p>
<p>Yath prioritizes running these tests above HARNESS-CATEGORY-LONG.</p>
<p><i>HARNESS-CATEGORY-GENERAL</i></p>
<p>This is the default category.</p>
<p><i>HARNESS-CONFLICTS-XXX</i></p>
<p>This lets you tell &quot;yath&quot; that no other test of type XXX can be run at the same time as this one. You are able to set multiple conflict types and &quot;yath&quot; will honor them.</p>
<p>XXX can be replaced with any type of your choosing.</p>
<p>NOTE: This directive does not alter the category of your test. You are free to mark the test with LONG or MEDIUM in addition to this marker.</p>
<p><i>HARNESS-JOB-SLOTS 2</i></p>
<p><i>HARNESS-JOB-SLOTS 1 10</i></p>
<p>Specify a range of job slots needed for the test to run. If set to a single value then the test will only run if it can have the specified number of slots. If given a range the test will require at least the lower number of slots, and use up to the maximum number of slots.</p>
<dl> 
<dt>Example with multiple lines.</dt> 
<dd> <pre>    #!/usr/bin/perl
    # DASH and space are split the same way.
    # HARNESS-CONFLICTS-DAEMON
    # HARNESS-CONFLICTS  MYSQL
    ...
    </pre> </dd> 
<dt>Or on a single line.</dt> 
<dd> <pre>    #!/usr/bin/perl
    # HARNESS-CONFLICTS DAEMON MYSQL
    ...
    </pre> </dd>
</dl>
<p><i>HARNESS-RETRY-n</i></p>
<p>This lets you specify a number (minimum n=1) of retries on test failure for a specific test. HARNESS-RETRY-1 means a failing test will be run twice and is equivalent to HARNESS-RETRY.</p>
<p><i>HARNESS-NO-RETRY</i></p>
<p>Use this to avoid this test being retried regardless of your retry settings.</p> <h2>MODULE DOCS</h2>
<p>This section documents the App::Yath module itself.</p> <h3>SYNOPSIS</h3>
<p>In practice you should never need to write your own yath script, or construct an App::Yath instance, or even access themain instance when yath is running. However some aspects of doing so are documented here for completeness.</p>
<p>A minimum yath script looks like this:</p>

<pre>    BEGIN {
        package App::Yath:Script;
        require Time::HiRes;
        require App::Yath;
        require Test2::Harness::Settings;
        my $settings = Test2::Harness::Settings-&gt;new(
            harness =&gt; {
                orig_argv       =&gt; [@ARGV],
                orig_inc        =&gt; [@INC],
                script          =&gt; __FILE__,
                start           =&gt; Time::HiRes::time(),
                version         =&gt; $App::Yath::VERSION,
            },
        );
        my $app = App::Yath-&gt;new(
            argv    =&gt; \@ARGV,
            config  =&gt; {},
            settings =&gt; $settings,
        );
        $app-&gt;generate_run_sub('App::Yath::Script::run');
    }
    exit(App::Yath::Script::run());
</pre>
<p>It is important that most logic live in a BEGIN block. This is so that goto::file can be used post-fork to execute a test script.</p>
<p>The actual yath script is significantly more complicated with the following behaviors:</p>
<dl> 
<dt>pre-process essential arguments such as -D and no-scan-plugins</dt> 
 
<dt>re-exec with a different yath script if in developer mode and a local copy is found</dt> 
 
<dt>Parse the yath-rc config files</dt> 
 
<dt>gather and store essential startup information</dt> 

</dl> <h3>METHODS</h3>
<p>App::Yath does not provide many methods to use externally.</p>
<dl> 
<dt>$app-&gt;generate_run_sub($symbol_name)</dt> 
<dd>This tells App::Yath to generate a subroutine at the specified symbol name which can be run and be expected to return an exit value.</dd> 
<dt>$lib_path = $app-&gt;<b>app_path()</b></dt> 
<dd>Get the include directory App::Yath was loaded from.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
