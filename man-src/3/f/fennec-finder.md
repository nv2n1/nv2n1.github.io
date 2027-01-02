---
title: "Fennec::Finder(3)"
name: "fennec-finder"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fennec-finder/"
description: "Fennec::Finder – Create one .t file to find all .pm test files."
---

<p>Fennec::Finder – Create one .t file to find all .pm test files.</p> <h2>DESCRIPTION</h2>
<p>Originally Fennec made use of a runner loaded in t/Fennec.t that sought out test files (modules) to run. This modules provides similar, but greatly simplified functionality.</p> <h2>SYNOPSIS</h2>
<p>Fennec.t:</p><pre><code>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Fennec::Finder;
    run();</code></pre><p>This will find all .pm and .ft files under t/ and load them. Any that contain Fennec tests will register themselves to be run once run() is called.</p><p>Warning, if you have .pm files in t/ that are not tests they will also be loaded, if any of these have interactions with the packages you are testing you must account for them.</p><h2>CUSTOMISATIONS</h2> <h3>SEARCH PATHS</h3>
<p>When you &quot;use Fennec::Finder;&quot; the './t/' directory will be searched if it exists, otherwise the './' directory will be used. You may optionally provide alternate paths at use time: &quot;use Fennec::Finder './Fennec', './SomeDir';&quot;</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Fennec::Finder './Fennec', './SomeDir';
    run();
</pre> <h3>FILE VALIDATION</h3>
<p>If you wish to customize which files are loaded you may subclass Fennec::Finder and override the &quot;validate_file( $file )&quot; method. This method takes the filename to verify as an argument. Return true if the file should be loaded, false if it should not. Currently the only check is that the filename ends with a &quot;.pm&quot;.</p> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 Chad Granum</p>
<p>Fennec is free software; Standard perl license.</p>
<p>Fennec is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
