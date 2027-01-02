---
title: "ebook(1)"
name: "ebook"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ebook/"
description: "ebook – create and manipulate e-books from the command line"
---

<p>ebook – create and manipulate e-books from the command line</p> <h2>SYNOPSIS</h2>
<pre><code> ebook COMMAND arg1 arg2 --opt1 --opt2</code></pre><p>See also "EXAMPLES".</p><h2>COMMANDS</h2> <h3>&quot;adddoc&quot;</h3>
<p>Adds a documents to both the book manifest and spine.</p>
<p><i>Options</i></p>
<dl> 
<dt>&quot;--opffile&quot;</dt> 
 
<dt>&quot;--opf&quot;</dt> 
<dd>The OPF file to modify. If not specified one will be searched for in the current directory.</dd> 
<dt>&quot;--identifier&quot;</dt> 
 
<dt>&quot;--id&quot;</dt> 
<dd>The ID attribute to use for the added manifest item. This is required, and ebook will abort if it is not specified.</dd> 
<dt>&quot;--mimetype&quot;</dt> 
 
<dt>&quot;--mtype&quot;</dt> 
<dd>The mime type string to use for the added manifest item. If not specified, it will be autodetected via File::Mimeinfo::Magic. This may not result in an optimal string.</dd>
</dl>
<p><i>Example</i></p>

<pre> ebook adddoc --opf mybook.opf --id 'text-ch1' chapter1.html
</pre> <h3>&quot;additem&quot;</h3>
<p>Add an item to the book manifest, but not the spine.</p>
<p>Note that the &quot;fix&quot; command will automatically insert manifest items for any local files referenced by existing manifest items.</p>
<p><i>Options</i></p>
<dl> 
<dt>&quot;--opffile&quot;</dt> 
 
<dt>&quot;--opf&quot;</dt> 
<dd>The OPF file to modify. If not specified one will be searched for in the current directory.</dd> 
<dt>&quot;--identifier&quot;</dt> 
 
<dt>&quot;--id&quot;</dt> 
<dd>The ID attribute to use for the added manifest item. This is required, and ebook will abort if it is not specified.</dd> 
<dt>&quot;--mimetype&quot;</dt> 
 
<dt>&quot;--mtype&quot;</dt> 
<dd>The mime type string to use for the added manifest item. If not specified, it will be autodetected via File::Mimeinfo::Magic. This may not result in an optimal string.</dd>
</dl>
<p><i>Example</i></p>

<pre> ebook additem --opf mybook.opf --id 'illus-ch1' chapter1-illus.jpg
</pre> <h3>&quot;bisac&quot;</h3>
<p>Search for a BISAC code matching a case-insensitive regular expression.</p>
<p><i>Options</i></p>
<dl> 
<dt>&quot;regexp&quot;</dt> 
<dd>The first argument is taken as a regular expression to use for the search. If this is either '.' or not specified, the entire list of valid codes is printed. <p>This requires that the BISAC codes be downloaded ahead of time. (See &quot;dlbisac&quot;.)</p> </dd>
</dl> <h3>&quot;blank&quot;</h3>
<p>Create a blank e-book structure.</p>
<p><i>Options</i></p>
<dl> 
<dt>&quot;--opffile filename.opf&quot;</dt> 
 
<dt>&quot;--opf filename.opf&quot;</dt> 
<dd>Use the specified OPF file. This can also be specified as the first non-option argument, which will override this option if it exists. If no file is specified, the program will abort with an error. =item &quot;--author&quot; &quot;Author Name&quot; <p>The author of the book. If not specified, defaults to &quot;Unknown Author&quot;.</p> </dd> 
<dt>&quot;--title&quot; &quot;Title Name&quot;</dt> 
<dd>The title of the book. If not specified, defaults to &quot;Unknown Title&quot;.</dd> 
<dt>&quot;--dir directory&quot;</dt> 
 
<dt>&quot;-d directory&quot;</dt> 
<dd>Output the OPF file in this directory, creating it if necessary.</dd>
</dl>
<p><i>Example</i></p>

