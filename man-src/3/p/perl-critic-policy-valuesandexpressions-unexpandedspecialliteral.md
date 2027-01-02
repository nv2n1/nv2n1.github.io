---
title: "Perl::Critic::Policy::ValuesAndExpressions::UnexpandedSpecialLiteral(3)"
name: "perl-critic-policy-valuesandexpressions-unexpandedspecialliteral"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-valuesandexpressions-unexpandedspecialliteral/"
description: "Perl::Critic::Policy::ValuesAndExpressions::UnexpandedSpecialLiteral – specials like __PACKAGE__ used literally"
---

<p>Perl::Critic::Policy::ValuesAndExpressions::UnexpandedSpecialLiteral – specials like __PACKAGE__ used literally</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It picks up some cases where the special literals &quot;__FILE__&quot;, &quot;__LINE__&quot; and &quot;__PACKAGE__&quot; (see &quot;Special Literals&quot; in perldata) are used with &quot;=&gt;&quot; or as a hash subscript and so don't expand to the respective filename, line number or package name.</p>

<pre>    my $seen = { __FILE__ =&gt; 1 };          # bad
    return ('At:'.__LINE__ =&gt; 123);        # bad
    $obj-&gt;{__PACKAGE__}-&gt;{myextra} = 123;  # bad
</pre>
<p>In each case you get a string &quot;__FILE__&quot;, &quot;__LINE__&quot; or &quot;__PACKAGE__&quot;, as if</p>

<pre>    my $seen = { '__FILE__' =&gt; 1 };
    return ('At:__LINE__' =&gt; 123);
    $obj-&gt;{'__PACKAGE__'}-&gt;{'myextra'} = 123;
</pre>
<p>where almost certainly it was meant to expand to the filename etc. On that basis this policy is under the &quot;bugs&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic).</p>
<p>Expression forms like</p>

<pre>    'MyExtra::'.__PACKAGE__ =&gt; 123    # bad
</pre>
<p>are still bad because the word immediately to the left of a &quot;=&gt;&quot; is quoted even when that word is part of an expression.</p>
<p>If you really do want a string &quot;__FILE__&quot; etc then the suggestion is to write the quotes, even if you're not in the habit of using quotes in hash constructors etc. It'll pass this policy and make it clear to everyone that you really did want the literal string.</p>
<p>The &quot;__PACKAGE__&quot; literal is new in Perl 5.004 but this policy is applied to all code. Even if you're targeting an earlier Perl extra quotes will make it clear to users of later Perl that a literal string &quot;__PACKAGE__&quot; is indeed intended.</p> <h3>Fat Comma After Newline</h3>
<p>A &quot;=&gt;&quot; fat comma only quotes when it's on the same line as the preceding bareword, so in the following &quot;__PACKAGE__&quot; is not quoted and is therefore not reported by this policy,</p>

<pre>    my %hash = (__PACKAGE__   # ok, expands
                =&gt;
                'blah');
</pre>
<p>Of course whether or not writing this is a good idea is another matter. It might be a bit subtle to depend on the newline. Probably a plain &quot;,&quot; comma would make the intention clearer than &quot;=&gt;&quot;.</p> <h3>Class Data</h3>
<p>A bad &quot;$obj-&gt;{__PACKAGE__}&quot; can arise when you're trying to hang extra data on an object using your package name to hopefully not clash with the object's native fields. Unexpanded &quot;__PACKAGE__&quot; like that is a mistake you'll probably only make once; after that the irritation of writing extra parens or similar will keep it fresh in your mind!</p>
<p>As usual there's more than one way to do it when associating extra data to an object. As a crib here are some ways,</p>
<dl> 
<dt>Subhash &quot;$obj-&gt;{(__PACKAGE__)}-&gt;{myfield}&quot;</dt> 
<dd>The extra parens ensure expansion, and you get a sub-hash (or sub-array or whatever) to yourself. It's easy to delete the single entry from $obj if/when you later want to cleanup.</dd> 
<dt>Subscript &quot;$obj-&gt;{__PACKAGE__,'myfield'}&quot;</dt> 
<dd>This makes entries in $obj, with the $; separator emulating multidimensional arrays/hashes (see &quot;$;&quot; in perlvar).</dd> 
<dt>Concated key &quot;$obj-&gt;{__PACKAGE__.'--myfield'}&quot;</dt> 
<dd>Again entries in $obj, but key formed by concatenation and an explicit unlikely separator. The advantage over &quot;,&quot; is that the key is a constant (after constant folding), instead of a &quot;join&quot; on every access because $; could change.</dd> 
<dt>Separate &quot;Tie::HashRef::Weak&quot;</dt> 
<dd>Use the object as a hash key and the value whatever data you want to associate. Keeps completely out of the object's hair and also works with objects which use a &quot;restricted hash&quot; (see Hash::Util) to prevent extra keys.</dd> 
<dt>Inside-Out &quot;Hash::Util::FieldHash&quot;</dt> 
<dd>Similar to HashRef with object as key and any value you want as the data outside the object, hence the jargon &quot;inside out&quot;. The docs are very hard to follow (as of its version 1.04), especially if you're not into OOP, but it's actually fairly simple.</dd> 
<dt>&quot;Scalar::Footnote&quot;</dt> 
<dd>Key/value pairs attached to an object using its &quot;magic&quot; list. Doesn't touch the object's contents but separate footnote users must be careful not to let their keys clash.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic, &quot;Special Literals&quot; in perldata</p> <h2>HOME PAGE</h2>
<p>http://user42.tuxfamily.org/perl-critic-pulp/index.html</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
