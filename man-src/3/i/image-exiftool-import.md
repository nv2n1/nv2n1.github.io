---
title: "Image::ExifTool::Import(3)"
name: "image-exiftool-import"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-import/"
description: "Image::ExifTool::Import – Import CSV and JSON database files"
---

<p>Image::ExifTool::Import – Import CSV and JSON database files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Image::ExifTool::Import qw(ReadCSV ReadJSON);
    $err = ReadCSV($csvFile, \%database);
    $err = ReadJSON($jsonfile, \%database);</code></pre><h2>DESCRIPTION</h2>
<p>This module contains routines for importing tag information from CSV (Comma Separated Value) and JSON (JavaScript Object Notation) database files.</p> <h2>EXPORTS</h2>
<p>Exports nothing by default, but ReadCSV and ReadJSON may be exported.</p> <h2>METHODS</h2> <h3>ReadCSV / ReadJSON</h3>
<p>Read CSV or JSON file into a database hash.</p>
<dl> 
<dt>Inputs:</dt> 
<dd>0) CSV file name or file reference. <p>1) Hash reference for database object.</p> <p>2) Optional string used to represent an undefined (missing) tag value. (Used for deleting tags.)</p> <p>3) For ReadCSV this gives the delimiter for CSV entries, with a default of &quot;,&quot;. For ReadJSON this is the character set for converting Unicode escape sequences in strings, with a default of &quot;UTF8&quot;. See the ExifTool Charset option for a list of valid character sets.</p> </dd> 
<dt>Return Value:</dt> 
<dd>These functions return an error string, or undef on success and populate the database hash with entries from the CSV or JSON file. Entries are keyed based on the SourceFile column of the CSV or JSON information, and are stored as hash lookups of tag name/value for each SourceFile. The order of the keys (CSV column order or order in a JSON object) is stored as an ARRAY reference in a special &quot;_ordered_keys_&quot; element of this hash.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm)</p>
