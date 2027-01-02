---
title: "Perl6::Export::Attrs(3)"
name: "perl6-export-attrs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl6-export-attrs/"
description: "Perl6::Export::Attrs – The Perl 6 'is export(...)' trait as a Perl 5 attribute"
---

<p>Perl6::Export::Attrs – The Perl 6 'is export(...)' trait as a Perl 5 attribute</p> <h2>VERSION</h2>
<p>This document describes Perl6::Export::Attrs version 0.000006</p> <h2>SYNOPSIS</h2>
<pre><code>    package Some::Module;
    use Perl6::Export::Attrs;
    # Export &amp;foo by default, when explicitly requested,
    # or when the ':ALL' export set is requested...
    sub foo :Export(:DEFAULT) {
        print "phooo!";
    }
    # Export &amp;var by default, when explicitly requested,
    # or when the ':bees', ':pubs', or ':ALL' export set is requested...
    # the parens after 'is export' are like the parens of a qw(...)
    sub bar :Export(:DEFAULT :bees :pubs) {
        print "baaa!";
    }
    # Export &amp;baz when explicitly requested
    # or when the ':bees' or ':ALL' export set is requested...
    sub baz :Export(:bees) {
        print "baassss!";
    }
    # Always export &amp;qux 
    # (no matter what else is explicitly or implicitly requested)
    sub qux :Export(:MANDATORY) {
        print "quuuuuuuuux!";
    }
    # Allow the constant $PI to be exported when requested...
    use Readonly;
    Readonly our $PI :Export =&gt; 355/113;
    # Allow the variable $EPSILON to be always exported...
    our $EPSILON :Export( :MANDATORY ) = 0.00001;
    sub IMPORT {
        # This subroutine is called when the module is used (as usual),
        # but it is called after any export requests have been handled.
    };</code></pre><h2>DESCRIPTION</h2>
<p>Implements a Perl 5 native version of what the Perl 6 symbol export mechanism will look like (with some unavoidable restrictions).</p>
<p>It's very straightforward:</p>
<ul> <li>If you want a subroutine or package variable to be capable of being exported (when explicitly requested in the &quot;use&quot; arguments), you mark it with the &quot;:Export&quot; attribute.</li> <li>If you want a subroutine or package variable to be automatically exported when the module is used (without specific overriding arguments), you mark it with the :Export(:DEFAULT) attribute.</li> <li>If you want a subroutine or package variable to be automatically exported when the module is used (even if the user specifies overriding arguments), you mark it with the :Export(:MANDATORY) attribute.</li> <li>If the subroutine or package variable should also be exported when particular export groups are requested, you add the names of those export groups to the attribute's argument list.</li>
</ul>
<p>That's it.</p> <h3>&quot;IMPORT&quot; blocks</h3>
<p>Perl 6 replaces the &quot;import&quot; subroutine with an &quot;IMPORT&quot; block. It's analogous to a &quot;BEGIN&quot; or &quot;END&quot; block, except that it's executed every time the corresponding module is &quot;use&quot;'d.</p>
<p>The &quot;IMPORT&quot; block is passed the argument list that was specified on the &quot;use&quot; line that loaded the corresponding module, minus the arguments that were used to specify exports.</p>
<p>Note that, due to limitations in Perl 5, the &quot;IMPORT&quot; block provided by this module must be terminated by a semi-colon, unless it is the last statement in the file.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>%s does not export: %s\nuse %s failed</dt> 
<dd>You tried to import the specified subroutine or package variable, but the module didn't export it. Often caused by a misspelling, or forgetting to add an &quot;:Export&quot; attribute to the definition of the subroutine or variable in question.</dd> 
<dt>Bad tagset in :Export attribute at %s line %s: [%s]</dt> 
<dd>You tried to import a collection of items via a tagset, but the module didn't export any subroutines under that tagset. Is the tagset name misspelled (maybe you forgot the colon?).</dd> 
<dt>Can't export lexical %s variable at %s</dt> 
<dd>The module can only export package variables. You applied the &quot;:Export&quot; marker to a non-package variable (almost certainly to a lexical). Change the variable's &quot;my&quot; declarator to an &quot;our&quot;.</dd> 
<dt>Can't export anonymous subroutine at %s</dt> 
<dd>Although you <i>can</i> apply the &quot;:Export&quot; marker to an anonymous subroutine, it rarely makes any sense to do so, since that subroutine can't be exported without a name to export it as. Either give the subroutine a name, or make sure it's aliased to a named typeglob at compile-time (or, at least, before it's exported).</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Perl6::Export::Attrs requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>This module requires the Attribute::Handlers module to handle the attributes.</p> <h2>INCOMPATIBILITIES</h2>
<p>This module cannot be used with the Memoize CPAN module, because memoization replaces the original subroutine with a wrapper. Because the &quot;:Export&quot; attribute is applied to the original (not the wrapper), the memoized wrapper is not found by the exporter mechanism.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Note that the module does not support exporting lexical variables, since there is no way for the exporter mechanism to determine the name of a lexical and hence to export it.</p>
<p>Nor does this module support the numerous addition export modes that Perl 6 offers, such as export-as-lexical or export-as-state.</p>
<p>Please report any bugs or feature requests to &quot;bug-perl6-export-attrs@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
