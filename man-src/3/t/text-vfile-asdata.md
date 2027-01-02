---
title: "Text::vFile::asData(3)"
name: "text-vfile-asdata"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-vfile-asdata/"
description: "Text::vFile::asData – parse vFile formatted files into data structures"
---

<p>Text::vFile::asData – parse vFile formatted files into data structures</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::vFile::asData;
  open my $fh, "foo.ics"
    or die "couldn't open ics: $!";
  my $data = Text::vFile::asData-&gt;new-&gt;parse( $fh );</code></pre><h2>DESCRIPTION</h2>
<p>Text::vFile::asData reads vFile format files, such as vCard (RFC 2426) and vCalendar (RFC 2445).</p> <h2>DATA STRUCTURE</h2>
<p>A vFile contains one or more objects, delimited by BEGIN and END tags.</p>

<pre>  BEGIN:VCARD
  ...
  END:VCARD
</pre>
<p>Objects may contain sub-objects;</p>

<pre>  BEGIN:VCALENDAR
  ...
  BEGIN:VEVENT
  ...
  END:VEVENT
  ...
  ENV:VCALENDAR
</pre>
<p>Each object consists of one or more properties. Each property consists of a name, zero or more optional parameters, and then a value. This fragment:</p>

<pre>  DTSTART;VALUE=DATE:19970317
</pre>
<p>identifies a property with the name, &quot;DSTART&quot;, the parameter &quot;VALUE&quot;, which has the value &quot;DATE&quot;, and the property's value is 19970317. Those of you with an XML bent might find this more recognisable as:</p>

<pre>  &lt;dtstart value=&quot;date&quot;&gt;19970317&lt;/dtstart&gt;
</pre>
<p>The return value from the &quot;parse()&quot; method is a hash ref.</p>
<p>The top level key, &quot;objects&quot;, refers to an array ref. Each entry in the array ref is a hash ref with two or three keys.</p>
<p>The value of the first key, &quot;type&quot;, is a string corresponding to the type of the object. E.g., &quot;VCARD&quot;, &quot;VEVENT&quot;, and so on.</p>
<p>The value of the second key, &quot;properties&quot;, is a hash ref, with property names as keys, and an array ref of those property values. It's an array ref, because some properties may appear within an object multiple times with different values. For example;</p>

<pre>  BEGIN:VEVENT
  ATTENDEE;CN=&quot;Nik Clayton&quot;:mailto:nik@FreeBSD.org
  ATTENDEE;CN=&quot;Richard Clamp&quot;:mailto:richardc@unixbeard.net
  ...
  END:VEVENT
</pre>
<p>Each entry in the array ref is a hash ref with one or two keys.</p>
<p>The first key, &quot;value&quot;, corresponds to the property's value.</p>
<p>The second key, &quot;param&quot;, contains a hash ref of the property's parameters. Keys in this hash ref are the parameter's name, the value is the parameter's value. (If you enable the &quot;preserve_params&quot; option there is an additional key populated, called &quot;params&quot;. It is an array ref of hash refs, each hash ref is the parameter's name and the parameter's value - these are collected in the order they are encountered to prevent hash collisions as seen in some vCard files) line.)</p>
<p>The third key in the top level &quot;objects&quot; hash ref is &quot;objects&quot;. If it exists, it indicates that sub-objects were found. The value of this key is an array ref of sub-objects, with identical keys and behaviour to that of the top level &quot;objects&quot; key. This recursive structure continues, nesting as deeply as there were sub-objects in the input file.</p>
<p>The &quot;bin/v2yaml&quot; script that comes with this distribution displays the format of a vFile as YAML. &quot;t/03usage.t&quot; has examples of picking out the relevant information from the data structure.</p> <h2>AUTHORS</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt; and Nik Clayton &lt;nik@FreeBSD.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, 2010, 2013 Richard Clamp and Nik Clayton. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>CAVEATS</h2>
<p>We don't do any decoding of property values, including descaping &quot;\,&quot;, we're still undecided as to whether this is a bug.</p> <h2>BUGS</h2>
<p>Aside from the TODO list items, none known.</p> <h2>SEE ALSO</h2>
<p>Text::vFile - parses to objects, doesn't handle nested items</p>
<p>RFC 2426 - vCard specification</p>
<p>RFC 2445 - vCalendar specification</p>
