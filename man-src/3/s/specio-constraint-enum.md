---
title: "Specio::Constraint::Enum(3)"
name: "specio-constraint-enum"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-constraint-enum/"
description: "Specio::Constraint::Enum – A class for constraints which require a string matching one of a set of values"
---

<p>Specio::Constraint::Enum – A class for constraints which require a string matching one of a set of values</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    my $type = Specio::Constraint::Enum-&gt;new(...);
    print $_, "\n" for @{ $type-&gt;values };</code></pre><h2>DESCRIPTION</h2>
<p>This is a specialized type constraint class for types which require a string that matches one of a list of values.</p> <h2>API</h2>
<p>This class provides all of the same methods as Specio::Constraint::Simple, with a few differences:</p> <h3>Specio::Constraint::Enum-&gt;new( ... )</h3>
<p>The &quot;parent&quot; parameter is ignored if it passed, as it is always set to the &quot;Str&quot; type.</p>
<p>The &quot;inline_generator&quot; and &quot;constraint&quot; parameters are also ignored. This class provides its own default inline generator subroutine reference.</p>
<p>Finally, this class requires an additional parameter, &quot;values&quot;. This must be a an arrayref of valid strings for the type.</p> <h3>$enum-&gt;values</h3>
<p>Returns an array reference of valid values for the type.</p> <h2>ROLES</h2>
<p>This class does the Specio::Constraint::Role::Interface and Specio::Role::Inlinable roles.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
