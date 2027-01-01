---
title: "Template::Plugin::Datafile(3)"
name: "template-plugin-datafile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-datafile/"
description: "Template::Plugin::Datafile – Plugin to construct records from a simple data file"
---

<p>Template::Plugin::Datafile – Plugin to construct records from a simple data file</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE mydata = datafile('/path/to/datafile') %]
    [% USE mydata = datafile('/path/to/datafile', delim = '|') %]
    [% USE mydata = datafile('/path/to/datafile', encoding = 'UTF-8') %]
    [% FOREACH record = mydata %]
       [% record.this %]  [% record.that %]
    [% END %]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin provides a simple facility to construct a list of hash references, each of which represents a data record of known structure, from a data file.</p>

<pre>    [% USE datafile(filename) %]
</pre>
<p>A absolute filename must be specified (for this initial implementation at least - in a future version it might also use the &quot;INCLUDE_PATH&quot;). An optional &quot;delim&quot; parameter may also be provided to specify an alternate delimiter character. The optional &quot;encoding&quot; parameter may be used to specify the input file encoding.</p>

<pre>    [% USE userlist = datafile('/path/to/file/users')     %]
    [% USE things   = datafile('items', delim = '|') %]
</pre>
<p>The format of the file is intentionally simple. The first line defines the field names, delimited by colons with optional surrounding whitespace. Subsequent lines then defines records containing data items, also delimited by colons. e.g.</p>

<pre>    id : name : email : tel
    abw : Andy Wardley : abw@tt2.org : 555-1234
    sam : Simon Matthews : sam@tt2.org : 555-9876
</pre>
<p>Each line is read, split into composite fields, and then used to initialise a hash array containing the field names as relevant keys. The plugin returns a blessed list reference containing the hash references in the order as defined in the file.</p>

<pre>    [% FOREACH user = userlist %]
       [% user.id %]: [% user.name %]
    [% END %]
</pre>
<p>The first line of the file <b>must</b> contain the field definitions. After the first line, blank lines will be ignored, along with comment line which start with a '&quot;#&quot;'.</p> <h2>BUGS</h2>
<p>Should handle file names relative to &quot;INCLUDE_PATH&quot;. Doesn't permit use of '&quot;:&quot;' in a field. Some escaping mechanism is required.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin</p>
