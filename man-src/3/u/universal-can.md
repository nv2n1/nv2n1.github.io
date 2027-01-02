---
title: "UNIVERSAL::can(3)"
name: "universal-can"
section: "3"
letter: "u"
url: "/docs/linux/man/3-universal-can/"
description: "UNIVERSAL::can – work around buggy code calling UNIVERSAL::can() as a function"
---

<p>UNIVERSAL::can – work around buggy code calling UNIVERSAL::can() as a function</p> <h2>SYNOPSIS</h2>
<p>To use this module, simply:</p><pre><code>  use UNIVERSAL::can;</code></pre><h2>DESCRIPTION</h2>
<p>The UNIVERSAL class provides a few default methods so that all objects can use them. Object orientation allows programmers to override these methods in subclasses to provide more specific and appropriate behavior.</p>
<p>Some authors call methods in the UNIVERSAL class on potential invocants as functions, bypassing any possible overriding. This is wrong and you should not do it. Unfortunately, not everyone heeds this warning and their bad code can break your good code.</p>
<p>This module replaces &quot;UNIVERSAL::can()&quot; with a method that checks to see if the first argument is a valid invocant has its own &quot;can()&quot; method. If so, it gives a warning and calls the overridden method, working around buggy code. Otherwise, everything works as you might expect.</p>
<p>Some people argue that you must call &quot;UNIVERSAL::can()&quot; as a function because you don't know if your proposed invocant is a valid invocant. That's silly. Use &quot;blessed()&quot; from Scalar::Util if you want to check that the potential invocant is an object or call the method anyway in an &quot;eval&quot; block and check for failure (though check the exception <i>returned</i>, as a poorly-written &quot;can()&quot; method could break Liskov and throw an exception other than &quot;You can't call a method on this type of invocant&quot;).</p>
<p>Just don't break working code.</p> <h2>AUTHOR</h2>
<p>chromatic, &quot;&lt;chromatic@wgz.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-universal-can@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=UNIVERSAL-can&gt;. This will contact me, hold onto patches so I don't drop them, and will notify you of progress on your request as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Inspired by UNIVERSAL::isa by Yuval Kogman, Autrijus Tang, and myself.</p>
<p>Adam Kennedy has tirelessly made me tired by reporting potential bugs and suggesting ideas that found actual bugs.</p>
<p>Mark Clements helped to track down an invalid invocant bug.</p>
<p>Curtis &quot;Ovid&quot; Poe finally provided the inspiration I needed to clean up the interface.</p>
<p>Peter du Marchie van Voorthuysen identified and fixed a problem with calling &quot;SUPER::can&quot;.</p>
<p>Daniel LeWarne found and fixed a deep recursion error.</p>
<p>Norbert Buchmüller fixed an overloading bug in blessed invocants.</p>
<p>The Perl QA list had a huge... discussion... which inspired my realization that this module needed to do what it does now.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2005 - 2014, chromatic. This module is made available under the same terms as Perl 5.12.</p>
