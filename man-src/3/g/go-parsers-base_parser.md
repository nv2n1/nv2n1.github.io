---
title: "GO::Parsers::base_parser(3)"
name: "go-parsers-base_parser"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-parsers-base_parser/"
description: "GO::Parsers::base_parser"
---

<pre>  GO::Parsers::base_parser     - base class for parsers
</pre> <h2>SYNOPSIS</h2>
<pre><code>  do not use this class directly; use GO::Parser</code></pre> <h2>AUTHOR</h2> <h3>show_messages</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>normalize_files</h3>
<pre>  Usage   - @files = $parser-&gt;normalize_files(@files)
  Returns -
  Args    -
</pre>
<p>takes a list of filenames/paths, &quot;glob&quot;s them, uncompresses any compressed files and returns the new file list</p> <h3>litemode</h3>
<pre>  Usage   - $p-&gt;litemode(1)
  Returns -
  Args    - bool
</pre>
<p>when set, parser will only throw the following events:</p>
<p>id|name|is_a|relationship|namespace</p>
<p>(optimisation for fast parsing)</p> <h3>acc2name_h</h3>
<pre>  Usage   - $n = $p-&gt;acc2name_h-&gt;{'GO:0003673'}
  Returns - hashref
  Args    - hashref [optional]
</pre>
<p>gets/sets a hash mapping IDs to names</p>
<p>this will be automatically set by an ontology parser</p>
<p>a non-ontology parser will use this index to verify the parsed data (see $p-&gt;acc_not_found($id), below)</p> <h3>acc_not_found</h3>
<pre>  Usage   - if ($p-&gt;acc_not_found($go_id)) { warn(&quot;$go_id not known&quot;) }
  Returns - bool
  Args    - acc string
</pre>
<p>uses acc2name_h - if this hash mapping has been created AND the acc is not in the hash, THEN it is considered not found</p>
<p>This is useful for non-ontology parsers (xref_parser, go_assoc_parser) to check whether a referenced ID is actually present in the ontology</p>
<p>note that if acc2name_h has not been created, then accs cannot be considered not-found, and this will always return 0/false</p>
