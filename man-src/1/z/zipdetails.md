---
title: "zipdetails(1)"
name: "zipdetails"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zipdetails/"
description: "zipdetails – display the internal structure of zip files"
---

<p>zipdetails – display the internal structure of zip files</p> <h2>SYNOPSIS</h2>
<pre><code>    zipdetails [options] zipfile.zip</code></pre><h2>DESCRIPTION</h2>
<p>This program creates a detailed report on the internal structure of zip files. For each item of metadata within a zip file the program will output</p>
<dl> 
<dt>the offset into the zip file where the item is located.</dt> 
<dd></dd> 
<dt>a textual representation for the item.</dt> 
<dd></dd> 
<dt>an optional hex dump of the item.</dt> 
<dd></dd>
</dl>
<p>The program assumes a prior understanding of the internal structure of Zip files. You should have a copy of the zip file definition, APPNOTE.TXT &lt;https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT&gt;, at hand to help understand the output from this program.</p> <h3>Default Behaviour</h3>
<p>By default the program expects to be given a well-formed zip file. It will navigate the zip file by first parsing the zip &quot;Central Directory&quot; at the end of the file. If the &quot;Central Directory&quot; is found, it will then walk sequentially through the zip records starting at the beginning of the file. See &quot;Advanced Analysis&quot; for other processing options.</p>
<p>If the program finds any structural or portability issues with the zip file it will print a message at the point it finds the issue and/or in a summary at the end of the output report. Whilst the set of issues that can be detected it exhaustive, don't assume that this program can find <i>all</i> the possible issues in a zip file - there are likely edge conditions that need to be addressed.</p>
<p>If you have suggestions for use-cases where this could be enhanced please consider creating an enhancement request (see &quot;SUPPORT&quot;).</p>
<p><i>Date &amp; Time fields</i></p>
<p>Date/time fields found in zip files are displayed in local time. Use the &quot;--utc&quot; option to display these fields in Coordinated Universal Time (UTC).</p>
<p><i>Filenames &amp; Comments</i></p>
<p>Filenames and comments are decoded/encoded using the default system encoding of the host running &quot;zipdetails&quot;. When the system encoding cannot be determined &quot;cp437&quot; will be used.</p>
<p>The exceptions are</p>
<ul> <li>when the &quot;Language Encoding Flag&quot; is set in the zip file, the filename/comment fields are assumed to be encoded in UTF-8.</li> <li>the definition for the metadata field implies UTF-8 charset encoding</li>
</ul>
<p>See &quot;Filename Encoding Issues&quot; and &quot;Filename &amp; Comment Encoding Options&quot; for ways to control the encoding of filename/comment fields.</p> <h3>OPTIONS</h3>
<p><i>General Options</i></p>
<dl> 
<dt>&quot;-h&quot;, &quot;--help&quot;</dt> 
<dd>Display help</dd> 
<dt>&quot;--redact&quot;</dt> 
<dd>Obscure filenames and payload data in the output. Handy for the use case where the zip files contains sensitive data that cannot be shared.</dd> 
<dt>&quot;--scan&quot;</dt> 
<dd>Pessimistically scan the zip file looking for possible zip records. Can be error-prone. For very large zip files this option is slow. Consider using the &quot;--walk&quot; option first. See &quot;Advanced Analysis Options&quot;</dd> 
<dt>&quot;--utc&quot;</dt> 
<dd>By default, date/time fields are displayed in local time. Use this option to display them in in Coordinated Universal Time (UTC).</dd> 
<dt>&quot;-v&quot;</dt> 
<dd>Enable Verbose mode. See &quot;Verbose Output&quot;.</dd> 
<dt>&quot;--version&quot;</dt> 
<dd>Display version number of the program and exit.</dd> 
<dt>&quot;--walk&quot;</dt> 
<dd>Optimistically walk the zip file looking for possible zip records. See &quot;Advanced Analysis Options&quot;</dd>
</dl>
<p><i>Filename &amp; Comment Encoding Options</i></p>
<p>See &quot;Filename Encoding Issues&quot;</p>
<dl> 
<dt>&quot;--encoding name&quot;</dt> 
<dd>Use encoding &quot;name&quot; when reading filenames/comments from the zip file. <p>When this option is not specified the default the system encoding is used.</p> </dd> 
<dt>&quot; --no-encoding&quot;</dt> 
<dd>Disable all filename &amp; comment encoding/decoding. Filenames/comments are processed as byte streams. <p>This option is not enabled by default.</p> </dd> 
<dt>&quot;--output-encoding name&quot;</dt> 
<dd>Use encoding &quot;name&quot; when writing filename/comments to the display. By default the system encoding will be used.</dd> 
<dt>&quot;--language-encoding&quot;, &quot;--no-language-encoding&quot;</dt> 
<dd>Modern zip files set a metadata entry in zip files, called the &quot;Language encoding flag&quot;, when they write filenames/comments encoded in UTF-8. <p>Occasionally some applications set the &quot;Language Encoding Flag&quot; but write data that is not UTF-8 in the filename/comment fields of the zip file. This will usually result in garbled text being output for the filenames/comments.</p> <p>To deal with this use-case, set the &quot;--no-language-encoding&quot; option and, if needed, set the &quot;--encoding name&quot; option to encoding actually used.</p> <p>Default is &quot;--language-encoding&quot;.</p> </dd> 
<dt>&quot;--debug-encoding&quot;</dt> 
<dd>Display extra debugging info when a filename/comment encoding has changed.</dd>
</dl>
<p><i>Message Control Options</i></p>
<dl> 
<dt>&quot;--messages&quot;, &quot;--no-messages&quot;</dt> 
<dd>Enable/disable the output of all info/warning/error messages. <p>Disabling messages means that no checks are carried out to check that the zip file is well-formed.</p> <p>Default is enabled.</p> </dd> 
<dt>&quot;--exit-bitmask&quot;, &quot;--no-exit-bitmask&quot;</dt> 
<dd>Enable/disable exit status bitmask for messages. Default disabled. Bitmask values are: 1 for info, 2 for warning and 4 for error.</dd>
</dl> <h3>Default Output</h3>
<p>By default &quot;zipdetails&quot; will output each metadata field from the zip file in three columns.</p>
<dl> 
<dt>1.</dt> 
<dd>The offset, in hex, to the start of the field relative to the beginning of the file.</dd> 
<dt>2.</dt> 
<dd>The name of the field.</dd> 
<dt>3.</dt> 
<dd>Detailed information about the contents of the field. The format depends on the type of data:</dd>
</dl> <ul> <li>Numeric Values <p>If the field contains an 8-bit, 16-bit, 32-bit or 64-bit numeric value, it will be displayed in both hex and decimal -- for example &quot;&quot;002A (42)&quot;&quot;.</p> <p>Note that Zip files store most numeric values in <i>little-endian</i> encoding (there area few rare instances where <i>big-endian</i> is used). The value read from the zip file will have the <i>endian</i> encoding removed before being displayed.</p> <p>Next, is an optional description of what the numeric value means.</p> </li> <li>String <p>If the field corresponds to a printable string, it will be output enclosed in single quotes.</p> </li> <li>Binary Data <p>The term <i>Binary Data</i> is just a catch-all for all other metadata in the zip file. This data is displayed as a series of ascii-hex byte values in the same order they are stored in the zip file.</p> </li>
</ul> 
<p>For example, assuming you have a zip file, &quot;test,zip&quot;, with one entry</p>

