---
title: "Data::TableReader::Field(3)"
name: "data-tablereader-field"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-tablereader-field/"
description: "Data::TableReader::Field – Field specification for Data::TableReader"
---

<p>Data::TableReader::Field – Field specification for Data::TableReader</p> <h2>VERSION</h2>
<p>version 0.021</p> <h2>DESCRIPTION</h2>
<p>This class describes aspects of one of the fields you want to find in your spreadsheet.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>Required. Used for the hashref key if you pull records as hashes, and used in diagnostic messages.</p> <h3>addr</h3>
<p>Convenience for refaddr($field). This should be used any time you use the field as a key in a hashref, if there is any chance your names aren't distinct.</p> <h3>header</h3>
<p>A string or regex describing the column header you want to find in the spreadsheet. If you specify a regex, it is used directly. If you specify a string, it becomes the regex matching any string with the same words (\w+) and non-whitespace (\S+) characters in the same order, case insensitive, surrounded by any amount of non-alphanumeric garbage (&quot;[\W_]*&quot;). When no header is specified, the &quot;name&quot; is used as a string after first breaking it into words on underscore or camel-case or numeric boundaries.</p>
<p>This deserves some examples:</p>

<pre>  Name           Implied Default Header
  &quot;zipcode&quot;      &quot;zipcode&quot;
  &quot;ZipCode&quot;      &quot;Zip Code&quot;
  &quot;Zip_Code&quot;     &quot;zip Code&quot;
  &quot;zip5&quot;         &quot;zip 5&quot;
  
  Header         Regex                                  Could Match...
  &quot;ZipCode&quot;      /^[\W_]*ZipCode[\W_]*$/i               &quot;zipcode:&quot;
  &quot;zip_code&quot;     /^[\W_]*zip_code[\W_]*$/i              &quot;--ZIP_CODE--&quot;
  &quot;zip code&quot;     /^[\W_]*zip[\W_]*code[\W_]*$/i         &quot;ZIP\nCODE    &quot;
  &quot;zip-code&quot;     /^[\W_]*zip[\W_]*-[\W_]*code[\W_]*$/i  &quot;ZIP-CODE:&quot;
  qr/Zip.*Code/  /Zip.*Code/                            &quot;Post(Zip)Code&quot;
