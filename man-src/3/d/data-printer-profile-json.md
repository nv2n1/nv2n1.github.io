---
title: "Data::Printer::Profile::JSON(3)"
name: "data-printer-profile-json"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-profile-json/"
description: "Data::Printer::Profile::JSON – dump variables in JSON format"
---

<p>Data::Printer::Profile::JSON – dump variables in JSON format</p> <h2>SYNOPSIS</h2>
<p>While loading Data::Printer:</p><pre><code>    use DDP profile =&gt; 'JSON';</code></pre><p>While asking for a print:</p><pre><code>    p $var, profile =&gt; 'JSON';</code></pre><p>or in your ".dataprinter" file:</p><pre><code>    profile = JSON</code></pre><h2>DESCRIPTION</h2>
<p>This profile outputs your variables in JSON format. It's not nearly as efficient as a regular JSON module, but it may be useful, specially if you're changing the format directly in your .dataprinter.</p> <h2>CAVEATS</h2>
<p>JSON is a super simple format that allows scalar, hashes and arrays. It doesn't support many types that could be present on Perl data structures, such as functions, globs and circular references. When printing those types, whenever possible, this module will stringify the result.</p>
<p>Objects are also not shown, but their internal data structure is exposed.</p>
<p>This module also attempts to render Regular expressions as plain JS regexes. While not directly supported in JSON, it should be parseable.</p> <h2>SEE ALSO</h2>
<p>Data::Printer JSON::MaybeXS&gt;</p>
