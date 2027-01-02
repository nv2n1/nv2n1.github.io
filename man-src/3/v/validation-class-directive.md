---
title: "Validation::Class::Directive(3)"
name: "validation-class-directive"
section: "3"
letter: "v"
url: "/docs/linux/man/3-validation-class-directive/"
description: "Validation::Class::Directive – Base Class for Validation Class Directives"
---

<p>Validation::Class::Directive – Base Class for Validation Class Directives</p> <h2>VERSION</h2>
<p>version 7.900059</p> <h2>SYNOPSIS</h2>
<pre><code>    package Validation::Class::Directive::CheckBlacklist;
    use base 'Validation::Class::Directive';
    use strict;
    use warnings;
    use Validation::Class::Util;
    use File::Slurp;
    has 'mixin'     =&gt; 0;
    has 'field'     =&gt; 1;
    has 'multi'     =&gt; 0;
    has 'message'   =&gt; '%s has been blacklisted';
    sub validate {
        my $self = shift;
        my ($proto, $field, $param) = @_;
        if (defined $field-&gt;{check_blacklist} &amp;&amp; $param) {
            # is the parameter value blacklisted?
            my @blacklist = read_file('/blacklist.txt');
            $self-&gt;error if grep { $param =~ /^$_$/ } @blacklist;
        }
    }
    1;</code></pre><p>... in your validation class:</p><pre><code>    package MyApp::Person;
    use Validation::Class;
    field ip_address =&gt; {
        required        =&gt; 1,
        check_blacklist =&gt; 1
    };
    1;</code></pre><p>... in your application:</p><pre><code>    package main;
    use MyApp::Person;
    my $person = MyApp::Person-&gt;new(ip_address =&gt; '0.0.0.0');
    unless ($person-&gt;validates('ip_address')) {
        # handle validation error
    }</code></pre><h2>DESCRIPTION</h2>
<p>You can extend Validation::Class by creating your own validation rules (directives). Validation::Class::Directive provides a base-class for you to use when creating new directive classes. Please see Validation::Class::Directives for a complete list of core directives.</p> <h2>AUTHOR</h2>
<p>Al Newkirk &lt;anewkirk@ana.io&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Al Newkirk.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
