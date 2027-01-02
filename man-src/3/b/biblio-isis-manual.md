---
title: "Biblio::Isis::Manual(3)"
name: "biblio-isis-manual"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-isis-manual/"
description: "CDS/ISIS manual appendix F, G and H"
---

<p>CDS/ISIS manual appendix F, G and H</p> <h2>DESCRIPTION</h2>
<p>This is partial scan of CDS/ISIS manual (appendix F, G and H, pages 257-272) which is than converted to text using OCR and proofread. However, there might be mistakes, and any corrections sent to &quot;dpavlin@rot13.org&quot; will be greatly appreciated.</p>
<p>This digital version is made because current version available in ditial form doesn't contain details about CDS/ISIS file format and was essential in making Biblio::Isis module.</p>
<p>This extract of manual has been produced in compliance with section (d) of WinIsis LICENCE for receiving institution/person which say:</p>

<pre> The receiving institution/person may:
 (d) Print/reproduce the CDS/ISIS manuals or portions thereof,
     provided that such copies reproduce the copyright notice;
</pre> <h2>CDS/ISIS Files</h2>
<p>This section describes the various files of the CDS/ISIS system, the file naming conventions and the file extensions used for each type of file. All CDS/ISIS files have standard names as follows:</p>

<pre>  nnnnnn.eee
</pre>
<p>where:</p>
<dl> 
<dt>&quot;nnnnnn&quot;</dt> 
<dd>is the file name (all file names, except program names, are limited to a maximum of 6 characters)</dd> 
<dt>&quot;.eee&quot;</dt> 
<dd>is the file extension identifying a particular type of file.</dd>
</dl>
<p>Files marked with &quot;*&quot; are ASCII files which you may display or print. The other files are binary files.</p> <h3>A. System files</h3>
<p>System files are common to all CDS/ISIS users and include the various executable programs as well as system menus, worksheets and message files provided by Unesco as well as additional ones which you may create.</p>
<p><i>CDS/ISIS Program</i></p>
<p>The name of the program file, as supplied by Unesco is</p>

<pre>  ISIS.EXE
</pre>
<p>Depending on the release and/or target computer, there may also be one or more overlay files. These, if present, have the extension &quot;OVL&quot;. Check the contents of your system diskettes or tape to see whether overlay files are present.</p>
<p><i>System menus and worksheets</i></p>
<p>All system menus and worksheets have the file extension FMT and the names are built as follows:</p>

