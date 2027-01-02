---
title: "Test2::Harness::Plugin(3)"
name: "test2-harness-plugin"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-plugin/"
description: "Test2::Harness::Plugin – Base class for Test2::Harness plugins."
---

<p>Test2::Harness::Plugin – Base class for Test2::Harness plugins.</p> <h2>DESCRIPTION</h2>
<p>This class holds the methods specific to Test2::Harness which is the backend. Most of the time you actually want to subclass App::Yath::Plugin which subclasses this class, and holds additional methods that apply to yath (the UI layer).</p> <h2>SYNOPSIS</h2>
<p>You probably want to subclass App::Yath::Plugin instead. This class here mainly exists to separate concerns, but is not something you should use directly.</p><pre><code>    package Test2::Harness::Plugin::MyPlugin;
    use parent 'Test2::Harness::Plugin';
    # ... Define methods
    1;</code></pre><h2>METHODS</h2>
<dl> 
<dt>$plugin-&gt;munge_search($input, $default_search, $settings)</dt> 
<dd>$input is an arrayref of files and/or directories provided at the command line. <p>$default_search is an arrayref with the default files/directories pulled in when nothing is specified at the command ine.</p> <p>$settings is an instance of Test2::Harness::Settings</p> </dd> 
<dt>$undef_or_inst = $plugin-&gt;claim_file($path, $settings)</dt> 
<dd>This is a chance for a plugin to claim a test file early, before Test2::Harness takes care of it. If your plugin does not want to claim the file just return undef. To claim the file return an instance of Test2::Harness::TestFile created with $path.</dd> 
<dt>$plugin-&gt;munge_files(\@tests, $settings)</dt> 
<dd>This is an opportunity for your plugin to modify the data for any test file that will be run. The first argument is an arrayref of Test2::Harness::TestFile objects.</dd> 
<dt>$hashref = $plugin-&gt;duration_data($settings, $test_names)</dt> 
<dd>If defined, this can return a hashref of duration data. This should return undef if no duration data is provided. The first plugin listed that provides duration data wins, no other plugins will be checked once duration data is obtained. <p>Example duration data:</p>  <pre>    {
        't/foo.t' =&gt; 'medium',
        't/bar.t' =&gt; 'short',
        't/baz.t' =&gt; 'long',
    }
    </pre> </dd> 
<dt>$hashref_or_arrayref = $plugin-&gt;coverage_data(\@changed)</dt> 
 
<dt>$hashref_or_arrayref = $plugin-&gt;<b>coverage_data()</b></dt> 
<dd>If defined, this can return a hashref of all coverage data, or an arrayref of tests that cover the tests listed in @changed. This should return undef if no coverage data is available. The first plugin to provide coverage data wins, no other plugins will be checked once coverage data has been obtained. <p>Examples:</p>  <pre>    [
        'foo.t',
        'bar.t',
        'baz.t',
    ]
    {
        'lib/Foo.pm' =&gt; [
            't/foo.t',
            't/integration.t',
        ],
        'lib/Bar.pm' =&gt; [
            't/bar.t',
            't/integration.t',
        ],
    }
    </pre> </dd> 
<dt>$plugin-&gt;post_process_coverage_tests($settings, \@tests)</dt> 
<dd>This is an opportunity for a plugin to do post-processing on the list of coverage tests to run. This is mainly useful to remove duplicates if multiple plugins add coverage data, or merging entries where applicable. This will be called after all plugins have generated their coverage test list. <p>Plugins may implement this without implementing <b>coverage_data()</b>, making this useful if you want to use a pre-existing coverage module and want to do post-processing on what it provides.</p> </dd> 
<dt>$plugin-&gt;inject_run_data(meta =&gt; $meta, fields =&gt; $fields, run =&gt; $run)</dt> 
<dd>This is a callback that lets your plugin add meta-data or custom fields to the run event. The meta-data and fields are available in the event log, and are particularily useful to App::Yath::UI.  <pre>    sub inject_run_data {
        my $class  = shift;
        my %params = @_;
        my $meta   = $params{meta};
        my $fields = $params{fields};
        # Meta-data is a hash, each plugin should define its own key, and put
        # data under that key
        $meta-&gt;{MyPlugin}-&gt;{stuff} = &quot;Stuff!&quot;;
        # Fields is an array of fields that a UI might want to display when showing the run.
        push @$fields =&gt; {name =&gt; 'MyPlugin', details =&gt; &quot;Human Friendly Stuff&quot;, raw =&gt; &quot;Less human friendly stuff&quot;, data =&gt; $all_the_stuff};
        return;
    }
    </pre> </dd> 
