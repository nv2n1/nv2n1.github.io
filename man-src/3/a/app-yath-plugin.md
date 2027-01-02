---
title: "App::Yath::Plugin(3)"
name: "app-yath-plugin"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-plugin/"
description: "App::Yath::Plugin – Base class for yath plugins"
---

<p>App::Yath::Plugin – Base class for yath plugins</p> <h2>DESCRIPTION</h2>
<p>This is a base class for yath plugins. Note this class also subclasses Test2::Harness::Plugin.</p>
<p>This class holds the methods specific to yath, which is the UI layer. Test2::Harness::Plugin holds the methods specific to Test2::Harness which is the backend.</p> <h2>SYNOPSIS</h2>
<pre><code>    package App::Yath::Plugin::MyPlugin;
    use parent 'App::Yath::Plugin';
    # ... Define methods
    1;</code></pre><p>Then to use it at the command line:</p><pre><code>    $ yath -pMyPlugin ...</code></pre><h2>NOTE ON INSTANCE VS CLASS</h2>
<p>None of the plugin base classes provide a new() method. By default plugins are not instantiated and only the plugin package name is passed around. All methods are then called on the class.</p>
<p>If you want your plugin to be instantiated as an object you need only define a new() method. If this method is defined yath will call it and create an instance. The instance created will then be used when calling all the methods.</p>
<p>To pass arguments to the constructor you can use &quot;yath -pYourPlugin=arg1,arg2,arg3...&quot;. Your plugin can also define options using App::Yath::Options which will be dropped into the $settings that get passed around.</p> <h2>METHODS</h2>
<p><b>Note:</b> See Test2::Harness::Plugin for additional method you can implement/override</p>
<dl> 
<dt>$plugin-&gt;handle_event($event, $settings)</dt> 
<dd>Called for every single event that yath sees. Note that this method is not defined by default for performance reasons, however it will be called if you define it.</dd> 
<dt>@sorted = $plugin-&gt;sort_files_2(settings =&gt; $settings, files =&gt; \@unsorted)</dt> 
<dd>This gives your plugin a chance to sort the files before they are added to the queue. Other things are done later to re-order the files optimally based on length or category, so this sort is just for initial job numbering, and to define a base order before optimization takes place. <p>All files to sort will be instances of Test2::Harness::TestFile.</p> <p>This method is normally left undefined, but will be called if you define it.</p> <p>If this is present then sort_files() will be ignored.</p> </dd> 
<dt>@sorted = $plugin-&gt;sort_files(@unsorted)</dt> 
<dd><b>DEPRECATED</b> Use sort_files_2() instead. <p>This gives your plugin a chance to sort the files before they are added to the queue. Other things are done later to re-order the files optimally based on length or category, so this sort is just for initial job numbering, and to define a base order before optimization takes place.</p> <p>All files to sort will be instances of Test2::Harness::TestFile.</p> <p>This method is normally left undefined, but will be called if you define it.</p> </dd> 
<dt>$plugin-&gt;finish(%args)</dt> 
<dd>This is what arguments are recieved:  <pre>    (
        settings     =&gt; $settings,                      # The settings
        final_data   =&gt; $final_data,                    # See below
        pass         =&gt; $pass ? 1 : 0,                  # Always a 0 or 1
        tests_seen   =&gt; $self-&gt;{+TESTS_SEEN} // 0,      # Integer 0 or greater
        asserts_seen =&gt; $self-&gt;{+ASSERTS_SEEN} // 0,    # Integer 0 or greater
    )
    </pre> <p>The final_data looks like this, note that some data may not be present if it is not applicable. The data structure can be as simple as &quot;{ pass =&gt; $bool }&quot;.</p>  <pre>    {
        pass =&gt; $pass,    # boolean, did the test run pass or fail?
        failed =&gt; [       # Jobs that failed, and did not pass on a retry
            [$job_id1, $file1],    # Failing job 1
            [$job_id2, $file2],    # Failing job 2
            ...
        ],
        retried =&gt; [               # Jobs that failed and were retried
            [$job_id1, $times_run1, $file1, $passed_eventually1],    # Passed_eventually is a boolean
            [$job_id2, $times_run2, $file2, $passed_eventually2],
            ...
        ],
        hatled =&gt; [                                                  # Jobs that caused the entire test suite to halt
            [$job_id1, $file1, $halt_reason1],                       # halt_reason is a human readible string
            [$job_id2, $file2, $halt_reason2],
        ],
    }
    </pre> </dd> 
<dt>$plugin-&gt;finalize($settings)</dt> 
<dd>This is called as late as possible before exit. This is mainly useful for outputting messages such as &quot;Extra log file written to ...&quot; which are best put at the end of output.</dd>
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