<pre> ebook blank newfile.opf --author &quot;Me Myself&quot; --title &quot;New File&quot;
 ebook blank --opffile newfile.opf --author &quot;Me Myself&quot; --title &quot;New File&quot;
</pre>
<p>Both of those commands have the same effect.</p> <h3>&quot;config&quot;</h3>
<p>Make changes to the EBook::Tools configuration file.</p>
<p>The configuration file itself is located as either &quot;$ENV{HOME}/.ebooktools/config.ini&quot; or as &quot;$ENV{USERPROFILE}\Application Data\EBook-Tools&quot;, depending on platform and which directory is found first. See &quot;<b>userconfigdir()</b>&quot; in EBook::Tools for details.</p>
<p><i>Arguments / Subcommands</i></p>
<p>Configuration is always handled in the format of:</p>

<pre> ebook config subcommand value
</pre>
<ul> <li>&quot;default&quot; <p>Replace any existing configuration file with a default template. This creates the file if it does not exist. This should be done once before any other configuration manipulation is done, unless a configuration file has been manually created ahead of time.</p> </li> <li>&quot;debug&quot; <p>Sets the default debugging level when no verbosity is specified. Note that verbosity can only be increased, not decreased, with the &quot;-v&quot; option.</p> </li> <li>&quot;tidysafety&quot; <p>Sets the default safety level when tidy is used. Valid values are from 0-4. See &quot;unpack&quot; for details on what each value means.</p> </li> <li>&quot;mobipids&quot; <p>A comma-separated list of Mobipocket PIDs to try to use to decrypt e-books. This value is only used if the appropriate plug-in modules or helper applications are available, as DRM is not supported natively by EBook::Tools. Note that if the PID includes a $ character, the entire PID string has to be enclosed in single quotes.</p> </li>
</ul>
<p><i>Examples</i></p>

<pre> ebook config default
 ebook config debug 2
 ebook config mobipids '1234567890,2345678$90'
</pre> <h3>&quot;convert&quot;</h3>
<p>Unpacks the ebook specified as the first argument, runs standard fixes on the contents, and repacks it into a new format in the output file specified as the second argument. Currently the only supported output format is epub, which is the format you will get irrespective of the extension you actually give the output file.</p>
<p><i>Options</i></p>

<p>All options from &quot;unpack&quot; and &quot;fix&quot; are technically valid here as well, though of course some options are nonsensical in this context and will likely break the conversion (e.g. --nosave).</p>
<p><i>Example</i></p>

<pre> ebook convert MyBook.prc MyBook.epub
 ebook convert --name MyBook.lit /home/myname/MyBook.epub
</pre> <h3>&quot;dlbisac&quot;</h3>
<p>Downloads and caches the Book Industry Study Group BISAC codes into a local database. This will destroy the existing contents of that table if this has been done previously.</p> <h3>&quot;downconvert&quot;</h3> <h3>&quot;dc&quot;</h3>
<p>If the appropriate helpers or plugins are available, write a copy of the input file with the DRM restrictions removed.</p>
<p>NOTE: no actual DRM-removal code is present in this package. This is just presents a unified interface to other programs that have that capability.</p>
<p><i>Arguments</i></p>
<ul> <li>&quot;infile&quot; <p>The first non-option argument is taken to be the input file. If not specified, the program exits with an error.</p> </li> <li>&quot;outfile&quot; <p>The second non-option argument is taken to be the output file. If not specified, the program will use a name based on the input file, appending '-nodrm' to the basename and keeping the extension. In the special case of Mobipocket files ending in '-sm', the '-sm' portion of the basename is simply removed, and nothing else is appended.</p> </li> <li>&quot;key&quot; <p>The third non-option argument is taken to be either the decryption key/PID, or in the case of Microsoft Reader (.lit) files, the &quot;keys.txt&quot; file containing the decryption keys.</p> <p>If not specified, this will be looked up from the configuration file. Convertlit keyfiles will be looked for in standard locations. If no key is found, the command aborts and exits with an error.</p> </li>
</ul>
<p><i>Example</i></p>

<pre> ebook downconvert NewBook.lit NewBook-readable.lit mykeys.txt
 ebook dc MyBook-sm.prc
