---
title: "marcvalidate(1)"
name: "marcvalidate"
section: "1"
letter: "m"
url: "/docs/linux/man/1-marcvalidate/"
description: "marcvalidate – Validate a file with MARC21 records"
---

<p>marcvalidate – Validate a file with MARC21 records</p> <h2>SYNOPSIS</h2>
<pre><code>  $ marcvalidate [options] FILE
  options:
  --type,-t         Type of MARC21 serialization (RAW|XML, default: RAW)
  --schema,-s       Location MARC JSON schema
  --help,-h         Print this help</code></pre><h2>DESCRIPTION</h2>
<p>&quot;marcvalidate&quot; validates a file with MARC21 records against MARC::Schema and prints out errors as tab separated list (id, field tag, error, value). The ID is extracted from MARC21 field 001 &lt;https://www.loc.gov/marc/bibliographic/bd001.html&gt;. For a detailed description of the (default) schema see &quot;MARC21 structure in JSON&quot; &lt;https://pkiraly.github.io/2018/01/28/marc21-in-json/&gt;.</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018- Johann Rolschewski</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Validator</p>
<p>JSON::Schema</p>
<p>PICA::Schema</p>
<p>MARC::Lint</p>
