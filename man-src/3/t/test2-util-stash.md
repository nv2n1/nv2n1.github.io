---
title: "Test2::Util::Stash(3)"
name: "test2-util-stash"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util-stash/"
description: "Test2::Util::Stash – Utilities for manipulating stashes and globs."
---

<p>Test2::Util::Stash – Utilities for manipulating stashes and globs.</p> <h2>DESCRIPTION</h2>
<p>This is a collection of utilities for manipulating and inspecting package stashes and globs.</p> <h2>EXPORTS</h2>
<dl> 
<dt>$stash = get_stash($package)</dt> 
<dd>Gets the package stash. This is the same as &quot;$stash = \%Package::Name::&quot;.</dd> 
<dt>$sym_spec = parse_symbol($symbol)</dt> 
 
<dt>$sym_spec = parse_symbol($symbol, $package)</dt> 
<dd>Parse a symbol name, and return a hashref with info about the symbol. <p>$symbol can be a simple name, or a fully qualified symbol name. The sigil is optional, and &quot;&amp;&quot; is assumed if none is provided. If $symbol is fully qualified, and $package is also provided, then the package of the symbol must match the $package.</p> <p>Returns a structure like this:</p>  <pre>    return {
        name    =&gt; 'BAZ',
        sigil   =&gt; '$',
        type    =&gt; 'SCALAR',
        symbol  =&gt; '&amp;Foo::Bar::BAZ',
        package =&gt; 'Foo::Bar',
    };
    </pre> </dd> 
<dt>$glob_ref = get_glob($symbol)</dt> 
 
<dt>$glob_ref = get_glob($symbol, $package)</dt> 
<dd>Get a glob ref. Arguments are the same as for &quot;parse_symbol&quot;.</dd> 
<dt>$ref = get_symbol($symbol)</dt> 
 
<dt>$ref = get_symbol($symbol, $package)</dt> 
<dd>Get a reference to the symbol. Arguments are the same as for &quot;parse_symbol&quot;.</dd> 
<dt>$ref = purge_symbol($symbol)</dt> 
 
<dt>$ref = purge_symbol($symbol, $package)</dt> 
<dd>Completely remove the symbol from the package symbol table. Arguments are the same as for &quot;parse_symbol&quot;. A reference to the removed symbol is returned.</dd> 
<dt>$sig = slot_to_sig($slot)</dt> 
<dd>Convert a slot (like 'SCALAR') to a sigil (like '$').</dd> 
<dt>$slot = sig_to_slot($sig)</dt> 
<dd>Convert a sigil (like '$') to a slot (like 'SCALAR').</dd>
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
