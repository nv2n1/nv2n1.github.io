---
title: "Data::TableReader::Decoder::Spreadsheet(3)"
name: "data-tablereader-decoder-spreadsheet"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-tablereader-decoder-spreadsheet/"
description: "Data::TableReader::Decoder::Spreadsheet – Base class for implementing spreadsheet decoders"
---

<p>Data::TableReader::Decoder::Spreadsheet – Base class for implementing spreadsheet decoders</p> <h2>VERSION</h2>
<p>version 0.021</p> <h2>DESCRIPTION</h2>
<p>This is a base class for any file format that exposes a spreadsheet API compatible with Spreadsheet::ParseExcel.</p> <h2>ATTRIBUTES</h2>
<p>See attributes from parent class: Data::TableReader::Decoder.</p> <h3>workbook</h3>
<p>This is an instance of Spreadsheet::ParseExcel, Spreadsheet::ParseXLSX, or Spreadsheet::XLSX (which all happen to have the same API). Subclasses can lazy-build this from the &quot;file_handle&quot;.</p> <h3>sheet</h3>
<p>This is either a sheet name, a regex for matching a sheet name, or a parser's worksheet object. It is also optional; if not set, all sheets will be iterated.</p> <h3>xls_formatter</h3>
<p>An optional object that is passed to Excel parsers Spreadsheet::ParseXLSX and Spreadsheet::ParseExcel. It governs how raw data in cells is formatted into values depending on the type of the cell. The parsers create one of their own if none is provided, usually Spreadsheet::ParseExcel::FmtDefault.</p>
<p>Note that it does not work for Spreadsheet::XLSX, which hardcodes the formatter as Spreadsheet::XLSX::Fmt2007.</p> <h2>AUTHOR</h2>
<p>Michael Conrad &lt;mike@nrdvana.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Michael Conrad.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
