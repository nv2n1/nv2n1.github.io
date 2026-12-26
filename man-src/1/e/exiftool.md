---

title: "exiftool(1)"
name: "exiftool"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exiftool/"
description: "exiftool – Read and write meta information in files"
---

<p>exiftool – Read and write meta information in files</p> <h2>SYNOPSIS</h2>
<h3>Reading</h3><p>exiftool [OPTIONS] [-TAG...] [--TAG...] FILE...</p><h3>Writing</h3><p>exiftool [OPTIONS] -TAG[+-^&lt;]=[VALUE]... FILE...</p><h3>Copying</h3><p>exiftool [OPTIONS] -tagsFromFile SRCFILE [-[DSTTAG&lt;]SRCTAG...] FILE...</p><h3>Other</h3><p>exiftool [ -ver | -list[w|f|r|wf|g[NUM]|d|x|geo] ]</p><p>For specific examples, see the EXAMPLES sections below.</p><p>This documentation is displayed if exiftool is run without an input FILE when one is expected.</p><h2>DESCRIPTION</h2>
<p>A command-line interface to Image::ExifTool, used for reading and writing meta information in a variety of file types. <i>FILE</i> is one or more source file names, directory names, or &quot;-&quot; for the standard input. Metadata is read from source files and printed in readable form to the console (or written to output text files with <b>-w</b>).</p>
<p>To write or delete metadata, tag values are assigned using -<i>TAG</i>=[<i>VALUE</i>], and/or the <b>-geotag</b>, <b>-csv=</b> or <b>-json=</b> options. To copy or move metadata, the <b>-tagsFromFile</b> feature is used. By default the original files are preserved with &quot;_original&quot; appended to their names -- be sure to verify that the new files are OK before erasing the originals. Once in write mode, exiftool will ignore any read-specific options.</p>
<p>Note: If <i>FILE</i> is a directory name then only supported file types in the directory are processed (in write mode only writable types are processed). However, files may be specified by name, or the <b>-ext</b> option may be used to force processing of files with any extension. Hidden files in the directory are also processed. Adding the <b>-r</b> option causes subdirectories to be processed recursively, but subdirectories with names beginning with &quot;.&quot; are skipped unless <b>-r.</b> is used.</p>
<p>Below is a list of file types and meta information formats currently supported by ExifTool (r = read, w = write, c = create):</p>

<pre>  File Types
  ------------+-------------+-------------+-------------+------------
  360   r/w   | DR4   r/w/c | JP2   r/w   | ODS   r     | RW2   r/w
  3FR   r     | DSF   r     | JPEG  r/w   | ODT   r     | RWL   r/w
  3G2   r/w   | DSS   r     | JSON  r     | OFR   r     | RWZ   r
  3GP   r/w   | DV    r     | JXL   r/w   | OGG   r     | RM    r
  7Z    r     | DVB   r/w   | K25   r     | OGV   r     | SEQ   r
  A     r     | DVR-MS r    | KDC   r     | ONP   r     | SKETCH r
  AA    r     | DYLIB r     | KEY   r     | OPUS  r     | SO    r
  AAC   r     | EIP   r     | KVAR  r     | ORF   r/w   | SR2   r/w
  AAE   r     | EPS   r/w   | LA    r     | ORI   r/w   | SRF   r
  AAX   r/w   | EPUB  r     | LFP   r     | OTF   r     | SRW   r/w
  ACR   r     | ERF   r/w   | LIF   r     | PAC   r     | SVG   r
  AFM   r     | EXE   r     | LNK   r     | PAGES r     | SWF   r
  AI    r/w   | EXIF  r/w/c | LRV   r/w   | PBM   r/w   | THM   r/w
  AIFF  r     | EXR   r     | M2TS  r     | PCAP  r     | TIFF  r/w
  APE   r     | EXV   r/w/c | M4A/V r/w   | PCAPNG r    | TNEF  r
  ARQ   r/w   | F4A/V r/w   | MACOS r     | PCD   r     | TORRENT r
  ARW   r/w   | FFF   r/w   | MAX   r     | PCX   r     | TTC   r
  ASF   r     | FITS  r     | MEF   r/w   | PDB   r     | TTF   r
  AVI   r     | FLA   r     | MIE   r/w/c | PDF   r/w   | TXT   r
  AVIF  r/w   | FLAC  r     | MIFF  r     | PEF   r/w   | URL   r
  AZW   r     | FLIF  r/w   | MKA   r     | PFA   r     | VCF   r
  BMP   r     | FLV   r     | MKS   r     | PFB   r     | VNT   r
  BPG   r     | FPF   r     | MKV   r     | PFM   r     | VRD   r/w/c
  BTF   r     | FPX   r     | MNG   r/w   | PGF   r     | VSD   r
  C2PA  r     | GIF   r/w   | MOBI  r     | PGM   r/w   | VSDX  r
  CHM   r     | GLV   r/w   | MODD  r     | PLIST r     | WAV   r
  COS   r     | GPR   r/w   | MOI   r     | PICT  r     | WDP   r/w
  CR2   r/w   | GZ    r     | MOS   r/w   | PMP   r     | WEBP  r/w
  CR3   r/w   | HDP   r/w   | MOV   r/w   | PNG   r/w   | WEBM  r
  CRM   r/w   | HDR   r     | MP3   r     | PPM   r/w   | WMA   r
  CRW   r/w   | HEIC  r/w   | MP4   r/w   | PPT   r     | WMV   r
  CS1   r/w   | HEIF  r/w   | MPC   r     | PPTX  r     | WOFF  r
  CSV   r     | HTML  r     | MPG   r     | PS    r/w   | WOFF2 r
  CUR   r     | ICC   r/w/c | MPO   r/w   | PSB   r/w   | WPG   r
  CZI   r     | ICO   r     | MQV   r/w   | PSD   r/w   | WTV   r
  DCM   r     | ICS   r     | MRC   r     | PSP   r     | WV    r
  DCP   r/w   | IDML  r     | MRW   r/w   | QTIF  r/w   | X3F   r/w
  DCR   r     | IIQ   r/w   | MXF   r     | R3D   r     | XCF   r
  DFONT r     | IND   r/w   | NEF   r/w   | RA    r     | XISF  r
  DIVX  r     | INSP  r/w   | NKA   r     | RAF   r/w   | XLS   r
  DJVU  r     | INSV  r     | NKSC  r/w   | RAM   r     | XLSX  r
  DLL   r     | INX   r     | NRW   r/w   | RAR   r     | XMP   r/w/c
  DNG   r/w   | ISO   r     | NUMBERS r   | RAW   r/w   | ZIP   r
  DOC   r     | ITC   r     | NXD   r     | RIFF  r     |
  DOCX  r     | J2C   r     | O     r     | RSRC  r     |
  DPX   r     | JNG   r/w   | ODP   r     | RTF   r     |
  Meta Information
  ----------------------+----------------------+---------------------
  EXIF           r/w/c  |  CIFF           r/w  |  Ricoh RMETA    r
  GPS            r/w/c  |  AFCP           r/w  |  Picture Info   r
  IPTC           r/w/c  |  Kodak Meta     r/w  |  Adobe APP14    r
  XMP            r/w/c  |  FotoStation    r/w  |  MPF            r
  MakerNotes     r/w/c  |  PhotoMechanic  r/w  |  Stim           r
  Photoshop IRB  r/w/c  |  JPEG 2000      r    |  DPX            r
  ICC Profile    r/w/c  |  DICOM          r    |  APE            r
  MIE            r/w/c  |  Flash          r    |  Vorbis         r
  JFIF           r/w/c  |  FlashPix       r    |  SPIFF          r
  Ducky APP12    r/w/c  |  QuickTime      r    |  DjVu           r
  PDF            r/w/c  |  Matroska       r    |  M2TS           r
  PNG            r/w/c  |  MXF            r    |  PE/COFF        r
  Canon VRD      r/w/c  |  PrintIM        r    |  AVCHD          r
  Nikon Capture  r/w/c  |  FLAC           r    |  ZIP            r
  GeoTIFF        r/w/c  |  ID3            r    |  (and more)
</pre> <h2>OPTIONS</h2>
<p>Case is not significant for any command-line option (including tag and group names), except for single-character options when the corresponding upper-case option exists. Many single-character options have equivalent long-name versions (shown in brackets), and some options have inverses which are invoked with a leading double-dash. Unrecognized options are interpreted as tag names (for this reason, multiple single-character options may NOT be combined into one argument). Contrary to standard practice, options may appear after source file names on the exiftool command line.</p> <h3>Option Overview</h3>
<p>Tag operations</p>

<pre>  -TAG or --TAG                    Extract or exclude specified tag
  -TAG[+-^]=[VALUE]                Write new value for tag
  -TAG[+-]&lt;=DATFILE                Write tag value from contents of file
  -[+]TAG[+-]&lt;SRCTAG               Copy tag value (see -tagsFromFile)
  -tagsFromFile SRCFILE            Copy tag values from file
  -x TAG      (-exclude)           Exclude specified tag
</pre>
<p>Input-output text formatting</p>

<pre>  -args       (-argFormat)         Format metadata as exiftool arguments
  -b          (-binary)            Output metadata in binary format
  -c FMT      (-coordFormat)       Set format for GPS coordinates
  -charset [[TYPE=]CHARSET]        Specify encoding for special characters
  -csv[[+]=CSVFILE]                Export/import tags in CSV format
  -csvDelim STR                    Set delimiter for CSV file
  -d FMT      (-dateFormat)        Set format for date/time values
  -D          (-decimal)           Show tag ID numbers in decimal
  -E,-ex,-ec  (-escape(HTML|XML|C))Escape tag values for HTML, XML or C
  -f          (-forcePrint)        Force printing of all specified tags
  -g[NUM...]  (-groupHeadings)     Organize output by tag group
  -G[NUM...]  (-groupNames)        Print group name for each tag
  -h          (-htmlFormat)        Use HTML formatting for output
  -H          (-hex)               Show tag ID numbers in hexadecimal
  -htmlDump[OFFSET]                Generate HTML-format binary dump
  -j[[+]=JSONFILE] (-json)         Export/import tags in JSON format
  -l          (-long)              Use long 2-line output format
  -L          (-latin)             Use Windows Latin1 encoding
  -lang [LANG]                     Set current language
  -listItem INDEX                  Extract specific item from a list
  -n          (--printConv)        No print conversion
  -p[-] STR   (-printFormat)       Print output in specified format
  -php                             Export tags as a PHP Array
  -plot                            Output tags as SVG plot file
  -s[NUM]     (-short)             Short output format (-s for tag names)
  -S          (-veryShort)         Very short output format
  -sep STR    (-separator)         Set separator string for list items
  -sort                            Sort output alphabetically
  -struct                          Enable output of structured information
  -t          (-tab)               Output in tab-delimited list format
  -T          (-table)             Output in tabular format
  -v[NUM]     (-verbose)           Print verbose messages
  -w[+|!] EXT (-textOut)           Write (or overwrite!) output text files
  -W[+|!] FMT (-tagOut)            Write output text file for each tag
  -Wext EXT   (-tagOutExt)         Write only specified file types with -W
  -X          (-xmlFormat)         Use RDF/XML output format
</pre>
<p>Processing control</p>

<pre>  -a          (-duplicates)        Allow duplicate tags to be extracted
  -e          (--composite)        Do not generate composite tags
  -ee[NUM]    (-extractEmbedded)   Extract information from embedded files
  -ext[+] EXT (-extension)         Process files with specified extension
  -F[OFFSET]  (-fixBase)           Fix the base for maker notes offsets
  -fast[NUM]                       Increase speed when extracting metadata
  -fileOrder[NUM] [-]TAG           Set file processing order
  -i DIR      (-ignore)            Ignore specified directory name
  -if[NUM] EXPR                    Conditionally process files
  -m          (-ignoreMinorErrors) Ignore minor errors and warnings
  -o OUTFILE  (-out)               Set output file or directory name
  -overwrite_original              Overwrite original by renaming tmp file
  -overwrite_original_in_place     Overwrite original by copying tmp file
  -P          (-preserve)          Preserve file modification date/time
  -password PASSWD                 Password for processing protected files
  -progress[NUM][:[TITLE]]         Show file progress count
  -q          (-quiet)             Quiet processing
  -r[.]       (-recurse)           Recursively process subdirectories
  -scanForXMP                      Brute force XMP scan
  -u          (-unknown)           Extract unknown tags
  -U          (-unknown2)          Extract unknown binary tags too
  -wm MODE    (-writeMode)         Set mode for writing/creating tags
  -z          (-zip)               Read/write compressed information
</pre>
<p>Other options</p>

<pre>  -@ ARGFILE                       Read command-line arguments from file
  -k          (-pause)             Pause before terminating
  -list[w|f|r|wf|g[NUM]|d|x|geo]   List various exiftool capabilities
  -ver                             Print exiftool version number
  --                               End of options
</pre>
<p>Special features</p>

<pre>  -diff FILE2                      Compare metadata with another file
  -geotag TRKFILE                  Geotag images from specified GPS log
  -globalTimeShift SHIFT           Shift all formatted date/time values
  -use MODULE                      Add features from plug-in module
</pre>
<p>Utilities</p>

<pre>  -delete_original[!]              Delete &quot;_original&quot; backups
  -restore_original                Restore from &quot;_original&quot; backups
</pre>
<p>Advanced options</p>

<pre>  -api [OPT[[^]=[VAL]]]            Set ExifTool API option
  -common_args                     Define common arguments
  -config CFGFILE                  Specify configuration file name
  -echo[NUM] TEXT                  Echo text to stdout or stderr
  -efile[NUM][!] TXTFILE           Save names of files with errors
  -execute[NUM]                    Execute multiple commands on one line
  -fileNUM ALTFILE                 Load tags from alternate file
  -list_dir                        List directories, not their contents
  -srcfile FMT                     Process a different source file
  -stay_open FLAG                  Keep reading -@ argfile even after EOF
  -userParam PARAM[[^]=[VAL]]      Set user parameter (API UserParam opt)
</pre> <h3>Option Details</h3>
<p><i>Tag operations</i></p>
<dl> 
<dt><b>-</b><i>TAG</i></dt> 
<dd>Extract information for the specified tag (eg. &quot;-CreateDate&quot;). Multiple tags may be specified in a single command. A tag name is the handle by which a piece of information is referenced. See Image::ExifTool::TagNames for documentation on available tag names. A tag name may include leading group names separated by colons (eg. &quot;-EXIF:CreateDate&quot;, or &quot;-Doc1:XMP:Creator&quot;), and each group name may be prefixed by a digit to specify family number (eg. &quot;-1IPTC:City&quot;). (Note that the API SavePath and SaveFormat options must be used for the family 5 and 6 groups respectively to be available.) Use the <b>-listg</b> option to list available group names by family. <p>A special tag name of &quot;All&quot; may be used to indicate all meta information (ie. <b>-All</b>). This is particularly useful when a group name is specified to extract all information in a group (but beware that unless the <b>-a</b> option is also used, some tags in the group may be suppressed by same-named tags in other groups). The wildcard characters &quot;?&quot; and &quot;*&quot; may be used in a tag name to match any single character and zero or more characters respectively. These may not be used in a group name, with the exception that a group name of &quot;*&quot; (or &quot;All&quot;) may be used to extract all instances of a tag (as if <b>-a</b> was used). Note that arguments containing wildcards must be quoted on the command line of most systems to prevent shell globbing.</p> <p>A &quot;#&quot; may be appended to the tag name to disable the print conversion on a per-tag basis (see the <b>-n</b> option). This may also be used when writing or copying tags.</p> <p>If no tags are specified, all available information is extracted (as if &quot;-All&quot; had been specified).</p> <p>Note: Descriptions, not tag names, are shown by default when extracting information. Use the <b>-s</b> option to see the tag names instead.</p> </dd> 
<dt><b>--</b><i>TAG</i></dt> 
<dd>Exclude specified tag from extracted information. Same as the <b>-x</b> option. Group names and wildcards are permitted as described above for <b>-</b><i>TAG</i>. Once excluded from the output, a tag may not be re-included by a subsequent option. Also note that this excludes the tag from being used in a &quot;-if&quot; condition. May be used following a <b>-tagsFromFile</b> option to exclude tags from being copied (when redirecting to another tag, it is the source tag that should be excluded), or to exclude groups from being deleted when deleting all information (eg. &quot;-all= --exif:all&quot; deletes all but EXIF information). But note that this will not exclude individual tags from a group delete (unless a family 2 group is specified, see note 4 below). Instead, individual tags may be recovered using the <b>-tagsFromFile</b> option (eg. &quot;-all= -tagsfromfile @ -artist&quot;). <p>To speed processing when reading XMP, exclusions in XMP groups also bypass processing of the corresponding XMP property and any contained properties. For example, &quot;--xmp-crs:all&quot; may speed processing significantly in cases where a large number of XMP-crs tags exist. To use this feature to bypass processing of a specific XMP property, the property name must be used instead of the ExifTool tag name (eg. &quot;--xmp-crs:dabs&quot;). Also, &quot;XMP-all&quot; may be used to to indicate any XMP namespace (eg. &quot;--xmp-all:dabs&quot;).</p> </dd> 
<dt><b>-</b><i>TAG</i>[+-^]<b>=</b>[<i>VALUE</i>]</dt> 
<dd>Write a new value for the specified tag (eg. &quot;-comment=wow&quot;), or delete the tag if no <i>VALUE</i> is given (eg. &quot;-comment=&quot;). &quot;+=&quot; and &quot;-=&quot; are used to add or remove existing entries from a list, or to shift date/time values (see Image::ExifTool::Shift.pl and notes 6 and 7 below for more details). &quot;+=&quot; may also be used to increment numerical values (or decrement if <i>VALUE</i> is negative), and &quot;-=&quot; may be used to conditionally delete or replace a tag (see &quot;WRITING EXAMPLES&quot; for examples). &quot;^=&quot; is used to write an empty string instead of deleting the tag when no <i>VALUE</i> is given, but otherwise it is equivalent to &quot;=&quot;. (Note that the caret must be quoted in the Windows CMD shell.) <p><i>TAG</i> may contain one or more leading family 0, 1, 2 or 7 group names, prefixed by optional family numbers, and separated colons. If no group name is specified, the tag is created in the preferred group, and updated in any other location where a same-named tag already exists. The preferred group in JPEG and TIFF-format images is the first group in the following list where <i>TAG</i> is valid: 1) EXIF, 2) IPTC, 3) XMP.</p> <p>The wildcards &quot;*&quot; and &quot;?&quot; may be used in tag names to assign the same value to multiple tags. When specified with wildcards, &quot;Unsafe&quot; tags are not written. A tag name of &quot;All&quot; is equivalent to &quot;*&quot; (except that it doesn't require quoting, while arguments with wildcards do on systems with shell globbing), and is often used when deleting all metadata (ie. &quot;-All=&quot;) or an entire group (eg. &quot;-XMP-dc:All=&quot;, see note 4 below). Note that not all groups are deletable, and that the JPEG APP14 &quot;Adobe&quot; group is not removed by default with &quot;-All=&quot; because it may affect the appearance of the image. However, color space information is removed, so the colors may be affected (but this may be avoided by copying back the tags defined by the ColorSpaceTags shortcut). Use the <b>-listd</b> option for a complete list of deletable groups, and see note 5 below regarding the &quot;APP&quot; groups. Also, within an image some groups may be contained within others, and these groups are removed if the containing group is deleted:</p>  <pre>  JPEG Image:
  - Deleting EXIF or IFD0 also deletes ExifIFD, GlobParamIFD,
    GPS, IFD1, InteropIFD, MakerNotes, PrintIM and SubIFD.
  - Deleting ExifIFD also deletes InteropIFD and MakerNotes.
  - Deleting Photoshop also deletes IPTC.
  TIFF Image:
  - Deleting EXIF only removes ExifIFD which also deletes
    InteropIFD and MakerNotes.
  MOV/MP4 Video:
  - Deleting ItemList also deletes Keys tags.
    </pre> <p>Notes:</p> <p>1) <b>Many tag values may be assigned in a single command</b>. If two assignments affect the same tag, the latter takes precedence (except for list-type tags, for which both values are written).</p> <p>2) In general, MakerNotes tags are considered &quot;Permanent&quot;, and may be edited but not created or deleted individually. This avoids many potential problems, including the inevitable compatibility problems with OEM software which may be very inflexible about the information it expects to find in the maker notes.</p> <p>3) Changes to PDF files by ExifTool are reversible (by deleting the update with &quot;-PDF-update:all=&quot;) because the original information is never actually deleted from the file. So ExifTool alone may not be used to securely edit metadata in PDF files.</p> <p>4) Specifying &quot;-GROUP:all=&quot; deletes the entire group as a block only if a single family 0 or 1 group is specified. Otherwise all deletable tags in the specified group(s) are removed individually, and in this case is it possible to exclude individual tags from a mass delete. For example, &quot;-time:all --Exif:Time:All&quot; removes all deletable Time tags except those in the EXIF. This difference also applies if family 2 is specified when deleting all groups. For example, &quot;-2all:all=&quot; deletes tags individually, while &quot;-all:all=&quot; deletes entire blocks.</p> <p>5) The &quot;APP&quot; group names (&quot;APP0&quot; through &quot;APP15&quot;) are used to delete JPEG application segments which are not associated with another deletable group. For example, specifying &quot;-APP14:All=&quot; will NOT delete the APP14 &quot;Adobe&quot; segment because this is accomplished with &quot;-Adobe:All&quot;. But note that these unnamed APP segments may not be excluded with &quot;--APPxx:all&quot; when deleting all information.</p> <p>6) When shifting a value, the shift is applied to the original value of the tag, overriding any other values previously assigned to the tag on the same command line. To shift a date/time value and copy it to another tag in the same operation, use the <b>-globalTimeShift</b> option.</p> <p>7) The &quot;+=&quot; operator may not be used to shift a List-type date/time tag (eg. XMP-dc:Date) because &quot;+=&quot; is used to add elements to the list. Instead, the <b>-globalTimeShift</b> option should be used.</p> <p>Special feature: Integer values may be specified in hexadecimal with a leading &quot;0x&quot;, and simple rational values may be specified as fractions.</p> </dd> 
