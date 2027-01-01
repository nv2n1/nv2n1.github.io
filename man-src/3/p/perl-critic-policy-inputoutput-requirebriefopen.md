---
title: "Perl::Critic::Policy::InputOutput::RequireBriefOpen(3)"
name: "perl-critic-policy-inputoutput-requirebriefopen"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-requirebriefopen/"
description: "Perl::Critic::Policy::InputOutput::RequireBriefOpen – Close filehandles as soon as possible after opening them."
---

<p>Perl::Critic::Policy::InputOutput::RequireBriefOpen – Close filehandles as soon as possible after opening them.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>One way that production systems fail unexpectedly is by running out of filehandles. Filehandles are a finite resource on every operating system that I'm aware of, and running out of them is virtually impossible to recover from. The solution is to not run out in the first place. What causes programs to run out of filehandles? Usually, it's leaks: you open a filehandle and forget to close it, or just wait a really long time before closing it.</p>
<p>This problem is rarely exposed by test systems, because the tests rarely run long enough or have enough load to hit the filehandle limit. So, the best way to avoid the problem is 1) always close all filehandles that you open and 2) close them as soon as is practical.</p>
<p>This policy takes note of calls to open() where there is no matching close() call within &quot;N&quot; lines of code. If you really need to do a lot of processing on an open filehandle, then you can move that processing to another method like this:</p>

<pre>    sub process_data_file {
        my ($self, $filename) = @_;
        open my $fh, '&lt;', $filename
            or croak 'Failed to read datafile ' .  $filename . '; ' . $OS_ERROR;
        $self-&gt;_parse_input_data($fh);
        close $fh;
        return;
    }
    sub _parse_input_data {
        my ($self, $fh) = @_;
        while (my $line = &lt;$fh&gt;) {
            ...
        }
        return;
    }
</pre>
<p>As a special case, this policy also allows code to return the filehandle after the &quot;open&quot; instead of closing it. Just like the close, however, that &quot;return&quot; has to be within the right number of lines. From there, you're on your own to figure out whether the code is promptly closing the filehandle.</p>
<p>The STDIN, STDOUT, and STDERR handles are exempt from this policy.</p> <h2>CONFIGURATION</h2>
<p>This policy allows close() invocations to be up to &quot;N&quot; lines after their corresponding open() calls, where &quot;N&quot; defaults to 9. You can override this to set it to a different number with the &quot;lines&quot; setting. To do this, put entries in a <i>.perlcriticrc</i> file like this:</p>

<pre>  [InputOutput::RequireBriefOpen]
  lines = 5
</pre> <h2>CAVEATS</h2> <h3>&quot;IO::File-&gt;new&quot;</h3>
<p>This policy only looks for explicit &quot;open&quot; calls. It does not detect calls to &quot;CORE::open&quot; or &quot;IO::File-&gt;new&quot; or the like.</p> <h3>Is it the right lexical?</h3>
<p>We don't currently check for redeclared filehandles. So the following code is false negative, for example, because the outer scoped filehandle is not closed:</p>

<pre>    open my $fh, '&lt;', $file1 or croak;
    if (open my $fh, '&lt;', $file2) {
        print &lt;$fh&gt;;
        close $fh;
    }
</pre>
<p>This is a contrived example, but it isn't uncommon for people to use $fh for the name of the filehandle every time. Perhaps it's time to think of better variable names...</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
