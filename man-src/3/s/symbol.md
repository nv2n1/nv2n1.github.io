---
title: "symbol(3)"
name: "symbol"
section: "3"
letter: "s"
url: "/docs/linux/man/3-symbol/"
description: "Symbol – manipulate Perl symbols and their names"
---

<p>Symbol – manipulate Perl symbols and their names</p> <h2>SYNOPSIS</h2>
<pre><code>    use Symbol;
    $sym = gensym;
    open($sym, '&lt;', "filename");
    $_ = &lt;$sym&gt;;
    # etc.
    ungensym $sym;      # no effect
    # replace *FOO{IO} handle but not $FOO, %FOO, etc.
    *FOO = geniosym;
    print qualify("x"), "\n";              # "main::x"
    print qualify("x", "FOO"), "\n";       # "FOO::x"
    print qualify("BAR::x"), "\n";         # "BAR::x"
    print qualify("BAR::x", "FOO"), "\n";  # "BAR::x"
    print qualify("STDOUT", "FOO"), "\n";  # "main::STDOUT" (global)
    print qualify(\*x), "\n";              # returns \*x
    print qualify(\*x, "FOO"), "\n";       # returns \*x
    use strict refs;
    print { qualify_to_ref $fh } "foo!\n";
    $ref = qualify_to_ref $name, $pkg;
    use Symbol qw(delete_package);
    delete_package('Foo::Bar');
    print "deleted\n" unless exists $Foo::{'Bar::'};</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Symbol::gensym&quot; creates an anonymous glob and returns a reference to it. Such a glob reference can be used as a file or directory handle.</p>
<p>For backward compatibility with older implementations that didn't support anonymous globs, &quot;Symbol::ungensym&quot; is also provided. But it doesn't do anything.</p>
<p>&quot;Symbol::geniosym&quot; creates an anonymous IO handle. This can be assigned into an existing glob without affecting the non-IO portions of the glob.</p>
<p>&quot;Symbol::qualify&quot; turns unqualified symbol names into qualified variable names (e.g. &quot;myvar&quot; -&gt; &quot;MyPackage::myvar&quot;). If it is given a second parameter, &quot;qualify&quot; uses it as the default package; otherwise, it uses the package of its caller. Regardless, global variable names (e.g. &quot;STDOUT&quot;, &quot;ENV&quot;, &quot;SIG&quot;) are always qualified with &quot;main::&quot;.</p>
<p>Qualification applies only to symbol names (strings). References are left unchanged under the assumption that they are glob references, which are qualified by their nature.</p>
<p>&quot;Symbol::qualify_to_ref&quot; is just like &quot;Symbol::qualify&quot; except that it returns a glob ref rather than a symbol name, so you can use the result even if &quot;use strict 'refs'&quot; is in effect.</p>
<p>&quot;Symbol::delete_package&quot; wipes out a whole package namespace. Note this routine is not exported by default--you may want to import it explicitly.</p> <h2>BUGS</h2>
<p>&quot;Symbol::delete_package&quot; is a bit too powerful. It undefines every symbol that lives in the specified package. Since perl, for performance reasons, does not perform a symbol table lookup each time a function is called or a global variable is accessed, some code that has already been loaded and that makes use of symbols in package &quot;Foo&quot; may stop working after you delete &quot;Foo&quot;, even if you reload the &quot;Foo&quot; module afterwards.</p>
