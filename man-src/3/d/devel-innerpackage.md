---
title: "Devel::InnerPackage(3)"
name: "devel-innerpackage"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-innerpackage/"
description: "Devel::InnerPackage – find all the inner packages of a package"
---

<p>Devel::InnerPackage – find all the inner packages of a package</p> <h2>SYNOPSIS</h2>
<pre><code>    use Foo::Bar;
    use Devel::InnerPackage qw(list_packages);
    my @inner_packages = list_packages('Foo::Bar');</code></pre><h2>DESCRIPTION</h2>
<p>Given a file like this</p>

<pre>    package Foo::Bar;
    sub foo {}
    package Foo::Bar::Quux;
    sub quux {}
    package Foo::Bar::Quirka;
    sub quirka {}
    1;
</pre>
<p>then</p>

<pre>    list_packages('Foo::Bar');
</pre>
<p>will return</p>

<pre>    Foo::Bar::Quux
    Foo::Bar::Quirka
</pre> <h2>METHODS</h2> <h3>list_packages &lt;package name&gt;</h3>
<p>Return a list of all inner packages of that package.</p> <h2>AUTHOR</h2>
<p>Simon Wistow &lt;simon@thegestalt.org&gt;</p> <h2>COPYING</h2>
<p>Copyright, 2005 Simon Wistow</p>
<p>Distributed under the same terms as Perl itself.</p> <h2>BUGS</h2>
<p>None known.</p>
