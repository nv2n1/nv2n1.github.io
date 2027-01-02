---
title: "Test2::Harness::Renderer(3)"
name: "test2-harness-renderer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-renderer/"
description: "Test2::Harness::Renderer – Base class for Test2::Harness event renderers."
---

<p>Test2::Harness::Renderer – Base class for Test2::Harness event renderers.</p>  <h2>ATTRIBUTES</h2>
<p>These are set at construction time and cannot be changed.</p>
<dl> 
<dt>$settings = $renderer-&gt;settings</dt> 
<dd>Get the Test2::Harness::Settings reference.</dd> 
<dt>$int = $renderer-&gt;verbose</dt> 
<dd>Get the verbosity level.</dd> 
<dt>$bool = $renderer-&gt;progress</dt> 
<dd>True if progress indicators should be shown.</dd> 
<dt>$bool = $renderer-&gt;color</dt> 
<dd>True if color should be used.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$renderer-&gt;render_event($event)</dt> 
<dd>Called for every event. Return is ignored.</dd> 
<dt>$renderer-&gt;finish(%ARGS)</dt> 
<dd>Called once after testing is done. <p>%ARGS:</p> </dd> 
<dt>$renderer-&gt;signal($signal)</dt> 
<dd>Called when the rendering process receives a signal. This is your chance to do any cleanup or report the signal. This is not an event, you can ignore it. Do not exit or throw any exceptions here please.</dd>
</dl> <dl> 
<dt>settings =&gt; $settings</dt> 
<dd>Get the Test2::Harness::Settings reference.</dd> 
<dt>pass =&gt; $bool</dt> 
<dd>True if tests passed.</dd> 
<dt>tests_seen =&gt; $int</dt> 
<dd>Number of test files seen.</dd> 
<dt>asserts_seen =&gt; $int</dt> 
<dd>Number of assertions made.</dd> 
<dt>final_data =&gt; $final_data</dt> 
<dd>The final_data looks like this, note that some data may not be present if it is not applicable. The data structure can be as simple as &quot;{ pass =&gt; $bool }&quot;.  <pre>    {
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
</dl>  <h2>SOURCE</h2>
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