<pre>  pctnnn.FMT
</pre>
<p>where:</p>
<dl> 
<dt>&quot;p&quot;</dt> 
<dd>is the page number (A for the first page, B for the second, etc.)</dd> 
<dt>&quot;c&quot;</dt> 
<dd>is the language code (e.g. E for English), which must be one of those provided for in the language selection menu xXLNG.</dd> 
<dt>&quot;t&quot;</dt> 
<dd>is X for menus and Y for system worksheets</dd> 
<dt>&quot;nnn&quot;</dt> 
<dd>is a unique identifier</dd>
</dl>
<p>For example the full name of the English version of the menu xXGEN is &quot;AEXGEN.FMT&quot;.</p>
<p>The page number is transparent to the CDS/ISIS user. Like the file extension the page number is automatically provided by the system. Therefore when a CDS/ISIS program prompts you to enter a menu or worksheet name you must not include the page number. Furthermore as file names are restricted to 6 characters, menus and worksheets names may not be longer than 5 characters.</p>
<p>System menus and worksheets may only have one page.</p>
<p>The language code is mandatory for system menus and standard system worksheets. For example if you want to link a HELP menu to the system menu EXGEN, its name must begin with the letter E.</p>
<p>The <b>X</b> convention is only enforced for standard system menus. It is a good practice, however, to use the same convention for menus that you create, and to avoid creating worksheets (including data entry worksheets) with X in this position, that is with names like x<b>X</b>xxx.</p>
<p>Furthermore, if a data base name contains <b>X</b> or <b>Y</b> in the second position, then the corresponding data entry worksheets will be created in the system worksheet directory (parameter 2 of &quot;SYSPAR.PAR&quot;) rather then the data base directory. Although this will not prevent normal operation of the data base, it is not recommended.</p>
<p><i>System messages files</i></p>
<p>System messages and prompts are stored in standard CDS/ISIS data bases. All corresponding data base files (see below) are required when updating a message file, but only the Master file is used to display messages.</p>
<p>There must be a message data base for each language supported through the language selection menu xXLNG.</p>
<p>The data base name assigned to message data bases is xMSG (where x is the language code).</p>
<p><i>System tables</i></p>
<p>System tables are used by CDS/ISIS to define character sets. Two are required at present:</p>
<dl> 
<dt>&quot;ISISUC.TAB&quot;*</dt> 
<dd>defines lower to upper-case translation</dd> 
<dt>&quot;ISISAC.TAB&quot;*</dt> 
<dd>defines the alphabetic characters.</dd>
</dl>
<p><i>System print and work files</i></p>
<p>Certain CDS/ISIS print functions do not send the output directly to the printer but store it on a disk file from which you may then print it at a convenient time. These files have all the file extension &quot;LST&quot; and are reused each time the corresponding function is executed.</p>
<p>In addition CDS/ISIS creates temporary work files which are normally automatically discarded at the end of the session. If the session terminates abnormally, however, they will not be deleted. A case of abnormal termination would be a power failure while you are using a CDS/ISIS program. Also these files, however, are reused each time, so that you do not normally need to delete them manually. Work files all have the extension &quot;TMP&quot;.</p>
<p>The print and work files created by CDS/ISIS are given below:</p>
<dl> 
<dt>&quot;IFLIST.LST&quot;*</dt> 
<dd>Inverted file listing file (produced by ISISINV)</dd> 
<dt>&quot;WSLIST.LST&quot;*</dt> 
<dd>Worksheet/menu listing file (produced by ISISUTL)</dd> 
<dt>&quot;xMSG.LST&quot;*</dt> 
<dd>System messages listing file (produced by ISISUTL)</dd> 
<dt>&quot;x.LST&quot;*</dt> 
<dd>Printed output (produced by ISISPRT when printing no print file name is supplied)</dd> 
<dt>&quot;SORTIO.TMP&quot;</dt> 
<dd>Sort work file 1</dd> 
<dt>&quot;SORTII.TMP&quot;</dt> 
<dd>Sort work file 2</dd> 
<dt>&quot;SORTI2.TMP&quot;</dt> 
<dd>Sort work file 3</dd> 
<dt>&quot;SORTI3.TMP&quot;</dt> 
<dd>Sort work file 4</dd> 
<dt>&quot;SORT20.TMP&quot;</dt> 
<dd>Sort work file 5</dd> 
<dt>&quot;SORT2I.TMP&quot;</dt> 
<dd>Sort work file 6</dd> 
<dt>&quot;SORT22.TMP&quot;</dt> 
<dd>Sort work file 7</dd> 
<dt>&quot;SORT23.TMP&quot;</dt> 
<dd>Sort work file 8</dd> 
<dt>&quot;TRACE.TMP&quot;*</dt> 
<dd>Trace file created by certain programs</dd> 
<dt>&quot;ATSF.TMP&quot;</dt> 
<dd>Temporary storage for hit lists created during retrieval</dd> 
<dt>&quot;ATSQ.TMP&quot;</dt> 
<dd>Temporary storage for search expressions</dd>
</dl> <h3>B. Data Base files</h3>
<dl> 
<dt>1.</dt> 
<dd>mandatory files, which must always be present. These are normally established when the data base is defined by means of the ISISDEF services and should never be deleted;</dd> 
<dt>2.</dt> 
<dd>auxiliary files created by the system whenever certain functions are performed. These can periodically be deleted when they are no longer needed.</dd> 
<dt>3.</dt> 
<dd>user files created by the data base user (such as display formats), which are fully under the user's responsibility.</dd>
</dl>
<p>Each data base consists of a number of physically distinct files as indicated below. There are three categories of data base files:</p>
<p>In the following description &quot;xxxxxx&quot; is the 1-6 character data base name.</p>
<p><i>Mandatory data base files</i></p>
<dl> 
<dt>&quot;xxxxxx.FDT&quot;*</dt> 
<dd>Field Definition Table</dd> 
<dt>&quot;xxxxxx.FST&quot;*</dt> 
<dd>Field Select Table for Inverted file</dd> 
<dt>&quot;xxxxxx.FMT&quot;*</dt> 
<dd>Default data entry worksheet (where p is the page number). <p>Note that the data base name is truncated to 5 characters if necessary</p> </dd> 
<dt>&quot;xxxxxx.PFT&quot;*</dt> 
<dd>Default display format</dd> 
<dt>&quot;xxxxxx.MST&quot;</dt> 
<dd>Master file</dd> 
<dt>&quot;xxxxxx.XRF&quot;</dt> 
<dd>Crossreference file (Master file index)</dd> 
<dt>&quot;xxxxxx.CNT&quot;</dt> 
<dd>B*tree (search term dictionary) control file</dd> 
<dt>&quot;xxxxxx.N01&quot;</dt> 
<dd>B*tree Nodes (for terms up to 10 characters long)</dd> 
<dt>&quot;xxxxxx.L01&quot;</dt> 
<dd>B*tree Leafs (for terms up to 10 characters long)</dd> 
<dt>&quot;xxxxxx.N02&quot;</dt> 
<dd>B*tree Nodes (for terms longer than 10 characters)</dd> 
<dt>&quot;xxxxxx.L02&quot;</dt> 
<dd>B*tree Leafs (for terms longer than 10 characters)</dd> 
<dt>&quot;xxxxxx.IFP&quot;</dt> 
<dd>Inverted file postings</dd> 
<dt>&quot;xxxxxx.ANY&quot;*</dt> 
<dd>ANY file</dd>
</dl>
<p><i>Auxiliary files</i></p>
<dl> 
<dt>&quot;xxxxx.STW&quot;*</dt> 
<dd>Stopword file used during inverted file generation</dd> 
<dt>&quot;xxxxxx.LN1&quot;*</dt> 
<dd>Unsorted Link file (short terms)</dd> 
<dt>&quot;xxxxxx.LN2&quot;*</dt> 
<dd>Unsorted Link file (long terms)</dd> 
<dt>&quot;xxxxxx.LKl&quot;*</dt> 
<dd>Sorted Link file (short terms)</dd> 
<dt>&quot;xxxxxx.LK2&quot;*</dt> 
<dd>Sorted Link file (long terms)</dd> 
<dt>&quot;xxxxxx.BKP&quot;</dt> 
<dd>Master file backup</dd> 
<dt>&quot;xxxxxx.XHF&quot;</dt> 
<dd>Hit file index</dd> 
<dt>&quot;xxxxxx.HIT&quot;</dt> 
<dd>Hit file</dd> 
<dt>&quot;xxxxxx.SRT&quot;*</dt> 
<dd>Sort conversion table (see &quot;Uppercase conversion table (1SISUC.TAB)&quot; on page 227)</dd>
</dl>
<p><i>User files</i></p>
<dl> 
<dt>&quot;yyyyyy.FST&quot;*</dt> 
<dd>Field Select tables used for sorting</dd> 
<dt>&quot;yyyyyy.PFT&quot;*</dt> 
<dd>Additional display formats</dd> 
<dt>&quot;yyyyyy.FMT&quot;*</dt> 
<dd>Additional data entry worksheets</dd> 
<dt>&quot;yyyyyy.STW&quot;*</dt> 
<dd>Additional stopword files</dd> 
<dt>&quot;yyyyyy.SAV&quot;</dt> 
<dd>Save files created during retrieval</dd>
</dl>
<p>The name of user files is fully under user control. However, in order to avoid possible name conflicts it is advisable to establish some standard conventions to be followed by all CDS/ISIS users at a given site, such as for example to define &quot;yyyyyy&quot; as follows:</p>

