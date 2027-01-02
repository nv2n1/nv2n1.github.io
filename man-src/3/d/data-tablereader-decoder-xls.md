---
title: "Data::TableReader::Decoder::XLS(3)"
name: "data-tablereader-decoder-xls"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-tablereader-decoder-xls/"
description: "Data::TableReader::Decoder::XLS – Access sheets/rows of a Microsoft Excel '97 workbook"
---

<p>Data::TableReader::Decoder::XLS – Access sheets/rows of a Microsoft Excel '97 workbook</p> <h2>VERSION</h2>
<p>version 0.021</p> <h2>DESCRIPTION</h2>
<p>See Data::TableReader::Decoder::Spreadsheet. This subclass simply parses the input using an instance of Spreadsheet::ParseExcel.</p> <h2>CLASS METHODS</h2> <h3>default_xls_module</h3>
<p>Initializes @Data::TableReader::Decoder::XLS::default_xls_module to the first available module in the list of @Data::TableReader::Decoder::XLS::xls_probe_modules and returns the cached value every time afterward.</p>
<p>Those variables can be modified as needed, if you have other XLS modules available.</p> <h2>AUTHOR</h2>
<p>Michael Conrad &lt;mike@nrdvana.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Michael Conrad.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
