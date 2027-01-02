---
title: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitBarewordDoubleColon(3)"
name: "perl-critic-policy-valuesandexpressions-prohibitbareworddoublecolon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-prohibitbareworddoublecolon/"
description: "Perl::Critic::Policy::ValuesAndExpressions::ProhibitBarewordDoubleColon – don't use Foo:: style barewords"
---

<p>Perl::Critic::Policy::ValuesAndExpressions::ProhibitBarewordDoubleColon – don't use Foo:: style barewords</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It asks you not to use the double-colon bareword like</p>

<pre>    $class = Foo::Bar::;     # bad
</pre>
<p>but instead a plain string</p>

<pre>    $class = 'Foo::Bar';     # ok
</pre>
<p>This is intended as a building block for a restricted coding style, or a matter of personal preference if you think the &quot;::&quot; is a bit obscure and that it's clearer to write a string when you mean a string. On that basis the policy is lowest severity and under the &quot;cosmetic&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p> <h3>Indirect Object Syntax</h3>
<p>By default a double-colon is allowed in the indirect object syntax (see &quot;Indirect Object Syntax&quot; in perlobj).</p>

<pre>    my $obj = new Foo::Bar:: $arg1,$arg2;   # ok
</pre>
<p>This is because &quot;::&quot; there is important to disambiguate a class name &quot;Foo::Bar&quot; from a function Foo::Bar(), ie. function Bar() in package &quot;Foo&quot;.</p>
<p>Whether you actually want indirect object syntax is a matter for other policies, like &quot;ProhibitIndirectSyntax&quot;. If you don't want the double-colon bareword then change to arrow style &quot;Foo::Bar-&gt;new($arg,...)&quot;.</p> <h3>Double-Colon Advantages</h3>
<p>The &quot;::&quot; bareword is for use on package names, not general bareword quoting. If there's no such package at compile time a warning is given (see &quot;Bareword &quot;%s&quot; refers to nonexistent package&quot; in perldiag)</p>

<pre>    my $class = No::Such::Package::;  # Perl warning
</pre>
<p>This warning can help pick up typos, though it relies on relevant packages being loaded at compile-time (ie. &quot;BEGIN&quot;). If the package is loaded by a &quot;require&quot; at runtime then the warning fires even though the code runs correctly. For reference, a warning isn't given for the indirect object syntax, which rather limits its benefit.</p> <h3>Disabling</h3>
<p>If you don't care about this you can always disable &quot;ProhibitBarewordDoubleColon&quot; from your <i>.perlcriticrc</i> in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-ValuesAndExpressions::ProhibitBarewordDoubleColon]
</pre> <h2>CONFIGURATION</h2>
<dl> 
<dt>&quot;allow_indirect_syntax&quot; (boolean, default true)</dt> 
<dd>If true then allow double-colon in the indirect object syntax as shown above. If false then report double-colons everywhere as violations  <pre>    # bad under allow_indirect_syntax=false
    my $obj = new Foo::Bar:: $arg1,$arg2;
    </pre> <p>This can be controlled from your <i>~/.perlcriticrc</i> in the usual way. For example</p>  <pre>    [ValuesAndExpressions::ProhibitBarewordDoubleColon]
    allow_indirect_syntax=no
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, Perl::Critic::Policy::Objects::ProhibitIndirectSyntax</p>
<p>&quot;&quot;Foo::&quot; can be used as implicitly quoted package name&quot; in perl5005delta</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses&gt;.</p>
