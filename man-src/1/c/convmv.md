---

title: "convmv(1)"
name: "convmv"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convmv/"
description: "convmv – converts filenames from one encoding to another"
---

<p>convmv – converts filenames from one encoding to another</p> <h2>SYNOPSIS</h2>
<pre><code>convmv [options] FILE(S) ... DIRECTORY(S)</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-f ENCODING</b></dt> 
<dd>specify the current encoding of the filename(s) from which should be converted</dd> 
<dt><b>-t ENCODING</b></dt> 
<dd>specify the encoding to which the filename(s) should be converted</dd> 
<dt><b>-i</b></dt> 
<dd>interactive mode (ask y/n for each action)</dd> 
<dt><b>-r</b></dt> 
<dd>recursively go through directories</dd> 
<dt><b>--nfc</b></dt> 
<dd>target files will be normalization form C for UTF-8 (Linux etc.)</dd> 
<dt><b>--nfd</b></dt> 
<dd>target files will be normalization form D for UTF-8 (OS X etc.).</dd> 
<dt><b>--qfrom</b> , <b>--qto</b></dt> 
<dd>be more quiet about the &quot;from&quot; or &quot;to&quot; of a rename (if it screws up your terminal e.g.). This will in fact do nothing else than replace any non-ASCII character (bytewise) with ? and any control character with * on printout, this does not affect rename operation itself.</dd> 
<dt><b>--exec</b> command</dt> 
<dd>execute the given command. You have to quote the command and #1 will be substituted by the old, #2 by the new filename. Using this option link targets will stay untouched. Have in mind that #1 and #2 will be quoted by convmv already, you must not add extra quotation marks around them. <p>Example:</p> <p>convmv -f latin1 -t utf-8 -r --exec &quot;echo #1 should be renamed to #2&quot; path/to/files</p> </dd> 
<dt><b>--list</b></dt> 
<dd>list all available encodings. To get support for more Chinese or Japanese encodings install the Perl HanExtra or JIS2K Encode packages. Also installing the Perl IMAPUTF7 package might be helpful if you need this encoding.</dd> 
<dt><b>--lowmem</b></dt> 
<dd>keep memory footprint low by not creating a hash of all files. This disables checking if symlink targets are in subtree. Symlink target pointers will be converted regardlessly. If you convert multiple hundredthousands or millions of files the memory usage of convmv might grow quite high. This option would help you out in that case.</dd> 
<dt><b>--nosmart</b></dt> 
<dd>by default convmv will detect if a filename is already UTF8 encoded and will skip this file if conversion from some charset to UTF8 should be performed. &quot;--nosmart&quot; will also force conversion to UTF-8 for such files, which might result in &quot;double encoded UTF-8&quot; (see section below).</dd> 
<dt><b>--fixdouble</b></dt> 
<dd>using the &quot;--fixdouble&quot; option convmv does only convert files which will still be UTF-8 encoded after conversion. That's useful for fixing double-encoded UTF-8 files. All files which are not UTF-8 or will not result in UTF-8 after conversion will not be touched. Also see chapter &quot;How to undo double UTF-8 ...&quot; below.</dd> 
<dt><b>--notest</b></dt> 
<dd>Needed to actually rename the files. By default convmv will just print what it wants to do.</dd> 
<dt><b>--parsable</b></dt> 
<dd>This is an advanced option that people who want to write a GUI front end will find useful (some others maybe, too). It will convmv make print out what it would do in an easy parsable way. The first column contains the action or some kind of information, the second column mostly contains the file that is to be modified and if appropriate the third column contains the modified value. Each column is separated by \0\n (nullbyte newline). Each row (one action) is separated by \0\0\n (nullbyte nullbyte newline).</dd> 
<dt><b>--run-parsable</b></dt> 
<dd>This option can be used to blindly execute the output of a previous <b>--parsable</b> run. This way it's possible to rename a huge amount of file in a minimum of time.</dd> 
<dt><b>--no-preserve-mtimes</b></dt> 
<dd>modifying filenames usually causes the parent directory's mtime being updated. Since version 2 convmv by default resets the mtime to the old value. If your filesystem supports sub-second resolution the sub-second part of the atime and mtime will be lost as Perl does not yet support that. With this option you can <b>disable</b> the preservation of the mtimes.</dd> 
<dt><b>--replace</b></dt> 
<dd>if the file to which shall be renamed already exists, it will be overwritten if the other file content is equal.</dd> 
<dt><b>--unescape</b></dt> 
<dd>this option will remove this ugly % hex sequences from filenames and turn them into (hopefully) nicer 8-bit characters. After --unescape you might want to do a charset conversion. This sequences like %20 etc. are sometimes produced when downloading via http or ftp.</dd> 
<dt><b>--upper</b> , <b>--lower</b></dt> 
<dd>turn filenames into all upper or all lower case. When the file is not ASCII-encoded, convmv expects a charset to be entered via the -f switch.</dd> 
<dt><b>--map=</b>some-extra-mapping</dt> 
<dd>apply some custom character mappings, currently supported are: <p>ntfs-sfm(-undo), ntfs-sfu(-undo) for the mapping of illegal ntfs characters for Linux or Macintosh cifs clients (see MS KB 117258 also mapchars mount option of mount.cifs on Linux).</p> <p>ntfs-pretty(-undo) for for the mapping of illegal ntfs characters to pretty legal Japanese versions of them.</p> <p>See the <b>map_get_newname()</b> function how to easily add own mappings if needed. Let me know if you think convmv is missing some useful mapping here.</p> </dd> 
<dt><b>--dotlessi</b></dt> 
<dd>care about the dotless i/I issue. A lowercase version of &quot;I&quot; will also be dotless while an uppercase version of &quot;i&quot; will also be dotted. This is an issue for Turkish and Azeri. <p>By the way: The superscript dot of the letter i was added in the Middle Ages to distinguish the letter (in manuscripts) from adjacent vertical strokes in such letters as u, m, and n. J is a variant form of i which emerged at this time and subsequently became a separate letter.</p> </dd> 
<dt><b>--caseful-sz</b></dt> 
<dd>let convmv convert the sz ligature (U+00DF) to the uppercase version (U+1E9E) and vice versa. As of 2017 most fs case mapping tables don't treat those two code points as case equivalents. Thus the default of convmv is to treat it caseless for now also (unless this option is used).</dd> 
<dt><b>--help</b></dt> 
<dd>print a short summary of available options</dd> 
<dt><b>--dump-options</b></dt> 
<dd>print a list of all available options</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>convmv</b> is meant to help convert a single filename, a directory tree and the contained files or a whole filesystem into a different encoding. It just converts the filenames, not the content of the files. A special feature of convmv is that it also takes care of symlinks, also converts the symlink target pointer in case the symlink target is being converted, too.</p>
<p>All this comes in very handy when one wants to switch over from old 8-bit locales to UTF-8 locales. It is also possible to convert directories to UTF-8 which are already partly UTF-8 encoded. convmv is able to detect if certain files are UTF-8 encoded and will skip them by default. To turn this smartness off use the &quot;--nosmart&quot; switch.</p> <h3>Filesystem issues</h3>
<p>Almost all POSIX filesystems do not care about how filenames are encoded, here are some exceptions:</p>
<p><i>HFS+ on OS X / Darwin</i></p>
<p>Linux and (most?) other Unix-like operating systems use the so called normalization form C (NFC) for its UTF-8 encoding by default but do not enforce this. HFS+ on the Macintosh OS enforces normalization form D (NFD), where a few characters are encoded in a different way. On OS X it's not possible to create NFC UTF-8 filenames because this is prevented at filesystem layer. On HFS+ filenames are internally stored in UTF-16 and when converted back to UTF-8 (because the Unix based OS can't deal with UTF-16 directly), NFD is created for whatever reason. See http://developer.apple.com/qa/qa2001/qa1173.html for defails. I think it was a very bad idea and breaks many things under OS X which expect a normal POSIX conforming system. Anywhere else convmv is able to convert files from NFC to NFD or vice versa which makes interoperability with such systems a lot easier.</p>
<p><i>APFS on macOS</i></p>
<p>Apple, with the introduction of APFS in macOS 10.3, gave up to impose NFD on user space. But once you enforced NFD there is no easy way back without breaking existing applications. So they had to make APFS normalization-insensitive, that means a file can be created in NFC or NFD in the filesystem and it can be accessed with both forms also. Under the hood they store hashes of the normalized form of the filename to provide normalization insensitivity. Sounds like a great idea? Let's see: If you readddir a directory, you will get back the files in the the normalization form that was used when those files were created. If you stat a file in NFC or in NFD form you will get back whatever normalization form you used in the stat call. So user space applications can't expect that a file that can be stat'ed and accessed successfully, is also part of directory listings because the returned normalization form is faked to match what the user asked for. Theoretically also user space will have to normalize strings all the time. This is the same problem as for the case insensitivity of filenames before, which still breaks many user space applications. Just that the latter one was much more obvious to spot and to implement than this thing. So long, and thanks for all the fish.</p>
<p><i>JFS</i></p>
<p>If people mount JFS partitions with iocharset=utf8, there is a similar problem, because JFS is designed to store filenames internally in UTF-16, too; that is because Linux' JFS is really JFS2, which was a rewrite of JFS for OS/2. JFS partitions should always be mounted with iocharset=iso8859-1, which is also the default with recent 2.6.6 kernels. If this is not done, JFS does not behave like a POSIX filesystem and it might happen that certain files cannot be created at all, for example filenames in ISO-8859-1 encoding. Only when interoperation with OS/2 is needed iocharset should be set according to your used locale charmap.</p>
<p><i>NFS4</i></p>
<p>Despite other POSIX filesystems RFC3530 (NFS 4) mandates UTF-8 but also says: &quot;The nfs4_cs_prep profile does not specify a normalization form. A later revision of this specification may specify a particular normalization form.&quot; In other words, if you want to use NFS4 you might find the conversion and normalization features of convmv quite useful.</p>
<p><i>FAT/VFAT and NTFS</i></p>
<p>NTFS and VFAT (for long filenames) use UTF-16 internally to store filenames. You should not need to convert filenames if you mount one of those filesystems. Use appropriate mount options instead!</p> <h3>How to undo double UTF-8 (or other) encoded filenames</h3>
<p>Sometimes it might happen that you &quot;double-encoded&quot; certain filenames, for example the file names already were UTF-8 encoded and you accidentally did another conversion from some charset to UTF-8. You can simply undo that by converting that the other way round. The from-charset has to be UTF-8 and the to-charset has to be the from-charset you previously accidentally used. If you use the &quot;--fixdouble&quot; option convmv will make sure that only files will be processed that will still be UTF-8 encoded after conversion and it will leave non-UTF-8 files untouched. You should check to get the correct results by doing the conversion without &quot;--notest&quot; before, also the &quot;--qfrom&quot; option might be helpful, because the double utf-8 file names might screw up your terminal if they are being printed - they often contain control sequences which do funny things with your terminal window. If you are not sure about the charset which was accidentally converted from, using &quot;--qfrom&quot; is a good way to fiddle out the required encoding without destroying the file names finally.</p> <h3>How to repair Samba files</h3>
<p>When in the smb.conf (of Samba 2.x) there hasn't been set a correct &quot;character set&quot; variable, files which are created from Win* clients are being created in the client's codepage, e.g. cp850 for western european languages. As a result of that the files which contain non-ASCII characters are screwed up if you &quot;ls&quot; them on the Unix server. If you change the &quot;character set&quot; variable afterwards to iso8859-1, newly created files are okay, but the old files are still screwed up in the Windows encoding. In this case convmv can also be used to convert the old Samba-shared files from cp850 to iso8859-1.</p>
<p>By the way: Samba 3.x finally maps to UTF-8 filenames by default, so also when you migrate from Samba 2 to Samba 3 you might have to convert your file names.</p> <h3>Netatalk interoperability issues</h3>
<p>When Netatalk is being switched to UTF-8 which is supported in version 2 then it is NOT sufficient to rename the file names. There needs to be done more. See http://netatalk.sourceforge.net/2.0/htmldocs/upgrade.html#volumes-and-filenames and the uniconv utility of Netatalk for details.</p> <h3>Dovecot</h3>
<p>Some versions of Dovecot use UTF-8 for Maildir folders, some use IMAP-UTF-7 aka mUTF7 aka modified UTF-7. In certain migration scenarios, administrators might have to convert the folder names, which can be done with convmv. Make sure to install the Perl IMAPUTF7 package to make use of this encoding with convmv.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1) <b><a href="/docs/linux/man/7-utf-8/">utf-8</a></b>(7) <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7)</p> <h2>BUGS</h2>
<p>no bugs or fleas known</p> <h2>DONATE</h2>
<p>You can support convmv by doing a donation, see &lt;https://www.j3e.de/donate.html&gt;</p> <h2>AUTHOR</h2>
<p>Bjoern JACKE</p>
<p>Send mail to bjoern [at] j3e.de for bug reports and suggestions.</p>
