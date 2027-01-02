---
title: "exif(1)"
name: "exif"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exif/"
description: "exif – shows EXIF information in JPEG files"
---

<p>exif – shows EXIF information in JPEG files</p> <h2>SYNOPSIS</h2>
<pre><code>exif [ OPTION ] [ file... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>exif</b> is a small command-line utility to show and change EXIF information in JPEG files.</p>
<p>Most digital cameras produce EXIF files, which are JPEG files with extra tags that contain information about the image. The <b>exif</b> command-line utility allows you to read EXIF information from and write EXIF information to those files. <b>exif</b> internally uses the <b>libexif</b> library.</p>
<p>Each input file given on the command line is acted upon in turn, using all the options given. Execution will be aborted immediately if one file is not readable or does not contain EXIF tags.</p>
<p>As EXIF tags are read, any unknown ones are discarded and known ones are automatically converted into the correct format, if they aren't already. Corrupted MakerNote tags are also removed, but no format changes are made.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Display the <b>exif</b> version number.</dd> 
<dt><b>-i, --ids</b></dt> 
<dd>Show ID numbers instead of tag names.</dd> 
<dt><b>-t, --tag=</b><i>TAG</i></dt> 
<dd>Select only this <i>TAG</i>. <i>TAG</i> is the tag title, the short tag name, or the tag number (hexadecimal numbers are prefixed with 0x), from the IFD specified with --ifd. The tag title is dependent on the current locale, whereas name and number are locale-independent.</dd> 
<dt><b>--ifd=</b><i>IFD</i></dt> 
<dd>Select a tag or tags from this <i>IFD</i>. Valid IFDs are &quot;0&quot;, &quot;1&quot;, &quot;EXIF&quot;, &quot;GPS&quot;, and &quot;Interoperability&quot;. Defaults to &quot;0&quot;.</dd> 
<dt><b>-l, --list-tags</b></dt> 
<dd>List all known EXIF tags and IFDs. A JPEG image must be provided, and those tags which appear in the file are shown with an asterisk in the corresponding position in the list.</dd> 
<dt><b>-|, --show-mnote</b></dt> 
<dd>Show the contents of the MakerNote tag. The contents of this tag are nonstandard (and often undocumented) and may therefore not be recognized, or if they are recognized they may not necessarily be interpreted correctly.</dd> 
<dt><b>--remove</b></dt> 
<dd>Remove the tag or (if no tag is specified) the entire IFD.</dd> 
<dt><b>-s, --show-description</b></dt> 
<dd>Show description of tag. The --tag option must also be given.</dd> 
<dt><b>-e, --extract-thumbnail</b></dt> 
<dd>Extract the thumbnail, writing the thumbnail image to the file specified with --output.</dd> 
<dt><b>-r, --remove-thumbnail</b></dt> 
<dd>Remove the thumbnail from the image, writing the new image to the file specified with --output.</dd> 
<dt><b>-n, --insert-thumbnail=</b><i>FILE</i></dt> 
<dd>Insert <i>FILE</i> as thumbnail. No attempt is made to ensure that the contents of <i>FILE</i> are in a valid thumbnail format.</dd> 
<dt><b>--no-fixup</b></dt> 
<dd>Do not attempt to fix EXIF specification violations when reading tags. When used in conjunction with --create-exif, this option inhibits the creation of the mandatory tags. <b>exif</b> will otherwise remove illegal or unknown tags, add some mandatory tags using default values, and change the data type of some tags to match that required by the specification.</dd> 
<dt><b>-o, --output=</b><i>FILE</i></dt> 
<dd>Write output image to <i>FILE</i>. If this option is not given and an image file must be written, the name used is the same as the input file with the suffix &quot;.modified.jpeg&quot;.</dd> 
<dt><b>--set-value=</b><i>VALUE</i></dt> 
<dd>Set the data for the tag specified with --tag and --ifd to <i>VALUE</i>. Compound values consisting of multiple components are separated with spaces.</dd> 
<dt><b>-c, --create-exif</b></dt> 
<dd>Create EXIF data if it does not exist. Mandatory tags are created with default values unless the --no-fixup option is given. This option can be used instead of specifying an input file name in most cases, to operate on the default values of the mandatory set of EXIF tags. In this case, the --output option has no effect and no file is written.</dd> 
<dt><b>-m, --machine-readable</b></dt> 
<dd>Produce output in a machine-readable (tab-delimited) format. The --xml-output and --machine-readable options are mutually exclusive.</dd> 
<dt><b>-w, --width=</b><i>N</i></dt> 
<dd>Set the maximum width of the output to N characters (default 80). This does not apply to some output formats (e.g. XML).</dd> 
<dt><b>-x, --xml-output</b></dt> 
<dd>Produce output in an XML format (when possible). The --xml-output and --machine-readable options are mutually exclusive. Note that the XML schema changes with the locale, and it sometimes produces invalid XML. This option is not recommended.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Show debugging messages. Also, when processing a file that contains corrupted data, this option causes <b>exif</b> to attempt to continue processing. Normally, corrupted data causes an abort.</dd>
</dl> <h3>Help options</h3>
<dl> 
<dt><b>-?, --help</b></dt> 
<dd>Show help message.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Display all recognized EXIF tags in an image and the tag contents, with bad tags fixed:</p>

<p>exif image.jpg</p>
<p>Display a table listing all known EXIF tags and whether each one exists in the given image:</p>

<p>exif --list-tags --no-fixup image.jpg</p>
<p>Display details on all XResolution tags found in the given image:</p>

<p>exif --tag=XResolution --no-fixup image.jpg</p>
<p>Display the raw contents of the &quot;Model&quot; tag in the given image (with a newline character appended):</p>

<p>exif --ifd=0 --tag=Model --machine-readable image.jpg</p>
<p>Extract the thumbnail into the file thumbnail.jpg:</p>

<p>exif --extract-thumbnail --output=thumbnail.jpg image.jpg</p>
<p>Display a list of the numeric values of only the EXIF tags in the thumbnail IFD (IFD 1) and the tag values:</p>

<p>exif --ids --ifd=1 --no-fixup image.jpg</p>
<p>Display the meaning of tag 0x9209 in the &quot;EXIF&quot; IFD according to the EXIF specification:</p>

<p>exif --show-description --ifd=EXIF --tag=0x9209</p>
<p>Add an Orientation tag with value &quot;Bottom-left&quot; (4) to an existing image, leaving the existing tags untouched:</p>

<p>exif --output=new.jpg --ifd=0 --tag=0x0112 --set-value=4 --no-fixup image.jpg</p>
<p>Add a YCbCr Sub-Sampling tag with value 2,1 (a.k.a YCbCr 4:2:2) to an existing image and fix the existing tags, if necessary:</p>

<p>exif --output=new.jpg --tag=YCbCrSubSampling --ifd=0 --set-value='2 1' image.jpg</p>
<p>Remove the &quot;User Comment&quot; tag from an image:</p>

<p>exif --output=new.jpg --remove --tag=&quot;User Comment&quot; --ifd=EXIF image.jpg</p>
<p>Display a table with all known EXIF tags, highlighting mandatory ones:</p>

<p>exif -cl</p> <h2>AUTHOR</h2>
<p><b>exif</b> was written by Lutz Mueller &lt;lutz@users.sourceforge.net&gt; and numerous contributors. This man page is Copyright © 2002-2012 Thomas Pircher, Dan Fandrich and others.</p> <h2>SEE ALSO</h2>
<p><a href="https://libexif.github.io/"><b>https://libexif.github.io/</b></a></p>
