---

title: "mimetype(1)"
name: "mimetype"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mimetype/"
description: "mimetype – Determine file type"
---

<p>mimetype – Determine file type</p> <h2>SYNOPSIS</h2>
<pre><code>mimetype [options] [-] files</code></pre><h2>DESCRIPTION</h2>
<p>This script tries to determine the mime type of a file using the Shared MIME-info database. It is intended as a kind of <b><i>file</i></b><i>(1)</i> work-alike, but uses mimetypes instead of descriptions.</p>
<p>If one symlinks the <i>file</i> command to <i>mimetype</i> it will behave a little more compatible, see &quot;--file-compat&quot;. Commandline options to specify alternative magic files are not implemented the same because of the conflicting data formats. Also the wording of the descriptions will differ.</p>
<p>For naming switches I followed the manpage of <b><a href="/docs/linux/man/1-file/">file</a></b>(1) version 4.02 when possible. They seem to differ completely from the spec in the 'utilities' chapter of IEEE Std 1003.1-2001 (POSIX).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Show output of all rules that match the file. <p>TODO: this method now just returns one match for each method (globs, magic, etc.).</p> </dd> 
<dt><b>-b</b>, <b>--brief</b></dt> 
<dd>Do not prepend filenames to output lines (brief mode).</dd> 
<dt><b>--database</b>=<i>mimedir</i>:<i>mimedir</i>:...</dt> 
<dd>Force the program to look in these directories for the shared mime-info database. The directories specified by the basedir specification are ignored.</dd> 
<dt><b>-d</b>, <b>--describe</b></dt> 
<dd>Print file descriptions instead of mime types, this is the default when using &quot;--file-compat&quot;.</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Print debug information about how the mimetype was determined.</dd> 
<dt><b>-f</b> <i>namefile</i>, <b>--namefile</b>=<i>namefile</i></dt> 
<dd>Read the names of the files to be examined from the file 'namefile' (one per line) before the argument list.</dd> 
<dt><b>--file-compat</b></dt> 
<dd>Make mimetype behave a little more <b><a href="/docs/linux/man/1-file/">file</a></b>(1) compatible. This is turned on automatically when you call mimetype by a link called 'file'. <p>A single '-' won't be considered a separator between options and filenames anymore, but becomes identical to &quot;--stdin&quot;. ( You can still use '--' as separator, but that is not backward compatible with the original file command. ) Also the default becomes to print descriptions instead of mimetypes.</p> </dd> 
<dt><b>-F</b> <i>string</i>, <b>--separator</b>=<i>string</i></dt> 
<dd>Use string as custom separator between the file name and its mimetype or description, defaults to ':' .</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
 
<dt><b>-u</b>, <b>--usage</b></dt> 
<dd>Print a help message and exits.</dd> 
<dt><b>-i</b>, <b>--mimetype</b></dt> 
<dd>Use mime types, opposite to &quot;--describe&quot;, this is the default when _not_ using &quot;--file-compat&quot;.</dd> 
<dt><b>-L</b>, <b>--dereference</b></dt> 
<dd>Follow symbolic links.</dd> 
<dt><b>-l</b> <i>code</i>, <b>--language</b>=<i>code</i></dt> 
<dd>The language attribute specifies a two letter language code, this makes descriptions being outputted in the specified language.</dd> 
<dt><b>-M</b>, <b>--magic-only</b></dt> 
<dd>Do not check for extensions, globs or inode type, only look at the content of the file. This is particularly useful if for some reason you don't trust the name or the extension a file has.</dd> 
<dt><b>-N</b>, <b>--noalign</b></dt> 
<dd>Do not align output fields.</dd> 
<dt><b>--output-format</b></dt> 
<dd>If you want an alternative output format, you can specify a format string containing the following escapes:  <pre>    %f for the filename
    %d description
    %m mime type
    </pre> <p>Alignment is not available when using this, you need to post-process the output to do that.</p> </dd> 
<dt><b>--stdin</b></dt> 
<dd>Determine type of content from STDIN, less powerful then normal file checking because it only uses magic typing. This will happen also if the STDIN filehandle is a pipe. <p>To use this option IO::Scalar needs to be installed.</p> </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version of the program and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>XDG_DATA_HOME</dt> 
 
<dt>XDG_DATA_DIRS</dt> 
<dd>These variables can list base directories to search for data files. The shared mime-info will be expected in the &quot;mime&quot; sub directory of one of these directories. If these are not set, there will be searched for the following directories:  <pre>    $HOME/.local/share/mime
    /usr/local/share/mime
    /usr/share/mime
    </pre> <p>See also the &quot;XDG Base Directory Specification&quot; &lt;http://freedesktop.org/Standards/basedir-spec&gt;</p> </dd>
</dl> <h2>FILES</h2>
<p>The base dir for all data files is determined by two environment variables, see &quot;ENVIRONMENT&quot;.</p>
<dl> 
<dt><i>BASE/mime/packages/SOURCE.xml</i></dt> 
<dd>All other files are compiled from these source files. To re-compile them use <b><a href="/docs/linux/man/1-update-mime-database/">update-mime-database</a>(1)</b>.</dd> 
<dt><i>BASE/mime/globs</i></dt> 
<dd>Compiled information about globs.</dd> 
<dt><i>BASE/mime/magic</i></dt> 
<dd>Compiled information about magic numbers.</dd> 
<dt><i>BASE/mime/MEDIA/SUBTYPE.xml</i></dt> 
<dd>Descriptions of a mimetype in multiple languages, used for the &quot;--describe&quot; switch.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If a file has an empty mimetype or an empty description, most probably the file doesn't exist and the given name doesn't match any globs. An empty description can also mean that there is no description available in the language you specified.</p>
<p>The program exits with a non-zero exit value if either the commandline arguments failed, a module it depends on wasn't found or the shared mime-info database wasn't accessible. See File::MimeInfo for more details.</p> <h2>TODO</h2>
<p>The '--all' switch doesn't really show all matches, but only one per mime-typing method. This needs to be implemented in the modules first.</p> <h2>BUGS</h2>
<p>If you find bugs, please file them in our Github issue tracker at &lt;https://codeberg.org/michielb/File-MimeInfo/issues&gt;.</p>
<p><b>mimetype</b> doesn't provide a switch for looking inside compressed files because it seems to me that this can only be done by un-compressing the file, something that defeats the purpose. On the other hand the option should exist for strict compatibility with <b><a href="/docs/linux/man/1-file/">file</a></b>(1). Possibly a subclass should be made for this one day.</p> <h2>AUTHOR</h2>
<p>Jaap Karssenberg &lt;pardus@cpan.org&gt; Maintained by Michiel Beijen &lt;mb@x14.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, 2012 Jaap G Karssenberg. All rights reserved. Copyright (c) 2013-2026 Michiel W. Beijen. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-file/">file</a></b>(1), <b><a href="/docs/linux/man/1-update-mime-database/">update-mime-database</a></b>(1), <b>File::MimeInfo</b>(3), &lt;http://freedesktop.org/Software/shared-mime-info&gt;</p>
