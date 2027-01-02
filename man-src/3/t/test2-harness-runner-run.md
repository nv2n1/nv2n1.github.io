---
title: "Test2::Harness::Runner::Run(3)"
name: "test2-harness-runner-run"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-runner-run/"
description: "Test2::Harness::Runner::Run – Runner specific subclass of a test run."
---

<p>Test2::Harness::Runner::Run – Runner specific subclass of a test run.</p> <h2>DESCRIPTION</h2>
<p>Runner subclass of Test2::Harness::Run for use inside the runner.</p> <h2>METHODS</h2>
<p>In addition to the methods provided by Test2::Harness::Run, these are provided.</p>
<dl> 
<dt>$dir = $run-&gt;workdir</dt> 
<dd>Runner directory.</dd> 
<dt>$dir = $run-&gt;run_dir</dt> 
<dd>Directory specific to this run.</dd> 
<dt>$path = $run-&gt;jobs_file</dt> 
<dd>Path to the &quot;jobs.jsonl&quot; file.</dd> 
<dt>$fh = $run-&gt;jobs</dt> 
<dd>Filehandle to &quot;jobs.jsonl&quot;.</dd>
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
