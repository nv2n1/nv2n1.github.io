---
title: "Spreadsheet::XLSX::Utility2007(3)"
name: "spreadsheet-xlsx-utility2007"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spreadsheet-xlsx-utility2007/"
description: "Spreadsheet::XLSX::Utility2007 – Utility function for Spreadsheet::XLSX"
---

<p>Spreadsheet::XLSX::Utility2007 – Utility function for Spreadsheet::XLSX</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    #Declare
    use Spreadsheet::XLSX::Utility2007 qw(ExcelFmt ExcelLocaltime LocaltimeExcel);
    
    #Convert localtime -&gt;Excel Time
    my $iBirth = LocaltimeExcel(11, 10, 12, 23, 2, 64);
                               # = 1964-3-23 12:10:11
    print $iBirth, "\n";       # 23459.5070717593
    
    #Convert Excel Time -&gt; localtime
    my @aBirth = ExcelLocaltime($iBirth, undef);
    print join(":", @aBirth), "\n";   # 11:10:12:23:2:64:1:0
    
    #Formatting
    print ExcelFmt('yyyy-mm-dd', $iBirth), "\n"; #1964-3-23
    print ExcelFmt('m-d-yy', $iBirth), "\n";     # 3-23-64
    print ExcelFmt('#,##0', $iBirth), "\n";      # 23,460
    print ExcelFmt('#,##0.00', $iBirth), "\n";   # 23,459.51
    print ExcelFmt('"My Birthday is (m/d):" m/d', $iBirth), "\n";
                                      # My Birthday is (m/d): 3/23</code></pre><h2>DESCRIPTION</h2>
<p>Spreadsheet::XLSX::Utility2007 exports utility functions concerned with Excel format setting.</p>
<p>ExcelFmt is used by Spreadsheet::XLSX::Fmt2007.pm which is used by Spreadsheet::XLSX.</p> <h2>Functions</h2>
<p>This module can export 3 functions: ExcelFmt, ExcelLocaltime and LocaltimeExcel.</p> <h3>ExcelFmt</h3>
<p>$sTxt = ExcelFmt($sFmt, $iData [, $i1904]);</p>
<p><i>$sFmt</i><i></i> is a format string for Excel. <i></i><i>$iData</i><i></i> is the target value. If <i></i><i>$flg1904</i><i></i> is true, this functions assumes that epoch is 1904. <i></i><i>$sTxt</i><i></i> is the result.</p>
<p>For more detail and examples, please refer sample/chkFmt.pl in this distribution.</p>
<p>ex.</p> <h3>ExcelLocaltime</h3>
<p>($iSec, $iMin, $iHour, $iDay, $iMon, $iYear, $iwDay, $iMSec) = <br/> ExcelLocaltime($iExTime [, $flg1904]);</p>
<p><i>ExcelLocaltime</i> converts time information in Excel format into Perl localtime format. <i>$iExTime</i><i></i> is a time of Excel. If <i></i><i>$flg1904</i><i></i> is true, this functions assumes that epoch is 1904. <i></i><i>$iSec</i><i></i>, <i></i><i>$iMin</i><i></i>, <i></i><i>$iHour</i><i></i>, <i></i><i>$iDay</i><i></i>, <i></i><i>$iMon</i><i></i>, <i></i><i>$iYear</i><i></i>, <i></i><i>$iwDay</i><i></i> are same as localtime. <i></i><i>$iMSec</i><i></i> means 1/1,000,000 seconds(ms).</p> <h3>LocaltimeExcel</h3>
<p><i>$iExTime</i><i></i> = LocaltimeExcel($iSec, $iMin, $iHour, $iDay, $iMon, $iYear [,$iMSec] [,$flg1904])</p>
<p><i>LocaltimeExcel</i> converts time information in Perl localtime format into Excel format . <i>$iSec</i><i></i>, <i></i><i>$iMin</i><i></i>, <i></i><i>$iHour</i><i></i>, <i></i><i>$iDay</i><i></i>, <i></i><i>$iMon</i><i></i>, <i></i><i>$iYear</i><i></i> are same as localtime.</p>
<p>If <i>$flg1904</i><i></i> is true, this functions assumes that epoch is 1904. <i></i><i>$iExTime</i><i></i> is a time of Excel.</p> <h3>col2int</h3>
<p><i>$iInt</i><i></i> = col2int($sCol);</p>
<p>converts a excel row letter into an int for use in an array</p>
<p>This function was contributed by Kevin Mulholland.</p> <h3>int2col</h3>
<p><i>$sCol</i><i></i> = int2col($iRow);</p>
<p>convert a column number into column letters NOET: This is quite a brute force coarse method does not manage values over 701 (ZZ)</p>
<p>This function was contributed by Kevin Mulholland.</p> <h3>sheetRef</h3>
<p>(<i>$iRow</i><i></i>, <i></i><i>$iCol</i><i></i>) = sheetRef($sStr);</p>
<p>convert an excel letter-number address into a useful array address NOTE: That also Excel uses X-Y notation, we normally use Y-X in arrays $sStr, excel coord (eg. A2).</p>
<p>This function was contributed by Kevin Mulholland.</p> <h3>xls2csv</h3>
<p>$sCsvTxt = xls2csv($sFileName, $sRegion, $iRotate);</p>
<p>convert a chunk of an excel file into csv text chunk $sRegions = &quot;sheet-colrow:colrow&quot; (ex. '1-A1:B2' means 'A1:B2' for sheet 1) $iRotate = 0 or 1 (output should be rotated or not)</p>
<p>This function was contributed by Kevin Mulholland.</p> <h2>AUTHOR</h2>
<p>Rob Polocz rob.polocz@trackvia.com based on work by for Spreadsheet::ParseExcel by Kawai Takanori (Hippo2000) used with permission</p> <h2>SEE ALSO</h2>
<p>Spreadsheet::ParseExcel, Spreadsheet::WriteExcel</p> <h2>COPYRIGHT</h2>
<p>This module is part of the Spreadsheet::XLSX distribution.</p>