</pre> <h3>&quot;fix&quot;</h3>
<p>Find and fix problems with an e-book, including enforcing a standard specification and ensuring that all linked objects are present in the manifest.</p>
<p><i>Options</i></p>
<dl> 
<dt>&quot;--opffile filename.opf&quot;</dt> 
 
<dt>&quot;--opf filename.opf&quot;</dt> 
<dd>Use the specified OPF file. This can also be specified as the first non-option argument, which will override this option if it exists. If no file is specified, one will be searched for.</dd> 
<dt>&quot;--oeb12&quot;</dt> 
<dd>Force the OPF to conform to the OEB 1.2 standard. This is the default.</dd> 
<dt>&quot;--opf20&quot;</dt> 
<dd>Force the OPF to conform to the OPF 2.0 standard. If both this and &quot;--oeb12&quot; are specified, the program will abort with an error.</dd> 
<dt>&quot;--mobi&quot;</dt> 
<dd>Correct Mobipocket-specific elements, creating an output element to force UTF-8 output if one does not yet exist.</dd> 
<dt>&quot;--erotic&quot; or &quot;--sex&quot;</dt> 
<dd>Enable special handling for erotic fiction (most notably special subject normalization rules).</dd> 
<dt>&quot;--names&quot;</dt> 
<dd>Normalize names to standard capitalization and format (primary name display is &quot;First Middle Last&quot;, but file-as is &quot;Last, First Middle&quot;. <p>This is not done by default as it can damage unusual but correct names.</p> </dd>
</dl> <h3>&quot;genepub&quot;</h3>
<p>Generate a .epub book from existing OPF data.</p>
<p><i>Options</i></p>
<dl> 
<dt>&quot;--input filename.opf&quot;</dt> 
 
<dt>&quot;--i filename.opf&quot;</dt> 
 
<dt>&quot;--opffile filename.opf&quot;</dt> 
 
<dt>&quot;--opf filename.opf&quot;</dt> 
<dd>Use the specified OPF file. If no file is specified, one will be searched for.</dd> 
<dt>&quot;--output bookname.epub&quot;</dt> 
 
<dt>&quot;-o bookname.epub&quot;</dt> 
<dd>Use the specified name for the final output file. This can also be specified as the first non-option argument, which will override this option if it exists. If not specified, the book will have the same filename as the OPF file, with the extension changed to &quot;.epub&quot;.</dd> 
<dt>&quot;--dir directory&quot;</dt> 
 
<dt>&quot;-d directory&quot;</dt> 
<dd>Output the final .epub book into the specified directory. The default is to use the current working directory.</dd>
</dl>
<p><i>Example</i></p>

<pre> ebook genepub mybook.opf -o my_special_book.epub -d ../epubbooks
</pre>
<p>or in the simplest case:</p>

<pre> ebook genepub
</pre> <h3>&quot;genimp&quot;</h3>
<p>Generate a eBookwise .imp book from a .RES directory</p>
<p><i>Options</i></p>
<dl> 
<dt>&quot;--input DIRNAME.RES&quot;</dt> 
 
<dt>&quot;-i DIRNAME.RES&quot;</dt> 
<dd>Specifies the resource directory to use for input. A valid resource directory will contain at least a &quot;RSRC.INF&quot; file, a &quot;DATA.FRK&quot; file, and several other files with four-capital-letter filenames. <p>This can also be specified as the first non-option argument, which will override this option if it exists. If not specified, the current directory will be used.</p> </dd> 
<dt>&quot;--output bookname.epub&quot;</dt> 
 
<dt>&quot;-o bookname.epub&quot;</dt> 
<dd>Use the specified name for the final output file. If not specified, the book will have the same filename as the input, with the extension changed to &quot;.imp&quot;.</dd>
</dl>
<p><i>Examples</i></p>

<pre> ebook genimp MyUnpackedBook.RES MyBook.imp
 ebook genimp --resdir ../MyUnpackedBook.RES -f imp/MyBook.imp
</pre> <h3>&quot;genmobi&quot;</h3>
<p>Generate a Mobipocket .mobi/.prc book from OPF, HTML, or ePub input.</p>
<p><i>Options</i></p>
<dl> 
<dt>&quot;--input filename&quot;</dt> 
 
<dt>&quot;--i filename&quot;</dt> 
<dd>Use the specified file for input. Valid formats are OPF, HTML, and ePub. This can also be specified as the first non-option argument, which will override this option if it exists. If no file is specified, an OPF file in the current directory will be searched for.</dd> 
<dt>&quot;--output bookname.prc&quot;</dt> 
 
<dt>&quot;-o bookname.prc&quot;</dt> 
<dd>Use the specified name for the final output file. If not specified, the book will have the same filename as the input file, with the extension changed to &quot;.mobi&quot; (this file is always created by &quot;mobigen&quot;, specifying a different filename only causes it to be renamed afterwards). <p>This can also be specified as the second non-option argument, which will override this option if it exists.</p> </dd> 
<dt>&quot;--dir directory&quot;</dt> 
 
<dt>&quot;-d directory&quot;</dt> 
<dd>Output the final book into the specified directory. The default is to use the current working directory, which is where &quot;mobigen&quot; will always place it initially; if specified this only forces the file to be moved after generation.</dd> 
<dt>&quot;--compression x&quot;</dt> 
 
<dt>&quot;-c x&quot;</dt> 
<dd>Use the specified compression level &quot;x&quot;, where 0 is no compression, 1 is PalmDoc compression, and 2 is HUFF/CDIC compression. If not specified, defaults to 1 (PalmDoc compression).</dd>
</dl>
<p><i>Example</i></p>

<pre> ebook genmobi mybook.opf -o my_special_book.prc -d ../mobibooks
 ebook genmobi mybook.html mybook.prc -c2
</pre>
<p>or in the simplest case:</p>

<pre> ebook genmobi
</pre> <h3>&quot;genncx&quot;</h3>
<p>Given an OPF file, creates a NCX-format table of contents from the package unique-identifier, the dc:title, dc:creator, and spine elements, and then add the NCX entry to the manifest if it is not already referenced.</p>
<p>The OPF file will be cleaned to OPF20 format before this happens.</p>
<p><i>Options</i></p>
<dl> 
<dt>&quot;--opffile filename.opf&quot;</dt> 
 
<dt>&quot;--opf filename.opf&quot;</dt> 
<dd>Use the specified OPF file. This can also be specified as the first non-option argument, which will override this option if it exists. If no file is specified, one will be searched for.</dd>
</dl> <h3>&quot;impmeta&quot;</h3>
<p>Set specific metadata values in an ETI .imp file.</p>
<p><i>Options</i></p>
<ul> <li>&quot;--input filename.imp&quot;</li> <li>&quot;-i filename.imp&quot; <p>Specify the input filename. This can also be specified as the first argument, in which case the -i option will be ignored.</p> </li> <li>&quot;--output modified.imp&quot;</li> <li>&quot;-o modified.imp&quot; <p>Specify the output filename. If not specified, the input file will be overwritten.</p> </li> <li>&quot;--identifier&quot; <p>Specify the identifier metadata.</p> </li> <li>&quot;--category&quot;</li> <li>&quot;--cat&quot; <p>Specify the category metadata.</p> </li> <li>&quot;--subcategory&quot;</li> <li>&quot;--subcat&quot; <p>Specify the subcategory metadata.</p> </li> <li>&quot;--title&quot; <p>Specify the title metadata.</p> </li> <li>&quot;--lastname&quot; <p>Specify the author last name metadata.</p> </li> <li>&quot;--middlename&quot; <p>Specify the author middle name metadata.</p> </li> <li>&quot;--firstname&quot; <p>Specify the author first name metadata. Note that IMP files commonly place the full name in this component, and leave the middlename and lastname entries blank.</p> </li>
</ul>
<p><i>Examples</i></p>

<pre> ebook impmeta mybook.imp --title 'Fixed Title' --lastname 'John Q. Brandy'
 ebook impmeta -i mybook.imp -o fixed.imp --title 'Fixed Title'
</pre> <h3>&quot;setcover&quot;</h3>
<p>Sets the cover image</p>
<p>Takes as a single argument the href of the file to use.</p>
<p><i>Options</i></p>
<ul> <li>&quot;--opffile&quot;</li> <li>&quot;--opf&quot; <p>Specifies the OPF file to modify. If not specified, the script will attempt to find one</p> </li> <li>&quot;--identifier&quot;</li> <li>&quot;--id&quot; <p>Specifies the ID to assign to the associated manifest item.</p> </li>
</ul> <h3>&quot;setmeta&quot;</h3>
<p>Set specific metadata values on an OPF file, creating a new entry if none exists.</p>
<p>Both the element to set and the value are specified as additional arguments, not as options.</p>
<p>The elements that can be set are currently:</p>
<dl> 
<dt>author</dt> 
 
<dt>date</dt> 
 
<dt>description</dt> 
 
<dt>publisher</dt> 
 
<dt>rights</dt> 
 
<dt>series</dt> 
 
<dt>subject</dt> 
 
<dt>title</dt> 
 
<dt>type</dt> 

</dl>
<p>The 'series' values can take an extra argument containing the series index position.</p>
<p>The 'subject' elements can be added multiple times (including in a single command-line, though --id will only set the ID on the first one specified). Other entries will be overwritten.</p>
<p>The element argument can be shortened to the minimum number of letters necessary to uniquely identify it.</p>
<p><i>Options</i></p>
<ul> <li>&quot;--opffile&quot; =item * &quot;--opf&quot; <p>Specifies the OPF file to modify. If not specified, the script will attempt to find one in the current directory.</p> </li> <li>&quot;--delete&quot; <p>Allows the deletion of subject and series metadata. Has no effect on other elements.</p> </li> <li>&quot;--fileas&quot; <p>Specifies the 'file-as' attribute when setting an author. Has no effect on other elements.</p> </li> <li>&quot;--identifier&quot;</li> <li>&quot;--id&quot; <p>Specifies the ID to assign to the element.</p> </li>
</ul>
<p><i>Examples</i></p>

<pre> ebook setmeta series 'Some Other Series' 03
 ebook setmeta title 'My Great Title'
 ebook setmeta t 'My Great Title'
 ebook --opf newfile.opf setmeta author 'John Smith' --fileas 'Smith, John' --id mainauthor
</pre> <h3>&quot;splitmeta&quot;</h3>
<p>Split the &lt;metadata&gt;...&lt;/metadata&gt; block out of a pseudo-HTML file that contains one.</p> <h3>&quot;splitpre&quot;</h3>
<p>Split &lt;pre&gt;...&lt;/pre&gt; blocks out of an existing HTML file, wrapping each one found into a separate HTML file.</p>
<p>The first non-option argument is taken to be the input file. The second non-option argument is taken to be the basename of the output files.</p> <h3>&quot;stripscript&quot;</h3>
<p>Strips &lt;script&gt;...&lt;/script&gt; blocks out of a HTML file.</p>
<p>The first non-option argument is taken to be the input file. The second non-option argument is taken to be the output file. If the latter is not specified, the input file will be overwritten.</p>
<p><i>Options</i></p>
<dl> 
<dt>•</dt> 
<dd>&quot;--noscript&quot; <p>Strips &lt;noscript&gt;...&lt;/noscript&gt; blocks as well.</p> </dd>
</dl> <h3>&quot;tidyxhtml&quot;</h3>
<p>Run tidy on a HTML file to enforce valid XHTML output (required by the OPF 2.0 specification).</p> <h3>&quot;tidyxml&quot;</h3>
<p>Run tidy an a XML file (for neatness).</p> <h3>&quot;unpack_ebook&quot;</h3>
<p>Unpacks an ebook into its component parts, creating an OPF for them if necessary.</p>
<p><i>Options</i></p>
<dl> 
<dt>&quot;--input&quot; =item &quot;-i&quot;</dt> 
<dd>The filename of the ebook to unpack. This can also be specified as the first non-option argument, in which case it will override the option if it exists.</dd> 
<dt>&quot;--dir&quot; =item &quot;-d&quot;</dt> 
<dd>The directory to unpack into, which will be created if it does not exist, defaulting to the filename with the extension removed. This can also be specified as the second non-option argument, in which case it will override the option if it exists.</dd> 
<dt>&quot;--format&quot;</dt> 
<dd>The unpacking routines should autodetect the type of book under normal conditions. If autodetection fails, a format can be forced here. See EBook::Tools::Unpack for a list of available formats.</dd> 
<dt>&quot;--htmlconvert&quot;</dt> 
<dd>Attempt to convert the extracted text to HTML. This is obviously only of value if the format doesn't use HTML normally.</dd> 
<dt>&quot;--raw&quot;</dt> 
<dd>This causes a lot of raw, unparsed, unmodified data to be dumped into the directory along with everything else. It's useful for debugging exactly what was in the file being unpacked, but not for much else.</dd> 
<dt>&quot;--author&quot;</dt> 
<dd>Set the primary author of the unpacked e-book, overriding what is detected. Not all e-book formats contain author metadata, and if none is found and this is not specified the primary author will be set to 'Unknown Author'.</dd> 
<dt>&quot;--title&quot;</dt> 
<dd>Set the title of the unpacked e-book, overriding what is detected. A title will always be detected in some form from the e-book, but the exact text can be overridden here.</dd> 
<dt>&quot;--opffile&quot;</dt> 
 
<dt>&quot;--opf&quot;</dt> 
<dd>The filename of the OPF metadata file that will be generated. If not specified, defaults to &quot;content.opf&quot;.</dd> 
<dt>&quot;--tidy&quot;</dt> 
<dd>Run tidy on any HTML output files to convert them to valid XHTML. Be warned that this can occasionally change the formatting, as Tidy isn't very forgiving on certain common tricks (such as empty &lt;pre&gt; elements with style elements) that abuse the standard.</dd> 
<dt>&quot;--tidycmd&quot;</dt> 
<dd>The tidy executable name. This has to be a fully qualified pathname if tidy isn't on the path. Defaults to 'tidy'.</dd> 
<dt>&quot;--tidysafety&quot;</dt> 
<dd>The safety level to use when running tidy (default is 1). Potential values are:</dd> 
<dt>&quot;$tidysafety &lt; 1&quot;:</dt> 
<dd>No checks performed, no error files kept, works like a clean tidy -m <p>This setting is DANGEROUS!</p> </dd> 
<dt>&quot;$tidysafety == 1&quot;:</dt> 
<dd>Overwrites original file if there were no errors, but even if there were warnings. Keeps a log of errors, but not warnings.</dd> 
<dt>&quot;$tidysafety == 2&quot;:</dt> 
<dd>Overwrites original file if there were no errors, but even if there were warnings. Keeps a log of both errors and warnings.</dd> 
<dt>&quot;$tidysafety == 3&quot;:</dt> 
<dd>Overwrites original file only if there were no errors or warnings. Keeps a log of both errors and warnings.</dd> 
<dt>$tidysafety = 4&gt;:</dt> 
<dd>Never overwrites original file. Keeps a log of both errors and warnings.</dd>
</dl>
<p><i>Examples</i></p>

<pre> ebook unpack mybook.pdb My_Book --author &quot;By Me&quot;
 ebook unpack -i mybook.pdb -d My_Book --author &quot;By Me&quot;
</pre>
<p>Both of the above commands do the same thing</p> <h2>EXAMPLES</h2>
<pre> ebook splitmeta book.html mybook.opf
 ebook tidyxhtml book.html
 ebook tidyxml mybook.opf
 ebook fix mybook.opf --oeb12 --mobi
 ebook genepub
 ebook blank newbook.opf --title &quot;My Title&quot; --author &quot;My Name&quot;
 ebook adddoc myfile.html
 ebook fix newbook.opf --opf20 -v
 ebook genepub
 ebook unpack mybook.pdb my_book
 cd my_book
 ebook addoc new_document.html
 ebook fix
 ebook genepub
</pre> <h2>BUGS/TODO</h2>
<ul> <li>Need to implement a one-pass conversion from one format to another. This will wait until more formats are supported by the underlying modules, however.</li> <li>Documentation is incomplete</li> <li>Not all configuration file options are actually used</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2008 Zed Pobre</p> <h2>LICENSE</h2>
<p>Licensed to the public under the terms of the GNU GPL, version 2.</p>
