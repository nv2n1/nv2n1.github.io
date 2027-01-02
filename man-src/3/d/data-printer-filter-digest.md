---
title: "Data::Printer::Filter::Digest(3)"
name: "data-printer-filter-digest"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-filter-digest/"
description: "Data::Printer::Filter::Digest – pretty-printing MD5, SHA and many other digests"
---

<p>Data::Printer::Filter::Digest – pretty-printing MD5, SHA and many other digests</p> <h2>SYNOPSIS</h2>
<p>In your ".dataprinter" file:</p><pre><code>    filters = Digest</code></pre><p>You may also setup the look and feel with the following options:</p><pre><code>    filter_digest.show_class_name = 0
    filter_digest.show_reset      = 1
    # you can even customize your themes:
    colors.digest = #27ac3c</code></pre><p>That's it!</p><h2>DESCRIPTION</h2>
<p>This is a filter plugin for Data::Printer. It filters through several message digest objects and displays their current value in hexadecimal format as a string.</p> <h3>Parsed Modules</h3>
<p>Any module that inherits from Digest::base. The following ones are actively supported:</p>
<ul> <li>Digest::Adler32</li> <li>Digest::MD2</li> <li>Digest::MD4</li> <li>Digest::MD5</li> <li>Digest::SHA</li> <li>Digest::SHA1</li> <li>Digest::Whirlpool</li>
</ul>
<p>If you have any suggestions for more modules or better output, please let us know.</p> <h3>Extra Options</h3>
<p>Aside from the display color, there are a few other options to be customized via the &quot;filter_digest&quot; option key:</p>
<p><i>show_class_name</i></p>
<p>If set to true (the default) the class name will be displayed right next to the hexadecimal digest.</p>
<p><i>show_reset</i></p>
<p>If set to true (the default), the filter will add a &quot;[reset]&quot; tag after dumping an empty digest object. See the rationale below.</p> <h3>Note on dumping Digest::* objects</h3>
<p>The digest operation is effectively a destructive, read-once operation. Once it has been performed, most Digest::* objects are automatically reset and can be used to calculate another digest value.</p>
<p>This behaviour - or, rather, forgetting about this behaviour - is a common source of issues when working with Digests.</p>
<p>This Data::Printer filter will <b>not</b> destroy your object. Instead, we work on a <i>cloned</i> version to display the hexdigest, leaving your original object untouched.</p>
<p>As another debugging convenience for developers, since the empty object will produce a digest even after being used, this filter adds by default a &quot;[reset]&quot; tag to indicate that the object is empty, in a 'reset' state - i.e. its hexdigest is the same as the hexdigest of a new, empty object of that same class.</p> <h2>SEE ALSO</h2>
<p>Data::Printer</p>
