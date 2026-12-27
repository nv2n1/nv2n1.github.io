---
title: "Test2::IPC::Driver::Files(3)"
name: "test2-ipc-driver-files"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-ipc-driver-files/"
description: "Test2::IPC::Driver::Files – Temp dir + Files concurrency model."
---

<p>Test2::IPC::Driver::Files – Temp dir + Files concurrency model.</p> <h2>DESCRIPTION</h2>
<p>This is the default, and fallback concurrency model for Test2. This sends events between processes and threads using serialized files in a temporary directory. This is not particularly fast, but it works everywhere.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::IPC::Driver::Files;
    # IPC is now enabled</code></pre><h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>T2_KEEP_TEMPDIR=0</dt> 
<dd>When true, the tempdir used by the IPC driver will not be deleted when the test is done.</dd> 
<dt>T2_TEMPDIR_TEMPLATE='test2-XXXXXX'</dt> 
<dd>This can be used to set the template for the IPC temp dir. The template should follow template specifications from File::Temp.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See Test2::IPC::Driver for methods.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