<dt><b>-</b><i>TAG</i>&lt;=<i>DATFILE</i> or <b>-</b><i>TAG</i>&lt;=<i>FMT</i></dt> 
<dd>Set the value of a tag from the contents of file <i>DATFILE</i>. The file name may also be given by a <i>FMT</i> string where %d, %f and %e represent the directory, file name and extension of the original <i>FILE</i> (see the <b>-w</b> option for more details). Note that quotes are required around this argument to prevent shell redirection since it contains a &quot;&lt;&quot; symbol. If <i>DATFILE</i>/<i>FMT</i> is not provided, the effect is the same as &quot;-TAG=&quot;, and the tag is simply deleted. &quot;+&lt;=&quot; or &quot;-&lt;=&quot; may also be used to add or delete specific list entries, to conditionally delete/replace tags, or to shift date/time values.</dd> 
<dt><b>-tagsFromFile</b> <i>SRCFILE</i> or <i>FMT</i></dt> 
<dd>Copy tag values from <i>SRCFILE</i> to <i>FILE</i>. Tag names on the command line after this option specify the tags to be copied, or excluded from the copy. Wildcards are permitted in these tag names. If no tags are specified, then all possible tags (see note 1 below) from the source file are copied to same-named tags in the preferred location of the output file (the same as specifying &quot;-all&quot;). More than one <b>-tagsFromFile</b> option may be used to copy tags from multiple files. <p>By default, this option will update any existing and writable same-named tags in the output <i>FILE</i>, but will create new tags only in their preferred groups. This allows some information to be automatically transferred to the appropriate group when copying between images of different formats. However, if a group name is specified for a tag then the information is written only to this group (unless redirected to another group, see below). If &quot;All&quot; is used as a group name, then the specified tag(s) are written to the same family 1 group they had in the source file (ie. the same specific location, like ExifIFD or XMP-dc). For example, the common operation of copying all writable tags to the same specific locations in the output <i>FILE</i> is achieved by adding &quot;-all:all&quot;. A different family may be specified by adding a leading family number to the group name (eg. &quot;-0all:all&quot; preserves the same general location, like EXIF or XMP).</p> <p><i>SRCFILE</i> may be the same as <i>FILE</i> to move information around within a single file. In this case, &quot;@&quot; may be used to represent the source file (ie. &quot;-tagsFromFile @&quot;), permitting this feature to be used for batch processing multiple files. Specified tags are then copied from each file in turn as it is rewritten. For advanced batch use, the source file name may also be specified using a <i>FMT</i> string in which %d, %f and %e represent the directory, file name and extension of <i>FILE</i>. (eg. the current <i>FILE</i> would be represented by &quot;%d%f.%e&quot;, with the same effect as &quot;@&quot;). See the <b>-w</b> option for <i>FMT</i> string examples.</p> <p>A powerful redirection feature allows a destination tag to be specified for each copied tag. With this feature, information may be written to a tag with a different name or group. This is done using &quot;'-<i>DSTTAG</i>&lt;<i>SRCTAG</i>'&quot; or &quot;'-<i>SRCTAG</i>&gt;<i>DSTTAG</i>'&quot; on the command line after <b>-tagsFromFile</b>, and causes the value of <i>SRCTAG</i> to be copied from <i>SRCFILE</i> and written to <i>DSTTAG</i> in <i>FILE</i>. Has no effect unless <i>SRCTAG</i> exists in <i>SRCFILE</i>. Note that this argument must be quoted to prevent shell redirection, and there is no &quot;=&quot; sign as when assigning new values. Source and/or destination tags may be prefixed by a group name and/or suffixed by &quot;#&quot;. Wildcards are allowed in both the source and destination tag names. A destination group and/or tag name of &quot;All&quot; or &quot;*&quot; writes to the same family 1 group and/or tag name as the source (but the family may be specified by adding a leading number to the group name, eg. &quot;0All&quot; writes to the same family 0 group as the source). If no destination group is specified, the information is written to the preferred group. Whitespace around the &quot;&gt;&quot; or &quot;&lt;&quot; is ignored. As a convenience, &quot;-tagsFromFile @&quot; is assumed for any redirected tags which are specified without a prior <b>-tagsFromFile</b> option. Copied tags may also be added or deleted from a list, or conditionally deleted/replaced with arguments of the form &quot;'-<i>SRCTAG</i>+&lt;<i>DSTTAG</i>'&quot; or &quot;'-<i>SRCTAG</i>-&lt;<i>DSTTAG</i>'&quot; (but see Note 5 below).</p> <p>An extension of the redirection feature allows strings involving tag names to be used on the right hand side of the &quot;&lt;&quot; symbol with the syntax &quot;'-<i>DSTTAG</i>&lt;<i>STR</i>'&quot;, where tag names in <i>STR</i> are prefixed with a &quot;$&quot; symbol. See the <b>-p</b> option and the &quot;Advanced formatting feature&quot; section for more details about this syntax. Strings starting with a &quot;=&quot; sign must insert a single space after the &quot;&lt;&quot; to avoid confusion with the &quot;&lt;=&quot; operator which sets the tag value from the contents of a file. A single space at the start of the string is removed if it exists, but all other whitespace in the string is preserved. See note 8 below about using the redirection feature with list-type tags, shortcuts or when using wildcards in tag names.</p> <p>See &quot;COPYING EXAMPLES&quot; for examples using <b>-tagsFromFile</b>.</p> <p>Notes:</p> <p>1) Some tags (generally tags which may affect the appearance of the image) are considered &quot;Unsafe&quot; to write, and are only copied if specified explicitly (ie. no wildcards). See the tag name documentation for more details about &quot;Unsafe&quot; tags.</p> <p>2) Be aware of the difference between excluding a tag from being copied (--<i>TAG</i>), and deleting a tag (-<i>TAG</i>=). Excluding a tag prevents it from being copied to the destination image, but deleting will remove a pre-existing tag from the image.</p> <p>3) The maker note information is copied as a block, so it isn't affected like other information by subsequent tag assignments on the command line, and individual makernote tags may not be excluded from a block copy. Also, since the PreviewImage referenced from the maker notes may be rather large, it is not copied, and must be transferred separately if desired.</p> <p>4) The order of operations is to copy all specified tags at the point of the <b>-tagsFromFile</b> option in the command line. Any tag assignment to the right of the <b>-tagsFromFile</b> option is made after all tags are copied. For example, new tag values are set in the order One, Two, Three then Four with this command:</p>  <pre>    exiftool -One=1 -tagsFromFile s.jpg -Two -Four=4 -Three d.jpg
    </pre> <p>This is significant in the case where an overlap exists between the copied and assigned tags because later operations may override earlier ones.</p> <p>5) The normal behaviour of copied tags differs from that of assigned tags for list-type tags and conditional replacements because each copy operation on a tag overrides any previous operations. While this avoids duplicate list items when copying groups of tags from a file containing redundant information, it also prevents values of different tags from being copied into the same list when this is the intent. To accumulate values from different operations into the same list, add a &quot;+&quot; after the initial &quot;-&quot; of the argument or use the <b>-addTagsFromFile</b> option. For example:</p>  <pre>    exiftool -tagsfromfile @ '-subject&lt;make' '-+subject&lt;model' ...
    </pre> <p>or</p>  <pre>    exiftool -addtagsfromfile @ '-subject&lt;make' '-subject&lt;model' ...
    </pre> <p>Similarly, &quot;-+DSTTAG&quot; or <b>-addTagsFromFile</b> must be used when conditionally replacing a tag to prevent overriding earlier conditions.</p> <p>Other than these differences, the <b>-tagsFromFile</b> and <b>-addTagsFromFile</b> options are equivalent.</p> <p>6) The <b>-a</b> option (allow duplicate tags) is always in effect when copying tags from <i>SRCFILE</i>, but the highest priority tag is always copied last so it takes precedence.</p> <p>7) Structured tags are copied by default when copying tags. See the <b>-struct</b> option for details.</p> <p>8) With the redirection feature, copying a tag directly (ie. &quot;'-<i>DSTTAG</i>&lt;<i>SRCTAG</i>'&quot;) is not the same as interpolating its value inside a string (ie. &quot;'-<i>DSTTAG</i>&lt;$<i>SRCTAG</i>'&quot;) for source tags which are list-type tags, shortcut tags, or tag names containing wildcards. When copying directly, the values of each matching source tag are copied individually to the destination tag (as if they were separate assignments). However, when interpolated inside a string, list items and the values of shortcut tags are concatenated (with a separator set by the <b>-sep</b> option), and wildcards are not allowed. Another difference is that a minor warning is generated if a tag doesn't exist when interpolating its value in a string (with &quot;$&quot;), but isn't when copying the tag directly.</p> <p>Finally, the behaviour is different when a destination tag or group of &quot;All&quot; is used. When copying directly, a destination group and/or tag name of &quot;All&quot; writes to the same family 1 group and/or tag name as the source. But when interpolated in a string, the identity of the source tags are lost and the value is written to all possible groups/tags. For example, the string form must be used in the following command since the intent is to set the value of all existing date/time tags from &quot;CreateDate&quot;:</p>  <pre>    exiftool '-time:all&lt;$createdate' -wm w FILE
    </pre> </dd> 
<dt><b>-x</b> <i>TAG</i> (<b>-exclude</b>)</dt> 
<dd>Exclude the specified tag. There may be multiple <b>-x</b> options. This has the same effect as --<i>TAG</i> on the command line. See the --<i>TAG</i> documentation above for a complete description.</dd>
</dl>
<p><i>Input-output text formatting</i></p>
<p>Note that trailing spaces are removed from extracted values for most output text formats. The exceptions are <b>-b</b>, <b>-csv</b>, <b>-j</b> and <b>-X</b>.</p>
<dl> 
<dt><b>-args</b> (<b>-argFormat</b>)</dt> 
<dd>Output information in the form of exiftool arguments, suitable for use with the <b>-@</b> option when writing. May be combined with the <b>-G</b> option to include group names. This feature may be used to effectively copy tags between images, but allows the metadata to be altered by editing the intermediate file (&quot;out.args&quot; in this example):  <pre>    exiftool -args -G1 --filename --directory src.jpg &gt; out.args
    exiftool -@ out.args -sep ', ' dst.jpg
    </pre> <p>Note: Be careful when copying information with this technique since it is easy to write tags which are normally considered &quot;Unsafe&quot;. For instance, the FileName and Directory tags are excluded in the example above to avoid renaming and moving the destination file. Also note that the second command above will produce warning messages for any tags which are not writable.</p> <p>As well, the <b>-sep</b> option should be used as in the second command above to maintain separate list items when writing metadata back to image files, and the <b>-struct</b> option may be used when extracting to preserve structured XMP information.</p> </dd> 
<dt><b>-b</b>, <b>--b</b> (<b>-binary</b>, <b>--binary</b>)</dt> 
<dd>Output requested metadata in binary format without tag names or descriptions (<b>-b</b> or <b>-binary</b>). This option is mainly used for extracting embedded images or other binary data, but it may also be useful for some text strings since control characters (such as newlines) are not replaced by '.' as they are in the default output. By default, list items are separated by a newline when extracted with the <b>-b</b> option and no terminator is added after each tag value, but the list separator may be changed with a <b>-sep</b> option and a terminator may be set by adding a second <b>-sep</b> option (see the <b>-sep</b> option for details). May be combined with <b>-j</b>, <b>-php</b> or <b>-X</b> to extract binary data in JSON, PHP or XML format, but note that &quot;Unsafe&quot; tags are not extracted as binary unless they are specified explicitly or the API RequestAll option is set to 3 or higher. <p>With a leading double dash (<b>--b</b> or <b>--binary</b>), tags which contain binary data are suppressed in the output when reading.</p> </dd> 
<dt><b>-c</b> <i>FMT</i> (<b>-coordFormat</b>)</dt> 
<dd>Set the print format for GPS coordinates. <i>FMT</i> uses the same syntax as a &quot;printf&quot; format string. The specifiers correspond to degrees, minutes and seconds in that order, but minutes and seconds are optional. For example, the following table gives the output for the same coordinate using various formats:  <pre>            FMT                  Output
    -------------------    ------------------
    &quot;%d deg %d' %.2f&quot;\&quot;    54 deg 59' 22.80&quot;  (default for reading)
    &quot;%d %d %.8f&quot;           54 59 22.80000000  (default for copying)
    &quot;%d deg %.4f min&quot;      54 deg 59.3800 min
    &quot;%.6f degrees&quot;         54.989667 degrees
    </pre> <p>Notes:</p> <p>1) To avoid loss of precision, the default coordinate format is different when copying tags using the <b>-tagsFromFile</b> option.</p> <p>2) If the hemisphere is known, a reference direction (N, S, E or W) is appended to each printed coordinate, but adding a &quot;+&quot; or &quot;-&quot; to the format specifier (eg. &quot;%+.6f&quot; or &quot;%-.6f&quot;) prints a signed coordinate instead. (&quot;+&quot; adds a leading &quot;+&quot; for positive coordinates, but &quot;-&quot; does not.)</p> <p>3) This print formatting may be disabled with the <b>-n</b> option to extract coordinates as signed decimal degrees.</p> </dd> 
<dt><b>-charset</b> [[<i>TYPE</i>=]<i>CHARSET</i>]</dt> 
<dd>If <i>TYPE</i> is &quot;ExifTool&quot; or not specified, this option sets the ExifTool character encoding for output tag values when reading and input values when writing, with a default of &quot;UTF8&quot;. If no <i>CHARSET</i> is given, a list of available character sets is returned. Valid <i>CHARSET</i> values are:  <pre>    CHARSET     Alias(es)        Description
    ----------  ---------------  ----------------------------------
    UTF8        cp65001, UTF-8   UTF-8 characters (default)
    Latin       cp1252, Latin1   Windows Latin1 (West European)
    Latin2      cp1250           Windows Latin2 (Central European)
    Cyrillic    cp1251, Russian  Windows Cyrillic
    Greek       cp1253           Windows Greek
    Turkish     cp1254           Windows Turkish
    Hebrew      cp1255           Windows Hebrew
    Arabic      cp1256           Windows Arabic
    Baltic      cp1257           Windows Baltic
    Vietnam     cp1258           Windows Vietnamese
    Thai        cp874            Windows Thai
    DOSLatinUS  cp437            DOS Latin US
    DOSLatin1   cp850            DOS Latin1
    DOSCyrillic cp866            DOS Cyrillic
    MacRoman    cp10000, Roman   Macintosh Roman
    MacLatin2   cp10029          Macintosh Latin2 (Central Europe)
    MacCyrillic cp10007          Macintosh Cyrillic
    MacGreek    cp10006          Macintosh Greek
    MacTurkish  cp10081          Macintosh Turkish
    MacRomanian cp10010          Macintosh Romanian
    MacIceland  cp10079          Macintosh Icelandic
    MacCroatian cp10082          Macintosh Croatian
    </pre> <p><i>TYPE</i> may be &quot;FileName&quot; to specify the encoding of file names on the command line (ie. <i>FILE</i> arguments). In Windows, this triggers use of wide-character i/o routines, thus providing support for Unicode file names. See the &quot;WINDOWS UNICODE FILE NAMES&quot; section below for details.</p> <p>Other values of <i>TYPE</i> listed below are used to specify the internal encoding of various meta information formats.</p>  <pre>    TYPE       Description                                  Default
    ---------  -------------------------------------------  -------
    EXIF       Internal encoding of EXIF &quot;ASCII&quot; strings    (none)
    ID3        Internal encoding of ID3v1 information       Latin
    IPTC       Internal IPTC encoding to assume when        Latin
                IPTC:CodedCharacterSet is not defined
    Photoshop  Internal encoding of Photoshop IRB strings   Latin
    QuickTime  Internal encoding of QuickTime strings       MacRoman
    RIFF       Internal encoding of RIFF strings            0
    </pre> <p>See &lt;https://exiftool.org/faq.html#Q10&gt; for more information about coded character sets, and the Image::ExifTool Options for more details about the <b>-charset</b> settings.</p> </dd> 
