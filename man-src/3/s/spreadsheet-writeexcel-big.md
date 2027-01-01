---
title: "Spreadsheet::WriteExcel::Big(3)"
name: "spreadsheet-writeexcel-big"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-writeexcel-big/"
description: "Big – A class for creating Excel files > 7MB."
---

<p>Big – A class for creating Excel files &gt; 7MB.</p> <h2>SYNOPSIS</h2>
<p>Use of this module is deprecated. See below.</p><h2>DESCRIPTION</h2>
<p>The module was a sub-class of Spreadsheet::WriteExcel used for creating Excel files greater than 7MB. However, it is no longer required and is now deprecated.</p>
<p>As of version 2.17 Spreadsheet::WriteExcel can create files larger than 7MB directly if OLE::Storage_Lite is installed.</p>
<p>This module only exists for backwards compatibility. If your programs use ::Big you should convert them to use Spreadsheet::WritExcel directly.</p> <h2>REQUIREMENTS</h2>
<p>OLE::Storage_Lite.</p> <h2>AUTHOR</h2>
<p>John McNamara jmcnamara@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright MM-MMX, John McNamara.</p>
<p>All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