<pre>    $ unzip -l  test.zip
    Archive:  test.zip
    Length      Date    Time    Name
    ---------  ---------- -----   ----
        446  2023-03-22 20:03   lorem.txt
    ---------                     -------
        446                     1 file
</pre>
<p>Running &quot;zipdetails&quot; will gives this output</p>

<pre>    $ zipdetails test.zip
    0000 LOCAL HEADER #1       04034B50 (67324752)
    0004 Extract Zip Spec      14 (20) '2.0'
    0005 Extract OS            00 (0) 'MS-DOS'
    0006 General Purpose Flag  0000 (0)
         [Bits 1-2]            0 'Normal Compression'
    0008 Compression Method    0008 (8) 'Deflated'
    000A Modification Time     5676A072 (1450614898) 'Wed Mar 22 20:03:36 2023'
    000E CRC                   F90EE7FF (4178503679)
    0012 Compressed Size       0000010E (270)
    0016 Uncompressed Size     000001BE (446)
    001A Filename Length       0009 (9)
    001C Extra Length          0000 (0)
    001E Filename              'lorem.txt'
    0027 PAYLOAD
    0135 CENTRAL HEADER #1     02014B50 (33639248)
    0139 Created Zip Spec      1E (30) '3.0'
    013A Created OS            03 (3) 'Unix'
    013B Extract Zip Spec      14 (20) '2.0'
    013C Extract OS            00 (0) 'MS-DOS'
    013D General Purpose Flag  0000 (0)
         [Bits 1-2]            0 'Normal Compression'
    013F Compression Method    0008 (8) 'Deflated'
    0141 Modification Time     5676A072 (1450614898) 'Wed Mar 22 20:03:36 2023'
    0145 CRC                   F90EE7FF (4178503679)
    0149 Compressed Size       0000010E (270)
    014D Uncompressed Size     000001BE (446)
    0151 Filename Length       0009 (9)
    0153 Extra Length          0000 (0)
    0155 Comment Length        0000 (0)
    0157 Disk Start            0000 (0)
    0159 Int File Attributes   0001 (1)
         [Bit 0]               1 'Text Data'
    015B Ext File Attributes   81ED0000 (2179792896)
         [Bits 16-24]          01ED (493) 'Unix attrib: rwxr-xr-x'
         [Bits 28-31]          08 (8) 'Regular File'
    015F Local Header Offset   00000000 (0)
    0163 Filename              'lorem.txt'
    016C END CENTRAL HEADER    06054B50 (101010256)
    0170 Number of this disk   0000 (0)
    0172 Central Dir Disk no   0000 (0)
    0174 Entries in this disk  0001 (1)
    0176 Total Entries         0001 (1)
    0178 Size of Central Dir   00000037 (55)
    017C Offset to Central Dir 00000135 (309)
    0180 Comment Length        0000 (0)
    #
    # Done
