---

title: "renrot(1)"
name: "renrot"
section: "1"
letter: "r"
url: "/docs/linux/man/1-renrot/"
description: "renrot – rename and rotate images according EXIF data"
---

<p>renrot – rename and rotate images according EXIF data</p> <h2>SYNOPSIS</h2>
<pre><code>renrot [OPTIONS] [[--] FILE1 FILE2 ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Renrot</b> is intended to work with a set of files containing EXIF data and can do two things to them -- rename and rotate. A set of files can be given either explicitly or using the <b>--extension</b> option, which select the files with the given suffix. <b>Renrot</b> operates on files in current working directory, unless given the <b>--work-directory</b> option, which changes this default.</p>
<p><b>Renrot</b> renames input files using a flexible name template (which, among others, uses DateTimeOriginal and FileModifyDate EXIF tags, if they exist, otherwise names the file according to the current timestamp). Further, <b>renrot</b> can aggregate files according to the shooting time period or to a given template.</p>
<p>Additionally, it rotates files and their thumbnails, as per Orientation EXIF tag. If that tag is absent, the program allows to set rotation parameters using <b>--rotate-angle</b> and <b>--rotate-thumb</b> command line options. This is currently implemented only for JPEG format.</p>
<p>The program can also place commentaries into the following locations:</p>

<p>- Commentary tag from file (see <b>--comment-file</b> option)</p><p>- UserComment tag from configuration variable (see &quot;TAGS&quot; section)</p> <p>Personal details may be specified via XMP tags defined in a configuration file, see &quot;TAGS&quot; section.</p>
<p>In addition, <b>renrot</b> can aggregate all files in different directories, according to a given date/time pattern template, set with <b>--aggr-template</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> or <b>--config-file</b> <i>FILE</i></dt> 
<dd>Path to the configuration file.</dd> 
<dt><b>-d</b> or <b>--work-directory</b> <i>DIR</i></dt> 
<dd>Define the working directory.</dd> 
<dt><b>--exclude</b> <i>FILE</i></dt> 
<dd>Specify files to exclude. Wildcards are not allowed. If a set of files is given, there must be as many occurrences of this option as there are files in the set.</dd> 
<dt><b>--sub-fileset</b> <i>FILE</i></dt> 
<dd>Get names of files to operate upon from <i>FILE</i>. The file must contain a file name per line. This option is useful when you need to process only a set of X from Y files in the directory. If specified, the rest of files given in the command line is ignored.</dd> 
<dt><b>-e</b> or <b>--extension</b> <i>EXTENSION</i></dt> 
<dd>Process the files with given <i>EXTENSION</i> (JPG, jpeg, CRW, crw, etc). Depending on the operating system, the extension search might or might not be case-sensitive.</dd> 
<dt><b>--mtime</b>, <b>--no-mtime</b></dt> 
<dd>Defines whether to set the file's mtime, using DateTimeOriginal tag value. Use <b>--no-mtime</b> to set it to current time stamp after processing.</dd> 
<dt><b>--no-renrot</b> or <b>--nochg</b></dt> 
<dd>Do not rename, rotate, tag and mtime images. It saves files from any changes while allows to do aggregation, contact sheet generation e.t.c.</dd> 
<dt><b>--use-color</b>, <b>--no-use-color</b></dt> 
<dd>Colorize output. This does NOT work under Windows.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Do not do anything, only print would have been done.</dd> 
<dt><b>-g</b> or <b>--generate-thumb</b></dt> 
<dd>Generation and writing ThumbnailImage tag. The original value of the ThumbnailImage tag remains intact. To rewrite it you need to delete it first (look exiftool examples).</dd> 
<dt><b>--use-ipc</b>, <b>--no-use-ipc</b></dt> 
<dd>Rotate thumbnails using pipe, rather than files. This does NOT work under Windows.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase debugging level by 1. Debugging levels from 1 to 4 are internal levels, the levels from 5 till 9 are equivalent to levels 1-5 levels ExifTool with the maximum verbosity for <b>renrot</b>.</dd> 
<dt><b>-?</b> or <b>--help</b></dt> 
<dd>Display short usage summary and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2><b>AGGREGATION</b></h2>
<dl> 
<dt><b>--aggr-mode</b> <i>MODE</i></dt> 
<dd>Run aggregation process in given <i>MODE</i>. Possible values are: none, delta or template.</dd> 
<dt><b>--aggr-delta</b> <i>NUMBER</i></dt> 
<dd>Aggregation time delta, in seconds. Files with DateTimeOriginal and ones of the previous file delta, greater than <b>--aggr-delta</b> are placed in the directories, with the names are constructed by concatenating the value of the <b>--aggr-directory</b> option and the directory name counter.</dd> 
<dt><b>--aggr-directory</b> <i>DIR</i></dt> 
<dd>Aggregation directory name prefix (default is <i>Images</i>), have to be on the same file system (or on the file system which supports symbolic links in case of virtual aggregation), relative to the current working directory or an absolute path.</dd> 
<dt><b>-a</b> or <b>--aggr-template</b> <i>TEMPLATE</i></dt> 
<dd>File name template to use for file aggregation. Images are aggregated by date/time patterns. You may use combination of <b>%d</b><b></b>, <b></b><b>%H</b><b></b>, <b></b><b>%M</b><b></b>, <b></b><b>%m</b><b></b>, <b></b><b>%S</b><b></b>, <b></b><b>%Y</b><b></b>, and <b></b><b>%y</b><b></b> meta-characters. The template can also be defined in the configuration file (see Aggregation Template variable). The default is <i></i><i>%Y</i><i>%m%d</i>. For the detailed description, refer to <b>--name-template</b> option. For practical uses, see &quot;TEMPLATE EXAMPLES&quot; section.</dd> 
<dt><b>--aggr-virtual</b>, <b>--no-aggr-virtual</b></dt> 
<dd>Defines virtualization for existent aggregation modes. The main effect of <b>--aggr-virtual</b> is that any files to be aggregated remain untouched in their places, and relative symbolic links pointing to them are stored in the directory tree created. Use <b>--no-aggr-virtual</b> to prevent virtualization.</dd>
</dl> <h2><b>CONTACT SHEET GENERATOR</b></h2>
<dl> 
<dt><b>--contact-sheet</b>, <b>--no-contact-sheet</b> or <b>--cs</b>, <b>--no-cs</b></dt> 
<dd>Create the contact sheet. Currently it works with ThumbnailImage EXIFs and the files defined as thumbnails (see the option <b>--contact-sheet-thm</b>, below)</dd> 
<dt><b>--contact-sheet-file</b> or <b>--cs-file</b> <i>FILE</i></dt> 
<dd>Base file name for montage files.</dd> 
<dt><b>--contact-sheet-dir</b> or <b>--cs-dir</b> <i>DIR</i></dt> 
<dd>Temporary directory for montage (created in the begining and deleted at the end of the process)</dd> 
<dt><b>--contact-sheet-thm</b> or <b>--cs-thm</b></dt> 
<dd>Files for the montage are already thumbnails</dd>
</dl>
<p>Options bellow are native ImageMagic montage options look ImageMagick documentation for montage options: <i>montage --help</i> and <i>http://www.imagemagick.org/</i></p>
<p>Note please, for <i>COLOR</i> use RGB triplets only like <i>000</i> for the <i>black</i> or <i>F00</i> for the <i>red</i>.</p>
<dl> 
<dt><b>--contact-sheet-tile</b> or <b>--cs-tile</b> <i>GEOMETRY</i></dt> 
<dd>Tile MxN (IM: -tile)</dd> 
<dt><b>--contact-sheet-title</b> or <b>--cs-title</b> <i>STRING</i></dt> 
<dd>Set the title of the contact sheet (IM: -title).</dd> 
<dt><b>--contact-sheet-bg</b> or <b>--cs-bg</b> <i>COLOR</i></dt> 
<dd>Background color (IM: -background).</dd> 
<dt><b>--contact-sheet-bd</b> or <b>--cs-bd</b> <i>COLOR</i></dt> 
<dd>Border color (IM: -bordercolor).</dd> 
<dt><b>--contact-sheet-mt</b> or <b>--cs-mt</b> <i>COLOR</i></dt> 
<dd>Frame color (IM: -mattecolor).</dd> 
<dt><b>--contact-sheet-fn</b> or <b>--cs-fn</b> <i>STRING</i></dt> 
<dd>Render text with this font (IM: -font).</dd> 
<dt><b>--contact-sheet-fl</b> or <b>--cs-fl</b> <i>COLOR</i></dt> 
<dd>Color to fill the text (IM: -fill).</dd> 
<dt><b>--contact-sheet-lb</b> or <b>--cs-lb</b> <i>STRING</i></dt> 
<dd>Assign a label to an image (IM: -label).</dd> 
<dt><b>--contact-sheet-fr</b> or <b>--cs-fr</b> <i>GEOMETRY</i></dt> 
<dd>Surround image with an ornamental border in N pixels (IM: -frame).</dd> 
<dt><b>--contact-sheet-pntsz</b> or <b>--cs-pntsz</b> <i>NUMBER</i></dt> 
<dd>Font point size (IM: -pointsize).</dd> 
<dt><b>--contact-sheet-shadow</b> or <b>--cs-shadow</b></dt> 
<dd>Set the shadow beneath a tile to simulate depth (IM: -shadow).</dd> 
<dt><b>--contact-sheet-thm-fl</b> or <b>--cs-thm-fl</b> <i>COLOR</i></dt> 
<dd>Color to fill the text in generated thumbnail.</dd> 
<dt><b>--contact-sheet-thm-fn</b> or <b>--cs-thm-fn</b> <i>STRING</i></dt> 
<dd>Render the generated thumbnail text with this font (IM: -font).</dd> 
<dt><b>--contact-sheet-thm-grfr</b> or <b>--cs-thm-grfr</b> <i>COLOR</i></dt> 
<dd>Generated thumbnail background gradient COLOR-from</dd> 
<dt><b>--contact-sheet-thm-grto</b> or <b>--cs-thm-grto</b> <i>COLOR</i></dt> 
<dd>Generated thumbnail background gradient COLOR-to</dd> 
<dt><b>--contact-sheet-thm-text</b> or <b>--cs-thm-text</b> <i>STRING</i></dt> 
<dd>Generated thumbnail text</dd> 
<dt><b>--contact-sheet-rank</b> or <b>--cs-rank</b></dt> 
<dd>Run ranking process according to the ranks defined with <b>--contact-sheet-rank-file</b> The result is the colored frames of the thumbnails of contact sheets.</dd> 
<dt><b>--contact-sheet-rank-file</b> or <b>--cs-rank-file</b></dt> 
<dd>Path to the file with ranks. Its format is a &quot;file rankcolor&quot; per line. Filename separated from the color by space or tabulation.</dd>
</dl> 
<p>01.file.jpg red</p><p>02.JPG CornflowerBlue</p>
<p>03.jpg aquamarine</p>
<p>04.file.JPG green</p> <p>Only the files found in the file will be ranked.</p> <h2><b>KEYWORDIZER</b></h2>
<dl> 
<dt><b>--keywords</b>, <b>--no-keywords</b></dt> 
<dd>Whether to fill Keywords tag. Default is to not. Be careful, since with this option enabled, the existing keywords are rewriten. The keywords are taken from <i>.keywords</i> file or file specified with option <b>--keywords-file</b>.</dd> 
<dt><b>-k</b> or <b>--keywords-file</b> <i>FILE</i></dt> 
<dd>Path to the file with keywords. Its format is a keyword per line. The CR and LF symbols are removed. Empty (only whitespace) lines are ignored. Any leading and trailing whitespace is removed. For example, the line &quot; _Test_ CRLF&quot; is read as &quot;_Test_&quot;.</dd> 
<dt><b>--keywords-replace</b>, <b>--no-keywords-replace</b></dt> 
<dd>Replace existing Keywords tag list rather than add new values to it. Default is not to replace.</dd>
</dl> <h2><b>RENAMING</b></h2>
<dl> 
<dt><b>-n</b> or <b>--name-template</b> <i>TEMPLATE</i></dt> 
<dd>A template to use for creating new file names while renaming. It can also be defined in the configuration file (variable Name Template). The default is <i>%Y</i><i>%m%d%H%M%S</i>. For practical uses, see &quot;TEMPLATE EXAMPLES&quot; section. <p>Interpreted sequences are:</p> </dd>
</dl> 
<p><b>%%</b>	a literal %</p><p><b>%#</b>	a literal #</p>
<p><b>%C</b><b></b>	Numeric part of the original file name. Implemented for the sake of cameras, that do not supply FileNumber EXIF tag (currently all makes, except <i>Canon</i>). Such cameras generate file names starting with letters and ended with digits. No other symbols are allowed in file names, except &quot;-&quot;, &quot;.&quot; and &quot;_&quot;.</p>
<p><b>%c</b><b></b>	Ordinal number of file in the processed file set (see also <b>--counter-fixed-field</b> option).</p>
<p><b>%d</b><b></b>	Day of month (01-31).</p>
<p><b>%E</b><b></b>	The value of ExposureTime tag, if defined.</p>
<p><b>%e</b><b></b>	Old file extension</p>
<p><b>%F</b><b></b>	The value of FNumber tag, if defined.</p>
<p><b>%H</b><b></b>	Hour (00-23).</p>
<p><b>%I</b><b></b>	The value of ISO tag, if defined.</p>
<p><b>%i</b><b></b>	FileNumber tag if exists (otherwise, it is replaced by string &quot;NA&quot;).</p>
<p><b>%M</b><b></b>	Minute (00-59).</p>
<p><b>%m</b><b></b>	Month (01-12).</p>
<p><b>%n</b><b></b>	Previous filename (the one before <b>renrot</b> started processing).</p>
<p><b>%O</b><b></b>	Base part of the original filename (see <b></b><b>%o</b><b></b>). In other words, the first part from the beginning to the last dot character.</p>
<p><b>%o</b><b></b>	The name file had before it was processed by <b>renrot</b> for the first time. If the file was processed only once, the tag RenRotFileNameOriginal is set to the original file name.</p>
<p><b>%S</b><b></b>	Second (00-59)</p>
<p><b>%W</b><b></b>	The value of WhiteBalance tag, if defined.</p>
<p><b>%Y</b><b></b>	Year with the century (1900, 1901, and so on)</p>
<p><b>%y</b><b></b>	Year without a century (00..99)</p>
<p>You can use value of any EXIF tag to be included as name part. To do that you need to embrace tag name with sign <b>&quot;#&quot;</b>, while building name template (see &quot;TEMPLATE EXAMPLES&quot;).</p>
<p>Be careful, since any binary EXIF (like ThumbnaiImage) can produce totally unexpected results.</p> 
<dl> 
<dt><b>--no-rename</b></dt> 
<dd>Do not rename files (default is to rename them to YYYYmmddHHMMSS.ext)</dd> 
<dt><b>--counter-fixed-field</b>, <b>--no-counter-fixed-field</b></dt> 
<dd>Set fixed length for file counter, used in file name templates (see <b>%c</b><b></b>). It is enabled by default. Use <b>--no-counter-fixed-field</b> to undo its effect.</dd> 
<dt><b>--counter-start</b> <i>NUMBER</i></dt> 
<dd>Initial value for the file counter (default is <i>1</i>)</dd> 
<dt><b>--counter-step</b> <i>NUMBER</i></dt> 
<dd>Step to increment file counter with (default is <i>1</i>)</dd>
</dl> <h2><b>ROTATING</b></h2>
<dl> 
<dt><b>-r</b> or <b>--rotate-angle</b> <i>ANGLE</i></dt> 
<dd>Define the angle to rotate files and thumbnails. Allowed values for <i>ANGLE</i> are 90, 180 or 270. It is useful for files not having Orientation tag.</dd> 
<dt><b>--rotate-thumb</b> <i>ANGLE</i></dt> 
<dd>Rotate only thumbnails. Allowed values for <i>ANGLE</i> are 90, 180 or 270 degrees. Use if the files which were already rotated, but their thumbnails were not.</dd> 
<dt><b>--only-orientation</b></dt> 
<dd>Rotate by changing the value of Orientation tag, no real rotation will be made. The sequence of values to rotate an image from normal (0 degrees) by 90 degrees clockwise is: 0 -&gt; 90 -&gt; 180 -&gt; 270 -&gt; 0. It means. set Orientation tag to 90cw after the first rotation, and increase that value by 90 each time the rotation is applied. For 270cw the rotation algorithm uses the reverted sequence. Rotation by 180cw triggers values in two pairs: 0 &lt;-&gt; 180 and 90 &lt;-&gt; 270. This option cannot be applied to mirror values of Orientation tag.</dd> 
<dt><b>--trim</b>, <b>--no-trim</b></dt> 
<dd>Pass the &quot;-trim&quot; option to <b><a href="/docs/linux/man/1-jpegtran/">jpegtran</a></b>(1), to trim if needed. By default, trimming is enabled. Use <b>--no-trim</b> to disable it.</dd> 
<dt><b>--no-rotate</b></dt> 
<dd>Do not rotate images (default is to rotate according to EXIF data).</dd>
</dl> <h2><b>TAG WRITER</b></h2>
<dl> 
<dt><b>--comment-file</b> <i>FILE</i></dt> 
<dd>File with commentaries. It is a low priority alias to <i>TagFile = Comment: FILE</i>.</dd> 
<dt><b>--user-comment</b> <i>STRING</i></dt> 
<dd>A low priority alias to <i>--tag UserComment: STRING</i></dd> 
<dt><b>-t</b> or <b>--tag</b> <i>TAG</i></dt> 
<dd>See the section &quot;TAGS&quot;, for the detailed description</dd> 
<dt><b>--no-tags</b></dt> 
<dd>No user's defined tags will be written.</dd>
</dl> <h2><b>TEMPLATE EXAMPLES</b></h2>
<p>The name template &quot;01.%c.%Y%m%d%H%M%S.%i.shtr-%E.f-%F.wb-%W.iso-%I&quot; (where <i>F</i> stays for FNumber, <i>E</i> for ExposureTime, <i>I</i> for ISO and <i>W</i> for WhiteBalance) can produce the following names:</p>

<p>01.0021.20030414103656.NA.shtr-1by40.f-2.8.wb-Auto.iso-160.jpg</p><p>01.0024.20040131230857.100-0078.shtr-1by320.f-2.8.wb-Auto.iso-50.jpg</p>
<p>01.0022.20000820222108.NA.jpg</p> <p>The name template &quot;01.%c.%Y%m%d%H%M%S.%i.shtr-#ExposureTime#.f-#FNumber#.wb-#WhiteBalance#.iso-#ISO#&quot; can produce the following names:</p>

<p>01.0021.20030414103656.NA.shtr-1_40.f-2.8.wb-Auto.iso-160.jpg</p><p>01.0024.20040131230857.100-0078.shtr-1_320.f-2.8.wb-Auto.iso-50.jpg</p>
<p>01.0022.20000820222108.NA.jpg</p> <p>The aggregation template &quot;%Y%m%d&quot; produces the following aggregation:</p>
<p>these three files</p>

<p>01.11.20030414103656.NA.jpg</p><p>01.12.20030414103813.NA.jpg</p>
<p>01.13.20030414103959.NA.jpg</p> <p>will be stored in the directory <i>20030414</i>, and</p>

<p>01.14.20040131130857.100-0078.jpg</p><p>01.15.20040131131857.100-0079.jpg</p>
<p>01.16.20040131133019.100-0080.jpg</p> <p>will be stored in the directory <i>20040131</i>.</p> <h2>CONFIG</h2>
<p>A configuration file can be used to set some variables. <b>Renrot</b> looks for its configuration file, named <i>renrot.conf</i>, in system configuration directories <i>/etc/renrot</i> and <i>/usr/local/etc/renrot</i>, and in subdirectory <i>.renrot</i>. of the current user home directory. An alternate configuration file can also be explicitly given using the <b>--config-file</b> option.</p>
<p>The configuration file consists of a set of case-insensive keywords and their values separated by equal sign. Each such keyword/value pair occupies a separate line. Boolean variables can have one of the following values: 0, No, False, Off, Disable for false, and 1, Yes, True, On, Enable for true.</p>
<p>The variables defined for use in the configuration file are, for example:</p>
<dl> 
<dt><b>mtime</b></dt> 
<dd>Set to &quot;Yes&quot; for synchronize mtime with tags, otherwise set it to &quot;No&quot;.</dd> 
<dt><b>name template</b></dt> 
<dd>File name template (see <b>--name-template</b>, for the description).</dd> 
<dt><b>trim</b></dt> 
<dd>Set to &quot;Yes&quot; to trim rotated images when using <b><a href="/docs/linux/man/1-jpegtran/">jpegtran</a></b>(1).</dd> 
<dt><b>aggregation mode</b></dt> 
<dd>Aggregation mode, possible values are: none, delta or template.</dd> 
<dt><b>aggregation template</b></dt> 
<dd>Aggregation template, which defines the file aggregation (see <b>--aggr-template</b>, for the description).</dd> 
<dt><b>aggregation virtual</b></dt> 
<dd>Defines virtualization for the existing aggregation modes (see the <b>--aggr-virtual</b> option).</dd> 
<dt><b>Tag</b>, <b>TagFile</b></dt> 
<dd>Refer to the section &quot;TAGS&quot;, for the detailed description</dd> 
<dt><b>include</b></dt> 
<dd>Include the named file.</dd>
</dl> <h2>TAGS</h2>
<p>A <i>TAG</i> is defined by the following combination: <i>TagName [Group]: 'value'</i>. The defined tags are selected to be set and writen to the EXIF tree using the command line option <b>--tag</b> and/or configuration file options <b>Tag</b>.</p>
<p>The syntax of the command line option <b>--tag</b> is:</p>

<p><b>--tag</b> <i>TagName [Group]: 'value'</i></p>
<p>The syntax of the configuration file option <b>Tag</b>:</p>

<p><b>Tag</b> = <i>TagName [Group]: 'value'</i></p>
<p>The parameters <i>TagName</i> and <i>Group</i> are passed to ExifTool as is. The name of the group must be enclosed in square brackets. Its <i>value</i> (after the semicolon) can be enclosed in single quotes.</p>
<p>The TagFile keyword allows to set multi-line tags from a file. Its syntax is:</p>

<p><b>TagFile</b> = <i>TagName [Group]:</i> <i>FILE</i></p>
<p>The following table summarizes the tags that can be used with the <b>--tag</b> option and <b>Tag</b> keyword:</p>
<dl> 
<dt><b>Copyright</b></dt> 
<dd>Copyright notes.</dd> 
<dt><b>Comment</b></dt> 
<dd>General comment.</dd> 
<dt><b>UserComment</b></dt> 
<dd>Anything you would like to put as a comment.</dd> 
<dt><b>CreatorContactInfoCiAdrCity</b></dt> 
<dd>A city tag.</dd> 
<dt><b>CreatorContactInfoCiAdrCtry</b></dt> 
<dd>A country tag.</dd> 
<dt><b>CreatorContactInfoCiAdrExtadr</b></dt> 
<dd>Extended address (usually includes street and apartment number).</dd> 
<dt><b>CreatorContactInfoCiAdrPcode</b></dt> 
<dd>Zip code.</dd> 
<dt><b>CreatorContactInfoCiAdrRegion</b></dt> 
<dd>Region.</dd> 
<dt><b>CreatorContactInfoCiEmailWork</b></dt> 
<dd>Email.</dd> 
<dt><b>CreatorContactInfoCiTelWork</b></dt> 
<dd>Phone number.</dd> 
<dt><b>CreatorContactInfoCiUrlWork</b></dt> 
<dd>URL.</dd>
</dl>
<p>Additionally, you can add any known tag here, using <b>Tag</b> or <b>TagFile</b> options as described above.</p> <h2>FILES</h2>
<dl> 
<dt>•</dt> 
<dd>The main configuration file <b>renrot.conf</b> is searched in the following locations (in the order of their appearance):</dd>
</dl> <dl> 
<dt><b>~/.renrot/</b></dt> 
<dd>directory under user's home place</dd> 
<dt><b>/usr/local/etc/renrot/</b></dt> 
<dd>system directory</dd> 
<dt><b>/etc/renrot/</b></dt> 
<dd>system directory</dd>
</dl> <p>Take into consideration, the files which are found will be loaded and parsed in the order when user's configuration has maximal priority.</p> <dl> 
<dt>•</dt> 
<dd>Other configuration files with additional options could be included into main file:</dd>
</dl> <dl> 
<dt><b>colors.conf</b></dt> 
<dd>colors setup for different output facilities</dd> 
<dt><b>tags.conf</b></dt> 
<dd>different tags setup</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>The following files could be placed locally in the working directory:</dd>
</dl> <dl> 
<dt><b>.keywords</b></dt> 
<dd>file with keywords (see <b>--keywords-file</b>)</dd> 
<dt><b>.rank</b></dt> 
<dd>file with ranks (see <b>--contact-sheet-rank-file</b>)</dd>
</dl>  <h2>BUGS</h2>
<p>If you found some bug or have some nice propositions, you are welcome. Additionally, please, read the section RESTRICTIONS in file README.</p>
<dl> 
<dt>1.</dt> 
<dd>It seems that on FreeBSD 6, Perl versions 5.8.x exhibits a bug that causes <b>renrot</b> to crash. The overal amount of memory for the perl process increasing up to the user datasize limit (in FreeBSD default is 512M). <p>It seems to be a bug in perl's own malloc implementation. The bug should not occur in any perl which uses the system malloc (unless the system malloc has the same bug).</p> <p><b>renrot</b> aborts with the error message:</p> </dd>
</dl> 
<p>Out of memory during &quot;large&quot; request for XXXX bytes ...</p> <p>This, however, does not happen with Perl v.5.6.x</p> <dl> 
<dt>2.</dt> 
<dd>Some versions of ImageMagick render contact sheets incorrectly. it seems it is the question to ImageMagick.</dd>
</dl> <h2>AUTHORS</h2>
<p>Copyright 2005-2012, Zeus Panchenko, Andy Shevchenko.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm), <b><a href="/docs/linux/man/1-exiftool/">exiftool</a></b>(1), <b><a href="/docs/linux/man/1-jpegtran/">jpegtran</a></b>(1), <b>Image::Magick</b>(3pm)</p>
