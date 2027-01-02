---
title: "App::Yath::Options::Debug(3)"
name: "app-yath-options-debug"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-options-debug/"
description: "App::Yath::Options::Debug – Debug options for Yath"
---

<p>App::Yath::Options::Debug – Debug options for Yath</p> <h2>DESCRIPTION</h2>
<p>This is where debug related command line options live.</p> <h2>PROVIDED OPTIONS</h2> <h3>YATH OPTIONS (PRE-COMMAND)</h3>
<p><i>Help and Debugging</i></p>
<dl> 
<dt>--show-opts</dt> 
 
<dt>--no-show-opts</dt> 
<dd>Exit after showing what yath thinks your options mean</dd> 
<dt>--version</dt> 
 
<dt>-V</dt> 
 
<dt>--no-version</dt> 
<dd>Exit after showing a helpful usage message</dd>
</dl> <h3>COMMAND OPTIONS</h3>
<p><i>Help and Debugging</i></p>
<dl> 
<dt>--dummy</dt> 
 
<dt>-d</dt> 
 
<dt>--no-dummy</dt> 
<dd>Dummy run, do not actually execute anything <p>Can also be set with the following environment variables: &quot;T2_HARNESS_DUMMY&quot;</p> </dd> 
<dt>--help</dt> 
 
<dt>-h</dt> 
 
<dt>--no-help</dt> 
<dd>exit after showing help information</dd> 
<dt>--interactive</dt> 
 
<dt>-i</dt> 
 
<dt>--no-interactive</dt> 
<dd>Use interactive mode, 1 test at a time, stdin forwarded to it</dd> 
<dt>--keep-dirs</dt> 
 
<dt>--keep_dir</dt> 
 
<dt>-k</dt> 
 
<dt>--no-keep-dirs</dt> 
<dd>Do not delete directories when done. This is useful if you want to inspect the directories used for various commands.</dd> 
<dt>--procname-prefix ARG</dt> 
 
<dt>--procname-prefix=ARG</dt> 
 
<dt>--no-procname-prefix</dt> 
<dd>Add a prefix to all proc names (as seen by ps).</dd> 
<dt>--summary</dt> 
 
<dt>--summary=/path/to/summary.json</dt> 
 
<dt>--no-summary</dt> 
<dd>Write out a summary json file, if no path is provided 'summary.json' will be used. The .json extension is added automatically if omitted.</dd>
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
