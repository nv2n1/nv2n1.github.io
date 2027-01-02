---
title: "Test2::Harness::Runner(3)"
name: "test2-harness-runner"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-runner/"
description: "Test2::Harness::Runner – Base class for test runners"
---

<p>Test2::Harness::Runner – Base class for test runners</p> <h2>DESCRIPTION</h2>
<p>This module does the heavy lifting of running all the tests.</p>
<p>You should never need to create an instance of the runner yourself. In most cases the runner module is exposed via a callback or a plugin affordance.</p> <h2>PUBLIC METHODS</h2> <h3>FROM SETTINGS</h3>
<p>These are attributesd with values set from the Test2::Harness::Settings instance created from command line arguments.</p>
<p>See App::Yath::Options::Runner for the most up to date documentation on these.</p>
<dl> 
<dt>$runner-&gt;includes</dt> 
 
<dt>$runner-&gt;tlib</dt> 
 
<dt>$runner-&gt;lib</dt> 
 
<dt>$runner-&gt;blib</dt> 
 
<dt>$runner-&gt;unsafe_inc</dt> 
 
<dt>$runner-&gt;use_fork</dt> 
 
<dt>$runner-&gt;preloads</dt> 
 
<dt>$runner-&gt;preload_threshold</dt> 
 
<dt>$runner-&gt;switches</dt> 
 
<dt>$runner-&gt;cover</dt> 
 
<dt>$runner-&gt;event_timeout</dt> 
 
<dt>$runner-&gt;post_exit_timeout</dt> 

</dl> <h3>FROM CONSTRUCTION</h3>
<p>These attributes are set when the runner is created.</p>
<dl> 
<dt>$path = $runner-&gt;dir</dt> 
<dd>Path to the working directory.</dd> 
<dt>$settings = $runner-&gt;settings</dt> 
<dd>The App::Yath::Settings instance.</dd> 
<dt>$coderef = $runner-&gt;fork_job_callback</dt> 
<dd>Callback used to spawn new tests via fork.</dd> 
<dt>$coderef = $runner-&gt;respawn_runner_callback</dt> 
<dd>Callback to restart the runner process.</dd> 
<dt>$bool = $runner-&gt;monitor_preloads</dt> 
<dd>True if preloads should be watched for changes.</dd> 
<dt>$int = $runner-&gt;jobs_todo</dt> 
<dd>A count of total jobs to run. This will always be 0 in a persistent runner.</dd>
</dl> <h3>OTHER PUBLIC METHODS</h3>
<p>If a method is not documented here then it is an implementation detail and you should not use it.</p>
<dl> 
<dt>$class = $runner-&gt;job_class</dt> 
<dd>Class for new test jobs.</dd> 
<dt>$preload = $runner-&gt;preloader</dt> 
<dd>Get the Test2::Harness::Runner::Preloader instance.</dd> 
<dt>$state = $runner-&gt;state</dt> 
<dd>Get the Test2::Harness::Runner::State instance.</dd> 
<dt>@list = $runner-&gt;all_libs</dt> 
<dd>Get all the libs that should be added to @INC by default. Note that specific runs and even specific tests can have custom paths on top of these.</dd>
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
