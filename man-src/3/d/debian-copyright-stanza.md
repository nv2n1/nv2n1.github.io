---
title: "Debian::Copyright::Stanza(3)"
name: "debian-copyright-stanza"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-copyright-stanza/"
description: "Debian::Copyright::Stanza – single stanza of Debian copyright file"
---

<p>Debian::Copyright::Stanza – single stanza of Debian copyright file</p> <h2>VERSION</h2>
<p>This document describes Debian::Copyright::Stanza version 0.2 .</p> <h2>SYNOPSIS</h2>
<pre><code>    package Header;
    use base 'Debian::Copyright::Stanza';
    use constant fields =&gt; qw(
        Format_Specification
        Name
        Source
        Maintainer
        X_Comment
    );
    1;</code></pre><h2>DESCRIPTION</h2>
<p>Debian::Copyright::Stanza is the base class for Debian::Copyright::Stanza::Header, Debian::Copyright::Stanza::Files and Debian::Copyright::Stanza::License classes.</p> <h2>FIELDS</h2>
<p>Stanza fields are to be defined in the class method <i>fields</i>. Typically this can be done like:</p>

<pre>    use constant fields =&gt; qw( Foo Bar Baz );
</pre>
<p>Fields that are to contain dependency lists (as per &quot;is_dependency_list&quot; method below) are automatically converted to instances of the Debian::Dependencies class.</p> <h2>CONSTRUCTOR</h2> <h3>new( { field =&gt; value, ... } )</h3>
<p>Creates a new Debian::Copyright::Stanza object and optionally initialises it with the supplied data. The object is hashref based and tied to Tie::IxHash.</p>
<p>You may use dashes for initial field names, but these will be converted to underscores:</p>

<pre>    my $s = Debian::Copyright::Stanza::Header( {Name =&gt; &quot;Blah&quot;} );
    print $s-&gt;Name;
</pre> <h2>METHODS</h2> <h3>is_or_separated($field)</h3>
<p>Returns true if the given field is to contain a 'or'-separated list of values. This is used in stringification, when considering where to wrap long lines.</p> <h3>get($field)</h3>
<p>Overrides the default get method from Class::Accessor with Tie::IxHash's FETCH.</p> <h3>set( $field, $value )</h3>
<p>Overrides the default set method from Class::Accessor with Tie::IxHash's STORE.</p> <h3>as_string([$width])</h3>
<p>Returns a string representation of the object. Ready to be printed into a real <i>debian/copyright</i> file. Used as a stringification operator.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2011 Nicholas Bamber &lt;nicholas@periapt.co.uk&gt;</p>
<p>This module is substantially based upon Debian::Control::Stanza. Copyright (C) 2009 Damyan Ivanov dmn@debian.org [Portions]</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