</pre>
<p>If this default matching doesn't meet your needs or paranoia level, then you should always specify your own header regexes.</p>
<p>(If your data actually doesn't have any header at all and you want to brazenly assume the columns match the fields, see reader attribute &quot;header_row_at&quot; in Data::TableReader)</p> <h3>required</h3>
<p>Whether or not this field must be found in order to detect a table. Defaults is <b>true</b>. Note this does <b>not</b> require the field of a row to contain data in order to read a record from the table; it just requires a column to exist.</p> <h3>trim</h3>
<pre>  # remove leading/trailing whitespace
  trim =&gt; 1
  
  # remove leading/trailing whitespace but also remove &quot;N/A&quot; and &quot;NULL&quot;
  trim =&gt; qr( ^ \s* N/A \s* $ | ^ \s* NULL \s* $ | ^ \s+ | \s+ $ )xi
  
  # custom search/replace in a coderef
  trim =&gt; sub { s/[\0-\1F\7F]+/ /g; s/^\s+//; s/\s+$//; };
</pre>
<p>If set to a non-reference, this is treated as a boolean of whether to remove leading and trailing whitespace. If set to a coderef, the coderef will be called for each value with $_ set to the current value; it should modify $_ as appropriate (return value is ignored). It can also be set to a regular expression of all the patterns to remove, as per &quot;s/$regexp//g&quot;.</p>
<p>Default is <b>1</b>, which is equivalent to a regular expression of &quot;qr/(^\s+)|(\s+$)/&quot;.</p> <h3>blank</h3>
<p>The value to extract when the spreadsheet cell is an empty string or undef. (after any processing done by &quot;trim&quot;) Default is &quot;undef&quot;. Another common value would be &quot;&quot;.</p> <h3>type</h3>
<p>A Type::Tiny type (or any object or class with a &quot;validate&quot; method) or a coderef which returns a validation error message (undef if it is valid).</p>

<pre>  use Types::Standard;
  ...
     type =&gt; Maybe[Int]
  
  # or without Type::Tiny
     type =&gt; sub { $_[0] =~ /^\w+/? undef : &quot;word-characters only&quot; },
</pre>
<p>This is an optional feature and there is no default. The behavior of a validation failure depends on the options to TableReader.</p> <h3>coerce</h3>
<p>If &quot;type&quot; validation fails, this gives you a second chance at fixing the field. Set this to a true value to call &quot;$field-&gt;type-&gt;coerce&quot; on the value, or set it to a coderef of the form &quot;$coerced_value= $coerce-&gt;($value)&quot;. Type validation will be attempted a second time on the coerced value, and if successful it replaces the original value. If it fails, the original value remains in the record (and you can handle it how you like in the TableReader &quot;on_validation_error&quot; callback.</p>
<p>If you want to apply a coercion before the first type validation is attempted, you can put that logic into the &quot;trim&quot; attribute.</p> <h3>array</h3>
<p>Boolean of whether this field can be found multiple times in one table. Default is <b>false</b>. If true, the value of the field will always be an arrayref (even if only one column matched).</p> <h3>follows</h3>
<p>Name (or arrayref of names) of a field which this field must follow, in a first-to-last ordering of the columns. This field must occur immediately after the named field(s), or after another field which also has a &quot;follows&quot; restriction and follows the named field(s).</p>
<p>The purpose of this attribute is to resolve ambiguous columns. Suppose you expect columns with the following headers:</p>

<pre>  Father    |          |      |       | Mother    |          |      |      
  FirstName | LastName | Tel. | Email | FirstName | LastName | Tel. | Email
</pre>
<p>You can use &quot;qr/Father\nFirstName/&quot; to identify the first column, but after FirstName the rest are ambiguous. But, TableReader can figure it out if you say:</p>

<pre>  { name =&gt; 'father_first', header =&gt; qr/Father\nFirstName/ },
  { name =&gt; 'father_last',  header =&gt; 'LastName', follows =&gt; 'father_first' },
  { name =&gt; 'father_tel',   header =&gt; 'Tel.',     follows =&gt; 'father_first' },
  { name =&gt; 'father_email', header =&gt; 'Email',    follows =&gt; 'father_first' },
  ..
</pre>
<p>and so on. Note how 'father_first' is used for each as the &quot;follows&quot; name; this way if any non-required fields (like maybe &quot;Tel&quot;) are completely removed from the file, TableReader will still be able to find &quot;LastName&quot; and &quot;Email&quot;.</p>
<p>You can also use this to accumulate an array of columns that lack headers:</p>

<pre>  Scores |      |       |      |       |       |       | OtherData
  12%    | 35%  | 42%   | 18%  | 65%   | 99%   | 55%   | xyz
  { name =&gt; 'scores', array =&gt; 1, trim =&gt; 1 },
  { name =&gt; 'scores', array =&gt; 1, trim =&gt; 1, header =&gt; '', follows =&gt; 'scores' },
</pre>
<p>The second field definition has an empty header, which would normally make it rather ambiguous and potentially capture blank-header columns that might not be part of the array. But, because it must follow a column named 'scores' there's no ambiguity; you get exactly any column starting from the header 'Scores' until a column of any other header.</p> <h3>follows_list</h3>
<p>Convenience accessor for &quot;@{ -&gt;follows }&quot;, useful because &quot;follows&quot; might be either a scalar or arrayref.</p> <h3>header_regex</h3>
<p>&quot;header&quot;, coerced to a regex if it wasn't already</p> <h2>AUTHOR</h2>
<p>Michael Conrad &lt;mike@nrdvana.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Michael Conrad.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
