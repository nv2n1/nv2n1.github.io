---
title: "App::Parcimonie::Role::HasEncoding(3)"
name: "app-parcimonie-role-hasencoding"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-parcimonie-role-hasencoding/"
description: "App::Parcimonie::Role::HasEncoding – role to provide an Encode::Encoding objet for the codeset being used"
---

<p>App::Parcimonie::Role::HasEncoding – role to provide an Encode::Encoding objet for the codeset being used</p> <h2>SYNOPSIS</h2>
<pre><code>    use Moo;
    with 'App::Parcimonie::Role::HasEncoding';
    sub foo { $self-&gt;encoding-&gt;decode("bla") }
    See App::Parcimonie::Daemon for a real-life usage example.</code></pre>