</pre> <h3>Verbose Output</h3>
<p>If the &quot;-v&quot; option is present, the metadata output is split into the following columns:</p>
<dl> 
<dt>1.</dt> 
<dd>The offset, in hex, to the start of the field relative to the beginning of the file.</dd> 
<dt>2.</dt> 
<dd>The offset, in hex, to the end of the field relative to the beginning of the file.</dd> 
<dt>3.</dt> 
<dd>The length, in hex, of the field.</dd> 
<dt>4.</dt> 
<dd>A hex dump of the bytes in field in the order they are stored in the zip file.</dd> 
<dt>5.</dt> 
<dd>A textual description of the field.</dd> 
<dt>6.</dt> 
<dd>Information about the contents of the field. See the description in the &quot;Default Output&quot; for more details.</dd>
</dl>
<p>Here is the same zip file, &quot;test.zip&quot;, dumped using the &quot;zipdetails&quot; &quot;-v&quot; option:</p>

<pre>    $ zipdetails -v test.zip
    0000 0003 0004 50 4B 03 04 LOCAL HEADER #1       04034B50 (67324752)
    0004 0004 0001 14          Extract Zip Spec      14 (20) '2.0'
    0005 0005 0001 00          Extract OS            00 (0) 'MS-DOS'
    0006 0007 0002 00 00       General Purpose Flag  0000 (0)
                               [Bits 1-2]            0 'Normal Compression'
    0008 0009 0002 08 00       Compression Method    0008 (8) 'Deflated'
    000A 000D 0004 72 A0 76 56 Modification Time     5676A072 (1450614898) 'Wed Mar 22 20:03:36 2023'
    000E 0011 0004 FF E7 0E F9 CRC                   F90EE7FF (4178503679)
    0012 0015 0004 0E 01 00 00 Compressed Size       0000010E (270)
    0016 0019 0004 BE 01 00 00 Uncompressed Size     000001BE (446)
    001A 001B 0002 09 00       Filename Length       0009 (9)
    001C 001D 0002 00 00       Extra Length          0000 (0)
    001E 0026 0009 6C 6F 72 65 Filename              'lorem.txt'
                   6D 2E 74 78
                   74
    0027 0134 010E ...         PAYLOAD
    0135 0138 0004 50 4B 01 02 CENTRAL HEADER #1     02014B50 (33639248)
    0139 0139 0001 1E          Created Zip Spec      1E (30) '3.0'
    013A 013A 0001 03          Created OS            03 (3) 'Unix'
    013B 013B 0001 14          Extract Zip Spec      14 (20) '2.0'
    013C 013C 0001 00          Extract OS            00 (0) 'MS-DOS'
    013D 013E 0002 00 00       General Purpose Flag  0000 (0)
                               [Bits 1-2]            0 'Normal Compression'
    013F 0140 0002 08 00       Compression Method    0008 (8) 'Deflated'
    0141 0144 0004 72 A0 76 56 Modification Time     5676A072 (1450614898) 'Wed Mar 22 20:03:36 2023'
    0145 0148 0004 FF E7 0E F9 CRC                   F90EE7FF (4178503679)
    0149 014C 0004 0E 01 00 00 Compressed Size       0000010E (270)
    014D 0150 0004 BE 01 00 00 Uncompressed Size     000001BE (446)
    0151 0152 0002 09 00       Filename Length       0009 (9)
    0153 0154 0002 00 00       Extra Length          0000 (0)
    0155 0156 0002 00 00       Comment Length        0000 (0)
    0157 0158 0002 00 00       Disk Start            0000 (0)
    0159 015A 0002 01 00       Int File Attributes   0001 (1)
                               [Bit 0]               1 'Text Data'
    015B 015E 0004 00 00 ED 81 Ext File Attributes   81ED0000 (2179792896)
                               [Bits 16-24]          01ED (493) 'Unix attrib: rwxr-xr-x'
                               [Bits 28-31]          08 (8) 'Regular File'
    015F 0162 0004 00 00 00 00 Local Header Offset   00000000 (0)
    0163 016B 0009 6C 6F 72 65 Filename              'lorem.txt'
                   6D 2E 74 78
                   74
    016C 016F 0004 50 4B 05 06 END CENTRAL HEADER    06054B50 (101010256)
    0170 0171 0002 00 00       Number of this disk   0000 (0)
    0172 0173 0002 00 00       Central Dir Disk no   0000 (0)
    0174 0175 0002 01 00       Entries in this disk  0001 (1)
    0176 0177 0002 01 00       Total Entries         0001 (1)
    0178 017B 0004 37 00 00 00 Size of Central Dir   00000037 (55)
    017C 017F 0004 35 01 00 00 Offset to Central Dir 00000135 (309)
    0180 0181 0002 00 00       Comment Length        0000 (0)
    #
    # Done
