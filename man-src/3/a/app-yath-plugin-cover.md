---
title: "App::Yath::Plugin::Cover(3)"
name: "app-yath-plugin-cover"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-plugin-cover/"
description: "App::Yath::Plugin::Cover – Plugin to collect and report basic coverage data"
---

<p>App::Yath::Plugin::Cover – Plugin to collect and report basic coverage data</p> <h2>DESCRIPTION</h2>
<p>Simple coverage data, file and sub coverage only. Use Devel::Cover if you want deep coverage stats.</p> <h2>PROVIDED OPTIONS</h2> <h3>COMMAND OPTIONS</h3>
<p><i>Cover Options</i></p>
<dl> 
<dt>--cover-aggregator ByTest</dt> 
 
<dt>--cover-aggregator ByRun</dt> 
 
<dt>--cover-aggregator +Custom::Aggregator</dt> 
 
<dt>--cover-agg ByTest</dt> 
 
<dt>--cover-agg ByRun</dt> 
 
<dt>--cover-agg +Custom::Aggregator</dt> 
 
<dt>--no-cover-aggregator</dt> 
<dd>Choose a custom aggregator subclass</dd> 
<dt>--cover-class ARG</dt> 
 
<dt>--cover-class=ARG</dt> 
 
<dt>--no-cover-class</dt> 
<dd>Choose a Test2::Plugin::Cover subclass</dd> 
<dt>--cover-dirs ARG</dt> 
 
<dt>--cover-dirs=ARG</dt> 
 
<dt>--cover-dir ARG</dt> 
 
<dt>--cover-dir=ARG</dt> 
 
<dt>--no-cover-dirs</dt> 
<dd>NO DESCRIPTION - FIX ME <p>Can be specified multiple times</p> </dd> 
<dt>--cover-exclude-private</dt> 
 
<dt>--no-cover-exclude-private</dt> 
 
<dt>--cover-files</dt> 
 
<dt>--no-cover-files</dt> 
<dd>Use Test2::Plugin::Cover to collect coverage data for what files are touched by what tests. Unlike Devel::Cover this has very little performance impact (About 4% difference)</dd> 
<dt>--cover-from path/to/log.jsonl</dt> 
 
<dt>--cover-from http://example.com/coverage</dt> 
 
<dt>--cover-from path/to/coverage.jsonl</dt> 
 
<dt>--no-cover-from</dt> 
<dd>This can be a test log, a coverage dump (old style json or new jsonl format), or a url to any of the previous. Tests will not be run if the file/url is invalid.</dd> 
<dt>--cover-from-type json</dt> 
 
<dt>--cover-from-type jsonl</dt> 
 
<dt>--cover-from-type log</dt> 
 
<dt>--no-cover-from-type</dt> 
<dd>File type for coverage source. Usually it can be detected, but when it cannot be you should specify. &quot;json&quot; is old style single-blob coverage data, &quot;jsonl&quot; is the new by-test style, &quot;log&quot; is a logfile from a previous run.</dd> 
<dt>--cover-manager My::Coverage::Manager</dt> 
 
<dt>--no-cover-manager</dt> 
<dd>Coverage 'from' manager to use when coverage data does not provide one</dd> 
<dt>--cover-maybe-from path/to/log.jsonl</dt> 
 
<dt>--cover-maybe-from http://example.com/coverage</dt> 
 
<dt>--cover-maybe-from path/to/coverage.jsonl</dt> 
 
<dt>--no-cover-maybe-from</dt> 
<dd>This can be a test log, a coverage dump (old style json or new jsonl format), or a url to any of the previous. Tests will coninue if even if the coverage file/url is invalid.</dd> 
<dt>--cover-maybe-from-type json</dt> 
 
<dt>--cover-maybe-from-type jsonl</dt> 
 
<dt>--cover-maybe-from-type log</dt> 
 
<dt>--no-cover-maybe-from-type</dt> 
<dd>Same as &quot;from_type&quot; but for &quot;maybe_from&quot;. Defaults to &quot;from_type&quot; if that is specified, otherwise auto-detect</dd> 
<dt>--cover-metrics</dt> 
 
<dt>--no-cover-metrics</dt> 
 
<dt>--cover-types ARG</dt> 
 
<dt>--cover-types=ARG</dt> 
 
<dt>--cover-type ARG</dt> 
 
<dt>--cover-type=ARG</dt> 
 
<dt>--no-cover-types</dt> 
<dd>NO DESCRIPTION - FIX ME <p>Can be specified multiple times</p> </dd> 
<dt>--cover-write</dt> 
 
<dt>--cover-write=coverage.jsonl</dt> 
 
<dt>--cover-write=coverage.json</dt> 
 
<dt>--no-cover-write</dt> 
<dd>Create a json or jsonl file of all coverage data seen during the run (This implies --cover-files).</dd>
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
