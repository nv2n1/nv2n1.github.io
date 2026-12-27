---
title: "Test2::Tools::Defer(3)"
name: "test2-tools-defer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-defer/"
description: "Test2::Tools::Defer – Write tests that get executed at a later time"
---

<p>Test2::Tools::Defer – Write tests that get executed at a later time</p> <h2>DESCRIPTION</h2>
<p>Sometimes you need to test things BEFORE loading the necessary functions. This module lets you do that. You can write tests, and then have them run later, after &quot;Test2&quot; is loaded. You tell it what test function to run, and what arguments to give it. The function name and arguments will be stored to be executed later. When ready, run do_def() to kick them off once the functions are defined.</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use Test2::Tools::Defer;
    BEGIN {
        def ok =&gt; (1, 'pass');
        def is =&gt; ('foo', 'foo', 'runs is');
        ...
    }
    use Test2::Tools::Basic;
    do_def(); # Run the tests
    # Declare some more tests to run later:
    def ok =&gt; (1, "another pass");
    ...
    do_def(); # run the new tests
    done_testing;</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>def function =&gt; @args;</dt> 
<dd>This will store the function name, and the arguments to be run later. Note that each package has a separate store of tests to run.</dd> 
<dt><b>do_def()</b></dt> 
<dd>This will run all the stored tests. It will also reset the list to be empty so you can add more tests to run even later.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
