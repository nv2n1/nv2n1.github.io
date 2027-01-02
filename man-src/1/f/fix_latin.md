---
title: "fix_latin(1)"
name: "fix_latin"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fix_latin/"
description: "fix_latin – filters a data stream that is predominantly utf8 and 'fixes' any latin (ie: non-ASCII 8 bit) characters"
---

<p>fix_latin – filters a data stream that is predominantly utf8 and 'fixes' any latin (ie: non-ASCII 8 bit) characters</p> <h2>SYNOPSIS</h2>
<pre><code>  fix_latin options &lt;input_file &gt;output_file
  Options:
   --use-xs &lt;value&gt; 'auto' | 'always' | 'never'
   --version        list version number
   --help           detailed help message</code></pre><h2>DESCRIPTION</h2>
<p>The script acts as a filter, taking source data which may contain a mix of ASCII, UTF8, ISO8859-1 and CP1252 characters, and producing output will be all ASCII/UTF8.</p>
<p>Multi-byte UTF8 characters will be passed through unchanged (although over-long UTF8 byte sequences will be converted to the shortest normal form). Single byte characters will be converted as follows:</p>

<pre>  0x00 - 0x7F   ASCII - passed through unchanged
  0x80 - 0x9F   Converted to UTF8 using CP1252 mappings
  0xA0 - 0xFF   Converted to UTF8 using Latin-1 mappings
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--use-xs 'auto' | 'always' | 'never'</b></dt> 
<dd>Override default ('auto') behaviour of trying to use XS module and falling back to pure-Perl version if not available. Set to 'never' to always use the Perl version or 'always' to always use XS and die if not available.</dd> 
<dt><b>--version</b> (alias -v)</dt> 
<dd>Display version number of underlying Encoding::FixLatin and XS modules.</dd> 
<dt><b>--help</b> (alias -?)</dt> 
<dd>Display this documentation.</dd>
</dl> <h2>EXAMPLES</h2>
<p>This script was originally written to assist in converting a Postgres database from SQL-ASCII encoding to UNICODE UTF8 encoding. The following examples illustrate its use in that context.</p>
<p>If you have a SQL format dump file that you would normally restore by piping into 'psql', you can simply filter the dump file through this script:</p>

<pre>  fix_latin &lt; dump_file | psql -d database
</pre>
<p>If you have a compressed dump file that you would normally restore using 'pg_restore', you can omit the '-d' option on pg_restore and pipe the resulting SQL through this script and into psql:</p>

<pre>  pg_restore -O dump_file | fix_latin | psql -d database
</pre>
<p>To take a look at non-ASCII lines in the dump file:</p>

<pre>  perl -ne '/^COPY (\S+)/ and $t = $1; print &quot;$t:$_&quot; if /[^\x00-\x7F]/' dump_file
</pre> <h2>SEE ALSO</h2>
<p>This script is implemented using the Encoding::FixLatin Perl module. For more details see the module documentation with the command:</p>

<pre>  perldoc Encoding::FixLatin
</pre>
<p>In particular you should read the 'LIMITATIONS' section to understand the circumstances under which data corruption might occur.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2014 Grant McLean &quot;&lt;grantm@cpan.org&gt;&quot;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
