---
title: "Symbol::Global::Name(3)"
name: "symbol-global-name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-symbol-global-name/"
description: "Symbol::Global::Name – finds name and type of a global variable"
---

<p>Symbol::Global::Name – finds name and type of a global variable</p> <h2>SYNOPSIS</h2>
<pre><code>    package My;
    our $VERSION = '0.1';
    use Symbol::Global::Name;
    print Symbol::Global::Name-&gt;find( \$VERSION );
    # prints '$My::VERSION'</code></pre><h2>DESCRIPTION</h2>
<p>Lookups symbol table to find an element by reference.</p> <h2>METHODS</h2> <h3>find</h3>
<pre>    Symbol::Global::Name-&gt;find( \$VERSION );
    Symbol::Global::Name-&gt;find( \$VERSION, package =&gt; 'My::Package' );
    Symbol::Global::Name-&gt;find( reference =&gt; \$VERSION );
    Symbol::Global::Name-&gt;find( reference =&gt; \$VERSION, package =&gt; 'My::Package' );
</pre>
<p>Takes a reference and optional package name. Returns name of the referenced variable as long as it's in the package or sub-package and it's a global variable. Returned name is prefixed with type sigil, eg. '$', '@', '%', '&amp;' or '*'.</p> <h2>AUTHOR</h2>
<p>Ruslan Zakirov &lt;ruz@bestpractical.com&gt;</p> <h2>LICENSE</h2>
<p>Under the same terms as perl itself.</p>
