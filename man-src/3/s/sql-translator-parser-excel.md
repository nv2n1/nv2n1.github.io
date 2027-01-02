---
title: "SQL::Translator::Parser::Excel(3)"
name: "sql-translator-parser-excel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-excel/"
description: "SQL::Translator::Parser::Excel – parser for Excel"
---

<p>SQL::Translator::Parser::Excel – parser for Excel</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $translator = SQL::Translator-&gt;new;
  $translator-&gt;parser('Excel');</code></pre><h2>DESCRIPTION</h2>
<p>Parses an Excel spreadsheet file using Spreadsheet::ParseExcel.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd>scan_fields <p>Indicates that the columns should be scanned to determine data types and field sizes. True by default.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Mike Mellilo &lt;mmelillo@users.sourceforge.net&gt;, darren chamberlain &lt;dlc@users.sourceforge.net&gt;, Ken Y. Clark &lt;kclark@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Spreadsheet::ParseExcel, SQL::Translator.</p>