<dt><b>-csv</b>[[+]=<i>CSVFILE</i>]</dt> 
<dd>Export information in CSV format, or import information if <i>CSVFILE</i> is specified. When importing, the CSV file must be in exactly the same format as the exported file. The first row of the <i>CSVFILE</i> must be the ExifTool tag names (with optional group names) for each column of the file, and values must be separated by commas. A special &quot;SourceFile&quot; column specifies the files associated with each row of information (and a SourceFile of &quot;*&quot; may be used to define default tags to be imported for all files, which are then combined with any tags specified for the specific SourceFile processed). To be clear, the imported CSV file acts as a lookup table to obtain the tags for import based on the files/directories and tags specified on the command line. The <b>-csvDelim</b> option may be used to change the input/output field delimiter if something other than a comma is required. <p>The following examples demonstrate basic use of the <b>-csv</b> option:</p>  <pre>    # generate CSV file with common tags from all images in a directory
    exiftool -common -csv dir &gt; out.csv
    # update metadata for all images in a directory from CSV file
    exiftool -csv=a.csv dir
    </pre> <p>When importing, empty values are ignored unless the <b>-f</b> option is used and the API MissingTagValue is set to an empty string (in which case the tag is deleted). Also, FileName and Directory columns are ignored if they exist (ie. ExifTool will not attempt to write these tags with a CSV import), but all other columns are imported. To force a tag to be deleted, use the <b>-f</b> option and set the value to &quot;-&quot; in the CSV file (or to the MissingTagValue if this API option was used). Multiple databases may be imported in a single command.</p> <p>Specific tags may be imported from the CSV database by adding <b>-</b><i>TAG</i> options to the command after <b>-csv=</b><i>CSVFILE</i>, or excluded with <b>--</b><i>TAG</i>, with exclusions taking priority. Group names and wildcards in tag names are allowed, but the group name must match exactly the group in the CSV file (eg. a &quot;XMP-dc:Subject&quot; column in the CSV file won't match &quot;-XMP:Subject&quot; on the command line. Also, tags from the CSV may be redirected and written to different tags in the target file with support for advanced-formatting expressions using the same syntax as the <b>-tagsFromFile</b> feature. If no tags are specified, then all tags except FileName, Directory and excluded tags are imported (in the same order as the database entries).</p> <p>When exporting a CSV file, the <b>-g</b> or <b>-G</b> option adds group names to the tag headings. If the <b>-a</b> option is used to allow duplicate tag names, the duplicate tags are only included in the CSV output if the column headings are unique. Adding the <b>-G4</b> option ensures a unique column heading for each tag. The <b>-b</b> option may be added to output binary data, encoded in base64 if necessary (indicated by ASCII &quot;base64:&quot; as the first 7 bytes of the value). Values may also be encoded in base64 if the <b>-charset</b> option is used and the value contains invalid characters.</p> <p>When exporting specific tags, the CSV columns are arranged in the same order as the specified tags provided the column headings exactly match the specified tag names, otherwise the columns are sorted in alphabetical order.</p> <p>When importing from a CSV file, only files specified on the command line are processed. Any extra entries in the CSV file are ignored.</p> <p>List-type tags are stored as simple strings in a CSV file, but the <b>-sep</b> option may be used to split them back into separate items when importing.</p> <p>Special feature: <b>-csv</b>+=<i>CSVFILE</i> may be used to add items to existing lists in the file. This affects only list-type tags. Also applies to the <b>-j</b> option.</p> <p>Note that this and the <b>-plot</b> options are fundamentally different than all other output format options because they require information from all input files to be buffered in memory before the output is written. This may result in excessive memory usage when processing a very large number of files with a single command. Also, when used with <b>-csv</b>, the <b>-w</b> option changes to specify a complete file name with no filename formatting codes or append mode allowed, and <b>-W</b> may not be used. When processing a large number of files, it is recommended to either use the JSON (<b>-j</b>) or XML (<b>-X</b>) output format, or use <b>-p</b> to generate a fixed-column CSV file instead of using the <b>-csv</b> option.</p> </dd> 
<dt><b>-csvDelim</b> <i>STR</i></dt> 
<dd>Set the delimiter for separating CSV entries for CSV file input/output via the <b>-csv</b> option. <i>STR</i> may contain &quot;\t&quot;, &quot;\n&quot;, &quot;\r&quot; and &quot;\\&quot; to represent TAB, LF, CR and '\' respectively. A double quote is not allowed in the delimiter. Default is ','.</dd> 
<dt><b>-d</b> <i>FMT</i> (<b>-dateFormat</b>)</dt> 
<dd>Set the format for date/time tag values. The <i>FMT</i> string may contain formatting codes beginning with a percent character (&quot;%&quot;) to represent the various components of a date/time value. ExifTool implements 3 format codes internally (see below), but other format codes are system dependent -- consult the &quot;strftime&quot; man page on your system for details. The default format is equivalent to &quot;%Y:%m:%d %H:%M:%S&quot;. This option has no effect on date-only or time-only tags. Requires POSIX::strptime or Time::Piece for the inversion conversion when writing. Only one <b>-d</b> option may be used per command. <p>Additional format codes implemented internally by ExifTool:</p> <p>1) %z represents the time zone in &quot;+/-HHMM&quot; format. Adding a colon (ie. %:z) adds a colon separator (eg. &quot;-05:00&quot;). If the date/time value doesn't contain a time zone then %z gives the system time zone for the specified date/time value.</p> <p>2) %f represents fractional seconds, and supports an optional width to specify the number of digits after the decimal point (eg. %3f would give something like &quot;.437&quot;). Adding a minus sign drops the decimal point (eg. &quot;%-3f&quot; would give &quot;437&quot;).</p> <p>3) %s represents the number of seconds since 00:00 UTC Jan 1, 1970, taking into account the specified time zone (or system time zone if not specified).</p> </dd> 
<dt><b>-D</b> (<b>-decimal</b>)</dt> 
<dd>Show tag ID number in decimal when extracting information.</dd> 
<dt><b>-E</b>, <b>-ex</b>, <b>-ec</b> (<b>-escapeHTML</b>, <b>-escapeXML</b>, <b>-escapeC</b>)</dt> 
<dd>Escape characters in output tag values for HTML (<b>-E</b>), XML (<b>-ex</b>) or C (<b>-ec</b>). For HTML, all characters with Unicode code points above U+007F are escaped as well as the following 5 characters: &amp; (&amp;amp;) ' (&amp;#39;) &quot; (&amp;quot;) &gt; (&amp;gt;) and &lt; (&amp;lt;). For XML, only these 5 characters are escaped. The <b>-E</b> option is implied with <b>-h</b>, <b>-ex</b> is implied with <b>-X</b>, <b>-ec</b> is implied with <b>-json</b>, and none of these options apply to the <b>-csv</b> output. For C, all control characters and the backslash are escaped. The inverse conversion is applied when writing tags.</dd> 
<dt><b>-f</b> (<b>-forcePrint</b>)</dt> 
<dd>Force printing of tags even if they don't exist. This option applies to tags specified on the command line, or with the <b>-p</b>, <b>-if</b> (unless the API UndefTags option is set), <b>-fileNUM</b> or <b>-tagsFromFile</b> options. When <b>-f</b> is used, the value of any missing tag is set to a dash (&quot;-&quot;) by default, but this may be configured via the API MissingTagValue option. <b>-f</b> is also used to add a 'flags' attribute to the <b>-listx</b> output, or to allow tags to be deleted when writing with the <b>-csv</b>=<i>CSVFILE</i> feature.</dd> 
<dt><b>-g</b>[<i>NUM</i>][:<i>NUM</i>...] (<b>-groupHeadings</b>)</dt> 
<dd>Organize output by tag group. <i>NUM</i> specifies a group family number, and may be 0 (general location), 1 (specific location), 2 (category), 3 (document number), 4 (instance number), 5 (metadata path), 6 (EXIF/TIFF format), 7 (tag ID) or 8 (file number). <b>-g0</b> is assumed if a family number is not specified. May be combined with other options to add group names to the output. Multiple families may be specified by separating them with colons. By default the resulting group name is simplified by removing any leading &quot;Main:&quot; and collapsing adjacent identical group names, but this can be avoided by placing a colon before the first family number (eg. <b>-g:3:1</b>). Use the <b>-listg</b> option to list group names for a specified family. The API SavePath and SaveFormat options are automatically enabled if the respective family 5 or 6 group names are requested. See the API GetGroup documentation for more information.</dd> 
<dt><b>-G</b>[<i>NUM</i>][:<i>NUM</i>...] (<b>-groupNames</b>)</dt> 
<dd>Same as <b>-g</b> but print group name for each tag. <b>-G0</b> is assumed if <i>NUM</i> is not specified. May be combined with a number of other options to add group names to the output. Note that <i>NUM</i> may be added wherever <b>-G</b> is mentioned in the documentation. See the <b>-g</b> option above for details.</dd> 
<dt><b>-h</b> (<b>-htmlFormat</b>)</dt> 
<dd>Use HTML table formatting for output. Implies the <b>-E</b> option. The formatting options <b>-D</b>, <b>-H</b>, <b>-g</b>, <b>-G</b>, <b>-l</b> and <b>-s</b> may be used in combination with <b>-h</b> to influence the HTML format.</dd> 
<dt><b>-H</b> (<b>-hex</b>)</dt> 
<dd>Show tag ID number in hexadecimal when extracting information.</dd> 
<dt><b>-htmlDump</b>[<i>OFFSET</i>]</dt> 
<dd>Generate a dynamic web page containing a hex dump of the EXIF information. This can be a very powerful tool for low-level analysis of EXIF information. The <b>-htmlDump</b> option is also invoked if the <b>-v</b> and <b>-h</b> options are used together. The verbose level controls the maximum length of the blocks dumped. An <i>OFFSET</i> may be given to specify the base for displayed offsets. If not provided, the EXIF/TIFF base offset is used. Use <b>-htmlDump0</b> for absolute offsets. Currently only EXIF/TIFF and JPEG information is dumped, but the -u option can be used to give a raw hex dump of other file formats.</dd> 
<dt><b>-j</b>[[+]=<i>JSONFILE</i>] (<b>-json</b>)</dt> 
<dd>Use JSON (JavaScript Object Notation) formatting for console output, or import JSON file if <i>JSONFILE</i> is specified. This option may be combined with <b>-g</b> to organize the output into objects by group, or <b>-G</b> to add group names to each tag. List-type tags with multiple items are output as JSON arrays unless <b>-sep</b> is used. By default XMP structures are flattened into individual tags in the JSON output, but the original structure may be preserved with the <b>-struct</b> option (this also causes all list-type XMP tags to be output as JSON arrays, otherwise single-item lists would be output as simple strings). The <b>-a</b> option is implied when <b>-json</b> is used, but entries with identical JSON names are suppressed in the output. (<b>-G4</b> may be used to ensure that all tags have unique JSON names.) <p>Adding the <b>-D</b> or <b>-H</b> option changes tag values to JSON objects with &quot;val&quot; and &quot;id&quot; fields. Adding <b>-l</b> adds a &quot;desc&quot; field, and a &quot;num&quot; field if the numerical value is different from the converted &quot;val&quot;, and &quot;fmt&quot; and &quot;hex&quot; fields for EXIF metadata if the API SaveFormat and SaveBin options are set respectively. The length of the &quot;hex&quot; output is limited by the API LimitLongValues setting. Setting the SaveBin option also causes the original values of Rational tags to be returned in string form as an extra &quot;rat&quot; field. The <b>-b</b> option may be added to output binary data, encoded in base64 if necessary (indicated by ASCII &quot;base64:&quot; as the first 7 bytes of the value), and <b>-t</b> may be added to include tag table information (see <b>-t</b> for details). The JSON output is UTF-8 regardless of any <b>-L</b> or <b>-charset</b> option setting, but the UTF-8 validation is disabled if a character set other than UTF-8 is specified.</p> <p>Note that ExifTool quotes JSON values only if they don't look like numbers (regardless of the original storage format or the relevant metadata specification). This may be a problem when reading the JSON via a strongly typed language. However, the API StructFormat option may be set to &quot;JSONQ&quot; to force quoting of numbers. As well, the <b>-sep</b> option may be used to convert arrays into strings. For example:</p>  <pre>    exiftool -j -api structformat=jsonq -sep &quot;, &quot; ...
    </pre> <p>If <i>JSONFILE</i> is specified, the JSON file is imported and the tag definitions from the JSON are used to set tag values on a per-file basis for each file specified on the command line. A special &quot;SourceFile&quot; entry in each JSON object associates the information with a specific target file. An object with a missing SourceFile or a SourceFile of &quot;*&quot; defines default tags for all target files which are combined with any tags specified for the specific SourceFile processed. The imported JSON file must have the same format as the exported JSON files with the exception that options exporting JSON objects instead of simple values are not compatible with the import file format (ie. export with <b>-D</b>, <b>-H</b>, <b>-l</b>, or <b>-T</b> is not compatible, and use <b>-G</b> instead of <b>-g</b>). Additionally, tag names in the input JSON file may be suffixed with a &quot;#&quot; to disable print conversion.</p> <p>Specific tags may be imported from the JSON database by adding <b>-</b><i>TAG</i> options to the command after <b>-j=</b><i>JSONFILE</i>, or excluded with <b>--</b><i>TAG</i>, with exclusions taking priority. Group names and wildcards in tag names are allowed, but the group name must match exactly the group in the JSON file (eg. a &quot;XMP-dc:Subject&quot; entry in the JSON file won't match &quot;-XMP:Subject&quot; on the command line. Also, tags from JSON may be redirected and written to different tags in the target file with support for advanced-formatting expressions using the same syntax as the <b>-tagsFromFile</b> feature. If no tags are specified, then all tags except FileName, Directory and excluded tags are imported (in the same order as the database entries).</p> <p>Unlike CSV import, empty values are not ignored, and will cause an empty value to be written if supported by the specific metadata type. Tags are deleted by using the <b>-f</b> option and setting the tag value to &quot;-&quot; (or to the MissingTagValue setting if this API option was used). Importing with <b>-j</b>+=<i>JSONFILE</i> causes new values to be added to existing lists in the target file.</p> </dd> 
<dt><b>-l</b> (<b>-long</b>)</dt> 
<dd>Use long 2-line Canon-style output format. Adds a description and unconverted value (if it is different from the converted value) to the XML, JSON or PHP output when <b>-X</b>, <b>-j</b> or <b>-php</b> is used. May also be combined with <b>-listf</b>, <b>-listr</b> or <b>-listwf</b> to add descriptions of the file types.</dd> 
<dt><b>-L</b> (<b>-latin</b>)</dt> 
<dd>Use Windows Latin1 encoding (cp1252) for output tag values instead of the default UTF-8. When writing, <b>-L</b> specifies that input text values are Latin1 instead of UTF-8. Equivalent to &quot;-charset latin&quot;.</dd> 
<dt><b>-lang</b> [<i>LANG</i>]</dt> 
<dd>Set current language for tag descriptions and converted values. <i>LANG</i> is &quot;de&quot;, &quot;fr&quot;, &quot;ja&quot;, etc. Use <b>-lang</b> with no other arguments to get a list of available languages. The default language is &quot;en&quot; if <b>-lang</b> is not specified. Note that tag/group names are always English, independent of the <b>-lang</b> setting, and translation of warning/error messages has not yet been implemented. May also be combined with <b>-listx</b> to output descriptions in one language only. <p>By default, ExifTool uses UTF-8 encoding for special characters, but the <b>-L</b> or <b>-charset</b> option may be used to invoke other encodings. Note that ExifTool uses Unicode::LineBreak if available to help preserve the column alignment of the plain text output for languages with a variable-width character set.</p> <p>Currently, the language support is not complete, but users are welcome to help improve this by submitting their own translations. To submit a translation, follow these steps (you must have Perl installed for this):</p> <p>1. Download and unpack the latest Image-ExifTool full distribution.</p> <p>2. 'cd' into the Image-ExifTool directory.</p> <p>3. Run this command to make an XML file of the desired tags (eg. EXIF):</p>  <pre>   ./exiftool -listx -exif:all &gt; out.xml
    </pre> <p>4. Copy this text into a file called 'import.pl' in the exiftool directory:</p>  <pre>    push @INC, 'lib';
    require Image::ExifTool::TagInfoXML;
    my $file = shift or die &quot;Expected XML file name\n&quot;;
    $Image::ExifTool::TagInfoXML::makeMissing = shift;
    Image::ExifTool::TagInfoXML::BuildLangModules($file,8);
    </pre> <p>5. Run the 'import.pl' script to Import the XML file, generating the 'MISSING' entries for your language (eg. Russian):</p>  <pre>   perl import.pl out.xml ru
    </pre> <p>6. Edit the generated language module lib/Image/ExifTool/Lang/ru.pm, and search and replace all 'MISSING' strings in the file with your translations.</p> <p>7. Email the module ('ru.pm' in this example) to exiftool@gmail.com</p> <p>8. Thank you!!</p> </dd> 
<dt><b>-listItem</b> <i>INDEX</i></dt> 
<dd>For list-type tags, this causes only the item with the specified index to be extracted. <i>INDEX</i> is 0 for the first item in the list. Negative indices may also be used to reference items from the end of the list. Has no effect on single-valued tags. Also applies to tag values when copying from a tag, and in <b>-if</b>, <b>-p</b> and <b>-fileNUM</b> arguments.</dd> 
<dt><b>-n</b> (<b>--printConv</b>)</dt> 
<dd>Disable print conversion for all tags. By default, extracted values are converted to a more human-readable format, but the <b>-n</b> option disables this conversion, revealing the machine-readable values. For example:  <pre>    &gt; exiftool -Orientation -S a.jpg
    Orientation: Rotate 90 CW
    &gt; exiftool -Orientation -S -n a.jpg
    Orientation: 6
    </pre> <p>The print conversion may also be disabled on a per-tag basis by suffixing the tag name with a &quot;#&quot; character:</p>  <pre>    &gt; exiftool -Orientation# -Orientation -S a.jpg
    Orientation: 6
    Orientation: Rotate 90 CW
    </pre> <p>These techniques may also be used to disable the inverse print conversion when writing. For example, the following commands all have the same effect:</p>  <pre>    &gt; exiftool -Orientation='Rotate 90 CW' a.jpg
    &gt; exiftool -Orientation=6 -n a.jpg
    &gt; exiftool -Orientation#=6 a.jpg
    </pre> </dd> 
<dt><b>-p</b>[-] <i>STR</i> or <i>FMTFILE</i> (<b>-printFormat</b>)</dt> 
<dd>Print output in the format specified by the given string or file. The argument is interpreted as a string unless a file of that name exists, in which case the string is loaded from the contents of the file. Tag names in the format string or file begin with a &quot;$&quot; symbol and may contain leading group names and/or a trailing &quot;#&quot; (to disable print conversion). Case is not significant. Braces &quot;{}&quot; may be used around the tag name to separate it from subsequent text (and must be used if subsequent text begins with an alphanumeric character, hyphen, underline, colon or number sign). Use $$ to represent a &quot;$&quot; symbol, and $/ for a newline. When the string argument is used (ie. <i>STR</i>), a newline is added to the end of the string unless <b>-p-</b> is specified or the <b>-b</b> option is used. <p>Multiple <b>-p</b> options may be used. Lines beginning with &quot;#[HEAD]&quot; and &quot;#[TAIL]&quot; are output before the first processed file and after the last processed file respectively. Lines beginning with &quot;#[SECT]&quot; and &quot;#[ENDS]&quot; are output before and after each section of files. A section is defined as a group of consecutive files with the same section header (eg. files are grouped by directory if &quot;#[SECT]&quot; contains $directory). Lines beginning with &quot;#[BODY]&quot; and lines not beginning with &quot;#&quot; are output for each processed file. Lines beginning with &quot;#[IF]&quot; are not output, but all BODY lines are skipped if any tag on an IF line doesn't exist. Other lines beginning with &quot;#&quot; are ignored. (To output a line beginning with &quot;#&quot;, use &quot;#[BODY]#&quot;.) For example, this format file:</p>  <pre>    # this is a comment line
    #[HEAD]-- Generated by ExifTool $exifToolVersion --
    File: $FileName - $DateTimeOriginal
    (f/$Aperture, ${ShutterSpeed}s, ISO $EXIF:ISO)
    #[TAIL]-- end --
    </pre> <p>with this command:</p>  <pre>    exiftool -p test.fmt a.jpg b.jpg
    </pre> <p>produces output like this:</p>  <pre>    -- Generated by ExifTool 13.55 --
    File: a.jpg - 2003:10:31 15:44:19
    (f/5.6, 1/60s, ISO 100)
    File: b.jpg - 2006:05:23 11:57:38
    (f/8.0, 1/13s, ISO 100)
    -- end --
    </pre> <p>The values of List-type tags with multiple items, Shortcut tags representing multiple tags, and matching tags when the &quot;All&quot; group is specified are joined according the <b>-sep</b> option setting when interpolated in the string. (Note that when &quot;All&quot; is used as a group name, dupicate tags are included regardless of the Duplicates option setting.) When &quot;All&quot; is used as a tag name, a value of 1 is returned if any tag exists in the specified group, or 0 otherwise (unless the &quot;All&quot; group is also specified, in which case the values of all matching tags are joined).</p> <p>The <b>-p</b> output iterates through the family 3 group names, with each sub-document producing additional output when combined with the <b>-ee</b> (ExtractEmbedded) option.</p> <p>If a specified tag does not exist, a minor warning is issued and the line with the missing tag is not printed. However, the <b>-f</b> option may be used to set the value of missing tags to '-' (but this may be configured via the API MissingTagValue option), or the <b>-m</b> option may be used to ignore minor warnings and leave the missing values empty. Alternatively, <b>-q -q</b> may be used to simply suppress the warning messages.</p> <p>The &quot;Advanced formatting feature&quot; may be used to modify the values of individual tags within the <b>-p</b> option string.</p> <p>Note that the API RequestTags option is automatically set for all tags used in the <i>FMTFILE</i> or <i>STR</i>. This allows all other tags to be ignored using <b>-API IgnoreTags=all</b>, resulting in reduced memory usage and increased speed.</p> </dd> 
