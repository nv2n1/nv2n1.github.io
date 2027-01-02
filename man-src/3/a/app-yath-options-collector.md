---
title: "App::Yath::Options::Collector(3)"
name: "app-yath-options-collector"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-options-collector/"
description: "App::Yath::Options::Collector – collector options for Yath."
---

<p>App::Yath::Options::Collector – collector options for Yath.</p> <h2>DESCRIPTION</h2>
<p>This is where the command line options for the collector are defined.</p> <h2>PROVIDED OPTIONS</h2> <h3>COMMAND OPTIONS</h3>
<p><i>Collector Options</i></p>
<dl> 
<dt>--max-open-jobs 18</dt> 
 
<dt>--no-max-open-jobs</dt> 
<dd>Maximum number of jobs a collector can process at a time, if more jobs are pending their output will be delayed until the earlier jobs have been processed. (Default: double the -j value)</dd> 
<dt>--max-poll-events 1000</dt> 
 
<dt>--no-max-poll-events</dt> 
<dd>Maximum number of events to poll from a job before jumping to the next job. (Default: 1000)</dd>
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
