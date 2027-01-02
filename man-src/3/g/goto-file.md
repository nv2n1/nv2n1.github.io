---
title: "goto::file(3)"
name: "goto-file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-goto-file/"
description: "goto::file – Stop parsing the current file and move on to a different one."
---

<p>goto::file – Stop parsing the current file and move on to a different one.</p> <h2>DESCRIPTION</h2>
<p>It is rare, but there are times where you want to swap out the currently compiling file for a different one. This module does that. From the point you &quot;use&quot; the module perl will be parsing the new file instead of the original.</p> <h2>WHY?!</h2>
<p>This was created specifically for Test2::Harness which can preload modules and fork to run each test. The problem was that using &quot;do&quot; to execute the test files post-fork was resuling in extra frames in the stack trace... in other words there are a lot of tests that assume the test file is the bottom of the stack. This happens all the time, specially if stack traces need to be verified.</p>
<p>This module allows Test2::Harness to swap out the main script for the new file without adding a stack frame.</p> <h2>SYNOPSIS</h2>
<p>Plain and simple:</p><pre><code>    #!/usr/bin/perl
    use goto::file 'some_file.pl';
    die "This will never be seen!";
    __DATA__
    This data will not be seen by &lt;DATA&gt;</code></pre><p>More useful:</p><pre><code>    #!/usr/bin/perl
    BEGIN {
        my $file = should_switch_files();
        if ($file) {
            print "about to switch to file '$file'\n";
            require goto::file;
            goto::file-&gt;import($file);
        }
    }
    print "Did not go to a file\n";</code></pre><p>Another thing you can do:</p><pre><code>    use goto::file [
        'print "Hi!\n";',
        "exit 0",
    ];
    die "Will not get here";</code></pre><h2>NOTES</h2>
<dl> 
<dt>__DATA__ and &lt;DATA&gt;</dt> 
<dd>This module does its very best to make sure the data you get from &lt;DATA&gt; comes from the NEW file, and not the old. At the moment there are no known failure cases, but there could be some.</dd>
</dl> <h2>IMPLEMENTATION DETAILS</h2>
<p>This is a source filter. The source filter simply disgards the lines from the original file and instead feeds perl lines from the new file. There is also a small source injection at the start that sets up &quot;&lt;DATA&gt;&quot; and makes sure line numbers and file name are all correct.</p> <h2>SOURCE</h2>
<p>The source code repository for goto-file can be found at <i>http://github.com/exodist/goto-file/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2017 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
