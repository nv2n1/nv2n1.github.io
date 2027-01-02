---
title: "Perl6::Export(3)"
name: "perl6-export"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl6-export/"
description: "Perl6::Export – Implements the Perl 6 'is export(...)' trait"
---

<p>Perl6::Export – Implements the Perl 6 'is export(...)' trait</p> <h2>SYNOPSIS</h2>
<pre><code>    # Perl 5 code...
    package Some::Module;
    use Perl6::Export;
    # Export &amp;foo by default, when explicitly requested,
    # or when the ':ALL' export set is requested...
    sub foo is export(:DEFAULT) {
        print "phooo!";
    }
    # Export &amp;bar by default, when explicitly requested,
    # or when the ':bees', ':pubs', or ':ALL' export set is requested...
    # the parens after 'is export' are like the parens of a qw(...)
    sub bar is export(:DEFAULT :bees :pubs) {
        print "baaa!";
    }
    # Export &amp;baz when explicitly requested
    # or when the ':bees' or ':ALL' export set is requested...
    sub baz is export(:bees) {
        print "baassss!";
    }
    # Always export &amp;qux 
    # (no matter what else is explicitly or implicitly requested)
    sub qux is export(:MANDATORY) {
        print "quuuuuuuuux!";
    }
    IMPORT {
        # This block is called when the module is used (as usual),
        # but it is called after any export requests have been handled.
        # Those requests will have been stripped from its @_ argument list
    }</code></pre><h2>DESCRIPTION</h2>
<p>Implements what I hope the Perl 6 symbol export mechanism might look like.</p>
<p>It's very straightforward:</p>
<ul> <li>If you want a subroutine to be capable of being exported (when explicitly requested in the &quot;use&quot; arguments), you mark it with the &quot;is export&quot; trait.</li> <li>If you want a subroutine to be automatically exported when the module is used (without specific overriding arguments), you mark it with the &quot;is export(:DEFAULT)&quot; trait.</li> <li>If you want a subroutine to be automatically exported when the module is used (even if the user specifies overriding arguments), you mark it with the &quot;is export(:MANDATORY)&quot; trait.</li> <li>If the subroutine should also be exported when particular export groups are requested, you add the names of those export groups to the trait's argument list.</li>
</ul>
<p>That's it.</p> <h3>&quot;IMPORT&quot; blocks</h3>
<p>Perl 6 replaces the &quot;import&quot; subroutine with an &quot;IMPORT&quot; block. It's analogous to a &quot;BEGIN&quot; or &quot;END&quot; block, except that it's executed every time the corresponding module is &quot;use&quot;'d.</p>
<p>Perl6::Export honours either the Perl5-ish:</p>

<pre>    sub import {...}
</pre>
<p>or the equivalent Perl6-ish:</p>

<pre>    IMPORT {...}
</pre>
<p>In either case the subroutine/block is passed the argument list that was specified on the &quot;use&quot; line that loaded the corresponding module. However, any export specifications (names of subroutines or tagsets to be exported) will have already been removed from that argument list before &quot;import&quot;/&quot;IMPORT&quot; receives it.</p> <h2>WARNING</h2>
<p>The syntax and semantics of Perl 6 is still being finalized and consequently is at any time subject to change. That means the same caveat applies to this module.</p> <h2>DEPENDENCIES</h2>
<p>Requires Filter::Simple</p> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Does not yet handle the export of variables. The author personally believes this is a feature, rather than a bug.</p>
<p>Comments, suggestions, and patches welcome.</p> <h2>COPYRIGHT</h2>
<pre> Copyright (c) 2003, Damian Conway. All Rights Reserved.
 This module is free software. It may be used, redistributed
    and/or modified under the same terms as Perl itself.
</pre>
