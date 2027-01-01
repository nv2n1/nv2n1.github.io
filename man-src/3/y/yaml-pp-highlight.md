---
title: "YAML::PP::Highlight(3)"
name: "yaml-pp-highlight"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-highlight/"
description: "YAML::PP::Highlight – Syntax highlighting utilities"
---

<p>YAML::PP::Highlight – Syntax highlighting utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::PP::Highlight qw/ Dump /;
    my $highlighted = Dump $data;</code></pre><h2>FUNCTIONS</h2>
<dl> 
<dt>Dump</dt> 

</dl>

<pre>    use YAML::PP::Highlight qw/ Dump /;
    my $highlighted = Dump $data;
    my $highlighted = Dump @docs;
</pre>
<p>It will dump the given data, and then parse it again to create tokens, which are then highlighted with ansi colors.</p>
<p>The return value is ansi colored YAML.</p>