<dt><b>-php</b></dt> 
<dd>Format output as a PHP Array. The <b>-g</b>, <b>-G</b>, <b>-D</b>, <b>-H</b>, <b>-l</b>, <b>-sep</b> and <b>-struct</b> options combine with <b>-php</b>, and duplicate tags are handled in the same way as with the <b>-json</b> option. As well, the <b>-b</b> option may be added to output binary data, and <b>-t</b> may be added to include tag table information (see <b>-t</b> for details). Here is a simple example showing how this could be used in a PHP script:  <pre>    &lt;?php
    eval('$array=' . `exiftool -php -q image.jpg`);
    print_r($array);
    ?&gt;
    </pre> </dd> 
<dt><b>-plot</b></dt> 
<dd>Write output for all specified tags and all input files as a single SVG-formatted plot. When combined with this feature, the <b>-w</b> option argument is a complete file name with no format codes and the append feature may not be used. Each tag specified on the command line represents a dataset in the plot (or more for array values or if the Split plot setting is used). Non-numerical values are ignored. Each input file may contribute multiple points to a dataset if it contains sub-documents and the <b>-ee</b> option is used, or if the tag value is a delimited string of numbers (valid delimiters are: space, comma, semicolon, tab and newline). Line, Scatter and Histogram plot types are available. See the API Plot Option and &lt;https://exiftool.org/plot.html&gt; for more details and information about the plot settings.</dd> 
<dt><b>-s</b>[<i>NUM</i>] (<b>-short</b>)</dt> 
<dd>Short output format. Prints tag names instead of descriptions. Add <i>NUM</i> or up to 3 <b>-s</b> options for even shorter formats:  <pre>    -s1 or -s        - print tag names instead of descriptions
    -s2 or -s -s     - no extra spaces to column-align values
    -s3 or -s -s -s  - print values only (no tag names)
    </pre> <p>Also effective when combined with <b>-t</b>, <b>-h</b>, <b>-X</b> or <b>-listx</b> options.</p> </dd> 
<dt><b>-S</b> (<b>-veryShort</b>)</dt> 
<dd>Very short format. The same as <b>-s2</b> or two <b>-s</b> options. Tag names are printed instead of descriptions, and no extra spaces are added to column-align values.</dd> 
<dt><b>-sep</b> <i>STR</i> (<b>-separator</b>)</dt> 
<dd>Specify separator string for items in list-type tags. When reading, the default is to join list items with &quot;, &quot;. When writing, this option causes values assigned to list-type tags to be split into individual items at each substring matching <i>STR</i> (otherwise they are not split by default). Space characters in <i>STR</i> match zero or more whitespace characters in the value. <p>Note that an empty separator (&quot;&quot;) is allowed, and will join items with no separator when reading, or split the value into individual characters when writing.</p> <p>For pure binary output (<b>-b</b> used without <b>-j</b>, <b>-php</b> or <b>-X</b>), the first <b>-sep</b> option specifies a list-item separator, and a second <b>-sep</b> option specifies a terminator for the end of the list (or after each value if not a list). In these strings, &quot;\n&quot;, &quot;\r&quot; and &quot;\t&quot; may be used to represent a newline, carriage return and tab respectively. By default, binary list items are separated by a newline, and no terminator is added.</p> </dd> 
<dt><b>-sort</b>, <b>--sort</b></dt> 
<dd>Sort output by tag description, or by tag name if the <b>-s</b> option is used. When sorting by description, the sort order will depend on the <b>-lang</b> option setting. Without the <b>-sort</b> option, tags appear in the order they were specified on the command line, or if not specified, the order they were extracted from the file. By default, tags are organized by groups when combined with the <b>-g</b> or <b>-G</b> option, but this grouping may be disabled with <b>--sort</b>.</dd> 
<dt><b>-struct</b>, <b>--struct</b></dt> 
<dd>Output structured XMP information instead of flattening to individual tags. This option works well when combined with the XML (<b>-X</b>) and JSON (<b>-j</b>) output formats. For other output formats, XMP structures and lists are serialized into the same format as when writing structured information (see &lt;https://exiftool.org/struct.html&gt; for details). When copying, structured tags are copied by default unless <b>--struct</b> is used to disable this feature (although flattened tags may still be copied by specifying them individually unless <b>-struct</b> is used). These options have no effect when assigning new values since both flattened and structured tags may always be used when writing.</dd> 
<dt><b>-t</b> (<b>-tab</b>)</dt> 
<dd>Output a tab-delimited list of description/values (useful for database import). May be combined with <b>-s</b> to print tag names instead of descriptions, or <b>-S</b> to print tag values only, tab-delimited on a single line. The <b>-t</b> option may be combined with <b>-j</b>, <b>-php</b> or <b>-X</b> to add tag table information (&quot;table&quot;, tag &quot;id&quot;, and &quot;index&quot; for cases where multiple conditional tags exist with the same ID), which allows the corresponding tag to be located in the <b>-listx</b> output.</dd> 
<dt><b>-T</b> (<b>-table</b>)</dt> 
<dd>Output tag values in table form. Equivalent to <b>-t -S -q -f</b>.</dd> 
<dt><b>-v</b>[<i>NUM</i>] (<b>-verbose</b>)</dt> 
<dd>Print verbose messages. <i>NUM</i> specifies the level of verbosity in the range 0-5, with higher numbers being more verbose. If <i>NUM</i> is not given, then each <b>-v</b> option increases the level of verbosity by 1. With any level greater than 0, most other options are ignored and normal console output is suppressed unless specific tags are extracted. Using <b>-v0</b> causes the console output buffer to be flushed after each line (which may be useful to avoid delays when piping exiftool output), and prints the name of each processed file when writing and the new file name when renaming, moving or copying. Verbose levels above <b>-v0</b> do not flush after each line. Also see the <b>-progress</b> option.</dd> 
<dt><b>-w</b>[+][!] <i>EXT</i> or <i>FMT</i> (<b>-textOut</b>)</dt> 
<dd>Write console output to files with names ending in <i>EXT</i>, one for each source file. The output file name is obtained by replacing the source file extension (including the '.') with the specified extension (and a '.' is added to the start of <i>EXT</i> if it doesn't already contain one). Alternatively, a <i>FMT</i> string may be used to give more control over the output file name and directory. In the format string, %d, %f and %e represent the directory, filename and extension of the source file, and %c represents a copy number which is automatically incremented if the file already exists. %d includes the trailing '/' if necessary, but %e does not include the leading '.'. For example:  <pre>    -w %d%f.txt       # same effect as &quot;-w txt&quot;
    -w dir/%f_%e.out  # write files to &quot;dir&quot; as &quot;FILE_EXT.out&quot;
    -w dir2/%d%f.txt  # write to &quot;dir2&quot;, keeping dir structure
    -w a%c.txt        # write to &quot;a.txt&quot; or &quot;a1.txt&quot; or &quot;a2.txt&quot;...
    </pre> <p>Existing files will not be changed unless an exclamation point is added to the option name (ie. <b>-w!</b> or <b>-textOut!</b>) to overwrite the file, or a plus sign (ie. <b>-w+</b> or <b>-textOut+</b>) to append to the existing file. Both may be used (ie. <b>-w+!</b> or <b>-textOut+!</b>) to overwrite output files that didn't exist before the command was run, and append the output from multiple source files. For example, to write one output file for all source files in each directory:</p>  <pre>    exiftool -filename -createdate -T -w+! %d/out.txt -r DIR
    </pre> <p>Capitalized format codes %D, %F, %E and %C provide slightly different alternatives to the lower case versions. %D does not include the trailing '/', %F is the full filename including extension, %E includes the leading '.', and %C increments the count for each processed file (see below).</p> <p>Notes:</p> <p>1) In a Windows BAT file the &quot;%&quot; character is represented by &quot;%%&quot;, so an argument like &quot;%d%f.txt&quot; is written as &quot;%%d%%f.txt&quot;.</p> <p>2) If the argument for <b>-w</b> does not contain a valid format code (eg. %f), then it is interpreted as a file extension, but there are three different ways to create a single output file from multiple source files:</p>  <pre>    # 1. Shell redirection
    exiftool FILE1 FILE2 ... &gt; out.txt
    # 2. With the -w option and a zero-width format code
    exiftool -w+! %0fout.txt FILE1 FILE2 ...
    # 3. With the -W option (see the -W option below)
    exiftool -W+! out.txt FILE1 FILE2 ...
    </pre> <p>3) The <b>-w</b> option changes when used with a multi-file output format (<b>-csv</b> or <b>-plot</b>). With these, the argument of <b>-w</b> is a complete file name with no formatting codes, and the append feature may not be used.</p> <p>Advanced features:</p> <p>A substring of the original file name, directory or extension may be taken by specifying a field width immediately following the '%' character. If the width is negative, the substring is taken from the end. The substring position (characters to ignore at the start or end of the string) may be given by a second optional value after a decimal point. For example:</p>  <pre>    Input File Name     Format Specifier    Output File Name
    ----------------    ----------------    ----------------
    Picture-123.jpg     %7f.txt             Picture.txt
    Picture-123.jpg     %-.4f.out           Picture.out
    Picture-123.jpg     %7f.%-3f            Picture.123
    Picture-123a.jpg    Meta%-3.1f.txt      Meta123.txt
    </pre> <p>(Note that special characters may have a width of greater than one.)</p> <p>For %d and %D, the field width/position specifiers may be applied to the directory levels instead of substring position by using a colon instead of a decimal point in the format specifier. For example:</p>  <pre>    Source Dir     Format   Result       Notes
    ------------   ------   ----------   ------------------
    pics/2012/02   %2:d     pics/2012/   take top 2 levels
    pics/2012/02   %-:1d    pics/2012/   up one directory level
    pics/2012/02   %:1d     2012/02/     ignore top level
    pics/2012/02   %1:1d    2012/        take 1 level after top
    pics/2012/02   %-1:D    02           bottom level folder name
    /Users/phil    %:2d     phil/        ignore top 2 levels
    </pre> <p>(Note that the root directory counts as one level when an absolute path is used as in the last example above.)</p> <p>For %c, these modifiers have a different effects. If a field width is given, the copy number is padded with zeros to the specified width. A leading '-' adds a dash before the copy number, and a '+' adds an underline. By default, the copy number is omitted from the first file of a given name, but this can be changed by adding a decimal point to the modifier. For example:</p>  <pre>    -w A%-cZ.txt      # AZ.txt, A-1Z.txt, A-2Z.txt ...
    -w B%5c.txt       # B.txt, B00001.txt, B00002.txt ...
    -w C%.c.txt       # C0.txt, C1.txt, C2.txt ...
    -w D%-.c.txt      # D-0.txt, D-1.txt, D-2.txt ...
    -w E%-.4c.txt     # E-0000.txt, E-0001.txt, E-0002.txt ...
    -w F%-.4nc.txt    # F-0001.txt, F-0002.txt, F-0003.txt ...
    -w G%+c.txt       # G.txt, G_1.txt G_2.txt ...
    -w H%-lc.txt      # H.txt, H-b.txt, H-c.txt ...
    -w I.%.3uc.txt    # I.AAA.txt, I.AAB.txt, I.AAC.txt ...
    </pre> <p>A special feature allows the copy number to be incremented for each processed file by using %C (upper case) instead of %c. This allows a sequential number to be added to output file names, even if the names are different. For %C, a copy number of zero is not omitted as it is with %c. A leading '-' causes the number to be reset at the start of each new directory (in the original directory structure if the files are being moved), and '+' has no effect. The number before the decimal place gives the starting index, the number after the decimal place gives the field width. To preserve synchronization with the processed file number, by default the copy number is not incremented to avoid file name collisions, so any existing same-named file will cause an error. However using a colon instead of a decimal point causes the number to be incremented to avoid collisions with existing files.</p> <p>The following examples show the output filenames when used with the command &quot;exiftool rose.jpg star.jpg jet.jpg ...&quot;:</p>  <pre>    -w %C%f.txt       # 0rose.txt, 1star.txt, 2jet.txt
    -w %f-%10C.txt    # rose-10.txt, star-11.txt, jet-12.txt
    -w %.3C-%f.txt    # 000-rose.txt, 001-star.txt, 002-jet.txt
    -w %57.4C%f.txt   # 0057rose.txt, 0058star.txt, 0059jet.txt
    </pre> <p>All format codes may be modified by 'l' or 'u' to specify lower or upper case respectively (ie. %le for a lower case file extension). When used to modify %c or %C, the numbers are changed to an alphabetical base (see example H above). Also, %c and %C may be modified by 'n' to count using natural numbers starting from 1, instead of 0 (see example F above).</p> <p>This same <i>FMT</i> syntax is used with the <b>-o</b> and <b>-tagsFromFile</b> options, although %c and %C are only valid for output file names.</p> </dd> 
<dt><b>-W</b>[+|!] <i>FMT</i> (<b>-tagOut</b>)</dt> 
<dd>This enhanced version of the <b>-w</b> option allows a separate output file to be created for each extracted tag. See the <b>-w</b> option documentation above for details of the basic functionality. Listed here are the differences between <b>-W</b> and <b>-w</b>: <p>1) With <b>-W</b>, a new output file is created for each extracted tag.</p> <p>2) <b>-W</b> supports four additional format codes: %t, %g and %s represent the tag name, group name, and suggested extension for the output file (based on the format of the data), and %o represents the value of the OriginalRawFileName or OriginalFileName tag from the input file (including extension). The %g code may be followed by a single digit to specify the group family number (eg. %g1), otherwise family 0 is assumed. The substring width/position/case specifiers may be used with these format codes in exactly the same way as with %f and %e.</p> <p>3) The argument for <b>-W</b> is interpreted as a file name if it contains no format codes. (For <b>-w</b>, this would be a file extension.) This change allows a simple file name to be specified, which, when combined with the append feature, provides a method to write metadata from multiple source files to a single output file without the need for shell redirection. For example, the following pairs of commands give the same result:</p>  <pre>    # overwriting existing text file
    exiftool test.jpg &gt; out.txt     # shell redirection
    exiftool test.jpg -W+! out.txt  # equivalent -W option
    # append to existing text file
    exiftool test.jpg &gt;&gt; out.txt    # shell redirection
    exiftool test.jpg -W+ out.txt   # equivalent -W option
    </pre> <p>4) Adding the <b>-v</b> option to <b>-W</b> sends a list of the tags and output file names to the console instead of giving a verbose dump of the entire file. (Unless appending all output to one file for each source file by using <b>-W+</b> with an output file <i>FMT</i> that does not contain %t, %g, %s or %o.)</p> <p>5) Individual list items are stored in separate files when <b>-W</b> is combined with <b>-b</b>, but note that for separate files to be created %c or %C must be used in <i>FMT</i> to give the files unique names.</p> </dd> 
<dt><b>-Wext</b> <i>EXT</i>, <b>--Wext</b> <i>EXT</i> (<b>-tagOutExt</b>)</dt> 
<dd>This option is used to specify the type of output file(s) written by the <b>-W</b> option. An output file is written only if the suggested extension matches <i>EXT</i>. Multiple <b>-Wext</b> options may be used to write more than one type of file. Use <b>--Wext</b> to write all but the specified type(s).</dd> 
<dt><b>-X</b> (<b>-xmlFormat</b>)</dt> 
<dd>Use ExifTool-specific RDF/XML formatting for console output. Implies the <b>-a</b> option, so duplicate tags are extracted. The formatting options <b>-b</b>, <b>-D</b>, <b>-H</b>, <b>-l</b>, <b>-s</b>, <b>-sep</b>, <b>-struct</b> and <b>-t</b> may be used in combination with <b>-X</b> to affect the output, but note that the tag ID (<b>-D</b>, <b>-H</b> and <b>-t</b>), binary data (<b>-b</b>) and structured output (<b>-struct</b>) options are not effective for the short output (<b>-s</b>). Another restriction of <b>-s</b> is that only one tag with a given group and name may appear in the output. Note that the tag ID options (<b>-D</b>, <b>-H</b> and <b>-t</b>) will produce non-standard RDF/XML unless the <b>-l</b> option is also used. <p>By default, <b>-X</b> outputs flattened tags, so <b>-struct</b> should be added if required to preserve XMP structures. List-type tags with multiple values are formatted as an RDF Bag, but they are combined into a single string when <b>-s</b> or <b>-sep</b> is used. Using <b>-L</b> changes the XML encoding from &quot;UTF-8&quot; to &quot;windows-1252&quot;. Other <b>-charset</b> settings change the encoding only if there is a corresponding standard XML character set. The <b>-b</b> option causes binary data values to be written, encoded in base64 if necessary. The <b>-t</b> option adds tag table information to the output (see <b>-t</b> for details).</p> <p>Note: This output is NOT the same as XMP because it uses dynamically-generated property names corresponding to the ExifTool tag names with ExifTool family 1 group names as namespaces, and not the standard XMP properties and namespaces. To write XMP instead, use the <b>-o</b> option with an XMP extension for the output file.</p> </dd>
</dl>
<p><i>Processing control</i></p>
<dl> 
<dt><b>-a</b>, <b>--a</b> (<b>-duplicates</b>, <b>--duplicates</b>)</dt> 
<dd>Allow (<b>-a</b>) or suppress (<b>--a</b>) duplicate tag names to be extracted. By default, duplicate tags are suppressed when reading unless the <b>-ee</b> or <b>-X</b> options are used or the Duplicates option is enabled in the configuration file. When writing, this option allows multiple Warning messages to be shown. Duplicate tags are always extracted when copying.</dd> 
<dt><b>-e</b> (<b>--composite</b>)</dt> 
<dd>Extract existing tags only -- don't generate composite tags.</dd> 
<dt><b>-ee</b>[<i>NUM</i>] (<b>-extractEmbedded</b>)</dt> 
<dd>Extract information from embedded documents in EPS files, embedded EPS information and JPEG and Jpeg2000 images in PDF files, embedded MPF images in JPEG and MPO files, streaming metadata in AVCHD videos, and the resource fork of Mac OS files. Implies the <b>-a</b> option. Use <b>-g3</b> or <b>-G3</b> to identify the originating document for extracted information. Embedded documents containing sub-documents are indicated with dashes in the family 3 group name. (eg. &quot;Doc2-3&quot; is the 3rd sub-document of the 2nd embedded document.) Note that this option may increase processing time substantially, especially for PDF files with many embedded images or videos with streaming metadata. <p>When used with <b>-ee</b>, the <b>-p</b> option is evaluated for each embedded document as if it were a separate input file. This allows, for example, generation of GPS track logs from timed metadata in videos. See &lt;https://exiftool.org/geotag.html#Inverse&gt; for examples.</p> <p>Setting <i>NUM</i> to 2 causes the H264 video stream in MP4 videos to be parsed until the first Supplemental Enhancement Information (SEI) message is decoded, or 3 to parse the entire H624 stream and decode all SEI information. For M2TS videos, a setting of 3 causes the entire file to be parsed in search of unlisted programs which may contain timed GPS.</p> </dd> 
<dt><b>-ext</b>[+] <i>EXT</i>, <b>--ext</b> <i>EXT</i> (<b>-extension</b>)</dt> 
<dd>Process only files with (<b>-ext</b>) or without (<b>--ext</b>) a specified extension. There may be multiple <b>-ext</b> and <b>--ext</b> options. A plus sign may be added (ie. <b>-ext+</b>) to add the specified extension to the normally processed files. EXT may begin with a leading '.', which is ignored. Case is not significant. &quot;*&quot; may be used to process files with any extension (or none at all), as in the last three examples:  <pre>    exiftool -ext JPG DIR             # process only JPG files
    exiftool --ext cr2 --ext dng DIR  # supported files but CR2/DNG
    exiftool -ext+ txt DIR            # supported files plus TXT
    exiftool -ext &quot;*&quot; DIR             # process all files
    exiftool -ext &quot;*&quot; --ext xml DIR   # process all but XML files
    exiftool -ext &quot;*&quot; --ext . DIR     # all but those with no ext
    </pre> <p>Using this option has two main advantages over specifying &quot;*.<i>EXT</i>&quot; on the command line: 1) It applies to files in subdirectories when combined with the <b>-r</b> option. 2) The <b>-ext</b> option is case-insensitive, which is useful when processing files on case-sensitive filesystems.</p> <p>Note that all files specified on the command line will be processed regardless of extension unless the <b>-ext</b> option is used.</p> </dd> 