</pre> <h3>Advanced Analysis</h3>
<p>If you have a corrupt or non-standard zip file, particulatly one where the &quot;Central Directory&quot; metadata at the end of the file is absent/incomplete, you can use either the &quot;--walk&quot; option or the &quot;--scan&quot; option to search for any zip metadata that is still present in the file.</p>
<p>When either of these options is enabled, this program will bypass the initial step of reading the &quot;Central Directory&quot; at the end of the file and simply scan the zip file sequentially from the start of the file looking for zip metadata records. Although this can be error prone, for the most part it will find any zip file metadata that is still present in the file.</p>
<p>The difference between the two options is how aggressive the sequential scan is: &quot;--walk&quot; is optimistic, while &quot;--scan&quot; is pessimistic.</p>
<p>To understand the difference in more detail you need to know a bit about how zip file metadata is structured. Under the hood, a zip file uses a series of 4-byte signatures to flag the start of a each of the metadata records it uses. When the &quot;--walk&quot; or the &quot;--scan&quot; option is enabled both work identically by scanning the file from the beginning looking for any the of these valid 4-byte metadata signatures. When a 4-byte signature is found both options will blindly assume that it has found a vald metadata record and display it.</p>
<p><i>&quot;--walk&quot;</i><i></i></p>
<p>The &quot;--walk&quot; option optimistically assumes that it has found a real zip metadata record and so starts the scan for the next record directly after the record it has just output.</p>
<p><i>&quot;--scan&quot;</i><i></i></p>
<p>The &quot;--scan&quot; option is pessimistic and assumes the 4-byte signature sequence may have been a false-positive, so before starting the scan for the next resord, it will rewind to the location in the file directly after the 4-byte sequecce it just processed. This means it will rescan data that has already been processed. For very large zip files the &quot;--scan&quot; option can be really really slow, so trying the &quot;--walk&quot; option first.</p>
<p><b>Important Note</b>: If the zip file being processed contains one or more nested zip files, and the outer zip file uses the &quot;STORE&quot; compression method, the &quot;--scan&quot; option will display the zip metadata for both the outer &amp; inner zip files.</p> <h3>Filename Encoding Issues</h3>
<p>Sometimes when displaying the contents of a zip file the filenames (or comments) appear to be garbled. This section walks through the reasons and mitigations that can be applied to work around these issues.</p>
<p><i>Background</i></p>
<p>When zip files were first created in the 1980's, there was no Unicode or UTF-8. Issues around character set encoding interoperability were not a major concern.</p>
<p>Initially, the only official encoding supported in zip files was IBM Code Page 437 (AKA &quot;CP437&quot;). As time went on users in locales where &quot;CP437&quot; wasn't appropriate stored filenames in the encoding native to their locale. If you were running a system that matched the locale of the zip file, all was well. If not, you had to post-process the filenames after unzipping the zip file.</p>
<p>Fast forward to the introduction of Unicode and UTF-8 encoding. The approach now used by all major zip implementations is to set the &quot;Language encoding flag&quot; (also known as &quot;EFS&quot;) in the zip file metadata to signal that a filename/comment is encoded in UTF-8.</p>
<p>To ensure maximum interoperability when sharing zip files store 7-bit filenames as-is in the zip file. For anything else the &quot;EFS&quot; bit needs to be set and the filename is encoded in UTF-8. Although this rule is kept to for the most part, there are exceptions out in the wild.</p>
<p><i>Dealing with Encoding Errors</i></p>
<p>The most common filename encoding issue is where the &quot;EFS&quot; bit is not set and the filename is stored in a character set that doesnt't match the system encoding. This mostly impacts legacy zip files that predate the introduction of Unicode.</p>
<p>To deal with this issue you first need to know what encoding was used in the zip file. For example, if the filename is encoded in &quot;ISO-8859-1&quot; you can display the filenames using the &quot;--encoding&quot; option</p>

