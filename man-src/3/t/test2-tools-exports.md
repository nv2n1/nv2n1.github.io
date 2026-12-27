---
title: "Test2::Tools::Exports(3)"
name: "test2-tools-exports"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-exports/"
description: "Test2::Tools::Exports – Tools for validating exporters."
---

<p>Test2::Tools::Exports – Tools for validating exporters.</p> <h2>DESCRIPTION</h2>
<p>These are tools for checking that symbols have been imported into your namespace.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Tools::Exports
    use Data::Dumper;
    imported_ok qw/Dumper/;
    not_imported_ok qw/dumper/;</code></pre><h2>EXPORTS</h2>
<p>All subs are exported by default.</p>
<dl> 
<dt>imported_ok(@SYMBOLS)</dt> 
<dd>Check that the specified symbols exist in the current package. This will not find inherited subs. This will only find symbols in the current package's symbol table. This <b>WILL NOT</b> confirm that the symbols were defined outside of the package itself.  <pre>    imported_ok( '$scalar', '@array', '%hash', '&amp;sub', 'also_a_sub' );
    </pre> <p>@SYMBOLS can contain any number of symbols. Each item in the array must be a string. The string should be the name of a symbol. If a sigil is present then it will search for that specified type, if no sigil is specified it will be used as a sub name.</p> </dd> 
<dt>not_imported_ok(@SYMBOLS)</dt> 
<dd>Check that the specified symbols do not exist in the current package. This will not find inherited subs. This will only look at symbols in the current package's symbol table.  <pre>    not_imported_ok( '$scalar', '@array', '%hash', '&amp;sub', 'also_a_sub' );
    </pre> <p>@SYMBOLS can contain any number of symbols. Each item in the array must be a string. The string should be the name of a symbol. If a sigil is present, then it will search for that specified type. If no sigil is specified, it will be used as a sub name.</p> </dd>
</dl> <h2>CAVEATS</h2>
<p>Before Perl 5.10, it is very difficult to distinguish between a package scalar that is undeclared vs declared and undefined. Currently &quot;imported_ok&quot; and &quot;not_imported_ok&quot; cannot see package scalars declared using &quot;our $var&quot; unless the variable has been assigned a defined value.</p>
<p>This will pass on recent perls, but fail on perls older than 5.10:</p>

<pre>    use Test2::Tools::Exports;
    our $foo;
    # Fails on perl onlder than 5.10
    imported_ok(qw/$foo/);
</pre>
<p>If $foo is imported from another module, or imported using &quot;use vars qw/$foo/;&quot; then it will work on all supported perl versions.</p>

<pre>    use Test2::Tools::Exports;
    use vars qw/$foo/;
    use Some::Module qw/$bar/;
    # Always works
    imported_ok(qw/$foo $bar/);
</pre> <h2>SOURCE</h2>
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
