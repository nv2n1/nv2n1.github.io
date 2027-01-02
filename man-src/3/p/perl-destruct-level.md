---
title: "Perl::Destruct::Level(3)"
name: "perl-destruct-level"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-destruct-level/"
description: "Perl::Destruct::Level – Allow to change perl's destruction level"
---

<p>Perl::Destruct::Level – Allow to change perl's destruction level</p> <h2>SYNOPSIS</h2>
<pre><code>    use Perl::Destruct::Level level =&gt; 1;
    my $current_destruct_level = Perl::Destruct::Level::get_destruct_level();</code></pre><h2>DESCRIPTION</h2>
<p>This module allows one to change perl's internal <i>destruction level</i>.</p>
<p>The default value of the destruct level is 0; it means that perl won't bother destroying all its internal data structures, but let the OS do the cleanup for it at exit.</p>
<p>For perls built with debugging support (&quot;-DDEBUGGING&quot;), an environment variable &quot;PERL_DESTRUCT_LEVEL&quot; allows one to control the destruction level. This modules enables to modify it on non-debugging perls too.</p>
<p>Relevant values recognized by perl are 1 and 2. Consult your source code to know exactly what they mean. Note that some embedded environments might extend the meaning of the destruction level for their own purposes: mod_perl does that, for example.</p> <h2>CAVEATS</h2>
<p>This module won't work when used from within an END block.</p>
<p>Loading the &quot;threads&quot; module will set the destruction level to 2. (This is to enable spawned threads to properly cleanup their objects.) Loading modules that load &quot;threads&quot;, even if they don't spawn threads, will also set the destruction level to 2. (A common example of such a module is &quot;Test::Builder&quot;.)</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2007 Rafael Garcia-Suarez. This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>perlrun, perlhack</p>
