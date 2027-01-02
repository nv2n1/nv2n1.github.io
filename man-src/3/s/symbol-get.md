---
title: "Symbol::Get(3)"
name: "symbol-get"
section: "3"
letter: "s"
url: "/docs/linux/man/3-symbol-get/"
description: "Symbol::Get – Read Perl’s symbol table programmatically"
---

<p>Symbol::Get – Read Perl’s symbol table programmatically</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    our $name = 'haha';
    our @list = ( 1, 2, 3 );
    our %hash = ( foo =&gt; 1, bar =&gt; 2 );
    use constant my_const =&gt; 'haha';
    use constant my_const_list =&gt; qw( a b c );
    sub doit { ... }
    my $name_sr = Symbol::Get::get('$Foo::name');    # \$name
    my $list_ar = Symbol::Get::get('@Foo::list');    # \@list
    my $hash_hr = Symbol::Get::get('%Foo::hash');    $ \%hash
    #Defaults to __PACKAGE__ if none is given:
    my $doit_cr = Symbol::Get::get('&amp;doit');
    #Constants:
    my $const_val = Symbol::Get::copy_constant('Foo::my_const');
    my @const_list = Symbol::Get::copy_constant('Foo::my_const_list');
    #The below return the same results since get_names() defaults
    #to the current package if none is given.
    my @names = Symbol::Get::get_names('Foo');      # keys %Foo::
    my @names = Symbol::Get::get_names();</code></pre><h2>DESCRIPTION</h2>
<p>Occasionally I have need to reference a variable programmatically. This module facilitates that by providing an easy, syntactic-sugar-y, read-only interface to the symbol table.</p>
<p>The SYNOPSIS above should pretty well cover usage.</p> <h2>ABOUT PERL CONSTANTS</h2>
<p>Previous versions of this module endorsed constructions like:</p>

<pre>    my $const_sr = Symbol::Get::get('Foo::my_const');
    my $const_ar = Symbol::Get::get('Foo::my_const_list');
</pre>
<p>… to read constants from the symbol table. This isn’t reliable across Perl versions, though, so don’t do it; instead, use copy_constant().</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Symbol::Values</dd>
</dl> <h2>LICENSE</h2>
<p>This module is licensed under the MIT License.</p>
