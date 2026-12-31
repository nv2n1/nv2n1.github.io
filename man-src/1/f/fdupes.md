---

title: "fdupes(1)"
name: "fdupes"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fdupes/"
description: "fdupes – finds duplicate files in a given set of directories"
---

<p>fdupes – finds duplicate files in a given set of directories</p> <h2>SYNOPSIS</h2>
<pre><code>fdupes [ options ] DIRECTORY ...</code></pre><h2>DESCRIPTION</h2>
<p>Searches the given path for duplicate files. Such files are found by comparing file sizes and MD5 signatures, followed by a byte-by-byte comparison.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-r --recurse</b></dt> 
<dd>For every directory given follow subdirectories encountered within.</dd> 
<dt><b>-R --recurse:</b></dt> 
<dd>For each directory given after this option follow subdirectories encountered within (note the ':' at the end of option; see the Examples section below for further explanation).</dd> 
<dt><b>-s --symlinks</b></dt> 
<dd>Follow symlinked directories.</dd> 
<dt><b>-H --hardlinks</b></dt> 
<dd>Normally, when two or more files point to the same disk area they are treated as non-duplicates; this option will change this behavior.</dd> 
<dt><b>-G --minsize=<i>SIZE</i></b></dt> 
<dd>Consider only files greater than or equal to SIZE in bytes.</dd> 
<dt><b>-L --maxsize=<i>SIZE</i></b></dt> 
<dd>Consider only files less than or equal to SIZE in bytes.</dd> 
<dt><b>-c --cache</b></dt> 
<dd>Speed up file comparisons by keeping track of their signatures in a database; additional parameters may be provided using one or more cache parameters (as indicated below). Please note that this option may not be available on some systems.</dd> 
<dt><b>-x cache.<i>OPTION</i></b></dt> 
<dd>Supply an optional cache parameter, where OPTION is one of the keywords below and multiple options may be supplied via successive -x arguments: <p> <br/> <i>readonly</i> <br/> read but do not update file signatures</p> <p> <br/> <i>prune</i> <br/> look through entire cache and delete orphaned entries</p> <p> <br/> <i>clear</i> <br/> clear all entries from cache</p> <p> <br/> <i>vacuum</i> <br/> reduce size of DB file, if possible</p> <p>The options prune, clear, and vacuum may be employed without supplying a DIRECTORY argument, and will take effect even if readonly is also specified. The order of operations is always clear, prune, update signatures (unless readonly), and vacuum.</p> </dd> 
<dt><b>-n --noempty</b></dt> 
<dd>Exclude zero-length files from consideration.</dd> 
<dt><b>-A --nohidden</b></dt> 
<dd>Exclude hidden files from consideration.</dd> 
<dt><b>-f --omitfirst</b></dt> 
<dd>Omit the first file in each set of matches.</dd> 
<dt><b>-1 --sameline</b></dt> 
<dd>List each set of matches on a single line.</dd> 
<dt><b>-S --size</b></dt> 
<dd>Show size of duplicate files.</dd> 
<dt><b>-t --time</b></dt> 
<dd>Show modification time of duplicate files.</dd> 
<dt><b>-m --summarize</b></dt> 
<dd>Summarize duplicate file information.</dd> 
<dt><b>-M --quicksummary</b></dt> 
<dd>Summarize dupe information quickly, skipping the slower byte-for-byte match confirmation.</dd> 
<dt><b>-q --quiet</b></dt> 
<dd>Hide progress indicator.</dd> 
<dt><b>-d --delete</b></dt> 
<dd>Prompt user for files to preserve, deleting all others (see <b>CAVEATS</b> below).</dd> 
<dt><b>-D --deferconfirmation</b></dt> 
<dd>In interactive mode, defer byte-for-byte confirmation of duplicates until just before file deletion.</dd> 
<dt><b>-P --plain</b></dt> 
<dd>With --delete, use a line-based prompt (as with older versions of fdupes) instead of the new screen-mode interface. On installations where the screen-mode interface is not supported, fdupes will default to a line-based prompt.</dd> 
<dt><b>-N --noprompt</b></dt> 
<dd>When used together with --delete, preserve the first file in each set of duplicates and delete the others without prompting the user.</dd> 
<dt><b>-I --immediate</b></dt> 
<dd>Delete duplicates as they are encountered, without grouping into sets; implies --noprompt.</dd> 
<dt><b>-p --permissions</b></dt> 
<dd>Don't consider files with different owner/group or permission bits as duplicates.</dd> 
<dt><b>-o --order=<i>WORD</i></b></dt> 
<dd>Order files according to WORD: time - sort by modification time, ctime - sort by status change time, name - sort by filename.</dd> 
<dt><b>-i --reverse</b></dt> 
<dd>Reverse order while sorting.</dd> 
<dt><b>-l --log=<i>LOGFILE</i></b></dt> 
<dd>Log file deletion choices to LOGFILE.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Display fdupes version.</dd> 
<dt><b>-h --help</b></dt> 
<dd>Display help.</dd>
</dl> <h2>NOTES</h2>
<p>Unless <b>-1</b> or <b>--sameline</b> is specified, duplicate files are listed together in groups, each file displayed on a separate line. The groups are then separated from each other by blank lines.</p>
<p>When <b>-1</b> or <b>--sameline</b> is specified, spaces and backslash characters (<b>\</b>) appearing in a filename are preceded by a backslash character.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>fdupes a --recurse: b</b></dt> 
<dd>Will follow subdirectories under b, but not those under a.</dd> 
<dt><b>fdupes a --recurse b</b></dt> 
<dd>Will follow subdirectories under both a and b.  </dd>
</dl> <h2>CAVEATS</h2>
<p>When using <b>-d</b> or <b>--delete</b>, care should be taken to insure against accidental data loss.</p>
<p>When used together with options <b>-s</b> or <b>--symlink</b>, a user could accidentally preserve a symlink while deleting the file it points to.</p>
<p>Furthermore, when specifying a particular directory more than once, all files within that directory will be listed as their own duplicates, leading to data loss should a user preserve a file without its &quot;duplicate&quot; (the file itself!).</p>
 <h2>AUTHOR</h2>
<p>Adrian Lopez &lt;adrianlopezroche@gmail.com&gt;</p>
