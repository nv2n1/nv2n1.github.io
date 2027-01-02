---
title: "XML::Atom::Person(3)"
name: "xml-atom-person"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-atom-person/"
description: "XML::Atom::Person – Author or contributor object"
---

<p>XML::Atom::Person – Author or contributor object</p> <h2>SYNOPSIS</h2>
<pre><code>    my $person = XML::Atom::Person-&gt;new;
    $person-&gt;email('foo@example.com');
    $person-&gt;name('Foo Bar');
    $entry-&gt;author($person);</code></pre><h2>DESCRIPTION</h2>
<p><i>XML::Atom::Person</i> represents an author or contributor element in an Atom feed or entry.</p> <h2>USAGE</h2> <h3>XML::Atom::Person-&gt;new</h3> <h3>$person-&gt;email([ $email ])</h3> <h3>$person-&gt;name([ $name ])</h3> <h3>$person-&gt;uri([ $uri ])</h3>