<dt><b>-F</b>[<i>OFFSET</i>] (<b>-fixBase</b>)</dt> 
<dd>Fix the base for maker notes offsets. A common problem with some image editors is that offsets in the maker notes are not adjusted properly when the file is modified. This may cause the wrong values to be extracted for some maker note entries when reading the edited file. This option allows an integer <i>OFFSET</i> to be specified for adjusting the maker notes base offset. If no <i>OFFSET</i> is given, ExifTool takes its best guess at the correct base. Note that exiftool will automatically fix the offsets for images which store original offset information (eg. newer Canon models). Offsets are fixed permanently if <b>-F</b> is used when writing EXIF to an image. eg)  <pre>    exiftool -F -exif:resolutionunit=inches image.jpg
    </pre> </dd> 
<dt><b>-fast</b>[<i>NUM</i>]</dt> 
<dd>Increase speed of extracting information. With <b>-fast</b> (or <b>-fast1</b>), ExifTool will not scan to the end of a JPEG image to check for an AFCP or PreviewImage trailer, or past the first comment in GIF images or the audio/video data in WAV/AVI files to search for additional metadata. These speed benefits are small when reading images directly from disk, but can be substantial if piping images through a network connection. Also bypasses CRC validation when writing PNG images which can be very slow. For more substantial speed benefits, <b>-fast2</b> also causes exiftool to avoid extracting any EXIF MakerNote information, and to stop processing at the IDAT chunk of PNG images and the mdat atom of QuickTime-format files (but note that some files may store metadata after this). <b>-fast3</b> avoids extracting metadata from the file, and returns only pseudo System tags, but still reads the file header to obtain an educated guess at FileType. <b>-fast4</b> doesn't even read the file header, and returns only System tags and a FileType based on the file extension. <b>-fast5</b> also disables generation of the Composite tags (like <b>-e</b>). Has no effect when writing. <p>Note that a separate <b>-fast</b> setting may be used for evaluation of a <b>-if</b> condition, or when ordering files with the <b>-fileOrder</b> option. See the <b>-if</b> and <b>-fileOrder</b> options for details.</p> </dd> 
<dt><b>-fileOrder</b>[<i>NUM</i>] [-]<i>TAG</i></dt> 
<dd>Set file processing order according to the sorted value of the specified <i>TAG</i>. Without this option, files are processed in the order returned by the system, which is commonly by file name, but this is filesystem dependent. For example, to process files in order of date:  <pre>    exiftool -fileOrder DateTimeOriginal DIR
    </pre> <p>Additional <b>-fileOrder</b> options may be added for secondary sort keys. Numbers are sorted numerically, and all other values are sorted alphabetically. Files missing the specified tag are sorted last. The sort order may be reversed by prefixing the tag name with a &quot;-&quot; (eg. &quot;-fileOrder -createdate&quot;). Print conversion of the sorted values is disabled with the <b>-n</b> option, or a &quot;#&quot; appended to the tag name. Other formatting options (eg. <b>-d</b>) have no effect on the sorted values. Note that the <b>-fileOrder</b> option can incur large performance penalty since it involves an additional initial processing pass of all files, but this impact may be reduced by specifying a <i>NUM</i> to effectively set the <b>-fast</b> level for the initial pass. For example, <b>-fileOrder4</b> may be used if <i>TAG</i> is a pseudo System tag. If multiple <b>-fileOrder</b> options are used, the extraction is done at the lowest <b>-fast</b> level. Note that files are sorted across directory boundaries if multiple input directories are specified.</p> </dd> 
<dt><b>-i</b> <i>DIR</i> (<b>-ignore</b>)</dt> 
<dd>Ignore specified directory name. <i>DIR</i> may be either an individual folder name, or a full path, and is case sensitive. If a full path is specified, it must match the Directory tag exactly to be ignored. Use multiple <b>-i</b> options to ignore more than one directory name. A special <i>DIR</i> value of &quot;SYMLINKS&quot; may be specified to avoid recursing into directories which are symbolic links when the <b>-r</b> option is used (note this does not currently work under Windows). As well, a value of &quot;HIDDEN&quot; may be used to ignore files with names that start with a &quot;.&quot; (ie. hidden files on Unix systems) when scanning a directory.</dd> 
<dt><b>-if</b>[<i>NUM</i>] <i>EXPR</i></dt> 
<dd>Specify a condition to be evaluated before processing each <i>FILE</i>. <i>EXPR</i> is a Perl-like logic expression containing tag names prefixed by &quot;$&quot; symbols. It is evaluated with the tags from each <i>FILE</i> in turn, and the file is processed only if the expression returns true. Unlike Perl variable names, tag names are not case sensitive and may contain a hyphen. As well, tag names may have a leading group names separated by colons, and/or a trailing &quot;#&quot; character to disable print conversion. The expression $GROUP:all evaluates to 1 if any tag exists in the specified &quot;GROUP&quot;, or 0 otherwise (see note 2 below). When multiple <b>-if</b> options are used, all conditions must be satisfied to process the file. Returns an exit status of 2 if all files fail the condition. Below are a few examples:  <pre>    # extract shutterspeed from all Canon images in a directory
    exiftool -shutterspeed -if '$make eq &quot;Canon&quot;' dir
    # add one hour to all images created on or after Apr. 2, 2006
    exiftool -alldates+=1 -if '$CreateDate ge &quot;2006:04:02&quot;' dir
    # set EXIF ISO value if possible, unless it is set already
    exiftool '-exif:iso&lt;iso' -if 'not $exif:iso' dir
    # find images containing a specific keyword (case insensitive)
    exiftool -if '$keywords =~ /harvey/i' -filename dir
    </pre> <p>Adding <i>NUM</i> to the <b>-if</b> option causes a separate processing pass to be executed for evaluating <i>EXPR</i> at a <b>-fast</b> level given by <i>NUM</i> (see the <b>-fast</b> option documentation for details). Without <i>NUM</i>, only one processing pass is done at the level specified by the <b>-fast</b> option. For example, using <b>-if5</b> is possible if <i>EXPR</i> uses only pseudo System tags, and may significantly speed processing if enough files fail the condition.</p> <p>The expression has access to the current ExifTool object through $self, and the following special functions are available to allow short-circuiting of the file processing. Both functions have a return value of 1. Case is significant for function names.</p>  <pre>    End()    - end processing after this file
    EndDir() - end processing of files in the current directory
               after this file (not compatible with -fileOrder)
    </pre> <p>Notes:</p> <p>1) The <b>-n</b> and <b>-b</b> options also apply to tags used in <i>EXPR</i>.</p> <p>2) The API RequestTags option is automatically set for all tags used in the <b>-if</b> condition.</p> <p>3) Tags in the string are interpolated in a similar way to <b>-p</b> before the expression is evaluated. In this interpolation, $/ is converted to a newline and $$ represents a single &quot;$&quot; symbol. So Perl variables, if used, require a double &quot;$&quot;, and regular expressions ending in $/ must use $$/ instead.</p> <p>4) The condition accesses only tags from the file being processed unless the <b>-fileNUM</b> option is used to read an alternate file and the corresponding family 8 group name is specified for the tag. See the <b>-fileNUM</b> option details for more information.</p> <p>5) The <b>-a</b> (Duplicates) option is implied when <b>-if</b> is used without a fast <i>NUM</i>, and the values of duplicate tags are accessible by specifying a group name in the expression (such as a family 4 instance number, eg. $Copy1:TAG, $Copy2:TAG, etc).</p> <p>6) A special &quot;OK&quot; UserParam is available to test the success of the previous command when <b>-execute</b> was used, and may be used like any other tag in the condition (ie. &quot;$OK&quot;).</p> <p>7) The values of undefined tags in the expression are affected by the <b>-f</b> and <b>-m</b> options unless the API UndefTags option is also set.</p> <p>8) The condition fails if a Perl error occurs. This could happen for instance if an undefined value (eg. a missing tag) is used improperly.</p> </dd> 
<dt><b>-m</b> (<b>-ignoreMinorErrors</b>)</dt> 
<dd>Ignore minor errors and warnings. This enables writing to files with minor errors and disables some validation checks which could result in minor warnings. Generally, minor errors/warnings indicate a problem which usually won't result in loss of metadata if ignored. However, there are exceptions, so ExifTool leaves it up to you to make the final decision. Minor errors and warnings are indicated by &quot;[minor]&quot; at the start of the message. Warnings which affect processing when ignored are indicated by &quot;[Minor]&quot; (with a capital &quot;M&quot;). Note that this causes missing values in <b>-tagsFromFile</b>, <b>-p</b>, <b>-if</b> and <b>-fileNUM</b> strings to be set to an empty string rather than an undefined value (but this may be avoided for <b>-if</b> using the API UndefTags option).</dd> 
<dt><b>-o</b> <i>OUTFILE</i> or <i>FMT</i> (<b>-out</b>)</dt> 
<dd>Set the output file or directory name when writing information. Without this option, when any &quot;real&quot; tags are written the original file is renamed to &quot;FILE_original&quot; and output is written to <i>FILE</i>. When writing only FileName and/or Directory &quot;pseudo&quot; tags, <b>-o</b> causes the file to be copied instead of moved, but directories specified for either of these tags take precedence over that specified by the <b>-o</b> option. <p><i>OUTFILE</i> may be &quot;-&quot; to write to stdout. The output file name may also be specified using a <i>FMT</i> string in which %d, %f and %e represent the directory, file name and extension of <i>FILE</i>. Also, %c may be used to add a copy number. See the <b>-w</b> option for <i>FMT</i> string examples.</p> <p>The output file is taken to be a directory name if it already exists as a directory or if the name ends with '/'. Output directories are created if necessary. Existing files will not be overwritten. Combining the <b>-overwrite_original</b> option with <b>-o</b> causes the original source file to be erased after the output file is successfully written.</p> <p>A special feature of this option allows the creation of certain types of files from scratch, or with the metadata from another type of file. The following file types may be created using this technique:</p>  <pre>    XMP, EXIF, EXV, MIE, ICC/ICM, VRD, DR4
    </pre> <p>The output file type is determined by the extension of <i>OUTFILE</i> (specified as &quot;-.EXT&quot; when writing to stdout). The output file is then created from a combination of information in <i>FILE</i> (as if the <b>-tagsFromFile</b> option was used), and tag values assigned on the command line. If no <i>FILE</i> is specified, the output file may be created from scratch using only tags assigned on the command line.</p> </dd> 
<dt><b>-overwrite_original</b></dt> 
<dd>Overwrite the original <i>FILE</i> (instead of preserving it by adding &quot;_original&quot; to the file name) when writing information to an image. Caution: This option should only be used if you already have separate backup copies of your image files. The overwrite is implemented by renaming a temporary file to replace the original. This deletes the original file and replaces it with the edited version in a single operation. When combined with <b>-o</b>, this option causes the original file to be deleted if the output file was successfully written (ie. the file is moved instead of copied).</dd> 
<dt><b>-overwrite_original_in_place</b></dt> 
<dd>Similar to <b>-overwrite_original</b> except that an extra step is added to allow the original file attributes to be preserved. For example, on a Mac this causes the original file creation date, type, creator, label color, icon, Finder tags, other extended attributes and hard links to the file to be preserved (but note that the Mac OS resource fork is always preserved unless specifically deleted with &quot;-rsrc:all=&quot;). This is implemented by opening the original file in update mode and replacing its data with a copy of a temporary file before deleting the temporary. The extra step results in slower performance, so the <b>-overwrite_original</b> option should be used instead unless necessary. <p>Note that this option reverts to the behaviour of the <b>-overwrite_original</b> option when also writing the FileName and/or Directory tags.</p> </dd> 
<dt><b>-P</b> (<b>-preserve</b>)</dt> 
<dd>Preserve the filesystem modification date/time (&quot;FileModifyDate&quot;) of the original file when writing. Note that some filesystems store a creation date (ie. &quot;FileCreateDate&quot; on Windows and Mac systems) which is not affected by this option. This creation date is preserved on Windows systems where Win32API::File and Win32::API are available regardless of this setting. For other systems, the <b>-overwrite_original_in_place</b> option may be used if necessary to preserve the creation date. The <b>-P</b> option is superseded by any value written to the FileModifyDate tag.</dd> 
<dt><b>-password</b> <i>PASSWD</i></dt> 
<dd>Specify password to allow processing of password-protected PDF documents. If a password is required but not given, a warning is issued and the document is not processed. This option is ignored if a password is not required.</dd> 
<dt><b>-progress</b>[NUM][:[<i>TITLE</i>]]</dt> 
<dd>Show the progress when processing files. Without a colon, the <b>-progress</b> option adds a progress count in brackets after the name of each processed file, giving the current file number and the total number of files to be processed. Implies the <b>-v0</b> option, causing the names of processed files to also be printed when writing. When combined with the <b>-if</b> option, the total count includes all files before the condition is applied, but files that fail the condition will not have their names printed. If NUM is specified, the progress is shown every NUM input files. <p>If followed by a colon (ie. <b>-progress:</b>), the console window title is set according to the specified <i>TITLE</i> string. If no <i>TITLE</i> is given, a default <i>TITLE</i> string of &quot;ExifTool %p%%&quot; is assumed. In the string, %f represents the file name, %p is the progress as a percent, %r is the progress as a ratio, %##b is a progress bar of width &quot;##&quot; (where &quot;##&quot; is an integer specifying the bar width in characters, or 20 characters by default if &quot;##&quot; is omitted), and %% is a % character. May be combined with the normal <b>-progress</b> option to also show the progress count in console messages. (Note: For this feature to function correctly on Mac/Linux, stderr must go to the console.)</p> </dd> 
<dt><b>-q</b> (<b>-quiet</b>)</dt> 
<dd>Quiet processing. One <b>-q</b> suppresses normal informational messages, and a second <b>-q</b> suppresses warnings as well. Error messages can not be suppressed, although minor errors may be downgraded to warnings with the <b>-m</b> option, which may then be suppressed with &quot;-q -q&quot;.</dd> 
<dt><b>-r</b>[.] (<b>-recurse</b>)</dt> 
<dd>Recursively process files in subdirectories. Only meaningful if <i>FILE</i> is a directory name. Subdirectories with names beginning with &quot;.&quot; are not processed unless &quot;.&quot; is added to the option name (ie. <b>-r.</b> or <b>-recurse.</b>). By default, exiftool will also follow symbolic links to directories if supported by the system, but this may be disabled with &quot;-i SYMLINKS&quot; (see the <b>-i</b> option for details). Combine this with <b>-ext</b> options to control the types of files processed.</dd> 
<dt><b>-scanForXMP</b></dt> 
<dd>Scan all files (even unsupported formats) for XMP information unless found already. When combined with the <b>-fast</b> option, only unsupported file types are scanned. Warning: It can be time consuming to scan large files.</dd> 
<dt><b>-u</b> (<b>-unknown</b>)</dt> 
<dd>Extract values of unknown tags. Add another <b>-u</b> to also extract unknown information from binary data blocks. This option applies to tags with numerical tag ID's, and causes tag names like &quot;Exif_0xc5d9&quot; to be generated for unknown information. It has no effect on information types which have human-readable tag ID's (such as XMP), since unknown tags are extracted automatically from these formats.</dd> 
<dt><b>-U</b> (<b>-unknown2</b>)</dt> 
<dd>Extract values of unknown tags as well as unknown information from some binary data blocks. This is the same as two <b>-u</b> options.</dd> 
<dt><b>-wm</b> <i>MODE</i> (<b>-writeMode</b>)</dt> 
<dd>Set mode for writing/creating tags. <i>MODE</i> is a string of one or more characters from the list below. The default write mode is &quot;wcg&quot;.  <pre>    w - Write existing tags
    c - Create new tags
    g - create new Groups as necessary
    </pre> <p>For example, use &quot;-wm cg&quot; to only create new tags (and avoid editing existing ones).</p> <p>The level of the group is the SubDirectory level in the metadata structure. For XMP or IPTC this is the full XMP/IPTC block (the family 0 group), but for EXIF this is the individual IFD (the family 1 group).</p> </dd> 
<dt><b>-z</b> (<b>-zip</b>)</dt> 
<dd>When reading, causes information to be extracted from .gz and .bz2 compressed images (only one image per archive; requires gzip and bzip2 to be available). When writing, causes compressed information to be written if supported by the metadata format (eg. PNG supports compressed textual metadata, JXL supports compressed EXIF and XML, and MIE supports any compressed metadata), disables the recommended padding in embedded XMP (saving 2424 bytes when writing XMP in a file), and writes XMP in shorthand format -- the equivalent of setting the API Compress=1 and Compact=&quot;NoPadding,Shorthand&quot;.</dd>
</dl>
<p><i>Other options</i></p>
<dl> 
<dt><b>-@</b> <i>ARGFILE</i></dt> 
<dd>Read command-line arguments from the specified file. The file contains one argument per line (NOT one option per line -- some options require additional arguments, and all arguments must be placed on separate lines). Blank lines and lines beginning with &quot;#&quot; are ignored (unless they start with &quot;#[CSTR]&quot;, in which case the rest of the line is treated as a C string, allowing standard C escape sequences such as &quot;\n&quot; for a newline). White space at the start of a line is removed. Normal shell processing of arguments is not performed, which among other things means that arguments should not be quoted and spaces are treated as any other character. <i>ARGFILE</i> may exist relative to either the current directory or the exiftool directory unless an absolute pathname is given. <p>For example, the following <i>ARGFILE</i> will set the value of Copyright to &quot;Copyright YYYY, Phil Harvey&quot;, where &quot;YYYY&quot; is the year of CreateDate:</p>  <pre>    -d
    %Y
    -copyright&lt;Copyright $createdate, Phil Harvey
    </pre> <p>Arguments in <i>ARGFILE</i> behave exactly the same as if they were entered at the location of the <b>-@</b> option on the command line, with the exception that the <b>-config</b> and <b>-common_args</b> options may not be used in an <i>ARGFILE</i>.</p> </dd> 
