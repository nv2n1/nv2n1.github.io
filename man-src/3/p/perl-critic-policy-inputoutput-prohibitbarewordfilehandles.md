---
title: "Perl::Critic::Policy::InputOutput::ProhibitBarewordFileHandles(3)"
name: "perl-critic-policy-inputoutput-prohibitbarewordfilehandles"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-prohibitbarewordfilehandles/"
description: "Perl::Critic::Policy::InputOutput::ProhibitBarewordFileHandles – Write \"open my $fh, q{<}, $filename;\" instead of \"open FH, q{<}, $filename;\"."
---

<p>Perl::Critic::Policy::InputOutput::ProhibitBarewordFileHandles – Write &quot;open my $fh, q{&lt;}, $filename;&quot; instead of &quot;open FH, q{&lt;}, $filename;&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Using bareword symbols to refer to file handles is particularly evil because they are global, and you have no idea if that symbol already points to some other file handle. You can mitigate some of that risk by &quot;local&quot;izing the symbol first, but that's pretty ugly. Since Perl 5.6, you can use an undefined scalar variable as a lexical reference to an anonymous filehandle. Alternatively, see the IO::Handle or IO::File or FileHandle modules for an object-oriented approach.</p>

<pre>    open FH, '&lt;', $some_file;           #not ok
    open my $fh, '&lt;', $some_file;       #ok
    my $fh = IO::File-&gt;new($some_file); #ok
</pre>
<p>There are three exceptions: STDIN, STDOUT and STDERR. These three standard filehandles are always package variables.</p>
<p>This policy also applies to the &quot;sysopen&quot; function as well.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>IO::Handle</p>
<p>IO::File</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2022 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
