---
title: "Validation::Class::Exporter(3)"
name: "validation-class-exporter"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-exporter/"
description: "Validation::Class::Exporter – Simple Exporter for Validation::Class Classes"
---

<p>Validation::Class::Exporter – Simple Exporter for Validation::Class Classes</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Validator;
    use Validation::Class;
    use Validation::Class::Exporter;
    my @settings = (
        classes =&gt; [
            MyApp::Validator::DomainAlpha
            MyApp::Validator::DomainBeta
        ]
    );
    Validation::Class::Exporter-&gt;apply_spec(
        routines =&gt; ['thing'], # export additional routines as is
        settings =&gt; [@settings] # passed to the `load` keyword in V::C
    );
    sub thing {
        my $args = pop;
        my $class = shift || caller;
        # routine as a keyword
        # ... do some thing
    };</code></pre><p>... in your application class:</p><pre><code>    package MyApp;
    use MyApp::Validator;
    thing ['a', 'b'];</code></pre><p>... in your application:</p><pre><code>    package main;
    my $app = MyApp-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This module (while experimental) encapsulates the exporting of keywords and routines. It applies the Validation::Class framework along with any keyword routines and/or sub-routines specified with the <b>apply_spec()</b> method. It does this by simply by copying the spec into the calling class.</p>
<p>To simplify writing exporter modules, &quot;Validation::Class::Exporter&quot; also imports &quot;strict&quot; and &quot;warnings&quot; into your exporter module, as well as into modules that use it.</p> <h2>METHODS</h2> <h3>apply_spec</h3>
<p>When you call this method, &quot;Validation::Class::Exporter&quot; builds a custom &quot;import&quot; method on the calling class. The &quot;import&quot; method will export the functions you specify, and can also automatically export &quot;Validation::Class&quot; making the calling class a Validation::Class derived class.</p>
<p>This method accepts the following parameters:</p>
<ul> <li>routines =&gt; [ ... ] <p>This list of function <i>names only</i> will be exported into the calling class exactly as is, the functions can be used traditionally or as keywords so their parameter handling should be configured accordingly.</p> </li> <li>settings =&gt; [ ... ] <p>This list of key/value pair will be passed to the load method imported from &quot;Validation::Class::load&quot; and will be applied on the calling class.</p> <p>This approach affords you some trickery in that you can utilize the load method to apply the current class' configuration to the calling class' configuration, etc.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
