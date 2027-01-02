---
title: "DBIx::Class::Helper::ResultClass::Tee(3)"
name: "dbix-class-helper-resultclass-tee"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultclass-tee/"
description: "DBIx::Class::Helper::ResultClass::Tee – Inflate to multiple result classes at the same time"
---

<p>DBIx::Class::Helper::ResultClass::Tee – Inflate to multiple result classes at the same time</p> <h2>SYNOPSIS</h2>
<pre><code>   my ($hashref, $obj) = $rs-&gt;search(undef, {
      result_class =&gt; DBIx::Class::Helper::ResultClass::Tee-&gt;new(
         inner_classes =&gt; [ '::HRI', 'MyApp::Schema::Result::User'],
      ),
   })-&gt;first-&gt;@*;
(If you've never seen "-&gt;@*" before, check out "Postfix-Dereference-Syntax" in perlref, added in Perl v5.20!)</code></pre><h2>DESCRIPTION</h2>
<p>This result class has one obvious use case: when you have prefetched data and DBIx::Class::ResultClass::HashRefInflator is the simplest way to access all the data, but you still want to use some of the methods on your existing result class.</p>
<p>The other important <i>raison d'être</i> of this module is that it is an example of how to make a &quot;parameterized&quot; result class. It's almost a secret that DBIx::Class supports using objects to inflate results. This is an incredibly powerful feature that can be used to make consistent interfaces to do all kinds of things.</p>
<p>Once when I was at Micro Technology Services, Inc. I used it to efficiently do a &quot;reverse synthetic, LIKE-ish join&quot;. The &quot;relationship&quot; was basically &quot;foreign.name =~ self.name&quot;, which cannot actually be done if you want to go from within the database, but if you are able to load the entire foreign table into memory this can be done on-demand, and cached within the result class for (in our case) the duration of a request.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
