---
title: "Perl::Critic::Policy::InputOutput::ProhibitBarewordDirHandles(3)"
name: "perl-critic-policy-inputoutput-prohibitbareworddirhandles"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-prohibitbareworddirhandles/"
description: "Perl::Critic::Policy::InputOutput::ProhibitBarewordDirHandles – Write \"opendir my $dh, $dirname;\" instead of \"opendir DH, $dirname;\"."
---

<p>Perl::Critic::Policy::InputOutput::ProhibitBarewordDirHandles – Write &quot;opendir my $dh, $dirname;&quot; instead of &quot;opendir DH, $dirname;&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Using bareword symbols to refer to directory handles is particularly evil because they are global, and you have no idea if that symbol already points to some other file or directory handle. You can mitigate some of that risk by &quot;local&quot;izing the symbol first, but that's pretty ugly. Since Perl 5.6, you can use an undefined scalar variable as a lexical reference to an anonymous file handle or directory handle. Alternatively, see the IO::Handle or IO::Dir modules for an object-oriented approach.</p>

<pre>    opendir DH, $some_dir;            #not ok
    opendir *DH, $some_dir;           #not ok
    opendir \*DH, $some_dir;          #not ok
    opendir local *DH, $some_dir;     #not ok
    opendir $dh, $some_dir;           #ok
    opendir my $dh, $some_dir;        #ok
    opendir our $dh, $some_dir;       #ok
    opendir local $dh, $some_dir;     #ok
    my $dh = IO::Dir-&gt;new($some_dir); #ok
</pre>
<p>And Perl7 will probably drop support for bareword filehandles.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::InputOutput::ProhibitBarewordFileHandles::Perl::Critic::Policy::InputOutput::ProhibitBarewordFileHandles</p>
<p>IO::Handle</p>
<p>IO::Dir</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;, &quot;github.com/pali&quot;, &quot;github.com/raforg&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011, 2021 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
