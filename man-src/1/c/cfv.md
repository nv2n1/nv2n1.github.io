---

title: "cfv(1)"
name: "cfv"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cfv/"
description: "cfv – Verify file consistency with .sfv, .csv, .crc, .md5, md5sum, sha1sum, sha224sum, sha256sum, sha384sum, sha512sum, .torrent, par, or par2 files"
---

<p>cfv – Verify file consistency with .sfv, .csv, .crc, .md5, md5sum, sha1sum, sha224sum, sha256sum, sha384sum, sha512sum, .torrent, par, or par2 files</p> <h2>SYNOPSIS</h2>
<pre><code>cfv [-p dir] [-v|-V|-VV|-q|-Q] [--progress VAL] [-r|-rr|-R] [-l|-L] [-n|-N] [--renameformat &lt;s&gt;] [-s|-S] [-zz|-z|-Z|-ZZ] [-T|-C] [-m|-M] [-i|-I] [-u|-uu|-U] [--encoding &lt;e&gt;] [--unquote &lt;b&gt;] [--fixpaths &lt;s&gt;] [--strippaths &lt;p&gt;] [--showpaths &lt;i&gt;] [--list/--list0 &lt;l&gt;] [--announceurl &lt;u&gt;] [--piece_size_pow2 &lt;n&gt;] [--private_torrent] [-t type] [-f file] [files...]</code></pre><h2>DESCRIPTION</h2>
<p><b>cfv</b> verifies that the files you have are the same as those that the were used to create the checksum file.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Enable printing of extra messages.</dd> 
<dt>-V</dt> 
<dd>Disable printing of extra messages. (default)</dd> 
<dt>-VV</dt> 
<dd>Like -V, but don't print status line at end either.</dd> 
<dt>-q</dt> 
<dd>Like -VV, but not even error messages are printed. Check the exit status.</dd> 
<dt>-Q</dt> 
<dd>Only status lines are printed, but not individual errors.</dd> 
<dt>--progress VAL</dt> 
<dd>Set when cfv should display progress bars. If no, progress bars are never displayed. If auto, progress bars are displayed when the output is to a tty.(default) If yes, progress is always displayed.</dd> 
<dt>-r</dt> 
<dd>Recursive mode 1. In create mode, make separate chksum files for each dir.</dd> 
<dt>-rr</dt> 
<dd>Recursive mode 2. In create mode make a single file with deep listing in it. Both recursive modes are equivalent for test mode.</dd> 
<dt>-R</dt> 
<dd>Disable recursive mode (default)</dd> 
<dt>-l</dt> 
<dd>Follow directory symlinks in recursive mode. (default)</dd> 
<dt>-L</dt> 
<dd>Don't follow directory symlinks in recursive mode.</dd> 
<dt>-T</dt> 
<dd>Set test mode. (default)</dd> 
<dt>-C</dt> 
<dd>Set create mode.</dd> 
<dt>-m</dt> 
<dd>Check only for missing files (don't compare checksums)</dd> 
<dt>-M</dt> 
<dd>Check checksums (default)</dd> 
<dt>-n</dt> 
<dd>Rename bad files. With -s, also renames misnamed files to the correct name.</dd> 
<dt>-N</dt> 
<dd>Don't rename bad files (default)</dd> 
<dt>--renameformat string</dt> 
<dd>Format string to use with -n option. Simply, put any of the 4 strings %(fullname)s, %(name)s, %(ext)s, and %(count)i in the format string, along with whatever other text you wish. <br/> The default is '%(name)s.bad-%(count)i%(ext)s' <br/> In detail, this is a standard python format string with mapping that contains {'fullname': original filename, 'name': fullname minus extension, 'ext': extension(including .), 'count': rename attempt}. If the format string does not contain count, then cfv will append '-%(count)i' to the filename if the first attempt fails.</dd> 
<dt>-s</dt> 
<dd>Search for misnamed files. No effect in create mode. Also, keep in mind that using -m together with -s will do nothing if the checksum type doesn't include filesizes, and if it does, can give false positives if some files have the same size.</dd> 
<dt>-S</dt> 
<dd>Don't search for misnamed files. (default)</dd> 
<dt>-i</dt> 
<dd>Ignore case. Currently has no effect in create mode.</dd> 
<dt>-I</dt> 
<dd>Don't ignore case (default)</dd> 
<dt>-u</dt> 
<dd>Show unverified files. If no files in a directory are verified, shows dir/*. If no files in a directory or its subdirs are verified, shows dir/**. Has no effect in create mode.</dd> 
<dt>-uu</dt> 
<dd>Show each unverified file individually, no special directory handling. Has no effect in create mode.</dd> 
<dt>-U</dt> 
<dd>Don't show unverified files (default)</dd> 
<dt>-zz</dt> 
<dd>Force making/reading checksum files as gzipped files, even if not ending in .gz (mainly useful for &quot;-f -&quot;)</dd> 
<dt>-z</dt> 
<dd>Make gzipped files in create mode.</dd> 
<dt>-Z</dt> 
<dd>Don't create gzipped files automatically. (default)</dd> 
<dt>-ZZ</dt> 
<dd>Never use gzip, even if file ends in &quot;.gz&quot;.</dd> 
<dt>--encoding ENCODING</dt> 
<dd>Specify the encoding to use when reading/writing checksum files. This can be any valid encoding name recognized by Python, or one of the following special values.</dd>
</dl> <dl> 
<dt>raw</dt> 
<dd>Read/write as raw byte streams. May be useful for handling invalid filenames on disk or within a checksum file. (For text based checksum file formats, this is how cfv versions prior to 2.0 behaved.)</dd> 
<dt>auto</dt> 
<dd>The default. For checksum file formats that specify their encoding explicitly, that value is used. For text checksum file formats that start with a Unicode BOM (Byte Order Mark), the encoding is detected automatically. Otherwise, Python's notion of the users preferred encoding is used.</dd>
</dl> <dl> 
<dt>--unquote BOOL</dt> 
<dd>If yes, handle checksum files that were generated by buggy encoders that quote filenames in checksum formats that don't need it. Default is no, since quotes can be a valid character in a filename and we don't want to remove them if they are actually part of the filename.</dd> 
<dt>--fixpaths string</dt> 
<dd>Convert all occurrences of any characters in string to the dir separator for the current platform. No effect in create mode. Use an empty string to disable.</dd> 
<dt>--strippaths VAL</dt> 
<dd>Strip NUM leading components from file names in test mode. Similar to the -p/--strip options of patch. VAL may be 'none': leave exactly as is, 'all': strip everything but the filename, 0: strip the leading driveletter/slash (if any), 1+: strip this many path components in addition. The default is 0.</dd> 
<dt>--showpaths VAL</dt> 
<dd>Show paths in displayed filenames. VAL should be one of yes/1/no/0/auto/2 or absolute/relative, or one from first list and one from second joined by a -. For backwards compatibility, 1=yes, 0=none, 2=auto. The default is auto-relative. Abrieviations are accepted. Examples: --showpaths=y-a always shows absolute paths. --showpaths=n never shows paths.</dd> 
<dt>-p dir</dt> 
<dd>Change to directory before doing anything.</dd> 
<dt>-f file</dt> 
<dd>Specify the name of the checksum file to test or create. If file is -, stdin (for -T) or stdout (for -C) will be used.</dd> 
<dt>-t type</dt> 
<dd>Specify the type of the file. Can be sfv, sfvmd5, csv, csv2, csv4, sha1, sha224, sha256, sha384, sha512, md5, bsdmd5, par, par2, torrent, crc, auto, or help. If the type is help, or an unknown type is given, a list of the types and their descriptions will be printed. The default is auto, which will detect the file type for you. When creating, if type is auto an sfv will be made, unless a different default has been set in the config file.</dd> 
<dt>--list listset</dt> 
<dd>Prints a raw listing of files in the given set (ok, bad, unverified, notfound). Usually used with -q, but not strictly needed since specifying --list will redirect all other messages to stderr.</dd> 
<dt>--list0 listset</dt> 
<dd>Like --list but files are separated by a null char. Useful in combination with xargs -0.</dd> 
<dt>--announceurl URL</dt> 
<dd>Tracker announce URL for .torrent file creation.</dd> 
<dt>--piece_size_pow2 N</dt> 
<dd>Power of two to set piece size to for .torrent file creation. The default is 18, which gives a piece size of 2^18=256KB.</dd> 
<dt>--private_torrent</dt> 
<dd>Set private flag in torrent during .torrent file creation.</dd> 
<dt>-h/--help</dt> 
<dd>Print help info.</dd> 
<dt>--version</dt> 
<dd>Print version of cfv and modules it uses.</dd>
</dl>
<p><b>sfv</b> is a Simple File Verify format file <br/> <b>sfvmd5</b> is a Simple File Verify format file, using MD5 checksums rather than crc32. <br/> <b>csv</b> is a Comma Separated Value file, with the fields being name,size,crc32, <br/> <b>csv2</b> is a Comma Separated Value file, with the fields being name,size, <br/> <b>csv4</b> is a Comma Separated Value file, with the fields being name,size,crc32,path <br/> <b>sha1</b> is a GNU sha1sum format file <br/> <b>sha224</b> is a GNU sha224sum format file <br/> <b>sha256</b> is a GNU sha256sum format file <br/> <b>sha384</b> is a GNU sha384sum format file <br/> <b>sha512</b> is a GNU sha512sum format file <br/> <b>md5</b> is a GNU md5sum format file <br/> <b>bsdmd5</b> is a BSD md5 format file <br/> <b>par</b> is parchive v1 format file (test-only) <br/> <b>par2</b> is parchive v2 format file (test-only) <br/> <b>torrent</b> is a BitTorrent metainfo file <br/> <b>crc</b> is a JPEG Sheriff format crc file</p> <h2>EXIT STATUS</h2>
<p>The exit status of cfv can be examined to determine what kind of errors, if any, occurred.</p>
<p>An exit status of 1 indictates a command line argument error, or an unhandled exception.</p>
<p>Otherwise, the exit status will be a bitwise OR of:</p>
<dl> 
<dt>2</dt> 
<dd>badcrc (a file had a different checksum than listed in the checksum file)</dd> 
<dt>4</dt> 
<dd>badsize (a file had a different size than listed. Not all checksum file formats include file size)</dd> 
<dt>8</dt> 
<dd>notfound (a file that was listed was not found)</dd> 
<dt>16</dt> 
<dd>ferror (some other file error occurred when trying to open/read a file)</dd> 
<dt>32</dt> 
<dd>unverified (a file was not verified, only with -u)</dd> 
<dt>64</dt> 
<dd>cferror (a checksum file was not found or not recognized)</dd>
</dl> <h2>NOTES</h2>
<p>Since different platforms represent the path separator differently, using recursive mode 2 (-rr) is not recommended for anything other than personal usage. Although the addition of the fixpaths option can be used to work around this, it isn't guaranteed that whatever program others user have will have a similar feature.</p>
<p>The -s option is not currently implemented for .torrent files. (Unless you also use -m)</p> <h2>EXAMPLES</h2>
<p>If no options are specified, the default will be -T -t auto, and it will search the current directory for any supported checksum files. <br/> <b>cfv</b></p>
<p>Force the file to test: <br/> <b>cfv -f funny.name</b></p>
<p>Test only the files you have, (avoid file not found errors): <br/> <b>cfv *</b></p>
<p>Create a csv file for all the files in the current dir: <br/> <b>cfv -C -tcsv</b></p>
<p>Create a csv file for only the zip files in the current dir, and specify the filename: <br/> <b>cfv -C -fsomezips.csv *.zip</b></p>
<p>Check if all files in current and subdirs are verified, but don't verify checksums of files that are. (For example, before writing a directory to a cdr and you want to make sure all the files are verified.): <br/> <b>cfv -r -m -u</b></p> <h2>CONFIGURATION</h2>
<p>Upon startup, cfv will test for ~/.cfvrc and if it exists, read configuration information from it. The file consists of any number of lines, each having a single option name and the value separated by a space. Empty lines and lines beginning with a # are ignored.</p> <h2>EXAMPLE CONFIGURATION</h2>
<p>#this is an example .cfvrc that specifies all the default options <br/> #don't be verbose (set to 1 or v for -v, 0 or V for -V, -1 or VV for -VV, -2 or q for -q, -3 or Q for -Q) <br/> verbose V <br/> #use progress meter when output is to a terminal (yes for always, no for never, auto for when output isatty) <br/> progress auto <br/> #create sfv files by default <br/> default sfv <br/> #sort dir listings before creating a checksum file <br/> dirsort 1 <br/> #sort command line specified files <br/> cmdlinesort 1 <br/> #expand wildcards in command line (yes for always, no for never, auto for when os.name is os2, nt, or dos) <br/> cmdlineglob auto <br/> #don't be recursive (set to 0 for -R, 1 for -r, 2 for -rr) <br/> recursive 0 <br/> #follow symbolic links <br/> dereference 1 <br/> #don't show unverified files (set to 0 for -U, 1 for -u, 2 for -uu) <br/> showunverified 0 <br/> #don't ignore case <br/> ignorecase 0 <br/> #don't use workaround for buggy encoders that quote filenames unnecessarily <br/> unquote 0 <br/> #don't fix any paths (note that there is a single space after fixpaths, thus the value it gets set to is an empty string) <br/> fixpaths <br/> #A more useful example would be: <br/> #fixpaths /\ <br/> #don't strip leading directories (all to strip all path info, 0+ to strip the leading / and the first X components, none for nothing) <br/> strippaths 0 <br/> #show full paths in recursive mode (set to 0 for never, 1 for always, 2 for only in recursive mode) <br/> showpaths 2 <br/> #access checksum filenames that end with .gz as gzipped files (-1 for never, 0 for with .gz, and 1 to make -C make .gz files automatically) <br/> gzip 0 <br/> #don't rename bad files <br/> rename 0 <br/> #format to use for renaming bad files with -n <br/> renameformat %(name)s.bad-%(count)i%(ext)s <br/> #don't search for files <br/> search 0 <br/> #filename_type can be used to override what type of file to create when -t isn't specified. <br/> #The format of the argument is &lt;typename&gt;=&lt;regex&gt;. Can be specified multiple times, the earlier instances having higher priority. <br/> #for example, the following line would cause cfv -C -f foo.md5 to create a 'sfvmd5' file rather than a 'md5' file. <br/> #filename_type sfvmd5=md5$</p>
<p>#torrent options: <br/> # you can specify a default announce url: <br/> #announceurl http://foo.bar/announce <br/> # piece size of 2^18 bytes (256KB): <br/> piece_size_pow2 18</p> <h2>FILES</h2>
<dl> 
<dt>~/.cfvrc</dt> 
<dd>cfv configuration file. See configuration section.</dd> 
<dt>~/_cfvrc</dt> 
<dd>alternate configuration file name. (Since windows won't let you create files starting with a dot.)</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>HOME</dt> 
<dd>Where to look for cfvrc file. Note that win9x doesn't set this to anything automatically.</dd> 
<dt>CFV_NOMMAP</dt> 
<dd>Set to a non-empty value to disable usage of mmap.</dd>
</dl> <h2>AUTHOR</h2>
<p>Matthew Mueller &lt;donut AT dakotacom DOT net&gt; <br/> Lisa Gnedt &lt;cfv-project AT davizone DOT at&gt;</p>
<p>The latest version can be found at: <br/> https://github.com/cfv-project/cfv</p>
<p>The original project can be found at: <br/> http://cfv.sourceforge.net/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-md5sum/">md5sum</a></b>(1), <b><a href="/docs/linux/man/1-sha1sum/">sha1sum</a></b>(1), <b><a href="/docs/linux/man/1-sha224sum/">sha224sum</a></b>(1), <b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1), <b><a href="/docs/linux/man/1-sha384sum/">sha384sum</a></b>(1), <b><a href="/docs/linux/man/1-sha512sum/">sha512sum</a></b>(1), <b>md5</b>(1), <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1)</p>
