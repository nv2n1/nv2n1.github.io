---
title: "OLE::Storage_Lite(3)"
name: "ole-storage_lite"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ole-storage_lite/"
description: "OLE::Storage_Lite – Simple Class for OLE document interface."
---

<p>OLE::Storage_Lite – Simple Class for OLE document interface.</p> <h2>SYNOPSIS</h2>
<pre><code>    use OLE::Storage_Lite;
    # Initialize.
    # From a file
    my $oOl = OLE::Storage_Lite-&gt;new("some.xls");
    # From a filehandle object
    use IO::File;
    my $oIo = new IO::File;
    $oIo-&gt;open("iofile.xls", "r");
    binmode($oIo);
    my $oOl = OLE::Storage_Lite-&gt;new($oFile);
    # Read data
    my $oPps = $oOl-&gt;getPpsTree(1);
    # Save Data
    # To a File
    $oPps-&gt;save("kaba.xls"); #kaba.xls
    $oPps-&gt;save('-');        #STDOUT
    # To a filehandle object
    my $oIo = new IO::File;
    $oIo-&gt;open("iofile.xls", "w");
    binmode($oIo);
    $oPps-&gt;save($oIo);</code></pre><h2>DESCRIPTION</h2>
<p>OLE::Storage_Lite allows you to read and write an OLE structured file.</p>
<p>OLE::Storage_Lite::PPS is a class representing PPS. OLE::Storage_Lite::PPS::Root, OLE::Storage_Lite::PPS::File and OLE::Storage_Lite::PPS::Dir are subclasses of OLE::Storage_Lite::PPS.</p> <h3><b>new()</b></h3>
<p>Constructor.</p>

<pre>    $oOle = OLE::Storage_Lite-&gt;new($sFile);
</pre>
<p>Creates a OLE::Storage_Lite object for $sFile. $sFile must be a correct file name.</p>
<p>The new() constructor also accepts a valid filehandle. Remember to binmode() the filehandle first.</p> <h3><b>getPpsTree()</b></h3>
<pre>    $oPpsRoot = $oOle-&gt;getPpsTree([$bData]);
</pre>
<p>Returns PPS as an OLE::Storage_Lite::PPS::Root object. Other PPS objects will be included as its children.</p>
<p>If $bData is true, the objects will have data in the file.</p> <h3><b>getPpsSearch()</b></h3>
<pre>    $oPpsRoot = $oOle-&gt;getPpsTree($raName [, $bData][, $iCase] );
</pre>
<p>Returns PPSs as OLE::Storage_Lite::PPS objects that has the name specified in $raName array.</p>
<p>If $bData is true, the objects will have data in the file. If $iCase is true, search is case insensitive.</p> <h3><b>getNthPps()</b></h3>
<pre>    $oPpsRoot = $oOle-&gt;getNthPps($iNth [, $bData]);
</pre>
<p>Returns PPS as &quot;OLE::Storage_Lite::PPS&quot; object specified number $iNth.</p>
<p>If $bData is true, the objects will have data in the file.</p> <h3><b>Asc2Ucs()</b></h3>
<pre>    $sUcs2 = OLE::Storage_Lite::Asc2Ucs($sAsc&gt;);
</pre>
<p>Utility function. Just adds 0x00 after every characters in $sAsc.</p> <h3><b>Ucs2Asc()</b></h3>
<pre>    $sAsc = OLE::Storage_Lite::Ucs2Asc($sUcs2);
</pre>
<p>Utility function. Just deletes 0x00 after words in $sUcs.</p> <h2>OLE::Storage_Lite::PPS</h2>
<p>OLE::Storage_Lite::PPS has these properties:</p>
<dl> 
<dt>No</dt> 
<dd>Order number in saving.</dd> 
<dt>Name</dt> 
<dd>Its name in UCS2 (a.k.a Unicode).</dd> 
<dt>Type</dt> 
<dd>Its type (1:Dir, 2:File (Data), 5: Root)</dd> 
<dt>PrevPps</dt> 
<dd>Previous pps (as No)</dd> 
<dt>NextPps</dt> 
<dd>Next pps (as No)</dd> 
<dt>DirPps</dt> 
<dd>Dir pps (as No).</dd> 
<dt>Time1st</dt> 
<dd>Timestamp 1st in array ref as similar format of localtime.</dd> 
<dt>Time2nd</dt> 
<dd>Timestamp 2nd in array ref as similar format of localtime.</dd> 
<dt>StartBlock</dt> 
<dd>Start block number</dd> 
<dt>Size</dt> 
<dd>Size of the pps</dd> 
<dt>Data</dt> 
<dd>Its data</dd> 
<dt>Child</dt> 
<dd>Its child PPSs in array ref</dd>
</dl> <h2>OLE::Storage_Lite::PPS::Root</h2>
<p>OLE::Storage_Lite::PPS::Root has 2 methods.</p> <h3><b>new()</b></h3>
<pre>    $oRoot = OLE::Storage_Lite::PPS::Root-&gt;new(
                    $raTime1st,
                    $raTime2nd,
                    $raChild);