<dt><b>-k</b> (<b>-pause</b>)</dt> 
<dd>Pause with the message &quot;-- press any key --&quot; or &quot;-- press RETURN --&quot; (depending on your system) before terminating. This option is used to prevent the command window from closing when run as a Windows drag and drop application.</dd> 
<dt><b>-list</b>, <b>-listw</b>, <b>-listf</b>, <b>-listr</b>, <b>-listwf</b>, <b>-listg</b>[<i>NUM</i>], <b>-listd</b>, <b>-listx</b>, <b>-listgeo</b></dt> 
<dd>Print a list of all valid tag names (<b>-list</b>), all writable tag names (<b>-listw</b>), all supported file extensions (<b>-listf</b>), all recognized file extensions (<b>-listr</b>), all writable file extensions (<b>-listwf</b>), all tag groups [in a specified family] (<b>-listg</b>[<i>NUM</i>]), all deletable tag groups (<b>-listd</b>), an XML database of tag details including language translations (<b>-listx</b>), or the Geolocation database (<b>-listgeo</b>). The <b>-list</b>, <b>-listw</b> and <b>-listx</b> options may be followed by an additional argument of the form &quot;-GROUP:All&quot; to list only tags in a specific group, where &quot;GROUP&quot; is one or more family 0-2 group names (excepting EXIF IFD groups) separated by colons. With <b>-listg</b>, <i>NUM</i> may be given to specify the group family, otherwise family 0 is assumed. The <b>-l</b> or <b>-v</b> option may be combined with <b>-listf</b>, <b>-listr</b> or <b>-listwf</b> to add file descriptions to the list. The <b>-lang</b> option may be combined with <b>-listx</b> to output descriptions in a single language, and the <b>-sort</b> and/or <b>-lang</b> options may be combined with <b>-listgeo</b> (installation of the alternate database is required for the additional languages). Also, the API GeolocMinPop, GeolocFeature and GeolocAltNames options apply to the <b>-listgeo</b> output. Here are some examples:  <pre>    -list               # list all tag names
    -list -EXIF:All     # list all EXIF tags
    -list -xmp:time:all # list all XMP tags relating to time
    -listw -XMP-dc:All  # list all writable XMP-dc tags
    -listf              # list all supported file extensions
    -listr              # list all recognized file extensions
    -listwf             # list all writable file extensions
    -listg1             # list all groups in family 1
    -listd              # list all deletable groups
    -listx -EXIF:All    # list database of EXIF tags in XML format
    -listx -XMP:All -s  # list short XML database of XMP tags
    -listgeo -lang de   # list geolocation database in German
    </pre> <p>When combined with <b>-listx</b>, the <b>-s</b> option shortens the output by omitting the descriptions and values (as in the last example above), and <b>-f</b> adds 'flags' and 'struct' attributes if applicable. The flags are formatted as a comma-separated list of the following possible values: Avoid, Binary, List, Mandatory, Permanent, Protected, Unknown and Unsafe (see the Tag Name documentation). For XMP List tags, the list type (Alt, Bag or Seq) is also given, and flattened structure tags are indicated by a Flattened flag with 'struct' giving the ID of the parent structure.</p> <p>Note that none of the <b>-list</b> options require an input <i>FILE</i>.</p> </dd> 
<dt><b>-ver</b></dt> 
<dd>Print exiftool version number. The <b>-v</b> option may be added to print addition system information (see the README file of the full distribution for more details about optional libraries), or <b>-v2</b> to also list the Perl include directories.</dd> 
<dt><b>--</b></dt> 
<dd>Indicates the end of options. Any remaining arguments are treated as file names, even if they begin with a dash (&quot;-&quot;).</dd>
</dl>
<p><i>Special features</i></p>
<dl> 
<dt><b>-diff</b> <i>FILE2</i></dt> 
<dd>Compare metadata in <i>FILE</i> with <i>FILE2</i>. The <i>FILE2</i> name may include filename formatting codes (see the <b>-w</b> option). All extracted tags from the files are compared, but the extracted tags may be controlled by adding <b>-</b><i>TAG</i> or <b>--</b><i>TAG</i> options. For example, below is a command to compare all the same-named files in two different directories, ignoring the System tags:  <pre>    exiftool DIR1 -diff DIR2/%f.%e --system:all
    </pre> <p>The <b>-g</b> and <b>-G</b> options may be used to organize the output by the specified family of groups, with <b>-G1</b> being the default. The <b>-a</b> option is implied. Adding <b>-v</b> includes a count of the number of tags that are the same in each group, and <b>-v2</b> also indicates when zero tags were the same. The following text formatting options are valid when <b>-diff</b> is used: <b>-c</b>, <b>-charset</b>, <b>-d</b>, <b>-E</b>, <b>-ec</b>, <b>-ex</b>, <b>-L</b>, <b>-lang</b>, <b>-n</b>, <b>-s</b>, <b>-sep</b>, <b>-struct</b> and <b>-w</b>.</p> </dd> 
