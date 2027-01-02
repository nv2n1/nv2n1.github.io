---
title: "SQL::Translator::Parser::xSV(3)"
name: "sql-translator-parser-xsv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-xsv/"
description: "SQL::Translator::Parser::xSV – parser for arbitrarily delimited text files"
---

<p>SQL::Translator::Parser::xSV – parser for arbitrarily delimited text files</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  use SQL::Translator::Parser::xSV;
  my $translator  =  SQL::Translator-&gt;new(
      parser      =&gt; 'xSV',
      parser_args =&gt; { field_separator =&gt; "\t" },
  );</code></pre><h2>DESCRIPTION</h2>
<p>Parses arbitrarily delimited text files. See the Text::RecordParser manpage for arguments on how to parse the file (e.g., &quot;field_separator&quot;, &quot;record_separator&quot;). Other arguments include:</p> <h2>OPTIONS</h2>
<ul> <li>scan_fields <p>Indicates that the columns should be scanned to determine data types and field sizes. True by default.</p> </li> <li>trim_fields <p>A shortcut to sending filters to Text::RecordParser, will create callbacks that trim leading and trailing spaces from fields and headers. True by default.</p> </li>
</ul>
<p>Field names will automatically be normalized by &quot;SQL::Translator::Utils::normalize_name&quot;.</p> <h2>AUTHORS</h2>
<p>Darren Chamberlain &lt;darren@cpan.org&gt;, Ken Y. Clark &lt;kclark@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Text::RecordParser, SQL::Translator.</p>
