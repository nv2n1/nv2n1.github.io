---
title: "Type::Tiny::Manual::UsingWithTestMore(3)"
name: "type-tiny-manual-usingwithtestmore"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-usingwithtestmore/"
description: "Type::Tiny::Manual::UsingWithTestMore – Type::Tiny for test suites"
---

<p>Type::Tiny::Manual::UsingWithTestMore – Type::Tiny for test suites</p> <h2>MANUAL</h2> <h3>Test::TypeTiny</h3>
<p>This is a module for testing that types you've defined accept and reject the values you think they should.</p>

<pre> should_pass($value, $type);
 should_fail($othervalue, $type);
</pre>
<p>Easy. (But yeah, I always forget whether the type goes first or second!)</p>
<p>There's also a function to test that subtype/supertype relationships are working okay.</p>

<pre> ok_subtype($type, @subtypes);
</pre>
<p>Of course you can just check a type like this:</p>

<pre> ok( $type-&gt;check($value) );
</pre>
<p>But the advantage of &quot;should_pass&quot; is that if the &quot;EXTENDED_TESTING&quot; environment variable is set to true, &quot;should_pass&quot; will also perform a strict check on the value, which involves climbing up the type's inheritance tree (its parent, its parent's parent, etc) to make sure the value passes all their constraints.</p>
<p>If a normal check and strict check differ, this is usually a problem in the inlining code somewhere.</p>
<p>See Test::TypeTiny for more information.</p> <h3>Type::Tiny as a Replacement for Test::Deep</h3>
<p>Here's one of the examples from the Test::Deep documentation:</p>

<pre> my $name_re = re('^(Mr|Mrs|Miss) \w+ \w+$');
 cmp_deeply(
   $person,
   {
     Name       =&gt; $name_re,
     Phone      =&gt; re('^0d{6}$'),
     ChildNames =&gt; array_each($name_re)
   },
   &quot;person ok&quot;
 );
</pre>
<p>It's pretty easy to rewrite this to use Types::Standard:</p>

<pre> my $name = StrMatch[ qr/^(Mr|Mrs|Miss) \w+ \w+$/ ];
 should_pass(
   $person,
   Dict[
     Name         =&gt; $name,
     Phone        =&gt; StrMatch[ qr/^0d{6}$/ ],
     ChildNames   =&gt; ArrayRef[$name]
   ]
 );
</pre>
<p>There's nothing especially wrong with Test::Deep, but if you're already familiar with Type::Tiny's built-in types and you've maybe written your own type libraries too, it will save you having to switch between using two separate systems of checks.</p> <h2>NEXT STEPS</h2>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::Params <p>Advanced information on Type::Params, and using Type::Tiny with other signature modules like Function::Parameters and Kavorka.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
