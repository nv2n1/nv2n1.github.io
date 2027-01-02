---
title: "App::Yath::Tester(3)"
name: "app-yath-tester"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-tester/"
description: "App::Yath::Tester – Tools for testing yath"
---

<p>App::Yath::Tester – Tools for testing yath</p> <h2>DESCRIPTION</h2>
<p>This package provides utilities for running yath from within tests to verify its behavior. This is primarily used for integration testing of yath and for third party components.</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::Yath::Tester qw/yath/;
    my $result = yath(
        # Command and arguments
        command =&gt; 'test',
        args    =&gt; ['-pMyPlugin', 'path/to/test', ...],
        # Exit code we expect from yath
        exit =&gt; 0,
        # Subtest to verify results
        test =&gt; sub {
            my $result = shift;
            # Redundant since we have the exit check above
            is($result-&gt;{exit}, 0, "Verify exit");
            is($result-&gt;{output}, $expected_output, "Got the expected output from yath");
        },
    );</code></pre><h2>EXPORTS</h2>
<p>There are 2 exports from this module.</p> <h3>$result = yath(...)</h3>
<pre>    my $result = yath(
        # Command and arguments
        command =&gt; 'test',
        args    =&gt; ['-pMyPlugin', 'path/to/test', ...],
        # Exit code we expect from yath
        exit =&gt; 0,
        # Subtest to verify results
        test =&gt; sub {
            my $result = shift;
            # Redundant since we have the exit check above
            is($result-&gt;{exit}, 0, &quot;Verify exit&quot;);
            is($result-&gt;{output}, $expected_output, &quot;Got the expected output from yath&quot;);
        },
    );
</pre>
<p><i>ARGUMENTS</i></p>
<dl> 
<dt>cmd =&gt; $command</dt> 
 
<dt>command =&gt; $command</dt> 
<dd>Either 'cmd' or 'command' can be used. This argument takes a string that should be a command name.</dd> 
<dt>cli =&gt; \@ARGS</dt> 
 
<dt>args =&gt; \@ARGS</dt> 
<dd>Either 'cli' or 'args' can be used. If none are provided an empty arrayref is used. This argument takes an arrayref of arguments to the yath command.  <pre>    $ yath [PRE_COMMAND] [COMMAND] [ARGS]
    </pre> </dd> 
<dt>pre =&gt; \@ARGS</dt> 
 
<dt>pre_command =&gt; \@ARGS</dt> 
<dd>Either 'pre' or 'pre_command' can be used. An empty arrayref is used if none are provided. These are arguments provided to yath BEFORE the command on the command line.  <pre>    $ yath [PRE_COMMAND] [COMMAND] [ARGS]
    </pre> </dd> 
<dt>env =&gt; \%ENV</dt> 
<dd>Provide custom environment variable values to set before running the yath command.</dd> 
<dt>encoding =&gt; $encoding_name</dt> 
<dd>If you expect your yath command's output to be in a specific encoding you can specify it here to make sure the &quot;$result-&gt;{output}&quot; text has been read properly.</dd> 
<dt>test =&gt; sub { ... }</dt> 
 
<dt>tests =&gt; sub { ... }</dt> 
 
<dt>subtest =&gt; sub { ... }</dt> 
<dd>These 3 arguments are all aliases for the same thing, only one should be used. The codeblock will be called with $result as the onyl argument. The codeblock will be run as a subtest. If you specify the 'exit' argument that check will also happen in the same subtest.  <pre>    test =&gt; sub {
        my $result = shift;
        ... verify result ...
    },
    </pre> </dd> 
<dt>exit =&gt; $integer</dt> 
<dd>Verify that the yath command exited with the specified exit code. This check will be run in a subtest. If you specify a custom subtest then this check will appear to come from that subtest.</dd> 
<dt>debug =&gt; $integer</dt> 
<dd>Output debug info in realtime, depending on the $integer value this may include the output from the yath command being run.  <pre>    0 - No debugging
    1 - Output the command and other action being taken by the tool
    2 - Echo yath output as it happens
    </pre> </dd> 
<dt>inc =&gt; $bool</dt> 
<dd>This defaults to true. <p>When true the tool will look for a directory next to your test file with an identical name except that '.t' or '.t2' will be stripped from it. If that directory exists it will be added as a dev-lib to the yath command.</p> <p>If your test file is 't/foo/bar.t' then your yath command will look like this:</p>  <pre>    $ yath -D=t/foo/bar [PRE-COMMAND] [COMMAND] [ARGS]
    </pre> </dd> 
<dt>capture =&gt; $bool</dt> 
<dd>Defaults to true. <p>When true the yath output will be captured and put into &quot;$result-&gt;{output}&quot;.</p> </dd> 
<dt>log =&gt; $bool</dt> 
<dd>Defaults to false. <p>When true yath will be instructed to produce a log, the log will be accessible via &quot;$result-&gt;{log}&quot;. &quot;$result-&gt;{log}&quot; will be an instance of Test2::Harness::Util::File::JSONL.</p> </dd> 
<dt>no_app_path =&gt; $bool</dt> 
<dd>Default to false. <p>Normally &quot;-D=/path/to/lib&quot; is added to the yath command where '/path/to/lib' is the path the the lib dir App::Yath was loaded from. This normally insures the correct version of yath libraries is loaded.</p> <p>When this argument is set to true the path is not added.</p> </dd> 
<dt>lib =&gt; [...]</dt> 
<dd>This poorly named argument allows you to inject command line argumentes between &quot;perl&quot; and &quot;yath&quot; in the command.  <pre>    perl [LIB] path/to/yath [PRE-COMMAND] [COMMAND] [ARGS]
    </pre> </dd>
</dl>
<p><i>RESULT</i></p>
<p>The result hashref may containt he following fields depending on the arguments passed into yath().</p>
<dl> 
<dt>exit =&gt; $integer</dt> 
<dd>Exit value returned from yath.</dd> 
<dt>output =&gt; $string</dt> 
<dd>The output produced by the yath command.</dd> 
<dt>log =&gt; $jsonl_object</dt> 
<dd>An instance of Test2::Harness::Util::File::JSONL opened from the log file produced by the yath command. <p><b>Note:</b> By default no logging is done, you must specify the &quot;log =&gt; 1&quot; argument to enable it.</p> </dd>
</dl> <h3>$path = <b>make_example_dir()</b></h3>
<p>This will create a temporary directory with 't', 't2', and 'xt' subdirectories each of which will contain a single passing test.</p> <h2>SOURCE</h2>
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
