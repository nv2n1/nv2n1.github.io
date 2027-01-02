---
title: "Mason::Plugin::DollarDot(3)"
name: "mason-plugin-dollardot"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-plugin-dollardot/"
description: "Mason::Plugin::DollarDot – Allow $. as substitution for $self-> and in attribute names"
---

<p>Mason::Plugin::DollarDot – Allow $. as substitution for $self-&gt; and in attribute names</p> <h2>SYNOPSIS</h2>
<pre><code>    &lt;%class&gt;
    has 'name';
    has 'date';
    &lt;/%class&gt;
    &lt;%method greet&gt;
    Hello, &lt;% $.name %&gt;. Today is &lt;% $.date %&gt;.
    &lt;/%method&gt;
    ...
    % $.greet();
    &lt;%init&gt;
    # Set the date
    $.date(scalar(localtime));
    # or, if combined with LvalueAttributes
    $.date = scalar(localtime);
    &lt;/%init&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This plugin substitutes &quot;$.<i>identifier</i>&quot; for &quot;$self-&gt;<i>identifier</i>&quot; in all Perl code inside components, so that $. can be used when referring to attributes and calling methods. The actual regex is</p>

<pre>    s/ \$\.([^\W\d]\w*) / \$self-&gt;$1 /gx;
</pre> <h2>RATIONALE</h2>
<p>In Mason 2, components have to write &quot;$self-&gt;&quot; a lot to refer to attributes that were simple scalars in Mason 1. This eases the transition pain. $. was chosen because of its similar use in Perl 6.</p>
<p>This plugin falls under the heading of gratuitous source filtering, which the author generally agrees is Evil. That said, this is a very limited filter, and seems unlikely to break any legitimate Perl syntax other than use of the $. special variable (input line number).</p> <h2>BUGS</h2>
<p>Will not interpolate as expected inside double quotes:</p>

<pre>    &quot;My name is $.name&quot;   # nope
</pre>
<p>instead you have to do</p>

<pre>    &quot;My name is &quot; . $.name
</pre> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