<dt>$plugin-&gt;setup($settings)</dt> 
<dd>This is a callback that lets you run setup logic when the runner starts. Note that in a persistent runner this is run once on startup, it is not run for each &quot;run&quot; command against the persistent runner.</dd> 
<dt>$plugin-&gt;teardown($settings)</dt> 
<dd>This is a callback that lets you run teardown logic when the runner stops. Note that in a persistent runner this is run once on termination, it is not run for each &quot;run&quot; command against the persistent runner.</dd> 
<dt>@files = $plugin-&gt;changed_files($settings)</dt> 
<dd>Get a list of files that have changed. Plugins are free to define what &quot;changed&quot; means. This may be used by the finder to determine what tests to run based on coverage data collected in previous runs. <p>Note that data from all <b>changed_files()</b> calls from all plugins will be merged.</p> </dd> 
<dt>($type, $value) = $plugin-&gt;changed_diff($settings)</dt> 
<dd>Generate a diff that can be used to calculate changed files/subs for which to run tests. Unlike <b>changed_files()</b>, only 1 diff will be used, first plugin listed that returns one wins. This is not run at all if a diff is provided via --changed-diff. <p>Diffs must be in the same format as this git command:</p>  <pre>    git diff -U1000000 -W --minimal BASE_BRANCH_OR_COMMIT
    </pre> <p>Some other diff formats may work by chance, but they are not dirfectly supported. In the future other diff formats may be directly supported, but not yet.</p> <p>The following return sets are allowed:</p> </dd>
</dl> <dl> 
<dt>file =&gt; string</dt> 
<dd>Path to a diff file</dd> 
<dt>diff =&gt; string</dt> 
<dd>In memory diff as a single string</dd> 
<dt>lines =&gt; \@lines</dt> 
<dd>Diff where each line is a seperate string in an arrayref.</dd> 
<dt>line_sub =&gt; sub { ... }</dt> 
<dd>Sub that returns one line per call and undef when there are no more lines</dd> 
<dt>handle =&gt; $FH</dt> 
<dd>A filehandle to the diff</dd>
</dl> 
<dl> 
<dt>$exit = $plugin-&gt;shellcall($settings, $name, $cmd)</dt> 
 
<dt>$exit = $plugin-&gt;shellcall($settings, $name, @cmd)</dt> 
<dd>This is essentially the same as system() except that STDERR and STDOUT are redirected to files that the yath collector will pick up so that any output from the command will be seen as events and will be part of the yath log. If no workspace is available this will not redirect IO and it will be identical to calling system(). <p>This is particularily useful in setup() and teardown() when running external commands, specially any that daemonize and continue to produce output after the setup/teardown method has completed.</p> <p>$name is required because it will be used for filenames, and will be used as the output tag (best to limit it to 8 characters).</p> </dd> 
<dt>$plugin-&gt;redirect_io($settings, $name)</dt> 
<dd><b>WARNING:</b> This must NEVER be called in a primary yath process. Only use this in forked processes that you control. If this is used in a main process it could hide ALL output. <p>This will redirect STDERR and STDOUT to files that will be picked up by the yath collector so that any output appears as proper yath events and will be included in the yath log.</p> <p>$name is required because it will be used for filenames, and will be used as the output tag (best to limit it to 8 characters).</p> </dd> 
<dt>$plugin-&gt;TO_JSON</dt> 
<dd>This is here as a bare minimum serialization method. It returns the plugin class name.</dd>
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