</pre>
<p>Constructor.</p>
<p>$raTime1st, $raTime2nd are array refs with ($iSec, $iMin, $iHour, $iDay, $iMon, $iYear). $iSec means seconds, $iMin means minutes. $iHour means hours. $iDay means day. $iMon is month -1. $iYear is year - 1900.</p>
<p>$raChild is a array ref of children PPSs.</p> <h3><b>save()</b></h3>
<pre>    $oRoot = $oRoot&gt;-&gt;save(
                    $sFile,
                    $bNoAs);
</pre>
<p>Saves information into $sFile. If $sFile is '-', this will use STDOUT.</p>
<p>The new() constructor also accepts a valid filehandle. Remember to binmode() the filehandle first.</p>
<p>If $bNoAs is defined, this function will use the No of PPSs for saving order. If $bNoAs is undefined, this will calculate PPS saving order.</p> <h2>OLE::Storage_Lite::PPS::Dir</h2>
<p>OLE::Storage_Lite::PPS::Dir has 1 method.</p> <h3><b>new()</b></h3>
<pre>    $oRoot = OLE::Storage_Lite::PPS::Dir-&gt;new(
                    $sName,
                  [, $raTime1st]
                  [, $raTime2nd]
                  [, $raChild&gt;]);
</pre>
<p>Constructor.</p>
<p>$sName is a name of the PPS.</p>
<p>$raTime1st, $raTime2nd is a array ref as ($iSec, $iMin, $iHour, $iDay, $iMon, $iYear). $iSec means seconds, $iMin means minutes. $iHour means hours. $iDay means day. $iMon is month -1. $iYear is year - 1900.</p>
<p>$raChild is a array ref of children PPSs.</p> <h2>OLE::Storage_Lite::PPS::File</h2>
<p>OLE::Storage_Lite::PPS::File has 3 method.</p> <h3>new</h3>
<pre>    $oRoot = OLE::Storage_Lite::PPS::File-&gt;new($sName, $sData);
</pre>
<p>$sName is name of the PPS.</p>
<p>$sData is data of the PPS.</p> <h3><b>newFile()</b></h3>
<pre>    $oRoot = OLE::Storage_Lite::PPS::File-&gt;newFile($sName, $sFile);
</pre>
<p>This function makes to use file handle for getting and storing data.</p>
<p>$sName is name of the PPS.</p>
<p>If $sFile is scalar, it assumes that is a filename. If $sFile is an IO::Handle object, it uses that specified handle. If $sFile is undef or '', it uses temporary file.</p>
<p>CAUTION: Take care $sFile will be updated by &quot;append&quot; method. So if you want to use IO::Handle and append a data to it, you should open the handle with &quot;r+&quot;.</p> <h3><b>append()</b></h3>
<pre>    $oRoot = $oPps-&gt;append($sData);
</pre>
<p>appends specified data to that PPS.</p>
<p>$sData is appending data for that PPS.</p> <h2>CAUTION</h2>
<p>A saved file with VBA (a.k.a Macros) by this module will not work correctly. However modules can get the same information from the file, the file occurs a error in application(Word, Excel ...).</p> <h2>DEPRECATED FEATURES</h2>
<p>Older version of &quot;OLE::Storage_Lite&quot; autovivified a scalar ref in the new() constructors into a scalar filehandle. This functionality is still there for backwards compatibility but it is highly recommended that you do not use it. Instead create a filehandle (scalar or otherwise) and pass that in.</p> <h2>COPYRIGHT</h2>
<p>The OLE::Storage_Lite module is Copyright (c) 2000,2001 Kawai Takanori. Japan. All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>First of all, I would like to acknowledge to Martin Schwartz and his module OLE::Storage.</p> <h2>AUTHOR</h2>
<p>Kawai Takanori kwitknr@cpan.org</p>
<p>This module is currently maintained by John McNamara jmcnamara@cpan.org</p> <h2>SEE ALSO</h2>
<p>OLE::Storage</p>
<p>Documentation for the OLE Compound document has been released by Microsoft under the <i>Open Specification Promise</i>. See http://www.microsoft.com/interop/docs/supportingtechnologies.mspx</p>
<p>The Digital Imaging Group have also detailed the OLE format in the JPEG2000 specification: see Appendix A of http://www.i3a.org/pdf/wg1n1017.pdf</p>