<pre>    zipdetails --encoding ISO-8859-1 myfile.zip
</pre>
<p>A less common variation of this is where the &quot;EFS&quot; bit is set, signalling that the filename will be encoded in UTF-8, but the filename is not encoded in UTF-8. To deal with this scenario, use the &quot;--no-language-encoding&quot; option along with the &quot;--encoding&quot; option.</p> <h2>LIMITATIONS</h2>
<p>The following zip file features are not supported by this program:</p>
<ul> <li>Multi-part/Split/Spanned Zip Archives. <p>This program cannot give an overall report on the combined parts of a multi-part zip file.</p> <p>The best you can do is run with either the &quot;--scan&quot; or &quot;--walk&quot; options against individual parts. Some will contains zipfile metadata which will be detected and some will only contain compressed payload data.</p> </li> <li>Encrypted Central Directory <p>When pkzip <i>Strong Encryption</i> is enabled in a zip file this program can still parse most of the metadata in the zip file. The exception is when the &quot;Central Directory&quot; of a zip file is also encrypted. This program cannot parse any metadata from an encrypted &quot;Central Directory&quot;.</p> </li> <li>Corrupt Zip files <p>When &quot;zipdetails&quot; encounters a corrupt zip file, it will do one or more of the following</p> </li>
</ul> <ul> <li>Display details of the corruption and carry on</li> <li>Display details of the corruption and terminate</li> <li>Terminate with a generic message</li>
</ul> <p>Which of the above is output is dependent in the severity of the corruption.</p> <h2>TODO</h2> <h3>JSON/YML Output</h3>
<p>Output some of the zip file metadata as a JSON or YML document.</p> <h3>Corrupt Zip files</h3>
<p>Although the detection and reporting of most of the common corruption use-cases is present in &quot;zipdetails&quot;, there are likely to be other edge cases that need to be supported.</p>
<p>If you have a corrupt Zip file that isn't being processed properly, please report it (see &quot;SUPPORT&quot;).</p> <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs/zipdetails/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>The primary reference for Zip files is APPNOTE.TXT &lt;https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT&gt;.</p>
<p>If you need to investigate the extra fields that are used in zip files the &quot;appnote&quot; document covers a lot of them. The Info-ZIP zip distribution, available at &lt;https://infozip.sourceforge.net/&gt;, contains additional extra field definitions. Look for the file &quot;extrafld.txt&quot;.</p>
<p>For details of WinZip AES encryption see AES Encryption Information: Encryption Specification AE-1 and AE-2 &lt;https://www.winzip.com/en/support/aes-encryption/&gt;.</p>
<p>The &quot;zipinfo&quot; program that comes with the info-zip distribution (&lt;http://www.info-zip.org/&gt;) can also display details of the structure of a zip file.</p> <h2>AUTHOR</h2>
<p>Paul Marquess <i>pmqs@cpan.org</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2026 Paul Marquess. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