<pre>  xxxyyy
</pre>
<p>where:</p>
<dl> 
<dt>&quot;xxx&quot;</dt> 
<dd>is a data base identifier (which could be the first three letters of the data base name if no two data bases names are allowed to begin with the same three letters)</dd> 
<dt>&quot;yyy&quot;</dt> 
<dd>a user chosen name.</dd>
</dl> <h2>Master file structure and record format</h2> <h3>A. Master file record format</h3>
<p>The Master record is a variable length record consisting of three sections: a fixed length leader; a directory; and the variable length data fields.</p>
<p><i>Leader format</i></p>
<p>The leader consists of the following 7 integers (fields marked with * are 31-bit signed integers):</p>
<dl> 
<dt>&quot;MFN&quot;*</dt> 
<dd>Master file number</dd> 
<dt>&quot;MFRL&quot;</dt> 
<dd>Record length (always an even number)</dd> 
<dt>&quot;MFBWB&quot;*</dt> 
<dd>Backward pointer - Block number</dd> 
<dt>&quot;MFBWP&quot;</dt> 
<dd>Backward pointer - Offset</dd> 
<dt>&quot;BASE&quot;</dt> 
<dd>Offset to variable fields (this is the combined length of the Leader and Directory part of the record, in bytes)</dd> 
<dt>&quot;NVF&quot;</dt> 
<dd>Number of fields in the record (i.e. number of directory entries)</dd> 
<dt>&quot;STATUS&quot;</dt> 
<dd>Logical deletion indicator (0=record active; 1=record marked for deletion)</dd>
</dl>
<p>&quot;MFBWB&quot; and &quot;MFBWP&quot; are initially set to 0 when the record is created. They are subsequently updated each time the record itself is updated (see below).</p>
<p><i>Directory format</i></p>
<p>The directory is a table indicating the record contents. There is one directory entry for each field present in, the record (i.e. the directory has exactly NVF entries). Each directory entry consists of 3 integers:</p>
<dl> 
<dt>&quot;TAG&quot;</dt> 
<dd>Field Tag</dd> 
<dt>&quot;POS&quot;</dt> 
<dd>Offset to first character position of field in the variable field section (the first field has &quot;POS=0&quot;)</dd> 
<dt>&quot;LEN&quot;</dt> 
<dd>Field length in bytes</dd>
</dl>
<p>The total directory length in bytes is therefore &quot;6*NVF&quot;; the &quot;BASE&quot; field in the leader is always: &quot;18+6*NVF&quot;.</p>
<p><i>Variable fields</i></p>
<p>This section contains the data fields (in the order indicated by the directory). Data fields are placed one after the other, with no separating characters.</p> <h3>B. Control record</h3>
<p>The first record in the Master file is a control record which the system maintains automatically. This is never accessible to the ISIS user. Its contents are as follows (fields marked with &quot;*&quot; are 31-bit signed integers):</p>
<dl> 
<dt>&quot;CTLMFN&quot;*</dt> 
<dd>always 0</dd> 
<dt>&quot;NXTMFN&quot;*</dt> 
<dd>MFN to be assigned to the next record created in the data base</dd> 
<dt>&quot;NXTMFB&quot;*</dt> 
<dd>Last block number allocated to the Master file (first block is 1)</dd> 
<dt>&quot;NXTMFP&quot;</dt> 
<dd>Offset to next available position in last block</dd> 
<dt>&quot;MFTYPE&quot;</dt> 
<dd>always 0 for user data base file (1 for system message files)</dd>
</dl>
<p>(the last four fields are used for statistics during backup/restore).</p> <h3>C. Master file block format</h3>
<p>The Master file records are stored consecutively, one after the other, each record occupying exactly &quot;MFRL&quot; bytes. The file is stored as physical blocks of 512 bytes. A record may begin at any word boundary between 0-498 (no record begins between 500-510) and may span over two or more blocks.</p>
<p>As the Master file is created and/or updated, the system maintains an index indicating the position of each record. The index is stored in the Crossreference file (&quot;.XRF&quot;)</p> <h3>D. Crossreference file</h3>
<p>The &quot;XRF&quot; file is organized as a table of pointers to the Master file. The first pointer corresponds to MFN 1, the second to MFN 2, etc.</p>
<p>Each pointer consists of two fields:</p>
<dl> 
<dt>&quot;RECCNT&quot;*</dt> 
 
