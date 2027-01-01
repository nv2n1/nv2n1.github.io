---
title: "Catmandu::Bag::IdGenerator(3)"
name: "catmandu-bag-idgenerator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-bag-idgenerator/"
description: "Catmandu::Bag::IdGenerator – A base role for bag identifier generators"
---

<p>Catmandu::Bag::IdGenerator – A base role for bag identifier generators</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyGenerator;
    use Moo;
    with 'Catmandu::Bag::IdGenerator';
    sub generate {
       my ($self, $bag) = @_;
       return $bag-&gt;name . "-" . int(ran(999999)) . "-" . time;
    }
    package main;
    my $gen = MyGenerator-&gt;new;
    for (1..100) {
       printf "id: %s\n" m $gen-&gt;generate;
    }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::IdGenerator::Mock , Catmandu::IdGenerator::UUID</p>
