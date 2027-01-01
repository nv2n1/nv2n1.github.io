---
title: "Text::Xslate::Util(3)"
name: "text-xslate-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-util/"
description: "Text::Xslate::Util – A set of utilities for Xslate"
---

<p>Text::Xslate::Util – A set of utilities for Xslate</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Xslate::Util qw(
        mark_raw
        unmark_raw
        html_escape
        uri_escape
        p
        html_builder
        hash_with_default
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides utilities for Xslate.</p> <h2>INTERFACE</h2> <h3>Exportable functions</h3>
<p><i>mark_raw($str)</i><i></i></p>
<p>This is the entity of the &quot;mark_raw&quot; filter.</p>
<p><i>unmark_raw($str)</i><i></i></p>
<p>This is the entity of the &quot;unmark_raw&quot; filter.</p>
<p><i>html_escape($str)</i><i></i></p>
<p>This is the entity of the &quot;html_escape&quot; filter.</p>
<p><i>uri_escape($str)</i><i></i></p>
<p>This is the entity of the &quot;uri&quot; filter.</p>
<p><i>p($any)</i><i> / </i><i>dump($any)</i><i></i></p>
<p>Displays the contents of <i>$any</i><i></i> using &quot;Data::Dumper&quot;.</p>
<p>This is the entity of the &quot;dump&quot; filter, useful for debugging.</p>
<p><i>&quot;html_builder { block } | \&amp;function :CodeRef&quot;</i><i></i></p>
<p>Wraps a block or <i>&amp;function</i> with &quot;mark_raw&quot; so that the new subroutine will return a raw string.</p>
<p>This function is the same as what Text::Xslate exports.</p>
<p><i>&quot;hash_with_default \%hash, $default :Any&quot;</i><i></i></p>
<p>Set a default value <i>$default</i><i></i> to <i></i><i>%hash</i><i></i> and returns a HashRef.</p>
<p>This is provided for debugging.</p> <h2>SEE ALSO</h2>
<p>Text::Xslate</p>
