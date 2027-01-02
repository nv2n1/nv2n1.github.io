---
title: "DBIx::Class::Helper::Schema::Verifier(3)"
name: "dbix-class-helper-schema-verifier"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-schema-verifier/"
description: "DBIx::Class::Helper::Schema::Verifier – Verify the Results and ResultSets of your Schemata"
---

<p>DBIx::Class::Helper::Schema::Verifier – Verify the Results and ResultSets of your Schemata</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema;
 __PACKAGE__-&gt;load_components('Helper::Schema::Verifier');
 sub result_verifiers {
   (
      sub {
         my ($self, $result, $set) = @_;
         for ($result, $set) {
            die "$_ does not start with the letter A" unless m/^A/
         }
      },
      shift-&gt;next::method,
   )
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DBIx::Class::Helper::Schema::Verifier&quot; is a minuscule framework to assist in creating schemata that are to your very own exacting specifications. It is inspired by my own travails in discovering that &quot;use mro 'c3'&quot; is both required and barely documented in much Perl code. As time goes by I expect to add many more verifiers, but with this inaugural release I am merely including DBIx::Class::Helper::Schema::Verifier::C3.</p> <h2>INTERFACE METHODS</h2> <h3>result_verifiers</h3>
<p>You must implement &quot;result_verifiers&quot; in your subclass of &quot;::Verifier&quot;. Each verifier gets called on the schema and gets each result and resultset together as arguments. You can use this to validate almost anything about the results and resultsets of a schema; contributions are warmly welcomed.</p> <h2>MORE ERRORS</h2>
<p>Initially I kept this module simple, but after using it in production at ZipRecruiter &lt;https://www.ziprecruiter.com&gt; I found that showing the user the first error that occurred and then giving up was pretty annoying. Now &quot;Schema::Verifier&quot; wraps both &quot;load_namespaces&quot; in DBIx::Class::Schema and &quot;load_classes&quot; in DBIx::Class::Schema and shows all the exceptions encoutered as a list at the end of loading all the results.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
