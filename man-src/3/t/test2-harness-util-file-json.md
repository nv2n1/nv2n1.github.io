---
title: "Test2::Harness::Util::File::JSON(3)"
name: "test2-harness-util-file-json"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-util-file-json/"
description: "Test2::Harness::Util::File::JSON – Utility class for a JSON file."
---

<p>Test2::Harness::Util::File::JSON – Utility class for a JSON file.</p> <h2>DESCRIPTION</h2>
<p>Subclass of Test2::Harness::Util::File which automatically handles encoding/decoding JSON data.</p> <h2>SYNOPSIS</h2>
<pre><code>    require Test2::Harness::Util::File::JSON;
    my $file = Test2::Harness::Util::File::JSON-&gt;new(name =&gt; '/path/to/file.json');
    $hash = $file-&gt;read;
    # or
    $$file-&gt;write({...});</code></pre><h2>SEE ALSO</h2>
<p>See the base class Test2::Harness::Util::File for methods.</p> <h2>SOURCE</h2>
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
