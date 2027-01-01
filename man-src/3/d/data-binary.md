---
title: "Data::Binary(3)"
name: "data-binary"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-binary/"
description: "Data::Binary – Simple detection of binary versus text in strings"
---

<p>Data::Binary – Simple detection of binary versus text in strings</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Binary qw(is_text is_binary);
 my $text = File::Slurp::read_file("test1.doc");
 my $is_text = is_text($text); # equivalent to -T "test1.doc"
 my $is_binary = is_binary($text); # equivalent to -B "test1.doc"</code></pre><h2>DESCRIPTION</h2>
<p>This simple module provides string equivalents to the -T / -B operators. Since these only work on file names and file handles, this module provides the same functions but on strings.</p>
<p>Note that the actual implementation is currently different, basically because the -T / -B functions are in C/XS, and this module is written in pure Perl. For now, anyway.</p> <h2>FUNCTIONS</h2> <h3>is_text($string)</h3>
<p>Uses the same kind of heuristics in -T, but applies them to a string. Returns true if the string is basically text.</p> <h3>is_binary($string)</h3>
<p>Uses the same kind of heuristics in -B, but applies them to a string. Returns true if the string is basically binary.</p> <h2>AUTHOR</h2>
<p>Stuart Watt, stuart@morungos.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014 Stuart Watt. All rights reserved.</p>
