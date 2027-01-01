---
title: "Excel::Writer::XLSX::Package::Packager(3)"
name: "excel-writer-xlsx-package-packager"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-writer-xlsx-package-packager/"
description: "Packager – A class for creating the Excel XLSX package."
---

<p>Packager – A class for creating the Excel XLSX package.</p> <h2>SYNOPSIS</h2>
<pre><code>See the documentation for Excel::Writer::XLSX.</code></pre><h2>DESCRIPTION</h2>
<p>This module is used in conjunction with Excel::Writer::XLSX to create an Excel XLSX container file.</p>
<p>From Wikipedia: <i>The Open Packaging Conventions (OPC) is a container-file technology initially created by Microsoft to store a combination of XML and non-XML files that together form a single entity such as an Open XML Paper Specification (OpenXPS) document</i>. &lt;http://en.wikipedia.org/wiki/Open_Packaging_Conventions&gt;.</p>
<p>At its simplest an Excel XLSX file contains the following elements:</p>

<pre>     ____ [Content_Types].xml
    |
    |____ docProps
    | |____ app.xml
    | |____ core.xml
    |
    |____ xl
    | |____ workbook.xml
    | |____ worksheets
    | | |____ sheet1.xml
    | |
    | |____ styles.xml
    | |
    | |____ theme
    | | |____ theme1.xml
    | |
    | |_____rels
    |   |____ workbook.xml.rels
    |
    |_____rels
      |____ .rels
</pre>
<p>The &quot;Excel::Writer::XLSX::Package::Packager&quot; class co-ordinates the classes that represent the elements of the package and writes them into the XLSX file.</p> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>(c) MM-MMXXV, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p> <h2>LICENSE</h2>
<p>Either the Perl Artistic Licence &lt;https://dev.perl.org/licenses/artistic.html&gt; or the GNU General Public License v1.0 or later &lt;https://dev.perl.org/licenses/gpl1.html&gt;.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>See the documentation for Excel::Writer::XLSX.</p>
