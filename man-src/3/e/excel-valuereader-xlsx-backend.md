---
title: "Excel::ValueReader::XLSX::Backend(3)"
name: "excel-valuereader-xlsx-backend"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-valuereader-xlsx-backend/"
description: "Excel::ValueReader::XLSX::Backend – abstract class, parent for the Regex and LibXML backends"
---

<p>Excel::ValueReader::XLSX::Backend -- abstract class, parent for the Regex and LibXML backends</p> <h2>DESCRIPTION</h2>
<p>Excel::ValueReader::XLSX has two possible implementation backends for parsing &quot;XLSX&quot; files : Excel::ValueReader::XLSX::Backend::Regex, based on regular expressions, or Excel::ValueReader::XLSX::Backend::LibXML, based on the libxml2 library. Both backends share some common features, so the present class implements those common features. This is about internal implementation; it should be of no interest to external users of the module.</p> <h2>ATTRIBUTES</h2>
<p>A backend instance possesses the following attributes :</p>
<dl> 
<dt>frontend</dt> 
<dd>a weak reference to the frontend instance</dd> 
<dt>zip</dt> 
<dd>an Archive::Zip instance for accessing the contents of the &quot;xlsx&quot; file</dd> 
<dt>date_styles</dt> 
<dd>an array of numeric styles for presenting dates and times. Styles are either Excel's builtin styles, or custom styles defined in the workbook.</dd> 
<dt>strings</dt> 
<dd>an array of all shared strings within the workbook</dd> 
<dt>workbook_data</dt> 
<dd>some metadata information about the workbook</dd>
</dl> <h2>ABSTRACT METHODS</h2>
<p>Not defined in this abstract class, but implemented in subclasses.</p>
<dl> 
<dt>values</dt> 
<dd>Inspects all cells within the XSLX files and returns a bi-dimensional array of values.</dd>
</dl> <h2>AUTHOR</h2>
<p>Laurent Dami, &lt;dami at cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2021 by Laurent Dami.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
