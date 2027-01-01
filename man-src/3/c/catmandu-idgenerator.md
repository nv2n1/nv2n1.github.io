---
title: "Catmandu::IdGenerator(3)"
name: "catmandu-idgenerator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-idgenerator/"
description: "Catmandu::IdGenerator – A base role for identifier generators"
---

<p>Catmandu::IdGenerator – A base role for identifier generators</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyGenerator;
    use Moo;
    with 'Catmandu::IdGenerator';
    sub generate {
       my ($self) = @_;
       return int(rand(999999)) . "-" . time;
    }
    package main;
    my $gen = MyGenerator-&gt;new;
    for (1..100) {
       printf "id: %s\n" m $gen-&gt;generate;
    }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::IdGenerator::Mock , Catmandu::IdGenerator::UUID</p>