<dt>&quot;MFCXX1&quot;*</dt> 
 
<dt>&quot;MFCXX2&quot;*</dt> 
 
<dt>&quot;MFCXX3&quot;*</dt> 
 
<dt>&quot;XRFMFB&quot;</dt> 
<dd>(21 bits) Block number of Master file block containing the record</dd> 
<dt>&quot;XRFMFP&quot;</dt> 
<dd>(11 bits) Offset in block of first character position of Master record (first block position is 0)</dd>
</dl>
<p>which are stored in a 31-bit signed integer (4 bytes) as follows:</p>

<pre>  pointer = XRFMFB * 2048 + XRFMFP
</pre>
<p>(giving therefore a maximum Master file size of 500 Megabytes).</p>
<p>Each block of the &quot;XRF&quot; file is 512 bytes and contains 127 pointers. The first field in each block (&quot;XRFPOS&quot;) is a 31-bit signed integer whose absolute value is the &quot;XRF&quot; block number. A negative &quot;XRFPOS&quot; indicates the last block.</p>
<p><i>Deleted</i> records are indicated as follows:</p>
<dl> 
<dt>&quot;XRFMFB &lt; 0&quot; and &quot;XRFMFP &gt; 0&quot;</dt> 
<dd>logically deleted record (in this case ABS(XRFMFB) is the correct block pointer and &quot;XRFMFP&quot; is the offset of the record, which can therefore still be retrieved)</dd> 
<dt>&quot;XRFMFB = -1&quot; and &quot;XRFMFP = 0&quot;</dt> 
<dd>physically deleted record</dd> 
<dt>&quot;XRFMFB = 0&quot; and &quot;XRFMFP = 0&quot;</dt> 
<dd>inexistent record (all records beyond the highest &quot;MFN&quot; assigned in the data base)</dd>
</dl> <h3>E. Master file updating technique</h3>
<p><i>Creation of new records</i></p>
<p>New records are always added at the end of the Master file, at the position indicated by the fields &quot;NXTMFB&quot;/&quot;NXTMFP&quot; in the Master file control record. The &quot;MFN&quot; to be assigned is also obtained from the field &quot;NXTMFN&quot; in the control record.</p>
<p>After adding the record, &quot;NXTMFN&quot; is increased by 1 and &quot;NXTMFB&quot;/&quot;NXTMFP&quot; are updated to point to the next available position. In addition a new pointer is created in the &quot;XRF&quot; file and the &quot;XRFMFP&quot; field corresponding to the record is increased by 1024 to indicate that this is a new record to be inverted (after the inversion of the record 1024 is subtracted from &quot;XRFMFP&quot;).</p>
<p><i>Update of existing records</i></p>
<p>Whenever you update a record (i.e., you call it in data entry and exit with option X from the editor) the system writes the record back to the Master file. Where it is written depends on the status of the record when it was initially read.</p>
<p>There was no inverted file update pending for the record</p>
<p>This condition is indicated by the following:</p>
<p>On &quot;XRF&quot; &quot;XRFMFP &lt; 512&quot; and</p>
<p>On &quot;MST&quot; &quot;MFBWB = 0&quot; and &quot;MFBWP = 0&quot;</p>
<p>In this case, the record is always rewritten at the end of the Master file (as if it were a new record) as indicated by &quot;NXTMFB&quot;/&quot;NXTMFP&quot; in the control record. In the new version of the record &quot;MFBWB&quot;/&quot;MFBWP&quot; are set to point to the old version of the record, while in the &quot;XRF&quot; file the pointer points to the new version. In addition 512 is added to &quot;XRFMFP&quot; to indicate that an inverted file update is pending. When the inverted file is updated, the old version of the record is used to determine the postings to be deleted and the new version is used to add the new postings. After the update of the Inverted file, 512 is subtracted from &quot;XRFMFP&quot;, and &quot;MFBWB&quot;/&quot;MFBWP&quot; are reset to 0.</p>
<p>An inverted file update was pending</p>
<p>This condition is indicated by the following:</p>
<p>On &quot;XRF&quot; &quot;XRFMFP &gt; 512&quot; and</p>
<p>On &quot;MST&quot; &quot;MFBWB &gt; 0&quot;</p>
<p>In this case &quot;MFBWB&quot;/&quot;MFBWP&quot; point to the version of the record which is currently reflected in the Inverted file. If possible, i.e. if the record length was not increased, the record is written back at its original location, otherwise it is written at the end of the file. In both cases, &quot;MFBWB&quot;/&quot;MFBWP&quot; are not changed.</p>
<p><i>Deletion of records</i></p>
<p>Record deletion is treated as an update, with the following additional markings:</p>
<p>On &quot;XRF&quot; &quot;XRFMFB&quot; is negative</p>
<p>On &quot;MST&quot; &quot;STATUS&quot; is set to 1</p> <h3>F. Master file reorganization</h3>
<p>As indicated above, as Master file records are updated the &quot;MST&quot; file grows in size and there will be lost space in the file which cannot be used. The reorganization facilities allow this space to be reclaimed by recompacting the file.</p>
<p>During the backup phase a Master file backup file is created (&quot;.BKP&quot;). The structure and format of this file is the same as the Master file (&quot;.MST&quot;), except that a Crossreference file is not required as all the records are adjacent. Records marked for deletion are not backed up. Because only the latest copy of each record is backed up, the system does not allow you to perform a backup whenever an Inverted file update is pending for one or more records.</p>
<p>During the restore phase the backup file is read sequentially and the program recreates the &quot;MST&quot; and &quot;XRF&quot; file. At this point alt records which were marked for logical deletion (before the backup) are now marked as physically deleted (by setting &quot;XRFMFB = -1&quot; and &quot;XRFMFP = 0&quot;. Deleted records are detected by checking holes in the &quot;MFN&quot; numbering.</p> <h2>Inverted file structure and record formats</h2> <h3>A. Introduction</h3>
<p>The CDS/ISIS Inverted file consists of six physical files, five of which contain the dictionary of searchable terms (organized as a B*tree) and the sixth contains the list of postings associated with each term. In order to optimize disk storage, two separate B*trees are maintained, one for terms of up to 10 characters (stored in files &quot;.N01&quot;/&quot;.L01&quot;) and one for terms longer than 10 characters, up to a maximum of 30 characters (stored in files &quot;.N02&quot;/&quot;.L02&quot;). The file &quot;CNT&quot; contains control fields for both B*trees. In each B*tree the file &quot;.N0x&quot; contains the nodes of the tree and the &quot;.L0x&quot; file contains the leafs. The leaf records point to the postings file &quot;.IFP&quot;.</p>
<p>The relationship between the various files is schematically represented in Figure 67.</p>
<p>The physical relationship between these six files is a pointer, which represents the relative address of the record being pointed to. A relative address is the ordinal record number of a record in a given file (i.e. the first record is record number 1, the second is record number 2, etc.). The file &quot;.CNT&quot; points to the file &quot;.N0x&quot;, &quot;.N0x&quot; points to &quot;.L0x&quot;, and &quot;.L0x&quot; points to &quot;.IFP&quot;. Because the &quot;.IFP&quot; is a packed file, the pointer from &quot;.L0x&quot; to &quot;.IFP&quot; has two components: the block number and the offset within the block, each expressed as an integer.</p> <h3>B. Format of &quot;.CNT&quot; file</h3>
<p>This file contain two 26-byte fixed length records (one for each B*tree) each containing 10 integers as follows (fields marked with * are 31-bit signed integers):</p>
<dl> 
<dt>&quot;IDTYPE&quot;</dt> 
<dd>B*tree type (1 for &quot;.N01&quot;/&quot;.L01&quot;, 2 for &quot;.N02&quot;/&quot;.L02&quot;)</dd> 
<dt>&quot;ORDN&quot;</dt> 
<dd>Nodes order (each &quot;.N0x&quot; record contains at most &quot;2*ORDN&quot; keys)</dd> 
<dt>&quot;ORDF&quot;</dt> 
<dd>Leafs order (each &quot;.L0x&quot; record contains at most &quot;2*ORDF&quot; keys)</dd> 
<dt>&quot;N&quot;</dt> 
<dd>Number of memory buffers allocated for nodes</dd> 
<dt>&quot;K&quot;</dt> 
<dd>Number of buffers allocated to lst level index (&quot;K &lt; N&quot;)</dd> 
<dt>&quot;LIV&quot;</dt> 
<dd>Current number of index levels</dd> 
<dt>&quot;POSRX&quot;*</dt> 
<dd>Pointer to Root record in &quot;.N0x&quot;</dd> 
<dt>&quot;NMAXPOS&quot;*</dt> 
<dd>Next available position in &quot;.N0x&quot; file</dd> 
<dt>&quot;FMAXPOS&quot;*</dt> 
<dd>Next available position in &quot;.L0x&quot; file</dd> 
<dt>&quot;ABNORMAL&quot;</dt> 
<dd>Formal B*tree normality indicator (0 if B*tree is abnormal, 1 if B*tree is normal). A B*tree is abnormal if the nodes file &quot;.N0x&quot; contains only the Root.</dd>
</dl>
<p>&quot;ORDN&quot;, &quot;ORDF&quot;, &quot;N&quot; and &quot;K&quot; are fixed for a given generated system. Currently these values are set as follows:</p>
<p>&quot;ORDN = 5&quot;; &quot;ORDF = 5&quot;; &quot;N = 15&quot;; &quot;K = 5&quot; for both B*trees</p>

<pre>                  +--------------+
                  | Root address |
                  +-------|------+
                          |                          .CNT file
                          |                      -------------
                          |                          .N0x file
              +-----------V--------+
              | Key1 Key2 ... Keyn |                   Root
              +---|-------------|--+
                  |             |
            +-----+             +------+
            |                          |
 +----------V----------+     +---------V----------+ 1st level
 | Key1  Key2 ... Keyn | ... | Key1 Key2 ... Keyn |   index
 +--|------------------+     +-----------------|--+
    |                                          :
    :                                  +-------+
    |                                  |
 +--V------------------+     +---------V----------+ last level
 | Key1  Key2 ... Keyn | ... | Key1 Key2 ... Keyn |   index
 +---------|-----------+     +---------|----------+
           |                           |
           |                           |         -------------
           |                           |             .L0x file
 +---------V-----------+     +---------V----------+
 | Key1  Key2 ... Keyn | ... | Key1 Key2 ... Keyn |
 +--|------------------+     +--------------------+
    |
    |                                            -------------
    |                                                .IPF file
 +--V----------------------------------+
 | P1  P2  P3 ..................... Pn |
 +-------------------------------------+
</pre>
<p><i>Figure 67: Inverted file structure</i></p>
<p>The other values are set as required when the B*trees are generated.</p> <h3>C. Format of &quot;.N0x&quot; files</h3>
<p>These files contain the indexes) of the dictionary of searchable terms (&quot;.N01&quot; for terms shorter than 11 characters and &quot;.N02&quot; for terms longer than 10 characters). The &quot;.N0x&quot; file records have the following format (fields marked with * are 31-bit signed integers):</p>
<dl> 
<dt>&quot;POS&quot;*</dt> 
<dd>an integer indicating the relative record number (1 for the first record, 2 for the second record, etc.)</dd> 
<dt>&quot;OCK&quot;</dt> 
<dd>an integer indicating the number of active keys in the record ( &quot;1 &lt;= OCK &lt;= 2*ORDN&quot; )</dd> 
<dt>&quot;IT&quot;</dt> 
<dd>an integer indicating the type of B*tree (1 for &quot;.N01&quot;, 2 for &quot;.N02&quot;)</dd> 
<dt>&quot;IDX&quot;</dt> 
<dd>an array of &quot;ORDN&quot; entries (&quot;OCK&quot; of which are active), each having the following format:</dd>
</dl> <dl> 
<dt>&quot;KEY&quot;</dt> 
<dd>a fixed length character string of length &quot;.LEx&quot; (&quot;LE1 =10&quot;, &quot;LE2 = 30&quot;)</dd> 
<dt>&quot;PUNT&quot;</dt> 
<dd>a pointer to the &quot;.N0x&quot; record (if &quot;PUNT &gt; 0&quot;) or &quot;.L0x&quot; record (if &quot;PUNT &lt; 0&quot;) whose &quot;IDX(1).KEY = KEY&quot;. &quot;PUNT = 0&quot; indicates an inactive entry. A positive &quot;PUNT&quot; indicates a branch to a hierarchically lower level index. The lowest level index (&quot;PUNT &lt; 0&quot;) points the leafs in the &quot;.L0x&quot; file.</dd>
</dl>  <h3>D. Format of &quot;.L0x&quot; files</h3>
<p>These files contain the full dictionary of searchable terms (&quot;.L01&quot; for terms shorter than 11 characters and &quot;.L02&quot; for terms longer than 10 characters). The &quot;.L0x&quot; file records have the following format (fields marked with &quot;*&quot; are 31-bit signed integers):</p>
<dl> 
<dt>&quot;POS&quot;*</dt> 
<dd>an integer indicating the relative record number (1 for the first record, 2 for the second record, etc.)</dd> 
<dt>&quot;OCK&quot;</dt> 
<dd>an integer indicating the number of active keys in the record (&quot;1 &lt; OCK &lt;= 2*ORDF&quot;)</dd> 
<dt>&quot;IT&quot;</dt> 
<dd>an integer indicating the type of B*tree (1 for &quot;.N01&quot;, 2 for &quot;.N02&quot;)</dd> 
<dt>&quot;PS&quot;*</dt> 
<dd>is the immediate successor of &quot;IDX[OCK].KEY&quot; in this record (this is used to speed up sequential access to the file)</dd> 
<dt>&quot;IDX&quot;</dt> 
<dd>an array of &quot;ORDN&quot; entries (&quot;OCK&quot; of which are active), each having the following format:</dd>
</dl> <dl> 
<dt>&quot;KEY&quot;</dt> 
<dd>a fixed length character string of length &quot;LEx&quot; (&quot;LE1=10&quot;, &quot;LE2=30&quot;)</dd> 
<dt>&quot;INFO&quot;</dt> 
<dd>a pointer to the &quot;.IFP&quot; record where the list of postings associated with &quot;KEY&quot; begins. This pointer consists of two 31-bit signed integers as follows:</dd>
</dl> <dl> 
<dt>&quot;INFO[1]&quot;*</dt> 
<dd>relative block number in &quot;.IFP&quot;</dd> 
<dt>&quot;INFO[2]&quot;*</dt> 
<dd>offset (word number relative to 0) to postings list</dd>
</dl>   <h3>E. Format of &quot;.IFP&quot; file</h3>
<p>This file contains the list of postings for each dictionary term. Each list of postings has the format indicated below. The file is structured in blocks of 512 characters, where (for an initially loaded and compacted file) the lists of postings for each term are adjacent, except as noted below.</p>
<p>The general format of each block is:</p>
<dl> 
<dt>&quot;IFPBLK&quot;</dt> 
<dd>a 31-bit signed integer indicating the Block number of this block (blocks are numbered from 1)</dd> 
<dt>&quot;IFPREC&quot;</dt> 
<dd>An array of 127 31-bit signed integers</dd>
</dl>
<p>&quot;IFPREC[1]&quot; and &quot;FPREC[2]&quot; of the first block are a pointer to the next available position in the &quot;.IFP&quot; file.</p>
<p>Pointers from &quot;.L0x&quot; to &quot;.IFP&quot; and pointers within &quot;.IFP&quot; consist of two 31-bit signed integers: the first integer is a block number, and the second integer is a word offset in &quot;IFPREC&quot; (e.g. the offset to the first word in &quot;IFPREC&quot; is 0). The list of postings associated with the first search term will therefore start at 1/0.</p>
<p>Each list of postings consists of a header (5 double-words) followed by the actual list of postings (8 bytes for each posting). The header has the following format (each field is a 31-bit signed integer):</p>
<dl> 
<dt>&quot;IFPNXTB&quot;*</dt> 
<dd>Pointer to next segment (Block number)</dd> 
<dt>&quot;IFPNXTP&quot;*</dt> 
<dd>Pointer to next segment (offset)</dd> 
<dt>&quot;IFPTOTP&quot;*</dt> 
<dd>Total number of postings (accurate only in first segment)</dd> 
<dt>&quot;IFPSEGP&quot;*</dt> 
<dd>Number of postings in this segment (&quot;IFPSEGP &lt;= IFPTOTP&quot;)</dd> 
<dt>&quot;IFPSEGC&quot;*</dt> 
<dd>Segment capacity (i.e. number of postings which can be stored in this segment)</dd>
</dl>
<p>Each posting is a 64-bit string partitioned as follows:</p>
<dl> 
<dt>&quot;PMFN&quot;</dt> 
<dd>(24 bits) Master file number</dd> 
<dt>&quot;PTAG&quot;</dt> 
<dd>(16 bits) Field identifier (assigned from the &quot;FST&quot;)</dd> 
<dt>&quot;POCC&quot;</dt> 
<dd>(8 bits) Occurrence number</dd> 
<dt>&quot;PCNT&quot;</dt> 
<dd>(16 bits) Term sequence number in field</dd>
</dl>
<p>Each field is stored in a strict left-to-right sequence with leading zeros added if necessary to adjust the corresponding bit string to the right (this allows comparisons of two postings as character strings).</p>
<p>The list of postings is stored in ascending &quot;PMFN&quot;/&quot;PTAG&quot;/&quot;POCC&quot;/&quot;PCNT&quot; sequence. When the inverted file is loaded sequentially (e.g. after a full inverted file generation with ISISINV), each list consists of one or more adjacent segments. If &quot;IFPTOT &lt;= 32768&quot; then: &quot;IFPNXTB/IFPNXTP = 0/0&quot; and &quot;IFPTOT = IFPSEGP = IFPSEGC&quot;.</p>
<p>As updates are performed, additional segments may be created whenever new postings must be added. In this case a new segment with capacity &quot;IFPTOTP&quot; is created and linked to other segments (through the pointer &quot;IFPNXTB&quot;/&quot;IFPNXTP&quot;) in such a way that the sequence &quot;PMFN&quot;/&quot;PTAG&quot;/&quot;POCC&quot;/&quot;PCNT&quot; is maintained. Whenever such a split occurs the postings of the segment where the new posting should have been inserted are equally distributed between this segment and the newly created segment. New segments are always written at the end of the file (which is maintained in &quot;IFPREC[1]&quot;/&quot;IFPREC[2]&quot; of the first &quot;.IFP&quot; block.</p>
<p>For example, assume that a new posting &quot;Px&quot; has to be inserted between &quot;P2&quot; and &quot;P3&quot; in the following list:</p>

<pre> +----------------------------+
 | 0 0 5 5 5 | P1 P2 P3 P4 P5 |
 +----------------------------+
</pre>
<p>after the split (and assuming that the next available position in &quot;.IFP&quot; is 3/4) the list of postings will consist of the following two segments:</p>

<pre> +----------------------------+
 | 3 4 5 3 5 | P2 P2 Px -- -- |
 +--|-------------------------+
    |
 +--V-------------------------+
 | 0 0 5 3 5 | P3 P4 P5 -- -- |
 +----------------------------+
</pre>
<p>In this situation, no new segment will be created until either segment becomes again full.</p>
<p>As mentioned above, the posting lists are normally stored one after the other. However, in order to facilitate access to the &quot;.IFP&quot; file the segments are stored in such a way that:</p>
<dl> 
<dt>1.</dt> 
<dd>the header and the first posting in each list (28 bytes) are never split between two blocks.</dd> 
<dt>2.</dt> 
<dd>a posting is never split between two blocks; if there is not enough room in the current block the whole posting is stored in the next block.</dd>
</dl> <h2>LICENCE</h2>
<p>UNESCO has developed and owns the intellectual property of the CDS/ISIS software (in whole or in part, including all files and documentation, from here on referred to as CDS/ISIS) for the storage and retrieval of information.</p>
<p>For complete text of licence visit &lt;http://www.unesco.org/isis/files/winisislicense.html&gt;.</p>
