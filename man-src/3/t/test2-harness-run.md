---
title: "Test2::Harness::Run(3)"
name: "test2-harness-run"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-run/"
description: "Test2::Harness::Run – Representation of a set of tests to run, and their options."
---

<p>Test2::Harness::Run – Representation of a set of tests to run, and their options.</p>  <h2>ATTRIBUTES</h2>
<p>These are set at construction time and cannot be modified.</p>
<p>See App::Yath::Options::Run for more documentation on these.</p> <h3>FROM OPTIONS</h3>
<dl> 
<dt>$bool = $run-&gt;author_testing</dt> 
 
<dt>$hashref = $run-&gt;env_vars</dt> 
 
<dt>$bool = $run-&gt;event_uuids</dt> 
 
<dt>$arrayref = $run-&gt;fields</dt> 
 
<dt>$string = $run-&gt;input</dt> 
 
<dt>$path = $run-&gt;input_file</dt> 
 
<dt>$bool = $run-&gt;io_events</dt> 
 
<dt>$arrayref = $run-&gt;links</dt> 
 
<dt>$arrayref = $run-&gt;load</dt> 
 
<dt>$hashref = $run-&gt;load_import</dt> 
 
<dt>$bool = $run-&gt;mem_usage</dt> 
 
<dt>$int = $run-&gt;retry</dt> 
 
<dt>$bool = $run-&gt;retry_isolated</dt> 
 
<dt>$string = $run-&gt;run_id</dt> 
 
<dt>$arrayref = $run-&gt;test_args</dt> 
 
<dt>$bool = $run-&gt;unsafe_inc</dt> 
 
<dt>$bool = $run-&gt;use_stream</dt> 

</dl> <h3>OTHER</h3>
<dl> 
<dt>$hashref = $run-&gt;meta</dt> 
<dd>meta-data plugins may have attached.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$path = $run-&gt;run_dir($workdir)</dt> 
<dd>Returns the path &quot;$workdir/$run_id&quot;.</dd> 
<dt>$hashref = $run-&gt;queue_item(\@PLUGINS)</dt> 
<dd>Gets the queue item that represents this object.</dd>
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
