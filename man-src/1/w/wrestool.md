---

title: "wrestool(1)"
name: "wrestool"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wrestool/"
description: "wrestool – extract resources from Microsoft Windows(R) binaries"
---

<p>wrestool – extract resources from Microsoft Windows(R) binaries</p> <h2>SYNOPSIS</h2>
<pre><code>wrestool [OPTIONS]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>wrestool</b> command. This manual page was written for the Debian GNU distribution because the original program does not have a manual page.</p>
<p>Wrestool reads 16- or 32-bit Microsoft Windows(R) binaries and lists or extracts the resources they contain. Some resources require processing before they can be written to files; wrestool is able to do this with icon and cursor resources.</p>
<p>Filters, specified as command line options, control what resources to extract.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
<dl> 
<dt><b>-x, --extract</b></dt> 
<dd>Extract resources. (By default, resources will be extracted to standard out if --output was not specified.)</dd> 
<dt><b>-l, --list</b></dt> 
<dd>Output list of resources (default).</dd> 
<dt><b>-t, --type=[+|-]ID</b></dt> 
<dd>Resource type identifier of affected resources. If preceded with a dash (``-''), id must be numeric; if preceded with a plus sign (``+''), id must be a string. <p>The type ID may also be the name of a resource type. (If this is the case, a leading dash or plus sign may not be included.) A list of resource types can be found in the ``Resource Types'' section.</p> </dd> 
<dt><b>-n, --name=[+|-]ID</b></dt> 
<dd>Resource name identifier of affected resources. Like the --type option, a leading dash or plus sign controls the datatype of the id.</dd> 
<dt><b>-L, --language=[+|-]ID</b></dt> 
<dd>Resource language identifier. Has no effect when processing 16-bit libraries.</dd> 
<dt><b>-a, --all</b></dt> 
<dd>Perform operation on all resource (default).</dd> 
<dt><b>-o, --output=PATH</b></dt> 
<dd>Where to place extracted resources. If ``PATH'' does not refer to an existing directory, and does not end with a slash (``/''), all output will be written to the file ``PATH''. (This means that if you extract multiple resources, PATH will contain the last resource only.)</dd> 
<dt><b>-R, --raw</b></dt> 
<dd>Do not parse resource contents - extract raw data. (This option will probably be replaced with --format=raw in future version of icoutils.)</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Explain what is being done. The verbose option may be specified more than once, like ``-vv'', to make wrestool even more verbose.</dd> 
<dt><b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>RESOURCE TYPES</h2>
<p>The wrestool program recognizes the resource types listed below. The ids of these resources are always numeric and not strings.</p>
<dl> 
<dt><b>cursor (1)</b></dt> 
<dd>A single cursor bitmap image. Read as part of group_cursor resources.</dd> 
<dt><b>bitmap (2)</b></dt> 
<dd>A bitmap image.</dd> 
<dt><b>icon (3)</b></dt> 
<dd>A single icon bitmap image. Read as part of group_icon resources. This resource is similar to cursor resources; cursors contain four additional bytes of hotspot coordinates.</dd> 
<dt><b>menu (4)</b></dt> 
<dd>Resources for menus (in popup and menubars). Currently wrestool does not support this resource type.</dd> 
<dt><b>dialog (5)</b></dt> 
<dd>Definitions (widgets with locations) for dialog boxes. Currently wrestool does not support this resource type.</dd> 
<dt><b>string (6)</b></dt> 
<dd>The string table resource, containing a number of unicode strings. Currently wrestool does not support this resource type.</dd> 
<dt><b>fontdir (7)</b></dt> 
<dd>The font directory, containing information on a number of font resources (8). Non-TTF font (.FON) files are actually libraries with resources in them. Currently wrestool does not support this resource type.</dd> 
<dt><b>font (8)</b></dt> 
<dd>A single font - the contents of a .FNT file. Read as part of fontdir resources. Currently wrestool does not support this resource type.</dd> 
<dt><b>accelerator (9)</b></dt> 
<dd>Keyboard accelerator tables. Currently wrestool does not support this resource type.</dd> 
<dt><b>rcdata (10)</b></dt> 
<dd>Arbitrary resource data, user-defined. There are no restrictions to the format of these resources.</dd> 
<dt><b>messagelist (11)</b></dt> 
<dd>Not supported.</dd> 
<dt><b>group_cursor (12)</b></dt> 
<dd>A set of cursors. With a few modifications (and with cursor resources), this resource can be extracted as a .CUR file.</dd> 
<dt><b>group_icon (14)</b></dt> 
<dd>A set of icons. With a few modifications (and with icons resources), this resource can be extracted as a .ICO file.</dd> 
<dt><b>version (16)</b></dt> 
<dd>Version information, stored as binary data. Could be extracted without modifications, but the data is of probably little use. Currently wrestool does not support this resource type.</dd> 
<dt><b>dlginclude (17)</b></dt> 
<dd>Not supported.</dd> 
<dt><b>plugplay (19)</b></dt> 
<dd>Not supported.</dd> 
<dt><b>vxd (20)</b></dt> 
<dd>Not supported.</dd> 
<dt><b>anicursor (21)</b></dt> 
<dd>Animated cursors. Currently wrestool does not support animated cursor or icons, nor does icotool.</dd> 
<dt><b>aniicon (22)</b></dt> 
<dd>Animated icons. I have only seen these in Windows(R) 3.x. Currently wrestool does not support animated cursor or icons, nor does icotool.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List all resources in file `write.exe': <br/> $ <b>wrestool -l write.exe</b> <br/> --type=3 --name=1 --lang=1033 [type=icon offset=0x3120 size=752] <br/> --type=3 --name=2 --lang=1033 [type=icon offset=0x3410 size=304] <br/> --type=14 --name=1 --lang=1033 [type=group_icon offset=0x3540 size=34] <br/> --type=16 --name=1 --lang=1033 [type=version offset=0x3564 size=808]</p>
<p>List all (group-) icon resource in file `write.exe': <br/> $ <b>wrestool -l --type=group_icon write.exe</b> <br/> --type=14 --name=1 --lang=1033 [type=group_icon offset=0x3540 size=34]</p>
<p>Extract all icons to current directory, naming the destination files `write.exe_T_N.ico': <br/> $ <b>wrestool -x --output=. -t14 write.exe</b> <br/> $ <b>ls *.ico</b> <br/> write.exe_14_1.ico</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-extresso/">extresso</a></b>(1), <b><a href="/docs/linux/man/1-genresscript/">genresscript</a></b>(1), <b><a href="/docs/linux/man/1-icotool/">icotool</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Colin Watson &lt;cjwatson@debian.org&gt; for the Debian GNU system (but may be used by others). It was later modified by Oskar Liljeblad &lt;oskar@osk.mine.nu&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001 Colin Watson</p>
<p>Copyright © 2001 Oskar Liljeblad</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>TRADEMARKS</h2>
<p>Windows is a registered trademark of Microsoft Corporation in the United States and other countries.</p>