<dt><b>-geotag</b> <i>TRKFILE</i></dt> 
<dd>Geotag images from the specified GPS track log file. Using the <b>-geotag</b> option is equivalent to writing a value to the &quot;Geotag&quot; tag. The GPS position is interpolated from the track at a time specified by the value written to the &quot;Geotime&quot; tag. If &quot;Geotime&quot; is not specified, the value is copied from &quot;SubSecDateTimeOriginal#&quot; if it exists, otherwise &quot;DateTimeOriginal#&quot; (the &quot;#&quot; is added to copy the unformatted value, avoiding potential conflicts with the <b>-d</b> option). For example, the following two commands are equivalent if SubSecDateTimeOriginal exists in the file:  <pre>    exiftool -geotag trk.log image.jpg
    exiftool -geotag trk.log &quot;-Geotime&lt;SubSecDateTimeOriginal#&quot; image.jpg
    </pre> <p>If the &quot;Geotime&quot; value does not contain a time zone then the local system timezone is assumed. Writing &quot;Geotime&quot; causes the following tags to be written (provided they can be calculated from the track log, and they are supported by the destination metadata format): GPSLatitude, GPSLatitudeRef, GPSLongitude, GPSLongitudeRef, GPSAltitude, GPSAltitudeRef, GPSDateStamp, GPSTimeStamp, GPSDateTime, GPSTrack, GPSTrackRef, GPSSpeed, GPSSpeedRef, GPSImgDirection, GPSImgDirectionRef, GPSMeasureMode, GPSDOP, GPSPitch, GPSRoll, GPSCoordinates, AmbientTemperature and CameraElevationAngle. By default, in image files tags are created in EXIF, and updated in XMP only if they already exist. In QuickTime-format files GPSCoordinates is created in the preferred location (ItemList by default) as well as in XMP. However, &quot;EXIF:Geotime&quot;, &quot;XMP:Geotime&quot; or &quot;QuickTime:Geotime&quot; may be specified to write to write only to one group. Also, &quot;ItemList:Geotime&quot;, &quot;Keys:Geotime&quot; or &quot;UserData:Geotime&quot; may be used to write to a specific location in QuickTime-format files. Note that GPSPitch and GPSRoll are non-standard, and require user-defined tags in order to be written.</p> <p>The &quot;Geosync&quot; tag may be used to specify a time correction which is applied to each &quot;Geotime&quot; value for synchronization with GPS time. For example, the following command compensates for image times which are 1 minute and 20 seconds behind GPS:</p>  <pre>    exiftool -geosync=+1:20 -geotag a.log DIR
    </pre> <p>Advanced &quot;Geosync&quot; features allow a piecewise linear time drift correction and synchronization from previously geotagged images. See &quot;geotag.html&quot; in the full ExifTool distribution for more information.</p> <p>Multiple <b>-geotag</b> options may be used to concatenate GPS track log data. Also, a single <b>-geotag</b> option may be used to load multiple track log files by using wildcards in the <i>TRKFILE</i> name, but note that in this case <i>TRKFILE</i> must be quoted on most systems (with the notable exception of Windows) to prevent filename expansion. For example:</p>  <pre>    exiftool -geotag &quot;TRACKDIR/*.log&quot; IMAGEDIR
    </pre> <p>Currently supported track file formats are GPX, NMEA RMC/GGA/GLL, KML, IGC, Garmin XML and TCX, Magellan PMGNTRK, Honeywell PTNTHPR, Bramor gEO, Winplus Beacon TXT, and GPS/IMU CSV files. See &quot;GEOTAGGING EXAMPLES&quot; for examples. Also see &quot;geotag.html&quot; in the full ExifTool distribution and the Image::ExifTool Options for more details and for information about geotag configuration options.</p> <p>The API Geolocation option may be set to the value &quot;geotag&quot; to also write the name, province/state and country of the nearest city while geotagging. See &lt;https://exiftool.org/geolocation.html&gt; for details.</p> </dd> 
<dt><b>-globalTimeShift</b> <i>SHIFT</i></dt> 
<dd>Shift all formatted date/time values by the specified amount when reading. Does not apply to unformatted (<b>-n</b>) output. <i>SHIFT</i> takes the same form as the date/time shift when writing (see Image::ExifTool::Shift.pl for details), with a negative shift being indicated with a minus sign (&quot;-&quot;) at the start of the <i>SHIFT</i> string. For example:  <pre>    # return all date/times, shifted back by 1 hour
    exiftool -globalTimeShift -1 -time:all a.jpg
    # set the file name from the shifted CreateDate (-1 day) for
    # all images in a directory
    exiftool &quot;-filename&lt;createdate&quot; -globaltimeshift &quot;-0:0:1 0:0:0&quot; \
        -d %Y%m%d-%H%M%S.%%e dir
    </pre> </dd> 
<dt><b>-use</b> <i>MODULE</i></dt> 
<dd>Add features from specified plug-in <i>MODULE</i>. Currently, the MWG module is the only plug-in module distributed with exiftool. This module adds read/write support for tags as recommended by the Metadata Working Group. As a convenience, &quot;-use MWG&quot; is assumed if the group name prefix starts with &quot;MWG:&quot; exactly for any requested tag. See the MWG Tags documentation for more details. Note that this option is not reversible, and remains in effect until the application terminates, even across the <b>-execute</b> option.</dd>
</dl>
<p><i>Utilities</i></p>
<dl> 
<dt><b>-restore_original</b></dt> 
 
<dt><b>-delete_original</b>[!]</dt> 
<dd>These utility options automate the maintenance of the &quot;_original&quot; files created by exiftool. They have no effect on files without an &quot;_original&quot; copy. The <b>-restore_original</b> option restores the specified files from their original copies by renaming the &quot;_original&quot; files to replace the edited versions. For example, the following command restores the originals of all JPG images in directory &quot;DIR&quot;:  <pre>    exiftool -restore_original -ext jpg DIR
    </pre> <p>The <b>-delete_original</b> option deletes the &quot;_original&quot; copies of all files specified on the command line. Without a trailing &quot;!&quot; this option prompts for confirmation before continuing. For example, the following command deletes &quot;a.jpg_original&quot; if it exists, after asking &quot;Are you sure?&quot;:</p>  <pre>    exiftool -delete_original a.jpg
    </pre> <p>These options may not be used with other options to read or write tag values in the same command, but may be combined with options such <b>-ext</b>, <b>-if</b>, <b>-r</b>, <b>-q</b> and <b>-v</b>.</p> </dd>
</dl>
<p><i>Advanced options</i></p>
<p>Among other things, the advanced options allow complex processing to be performed from a single command without the need for additional scripting. This may be particularly useful for implementations such as Windows drag-and-drop applications. These options may also be used to improve performance in multi-pass processing by reducing the overhead required to load exiftool for each invocation.</p>
<dl> 
<dt><b>-api</b> [<i>OPT[[^]=[VAL]]</i>]</dt> 
<dd>Set ExifTool API option. <i>OPT</i> is an API option name. The option value is set to 1 if <i>=VAL</i> is omitted. If just <i>VAL</i> is omitted, the option value is set to undef if &quot;=&quot; is used, or an empty string with &quot;^=&quot;. If <i>OPT</i> is not specified a list of available options is returned. The option name is not case sensitive, but the option values are. See Image::ExifTool Options for option details. This overrides API options set via the config file. Note that the exiftool app sets some API options internally, and attempts to change these via the command line will have no effect.</dd> 
<dt><b>-common_args</b></dt> 
<dd>Specifies that all arguments following this option are common to all executed commands when <b>-execute</b> is used. This and the <b>-config</b> option are the only options that may not be used inside a <b>-@</b> <i>ARGFILE</i>. Note that by definition this option and its arguments MUST come after all other options on the command line.</dd> 
<dt><b>-config</b> <i>CFGFILE</i></dt> 
<dd>Load specified configuration file instead of the default &quot;.ExifTool_config&quot;. If used, this option must come before all other arguments on the command line and applies to all <b>-execute</b>'d commands. This file is used to create user-defined tags as well as set default ExifTool options. The <i>CFGFILE</i> must exist relative to the current working directory or the exiftool application directory unless an absolute path is specified. Loading of the default config file may be disabled by setting <i>CFGFILE</i> to an empty string (ie. &quot;&quot;). See &lt;https://exiftool.org/config.html&gt; and config_files/example.config in the full ExifTool distribution for details about the configuration file syntax.</dd> 
<dt><b>-echo</b>[<i>NUM</i>] <i>TEXT</i></dt> 
<dd>Echo <i>TEXT</i> to stdout (<b>-echo</b> or <b>-echo1</b>) or stderr (<b>-echo2</b>). Text is output as the command line is parsed, before the processing of any input files. <i>NUM</i> may also be 3 or 4 to output text (to stdout or stderr respectively) after processing is complete. For <b>-echo3</b> and <b>-echo4</b>, &quot;${status}&quot; may be used in the <i>TEXT</i> string to represent the numerical exit status of the command (see &quot;EXIT STATUS&quot;).</dd> 
<dt><b>-efile</b>[<i>NUM</i>][!] <i>TXTFILE</i></dt> 
<dd>Save the names of files giving errors (<i>NUM</i> missing or 1), files that were unchanged (<i>NUM</i> is 2), files that fail the <b>-if</b> condition (<i>NUM</i> is 4), files that were updated (<i>NUM</i> is 8), files that were created (<i>NUM</i> is 16), or any combination thereof by summing <i>NUM</i> (eg. <b>-efile3</b> is the same has having both <b>-efile</b> and <b>-efile2</b> options with the same <i>TXTFILE</i>). By default, file names are appended to any existing <i>TXTFILE</i>, but <i>TXTFILE</i> is overwritten if an exclamation point is added to the option (eg. <b>-efile!</b>). Saves the name of the file specified by the <b>-srcfile</b> option if applicable.</dd> 
<dt><b>-execute</b>[<i>NUM</i>]</dt> 
<dd>Execute command for all arguments up to this point on the command line (plus any arguments specified by <b>-common_args</b>). The result is as if the commands were executed as separate command lines (with the exception of the <b>-config</b> and <b>-use</b> options which remain in effect for subsequent commands). Allows multiple commands to be executed from a single command line. <i>NUM</i> is an optional number that is echoed in the &quot;{ready}&quot; message when using the <b>-stay_open</b> feature. If a <i>NUM</i> is specified, the <b>-q</b> option no longer suppresses the output &quot;{readyNUM}&quot; message.</dd> 
<dt><b>-file</b><i>NUM</i> <i>ALTFILE</i></dt> 
<dd>Read tags from an alternate source file. Among other things, this allows tags from different files to be compared and combined using the <b>-if</b> and <b>-p</b> options. <i>NUM</i> is any string of digits. Tags from alternate files are accessed via the corresponding family 8 group name (eg. &quot;File1:TAG&quot; for the <b>-file1</b> option, &quot;File2:TAG&quot; for <b>-file2</b>, etc). <i>ALTFILE</i> may contain filename formatting codes like the <b>-w</b> option (%d, %f, etc), and/or tag names with a leading &quot;$&quot; symbol to access tags from the source file in the same way as the <b>-p</b> option (so any other dollar symbol in the file name must be doubled, eg. &quot;money$$.jpg&quot;). For example, assuming that the OriginalFileName tag has been set in the edited file, a command to copy Rights from the original file could look like this:  <pre>    exiftool -file1 '$originalfilename' '-rights&lt;file1:rights' edited.jpg
    </pre> <p>Subtle note: If a <b>-tagsFromFile</b> option is used, tags in the <i>ALTFILE</i> argument come from the <i>SRCFILE</i> that applies to the first argument accessing tags from the corresponding &quot;FileNUM&quot; group.</p> <p><i>ALTFILE</i> may also be &quot;@&quot; to access tags from the specified <i>FILE</i>, which may be useful when the <b>-srcfile</b> option is used to process a different source file.</p> <p>User-defined Composite tags may access tags from alternate files using the appropriate (case-sensitive) family 8 group name.</p> <p>The <b>-fast</b> option, if used, also applies to processing of the alternate files.</p> </dd> 
<dt><b>-list_dir</b></dt> 
<dd>List directories themselves instead of their contents. This option effectively causes directories to be treated as normal files when reading and writing. For example, with this option the output of the &quot;ls -la&quot; command on Mac/Linux may be approximated by this exiftool command:  <pre>    exiftool -list_dir -T -ls-l -api systemtags -fast5 .* *
    </pre> <p>(The <b>-T</b> option formats the output in tab-separated columns, <b>-ls-l</b> is a shortcut tag, the API SystemTags option is required to extract some necessary tags, and the <b>-fast5</b> option is added for speed since only system tags are being extracted.)</p> </dd> 
<dt><b>-srcfile</b> <i>FMT</i></dt> 
<dd>Specify a different source file to be processed based on the name of the original <i>FILE</i>. This may be useful in some special situations for processing related preview images or sidecar files. See the <b>-w</b> option for a description of the <i>FMT</i> syntax. Note that file name <i>FMT</i> strings for all options are based on the original <i>FILE</i> specified from the command line, not the name of the source file specified by <b>-srcfile</b>. <p>For example, to copy metadata from NEF files to the corresponding JPG previews in a directory where other JPG images may exist:</p>  <pre>    exiftool -ext nef -tagsfromfile @ -srcfile %d%f.jpg dir
    </pre> <p>If more than one <b>-srcfile</b> option is specified, the files are tested in order and the first existing source file is processed. If none of the source files already exist, then exiftool uses the first <b>-srcfile</b> specified.</p> <p>A <i>FMT</i> of &quot;@&quot; may be used to represent the original <i>FILE</i>, which may be useful when specifying multiple <b>-srcfile</b> options (eg. to fall back to processing the original <i>FILE</i> if no sidecar exists).</p> <p>When this option is used, two special UserParam tags (OriginalFileName and OriginalDirectory) are generated to allow access to the original <i>FILE</i> name and directory.</p> </dd> 
<dt><b>-stay_open</b> <i>FLAG</i></dt> 
<dd>If <i>FLAG</i> is 1 or &quot;True&quot; (case insensitive), causes exiftool keep reading from the <b>-@</b> <i>ARGFILE</i> even after reaching the end of file. This feature allows calling applications to pre-load exiftool, thus avoiding the overhead of loading exiftool for each command. The procedure is as follows: <p>1) Execute &quot;exiftool -stay_open True -@ <i>ARGFILE</i>&quot;, where <i>ARGFILE</i> is the name of an existing (possibly empty) argument file or &quot;-&quot; to pipe arguments from the standard input.</p> <p>2) Write exiftool command-line arguments to <i>ARGFILE</i>, one argument per line (see the <b>-@</b> option for details).</p> <p>3) Write &quot;-execute\n&quot; to <i>ARGFILE</i>, where &quot;\n&quot; represents a newline sequence. (Note: You may need to flush your write buffers here if using buffered output.) ExifTool will then execute the command with the arguments received up to this point, send a &quot;{ready}&quot; message to stdout when done (unless the <b>-q</b> or <b>-T</b> option is used), and continue trying to read arguments for the next command from <i>ARGFILE</i>. To aid in command/response synchronization, any number appended to the <b>-execute</b> option is echoed in the &quot;{ready}&quot; message. For example, &quot;-execute613&quot; results in &quot;{ready613}&quot;. When this number is added, <b>-q</b> no longer suppresses the &quot;{ready}&quot; message. (Also, see the <b>-echo3</b> and <b>-echo4</b> options for additional ways to pass signals back to your application.)</p> <p>4) Repeat steps 2 and 3 for each command.</p> <p>5) Write &quot;-stay_open\nFalse\n&quot; (or &quot;-stay_open\n0\n&quot;) to <i>ARGFILE</i> when done. This will cause exiftool to process any remaining command-line arguments then exit normally.</p> <p>The input <i>ARGFILE</i> may be changed at any time before step 5 above by writing the following lines to the currently open <i>ARGFILE</i>:</p>  <pre>    -stay_open
    True
    -@
    NEWARGFILE
    </pre> <p>This causes <i>ARGFILE</i> to be closed, and <i>NEWARGFILE</i> to be kept open. (Without the <b>-stay_open</b> here, exiftool would have returned to reading arguments from <i>ARGFILE</i> after reaching the end of <i>NEWARGFILE</i>.)</p> <p>Note: When writing arguments to a disk file there is a delay of up to 0.01 seconds after writing &quot;-execute\n&quot; before exiftool starts processing the command. This delay may be avoided by sending a CONT signal to the exiftool process immediately after writing &quot;-execute\n&quot;. (There is no associated delay when writing arguments via a pipe with &quot;-@ -&quot;, so the signal is not necessary when using this technique.)</p> </dd> 
<dt><b>-userParam</b> <i>PARAM[[^]=[VAL]]</i></dt> 
<dd>Set user parameter. <i>PARAM</i> is an arbitrary user parameter name. This is an interface to the API UserParam option (see the Image::ExifTool Options documentation), and provides a method to access user-defined parameters in arguments to the <b>-if</b>, <b>-p</b> and <b>-fileNUM</b> options as if they were any other tag. Appending a hash tag (&quot;#&quot;) to <i>PARAM</i> (eg. &quot;-userParam MyTag#=yes&quot;) also causes the parameter to be extracted as a normal tag in the UserParam group. <br/> Similar to the <b>-api</b> option, the parameter value is set to 1 if <i>=VAL</i> is omitted, undef if just <i>VAL</i> is omitted with &quot;=&quot;, or an empty string if <i>VAL</i> is omitted with &quot;^=&quot;.  <pre>    exiftool -p '$test from $filename' -userparam test=Hello FILE
    </pre> </dd>
</dl>
<p><i>Advanced formatting feature</i></p>
<p>An advanced formatting feature allows modification of the value of any tag interpolated within a <b>-if</b>, <b>-p</b> or <b>-fileNUM</b> argument, or a <b>-tagsFromFile</b> redirection string. Tag names within these strings are prefixed by a &quot;$&quot; symbol, and an arbitrary Perl expression may be applied to the tag value by placing braces around the tag name and inserting the expression after the name, separated by a semicolon (ie. &quot;${TAG;EXPR}&quot;). The expression acts on the value of the tag through the default input variable ($_), and has access to the full ExifTool API through the current ExifTool object ($self) and the tag key ($tag). It may contain any valid Perl code, including translation (&quot;tr///&quot;) and substitution (&quot;s///&quot;) operations, but note that braces within the expression must be balanced. If the expression does not modify $_ the original tag value is returned. The example below prints the camera Make with spaces translated to underlines, and multiple consecutive underlines replaced by a single underline:</p>

<pre>    exiftool -p '${make;tr/ /_/;s/__+/_/g}' image.jpg
</pre>
<p>An &quot;@&quot; may be added after the tag name to make the expression act on individual list items for list-type tags, simplifying list processing. Set $_ to undef to remove an item from the list. As an example, the following command returns all subjects not containing the string &quot;xxx&quot;:</p>

<pre>    exiftool -p '${subject@;$_=undef if /xxx/}' image.jpg
</pre>
<p>A default expression of &quot;tr(/\\?*:|&quot;&lt;&gt;\0)()d&quot; is assumed if the expression is empty (ie. &quot;${TAG;}&quot;). This removes the characters / \ ? * : | &lt; &gt; and null from the printed value. (These characters are illegal in Windows file names, so this feature is useful if tag values are used in file names.)</p>
<p>Note that the expression is not evaluated for undefined (non-existant) tags, which may have other values if either the <b>-m</b> or <b>-f</b> command-line option or the API MissingTagValue option is used.</p>
<p>Helper functions</p>
<p>Note that function names are case sensitive.</p>
<p><b>&quot;DateFmt&quot;</b><b></b></p>
<p>Simplifies reformatting of individual date/time values. This function acts on a standard EXIF-formatted date/time value in $_ and formats it according to the specified format string (see the <b>-d</b> option). To avoid trying to reformat an already-formatted date/time value, a &quot;#&quot; must be added to the tag name (as in the example below) if the <b>-d</b> option is also used. For example:</p>

<pre>    exiftool -p '${createdate#;DateFmt(&quot;%Y-%m-%d_%H%M%S&quot;)}' a.jpg
</pre>
<p><b>&quot;ShiftTime&quot;</b><b></b></p>
<p>Shifts EXIF-formatted date/time string by a specified amount. Start with a leading minus sign to shift backwards in time. See Image::ExifTool::Shift.pl for details about shift syntax. For example, to shift a date/time value back by one year:</p>

<pre>    exiftool -p '${createdate;ShiftTime(&quot;-1:0:0 0&quot;)}' a.jpg
</pre>
<p><b>&quot;NoDups&quot;</b><b></b></p>
<p>Removes duplicate items from a list with a separator specified by the <b>-sep</b> option. This function is most useful when copying list-type tags. For example, the following command may be used to remove duplicate Keywords:</p>

<pre>    exiftool -sep '##' '-keywords&lt;${keywords;NoDups}' a.jpg
</pre>
<p>The <b>-sep</b> option is necessary to split the string back into individual list items when writing to a list-type tag.</p>
<p>An optional flag argument may be set to 1 to cause &quot;NoDups&quot; to set $_ to undef if no duplicates existed, thus preventing the file from being rewritten unnecessarily:</p>

<pre>    exiftool -sep '##' '-keywords&lt;${keywords;NoDups(1)}' a.jpg
</pre>
<p>ExifTool 12.64 adds an API NoDups option which makes the NoDups helper function largely redundant, with all the functionality except the ability to avoid rewriting the file if there are no duplicates, but with the advantage the duplicates may be removed when accumulating list items from multiple sources. An equivalent to the above commands using this feature would be:</p>

<pre>    exiftool -tagsfromfile @ -keywords -api nodups a.jpg
</pre>
<p><b>&quot;SetTags&quot;</b><b></b></p>
<p>Used to set tags in extracted images. With no arguments, copies all tags from the source file to the embedded image:</p>

<pre>    exiftool -p '${previewimage;SetTags}' -b a.arw &gt; preview.jpg
</pre>
<p>Arguments may be added to copy or set specific tags. Arguments take exactly the same form as those on the command line when copying or writing tags, but without the leading dash. For example:</p>

<pre>    exiftool -p '${previewimage;SetTags(&quot;comment=test&quot;,&quot;title&lt;filename&quot;)}' ...
</pre> <h2>WINDOWS UNICODE FILE NAMES</h2>
<p>In Windows, command-line arguments are specified using the current code page and are recoded automatically to the system code page. This recoding is not done for arguments in ExifTool arg files, so by default filenames in arg files use the system code page. Unfortunately, these code pages are not complete character sets, so not all file names may be represented.</p>
<p>ExifTool 9.79 and later allow the file name encoding to be specified with &quot;-charset filename=CHARSET&quot;, where &quot;CHARSET&quot; is the name of a valid ExifTool character set, preferably &quot;UTF8&quot; (see the <b>-charset</b> option for a complete list). Setting this triggers the use of Windows wide-character i/o routines, thus providing support for most Unicode file names (see note 4). But note that it is not trivial to pass properly encoded file names on the Windows command line (see &lt;https://exiftool.org/faq.html#Q18&gt; for details), so placing them in a UTF-8 encoded <b>-@</b> argfile and using &quot;-charset filename=utf8&quot; is recommended if possible.</p>
<p>A warning is issued if a specified filename contains special characters and the filename character set was not provided. However, the warning may be disabled by setting &quot;-charset filename=&quot;&quot;&quot;, and ExifTool may still function correctly if the system code page matches the character set used for the file names.</p>
<p>When a directory name is provided, the file name encoding need not be specified (unless the directory name contains special characters), and ExifTool will automatically use wide-character routines to scan the directory.</p>
<p>The filename character set applies to the <i>FILE</i> arguments as well as filename arguments of <b>-@</b>, <b>-geotag</b>, <b>-o</b>, <b>-p</b>, <b>-srcfile</b>, <b>-tagsFromFile</b>, <b>-csv</b>=, <b>-j</b>= and <b>-</b><i>TAG</i>&lt;=. However, it does not apply to the <b>-config</b> filename, which always uses the system character set. The &quot;-charset filename=&quot; option must come before the <b>-@</b> option to be effective, but the order doesn't matter with respect to other options.</p>
<p>Notes:</p>
<p>1) FileName and Directory tag values still use the same encoding as other tag values, and are converted to/from the filename character set when writing/reading if specified.</p>
<p>2) Unicode support is not yet implemented for other Windows-based systems like Cygwin.</p>
<p>3) See &quot;WRITING READ-ONLY FILES&quot; below for a note about editing read-only files with Unicode names.</p>
<p>4) Unicode file names with surrogate pairs (code points over U+FFFF) still cause problems.</p> <h2>WRITING READ-ONLY FILES</h2>
<p>In general, ExifTool may be used to write metadata to read-only files provided that the user has write permission in the directory. However, there are three cases where file write permission is also required:</p>
<p>1) When using the <b>-overwrite_original_in_place</b> option.</p>
<p>2) When writing only pseudo System tags (eg. FileModifyDate).</p>
<p>3) On Windows if the file has Unicode characters in its name, and a) the <b>-overwrite_original</b> option is used, or b) the &quot;_original&quot; backup already exists.</p>
<p>Hidden files in Windows behave as read-only files when attempting to write any real tags to the file -- an error is generated when using the <b>-overwrite_original_in_place</b>, otherwise writing should be successful and the hidden attribute will be removed. But the <b>-if</b> option may be used to avoid processing hidden files (provided Win32API::File is available):</p>

<pre>    exiftool -if &quot;$fileattributes !~ /Hidden/&quot; ...
</pre> <h2>READING EXAMPLES</h2>
<p><b>Note</b>: Beware when cutting and pasting these examples into your terminal! Some characters such as single and double quotes and hyphens may have been changed into similar-looking yet functionally-different characters by the text formatter used to display this documentation. Also note that in the Windows cmd shell double quotes must be used instead of the single quotes used in the examples.</p>
<dl> 
<dt>&quot;exiftool -a -u -g1 a.jpg&quot;</dt> 
<dd>Print all meta information in an image, including duplicate and unknown tags, sorted by group (for family 1). For performance reasons, this command may not extract all available metadata. (Metadata in embedded documents, metadata extracted by external utilities, and metadata requiring excessive processing time may not be extracted). Add &quot;-ee3&quot; and &quot;-api RequestAll=3&quot; to the command to extract absolutely everything available.</dd> 
<dt>&quot;exiftool -common dir&quot;</dt> 
<dd>Print common meta information for all images in &quot;dir&quot;. &quot;-common&quot; is a shortcut tag representing common EXIF meta information.</dd> 
<dt>&quot;exiftool -T -createdate -aperture -shutterspeed -iso dir &gt; out.txt&quot;</dt> 
<dd>List specified meta information in tab-delimited column form for all images in &quot;dir&quot; to an output text file named &quot;out.txt&quot;.</dd> 
<dt>&quot;exiftool -s -ImageSize -ExposureTime b.jpg&quot;</dt> 
<dd>Print ImageSize and ExposureTime tag names and values.</dd> 
<dt>&quot;exiftool -l -canon c.jpg d.jpg&quot;</dt> 
<dd>Print standard Canon information from two image files.</dd> 
<dt>&quot;exiftool -r -w .txt -common pictures&quot;</dt> 
<dd>Recursively extract common meta information from files in &quot;pictures&quot; directory, writing text output to &quot;.txt&quot; files with the same names.</dd> 
<dt>&quot;exiftool -b -ThumbnailImage image.jpg &gt; thumbnail.jpg&quot;</dt> 
<dd>Save thumbnail image from &quot;image.jpg&quot; to a file called &quot;thumbnail.jpg&quot;.</dd> 
<dt>&quot;exiftool -b -JpgFromRaw -w _JFR.JPG -ext NEF -r .&quot;</dt> 
<dd>Recursively extract JPG image from all Nikon NEF files in the current directory, adding &quot;_JFR.JPG&quot; for the name of the output JPG files.</dd> 
<dt>&quot;exiftool -a -b -W %d%f_%t%-c.%s -preview:all dir&quot;</dt> 
<dd>Extract all types of preview images (ThumbnailImage, PreviewImage, JpgFromRaw, etc.) from files in directory &quot;dir&quot;, adding the tag name to the output preview image file names.</dd> 
<dt>&quot;exiftool -d '%r %a, %B %e, %Y' -DateTimeOriginal -S -s -ext jpg .&quot;</dt> 
<dd>Print formatted date/time for all JPG files in the current directory.</dd> 
<dt>&quot;exiftool -IFD1:XResolution -IFD1:YResolution image.jpg&quot;</dt> 
<dd>Extract image resolution from EXIF IFD1 information (thumbnail image IFD).</dd> 
<dt>&quot;exiftool '-*resolution*' image.jpg&quot;</dt> 
<dd>Extract all tags with names containing the word &quot;Resolution&quot; from an image.</dd> 
<dt>&quot;exiftool -xmp:author:all -a image.jpg&quot;</dt> 
<dd>Extract all author-related XMP information from an image.</dd> 
<dt>&quot;exiftool -xmp -b a.jpg &gt; out.xmp&quot;</dt> 
<dd>Extract complete XMP data record intact from &quot;a.jpg&quot; and write it to &quot;out.xmp&quot; using the special &quot;XMP&quot; tag (see the Extra tags in Image::ExifTool::TagNames).</dd> 
<dt>&quot;exiftool -p '$filename has date $dateTimeOriginal' -q -f dir&quot;</dt> 
<dd>Print one line of output containing the file name and DateTimeOriginal for each image in directory &quot;dir&quot;.</dd> 
<dt>&quot;exiftool -ee3 -p '$gpslatitude, $gpslongitude, $gpstimestamp' a.m2ts&quot;</dt> 
<dd>Extract all GPS positions from an AVCHD video.</dd> 
<dt>&quot;exiftool -icc_profile -b -w icc image.jpg&quot;</dt> 
<dd>Save complete ICC_Profile from an image to an output file with the same name and an extension of &quot;.icc&quot;.</dd> 
<dt>&quot;exiftool -htmldump -w tmp/%f_%e.html t/images&quot;</dt> 
<dd>Generate HTML pages from a hex dump of EXIF information in all images from the &quot;t/images&quot; directory. The output HTML files are written to the &quot;tmp&quot; directory (which is created if it didn't exist), with names of the form 'FILENAME_EXT.html'.</dd> 
<dt>&quot;exiftool -a -b -ee -embeddedimage -W Image_%.3g3.%s file.pdf&quot;</dt> 
<dd>Extract embedded JPG and JP2 images from a PDF file. The output images will have file names like &quot;Image_#.jpg&quot; or &quot;Image_#.jp2&quot;, where &quot;#&quot; is the ExifTool family 3 embedded document number for the image.</dd>
</dl> <h2>WRITING EXAMPLES</h2>
<p>Note that quotes are necessary around arguments which contain certain special characters such as &quot;&gt;&quot;, &quot;&lt;&quot; or any white space. These quoting techniques are shell dependent, but the examples below will work for most Unix shells. With the Windows cmd shell however, double quotes should be used (eg. -Comment=&quot;This is a new comment&quot;).</p>
<dl> 
<dt>&quot;exiftool -tagsfromfile src.jpg -exif:all --subifd:all dst.jpg&quot;</dt> 
<dd>Write new comment to a JPG image (replaces any existing comment).</dd> 
<dt>&quot;exiftool -comment= -o newdir -ext jpg .&quot;</dt> 
<dd>Remove comment from all JPG images in the current directory, writing the modified images to a new directory.</dd> 
<dt>&quot;exiftool -keywords=EXIF -keywords=editor dst.jpg&quot;</dt> 
<dd>Replace existing keyword list with two new keywords (&quot;EXIF&quot; and &quot;editor&quot;).</dd> 
<dt>&quot;exiftool -Keywords+=word -o newfile.jpg src.jpg&quot;</dt> 
<dd>Copy a source image to a new file, and add a keyword (&quot;word&quot;) to the current list of keywords.</dd> 
<dt>&quot;exiftool -exposurecompensation+=-0.5 a.jpg&quot;</dt> 
<dd>Decrement the value of ExposureCompensation by 0.5 EV. Note that += with a negative value is used for decrementing because the -= operator is used for conditional deletion (see next example).</dd> 
<dt>&quot;exiftool -credit-=xxx dir&quot;</dt> 
<dd>Delete Credit information from all files in a directory where the Credit value was &quot;xxx&quot;.</dd> 
<dt>&quot;exiftool -xmp:description-de='k&amp;uuml;hl' -E dst.jpg&quot;</dt> 
<dd>Write alternate language for XMP:Description, using HTML character escaping to input special characters.</dd> 
<dt>&quot;exiftool -all= dst.jpg&quot;</dt> 
<dd>Delete all meta information from an image. Note: You should NOT do this to RAW images (except DNG) since proprietary RAW image formats often contain information in the makernotes that is necessary for converting the image.</dd> 
<dt>&quot;exiftool -all= -comment='lonely' dst.jpg&quot;</dt> 
<dd>Delete all meta information from an image and add a comment back in. (Note that the order is important: &quot;-comment='lonely' -all=&quot; would also delete the new comment.)</dd> 
<dt>&quot;exiftool -all= --jfif:all dst.jpg&quot;</dt> 
<dd>Delete all meta information except JFIF group from an image.</dd> 
<dt>&quot;exiftool -Photoshop:All= dst.jpg&quot;</dt> 
<dd>Delete Photoshop meta information from an image (note that the Photoshop information also includes IPTC).</dd> 
<dt>&quot;exiftool -r -XMP-crss:all= DIR&quot;</dt> 
<dd>Recursively delete all XMP-crss information from images in a directory.</dd> 
<dt>&quot;exiftool '-ThumbnailImage&lt;=thumb.jpg' dst.jpg&quot;</dt> 
<dd>Set the thumbnail image from specified file (Note: The quotes are necessary to prevent shell redirection).</dd> 
<dt>&quot;exiftool '-JpgFromRaw&lt;=%d%f_JFR.JPG' -ext NEF -r .&quot;</dt> 
<dd>Recursively write JPEG images with filenames ending in &quot;_JFR.JPG&quot; to the JpgFromRaw tag of like-named files with extension &quot;.NEF&quot; in the current directory. (This is the inverse of the &quot;-JpgFromRaw&quot; command of the &quot;READING EXAMPLES&quot; section above.)</dd> 
<dt>&quot;exiftool -DateTimeOriginal-='0:0:0 1:30:0' dir&quot;</dt> 
<dd>Adjust original date/time of all images in directory &quot;dir&quot; by subtracting one hour and 30 minutes. (This is equivalent to &quot;-DateTimeOriginal-=1.5&quot;. See Image::ExifTool::Shift.pl for details.)</dd> 
<dt>&quot;exiftool -createdate+=3 -modifydate+=3 a.jpg b.jpg&quot;</dt> 
<dd>Add 3 hours to the CreateDate and ModifyDate timestamps of two images.</dd> 
<dt>&quot;exiftool -AllDates+=1:30 -if '$make eq &quot;Canon&quot;' dir&quot;</dt> 
<dd>Shift the values of DateTimeOriginal, CreateDate and ModifyDate forward by 1 hour and 30 minutes for all Canon images in a directory. (The AllDates tag is provided as a shortcut for these three tags, allowing them to be accessed via a single tag.)</dd> 
<dt>&quot;exiftool -xmp:city=Kingston image1.jpg image2.nef&quot;</dt> 
<dd>Write a tag to the XMP group of two images. (Without the &quot;xmp:&quot; this tag would get written to the IPTC group since &quot;City&quot; exists in both, and IPTC is preferred by default.)</dd> 
<dt>&quot;exiftool -LightSource-='Unknown (0)' dst.tiff&quot;</dt> 
<dd>Delete &quot;LightSource&quot; tag only if it is unknown with a value of 0.</dd> 
<dt>&quot;exiftool -whitebalance-=auto -WhiteBalance=tung dst.jpg&quot;</dt> 
<dd>Set &quot;WhiteBalance&quot; to &quot;Tungsten&quot; only if it was previously &quot;Auto&quot;.</dd> 
<dt>&quot;exiftool -comment-= -comment='new comment' a.jpg&quot;</dt> 
<dd>Write a new comment only if the image doesn't have one already.</dd> 
<dt>&quot;exiftool -o %d%f.xmp dir&quot;</dt> 
<dd>Create XMP meta information data files for all images in &quot;dir&quot;.</dd> 
<dt>&quot;exiftool -o test.xmp -owner=Phil -title='XMP File'&quot;</dt> 
<dd>Create an XMP data file only from tags defined on the command line.</dd> 
<dt>&quot;exiftool '-ICC_Profile&lt;=%d%f.icc' image.jpg&quot;</dt> 
<dd>Write ICC_Profile to an image from a &quot;.icc&quot; file of the same name.</dd> 
<dt>&quot;exiftool -hierarchicalkeywords='{keyword=one,children={keyword=B}}'&quot;</dt> 
<dd>Write structured XMP information. See &lt;https://exiftool.org/struct.html&gt; for more details.</dd> 
<dt>&quot;exiftool -trailer:all= image.jpg&quot;</dt> 
<dd>Delete any trailer found after the end of image (EOI) in a JPEG file. A number of digital cameras store a large PreviewImage after the JPEG EOI, and the file size may be reduced significantly by deleting this trailer. See the JPEG Tags documentation for a list of recognized JPEG trailers.</dd>
</dl> <h2>COPYING EXAMPLES</h2>
<p>These examples demonstrate the ability to copy tag values between files.</p>
<dl> 
<dt>&quot;exiftool -tagsFromFile src.cr2 dst.jpg&quot;</dt> 
<dd>Copy the values of all writable tags from &quot;src.cr2&quot; to &quot;dst.jpg&quot;, writing the information to same-named tags in the preferred groups.</dd> 
<dt>&quot;exiftool -TagsFromFile src.jpg -all:all dst.jpg&quot;</dt> 
<dd>Copy the values of all writable tags from &quot;src.jpg&quot; to &quot;dst.jpg&quot;, preserving the original tag groups.</dd> 
<dt>&quot;exiftool -all= -tagsfromfile src.jpg -exif:all dst.jpg&quot;</dt> 
<dd>Erase all meta information from &quot;dst.jpg&quot; image, then copy EXIF tags from &quot;src.jpg&quot;.</dd> 
<dt>&quot;exiftool -exif:all= -tagsfromfile @ -all:all -unsafe bad.jpg&quot;</dt> 
<dd>Rebuild all EXIF meta information from scratch in an image. This technique can be used in JPEG images to repair corrupted EXIF information which otherwise could not be written due to errors. The &quot;Unsafe&quot; tag is a shortcut for unsafe EXIF tags in JPEG images which are not normally copied. See the tag name documentation for more details about unsafe tags.</dd> 
<dt>&quot;exiftool -Tagsfromfile a.jpg out.xmp&quot;</dt> 
<dd>Copy meta information from &quot;a.jpg&quot; to an XMP data file. If the XMP data file &quot;out.xmp&quot; already exists, it will be updated with the new information. Otherwise the XMP data file will be created. Only metadata-only files may be created like this (files containing images may be edited but not created). See &quot;WRITING EXAMPLES&quot; above for another technique to generate XMP files.</dd> 
<dt>&quot;exiftool -tagsFromFile a.jpg -XMP:All= -ThumbnailImage= -m b.jpg&quot;</dt> 
<dd>Copy all meta information from &quot;a.jpg&quot; to &quot;b.jpg&quot;, deleting all XMP information and the thumbnail image from the destination.</dd> 
<dt>&quot;exiftool -TagsFromFile src.jpg -title -author=Phil dst.jpg&quot;</dt> 
<dd>Copy title from one image to another and set a new author name.</dd> 
<dt>&quot;exiftool -TagsFromFile a.jpg -ISO -TagsFromFile b.jpg -comment dst.jpg&quot;</dt> 
<dd>Copy ISO from one image and Comment from another image to a destination image.</dd> 
<dt>&quot;exiftool -tagsfromfile src.jpg -exif:all --subifd:all dst.jpg&quot;</dt> 
<dd>Copy only the EXIF information from one image to another, excluding SubIFD tags.</dd> 
<dt>&quot;exiftool '-FileModifyDate&lt;DateTimeOriginal' dir&quot;</dt> 
<dd>Use the original date from the meta information to set the same file's filesystem modification date for all images in a directory. (Note that &quot;-TagsFromFile @&quot; is assumed if no other <b>-TagsFromFile</b> is specified when redirecting information as in this example.)</dd> 
<dt>&quot;exiftool -TagsFromFile src.jpg '-xmp:all&lt;all' dst.jpg&quot;</dt> 
<dd>Copy all possible information from &quot;src.jpg&quot; and write in XMP format to &quot;dst.jpg&quot;.</dd> 
<dt>&quot;exiftool '-Description&lt;${FileName;s/\.[^.]*$//}' dir&quot;</dt> 
<dd>Set the image Description from the file name after removing the extension. This example uses the &quot;Advanced formatting feature&quot; to perform a substitution operation to remove the last dot and subsequent characters from the file name.</dd> 
<dt>&quot;exiftool -@ iptc2xmp.args -iptc:all= a.jpg&quot;</dt> 
<dd>Translate IPTC information to XMP with appropriate tag name conversions, and delete the original IPTC information from an image. This example uses iptc2xmp.args, which is a file included with the ExifTool distribution that contains the required arguments to convert IPTC information to XMP format. Also included with the distribution are xmp2iptc.args (which performs the inverse conversion) and a few more .args files for other conversions between EXIF, IPTC and XMP.</dd> 
<dt>&quot;exiftool -tagsfromfile %d%f.CR2 -r -ext JPG dir&quot;</dt> 
<dd>Recursively rewrite all &quot;JPG&quot; images in &quot;dir&quot; with information copied from the corresponding &quot;CR2&quot; images in the same directories.</dd> 
<dt>&quot;exiftool '-keywords+&lt;make' image.jpg&quot;</dt> 
<dd>Add camera make to list of keywords.</dd> 
<dt>&quot;exiftool '-comment&lt;ISO=$exif:iso Exposure=${shutterspeed}' dir&quot;</dt> 
<dd>Set the Comment tag of all images in &quot;dir&quot; from the values of the EXIF:ISO and ShutterSpeed tags. The resulting comment will be in the form &quot;ISO=100 Exposure=1/60&quot;.</dd> 
<dt>&quot;exiftool -TagsFromFile src.jpg -icc_profile dst.jpg&quot;</dt> 
<dd>Copy ICC_Profile from one image to another.</dd> 
<dt>&quot;exiftool -TagsFromFile src.jpg -all:all dst.mie&quot;</dt> 
<dd>Copy all meta information in its original form from a JPEG image to a MIE file. The MIE file will be created if it doesn't exist. This technique can be used to store the metadata of an image so it can be inserted back into the image (with the inverse command) later in a workflow.</dd> 
<dt>&quot;exiftool -o dst.mie -all:all src.jpg&quot;</dt> 
<dd>This command performs exactly the same task as the command above, except that the <b>-o</b> option will not write to an output file that already exists.</dd> 
<dt>&quot;exiftool -b -jpgfromraw -w %d%f_%ue.jpg -execute -b -previewimage -w %d%f_%ue.jpg -execute -tagsfromfile @ -srcfile %d%f_%ue.jpg -overwrite_original -common_args --ext jpg DIR&quot;</dt> 
<dd>[Advanced] Extract JpgFromRaw or PreviewImage from all but JPG files in DIR, saving them with file names like &quot;image_EXT.jpg&quot;, then add all meta information from the original files to the extracted images. Here, the command line is broken into three sections (separated by <b>-execute</b> options), and each is executed as if it were a separate command. The <b>-common_args</b> option causes the &quot;--ext jpg DIR&quot; arguments to be applied to all three commands, and the <b>-srcfile</b> option allows the extracted JPG image to be the source file for the third command (whereas the RAW files are the source files for the other two commands).</dd>
</dl> <h2>RENAMING EXAMPLES</h2>
<p>By writing the &quot;FileName&quot; and &quot;Directory&quot; tags, files are renamed and/or moved to new directories. This can be particularly useful and powerful for organizing files by date when combined with the <b>-d</b> option. New directories are created as necessary, but existing files will not be overwritten. The format codes %d, %f and %e may be used in the new file name to represent the directory, name and extension of the original file, and %c may be used to add a copy number if the file already exists (see the <b>-w</b> option for details). Note that if used within a date format string, an extra '%' must be added to pass these codes through the date/time parser. (And further note that in a Windows batch file, all '%' characters must also be escaped, so in this extreme case '%%%%f' is necessary to pass a simple '%f' through the two levels of parsing.) See &lt;https://exiftool.org/filename.html&gt; for additional documentation and examples.</p>
<dl> 
<dt>&quot;exiftool -filename=new.jpg dir/old.jpg&quot;</dt> 
<dd>Rename &quot;old.jpg&quot; to &quot;new.jpg&quot; in directory &quot;dir&quot;.</dd> 
<dt>&quot;exiftool -directory=%e dir&quot;</dt> 
<dd>Move all files from directory &quot;dir&quot; into directories named by the original file extensions.</dd> 
<dt>&quot;exiftool '-Directory&lt;DateTimeOriginal' -d %Y/%m/%d dir&quot;</dt> 
<dd>Move all files in &quot;dir&quot; into a directory hierarchy based on year, month and day of &quot;DateTimeOriginal&quot;. eg) This command would move the file &quot;dir/image.jpg&quot; with a &quot;DateTimeOriginal&quot; of &quot;2005:10:12 16:05:56&quot; to &quot;2005/10/12/image.jpg&quot;.</dd> 
<dt>&quot;exiftool -o . '-Directory&lt;DateTimeOriginal' -d %Y/%m/%d dir&quot;</dt> 
<dd>Same effect as above except files are copied instead of moved.</dd> 
<dt>&quot;exiftool '-filename&lt;%f_${model;}.%e' dir&quot;</dt> 
<dd>Rename all files in &quot;dir&quot; by adding the camera model name to the file name. The semicolon after the tag name inside the braces causes characters which are invalid in Windows file names to be deleted from the tag value (see the &quot;Advanced formatting feature&quot; for an explanation).</dd> 
<dt>&quot;exiftool '-FileName&lt;CreateDate' -d %Y%m%d_%H%M%S%%-c.%%e dir&quot;</dt> 
<dd>Rename all images in &quot;dir&quot; according to the &quot;CreateDate&quot; date and time, adding a copy number with leading '-' if the file already exists (&quot;%-c&quot;), and preserving the original file extension (%e). Note the extra '%' necessary to escape the filename codes (%c and %e) in the date format string.</dd> 
<dt>&quot;exiftool -r '-FileName&lt;CreateDate' -d %Y-%m-%d/%H%M_%%f.%%e dir&quot;</dt> 
<dd>Both the directory and the filename may be changed together via the &quot;FileName&quot; tag if the new &quot;FileName&quot; contains a '/'. The example above recursively renames all images in a directory by adding a &quot;CreateDate&quot; timestamp to the start of the filename, then moves them into new directories named by date.</dd> 
<dt>&quot;exiftool '-FileName&lt;${CreateDate}_$filenumber.jpg' -d %Y%m%d -ext jpg .&quot;</dt> 
<dd>Set the filename of all JPG images in the current directory from the CreateDate and FileNumber tags, in the form &quot;20060507_118-1861.jpg&quot;.</dd>
</dl> <h2>GEOTAGGING EXAMPLES</h2>
<p>ExifTool implements geotagging from GPS log files via 3 special tags: Geotag (which for convenience is also implemented as an exiftool option), Geosync and Geotime. The examples below highlight some geotagging features. See &lt;https://exiftool.org/geotag.html&gt; for additional documentation. (Note that geotagging from known GPS coordinates is done by writing the GPS tags directly rather than using the <b>-geotag</b> option.)</p>
<dl> 
<dt>&quot;exiftool -geotag track.log a.jpg&quot;</dt> 
<dd>Geotag an image (&quot;a.jpg&quot;) from position information in a GPS track log (&quot;track.log&quot;). Since the &quot;Geotime&quot; tag is not specified, the value of SubSecDateTimeOriginal (preferentially) or DateTimeOriginal is used for geotagging. Local system time is assumed unless the time contains a timezone.</dd> 
<dt>&quot;exiftool -geotag track.log -geolocate=geotag a.jpg&quot;</dt> 
<dd>Geotag an image and also write geolocation information of the nearest city (city name, state/province and country). Read here for more details about the Geolocation feature: &lt;https://exiftool.org/geolocation.html#Write&gt;</dd> 
<dt>&quot;exiftool -geotag t.log -geotime='2009:04:02 13:41:12-05:00' a.jpg&quot;</dt> 
<dd>Geotag an image with the GPS position for a specific time.</dd> 
<dt>&quot;exiftool -geotag log.gpx '-xmp:geotime&lt;createdate' dir&quot;</dt> 
<dd>Geotag all images in directory &quot;dir&quot; with XMP tags instead of EXIF tags, based on the image CreateDate.</dd> 
<dt>&quot;exiftool -geotag a.log -geosync=-20 dir&quot;</dt> 
<dd>Geotag images in directory &quot;dir&quot;, accounting for image timestamps which were 20 seconds ahead of GPS.</dd> 
<dt>&quot;exiftool -geotag a.log -geosync=1.jpg -geosync=2.jpg dir&quot;</dt> 
<dd>Geotag images using time synchronization from two previously geotagged images (1.jpg and 2.jpg), synchronizing the image and GPS times using a linear time drift correction.</dd> 
<dt>&quot;exiftool -geotag a.log '-geotime&lt;${createdate}+01:00' dir&quot;</dt> 
<dd>Geotag images in &quot;dir&quot; using CreateDate with the specified timezone. If CreateDate already contained a timezone, then the timezone specified on the command line is ignored.</dd> 
<dt>&quot;exiftool -geotag= a.jpg&quot;</dt> 
<dd>Delete GPS tags which may have been added by the geotag feature. Note that this does not remove all GPS tags -- to do this instead use &quot;-gps:all=&quot;.</dd> 
<dt>&quot;exiftool -xmp:geotag= a.jpg&quot;</dt> 
<dd>Delete XMP GPS tags which were added by the geotag feature.</dd> 
<dt>&quot;exiftool -xmp:geotag=track.log a.jpg&quot;</dt> 
<dd>Geotag an image with XMP tags, using the time from SubSecDateTimeOriginal or DateTimeOriginal.</dd> 
<dt>&quot;exiftool -geotag a.log -geotag b.log -r dir&quot;</dt> 
<dd>Combine multiple track logs and geotag an entire directory tree of images.</dd> 
<dt>&quot;exiftool -geotag 'tracks/*.log' -r dir&quot;</dt> 
<dd>Read all track logs from the &quot;tracks&quot; directory.</dd> 
<dt>&quot;exiftool -p gpx.fmt dir &gt; out.gpx&quot;</dt> 
<dd>Generate a GPX track log from all images in directory &quot;dir&quot;. This example uses the &quot;gpx.fmt&quot; file included in the full ExifTool distribution package and assumes that the images in &quot;dir&quot; have all been previously geotagged.</dd>
</dl> <h2>PIPING EXAMPLES</h2>
<dl> 
<dt>&quot;cat a.jpg | exiftool -&quot;</dt> 
<dd>Extract information from stdin.</dd> 
<dt>&quot;exiftool image.jpg -thumbnailimage -b | exiftool -&quot;</dt> 
<dd>Extract information from an embedded thumbnail image.</dd> 
<dt>&quot;cat a.jpg | exiftool -iptc:keywords+=fantastic - &gt; b.jpg&quot;</dt> 
<dd>Add an IPTC keyword in a pipeline, saving output to a new file.</dd> 
<dt>&quot;curl -s http://a.domain.com/bigfile.jpg | exiftool -fast -&quot;</dt> 
<dd>Extract information from an image over the internet using the cURL utility. The <b>-fast</b> option prevents exiftool from scanning for trailer information, so only the meta information header is transferred.</dd> 
<dt>&quot;exiftool a.jpg -thumbnailimage -b | exiftool -comment=wow - | exiftool a.jpg -thumbnailimage'&lt;=-'&quot;</dt> 
<dd>Add a comment to an embedded thumbnail image. (Why anyone would want to do this I don't know, but I've included this as an example to illustrate the flexibility of ExifTool.)</dd>
</dl> <h2>INTERRUPTING EXIFTOOL</h2>
<p>Interrupting exiftool with a CTRL-C or SIGINT will not result in partially written files or temporary files remaining on the hard disk. The exiftool application traps SIGINT and defers it until the end of critical processes if necessary, then does a proper cleanup before exiting.</p> <h2>EXIT STATUS</h2>
<p>The exiftool application exits with a status of 0 on success, or 1 if an error occurred, or 2 if all files failed the <b>-if</b> condition (for any of the commands if <b>-execute</b> was used).</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm), <b>Image::ExifTool::TagNames</b>(3pm), <b>Image::ExifTool::Shortcuts</b>(3pm), Image::ExifTool::Shift.pl</p>
