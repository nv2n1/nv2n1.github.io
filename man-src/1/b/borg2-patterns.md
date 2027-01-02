---
title: "borg2-patterns(1)"
name: "borg2-patterns"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-patterns/"
description: "borg-patterns – Details regarding patterns"
---

<p>borg-patterns - Details regarding patterns</p> <h2>DESCRIPTION</h2>
<p>When specifying one or more file paths in a Borg command that supports patterns for the respective option or argument, you can apply the patterns described here to include only desired files and/or exclude unwanted ones. Patterns can be used</p> <ul> <li>for <b>--exclude</b> option,</li> <li>in the file given with <b>--exclude-from</b> option,</li> <li>for <b>--pattern</b> option,</li> <li>in the file given with <b>--patterns-from</b> option and</li> <li>for <b>PATH</b> arguments that explicitly support them.</li>
</ul><p>The path/filenames used as input for the pattern matching start with the currently active recursion root. You usually give the recursion root(s) when invoking borg and these can be either relative or absolute paths.</p>
<p>Be careful, your patterns must match the archived paths:</p> <dl> 
<dt>•</dt> 
<dd>Archived paths never start with a leading slash ('/'), nor with '.', nor with '..'.</dd>
</dl> <ul> <li>When you back up absolute paths like <b>/home/user</b>, the archived paths start with <b>home/user</b>.</li> <li>When you back up relative paths like <b>./src</b>, the archived paths start with <b>src</b>.</li> <li>When you back up relative paths like <b>../../src</b>, the archived paths start with <b>src</b>.</li> <li>On native Windows, archived absolute paths look like <b>C/Windows/System32</b>.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>When using the slashdot hack, patterns match against the unstripped path, i.e., when you back up <b>/this/gets/stripped/./this/gets/archived</b>, patterns must match <b>this/gets/stripped/this/gets/archived</b>.</dd>
</dl><p>Borg supports different pattern styles. To define a non-default style for a specific pattern, prefix it with two characters followed by a colon ':' (i.e. <b>fm:path/*</b>, <b>sh:path/**</b>).</p>
<p>Note: Windows users must only use forward slashes in patterns, not backslashes.</p>
<p>The default pattern style for <b>--exclude</b> differs from <b>--pattern</b>, see below.</p> <dl> 
<dt><b>Fnmatch &lt;https://docs.python.org/3/library/fnmatch.html&gt;, selector <b>fm:</b></b></dt> 
<dd>This is the default style for <b>--exclude</b> and <b>--exclude-from</b>. These patterns use a variant of shell pattern syntax, with '*' matching any number of characters, '?' matching any single character, '[...]' matching any single character specified, including ranges, and '[!...]' matching any character not specified. For the purpose of these patterns, the path separator (forward slash '/') is not treated specially. Wrap meta-characters in brackets for a literal match (i.e. <b>[?]</b> to match the literal character '?'). For a path to match a pattern, the full path must match, or it must match from the start of the full path to just before a path separator. Except for the root path, paths will never end in the path separator when matching is attempted. Thus, if a given pattern ends in a path separator, a '*' is appended before matching is attempted. A leading path separator is always removed.</dd> 
<dt><b>Shell-style patterns, selector <b>sh:</b></b></dt> 
<dd>This is the default style for <b>--pattern</b> and <b>--patterns-from</b>. Like fnmatch patterns these are similar to shell patterns. The difference is that the pattern may include <b>**/</b> for matching zero or more directory levels, <b>*</b> for matching zero or more arbitrary characters with the exception of any path separator, <b>{}</b> containing comma-separated alternative patterns. A leading path separator is always removed.</dd> 
<dt><b>Regular expressions &lt;https://docs.python.org/3/library/re.html&gt;, selector <b>re:</b></b></dt> 
<dd>Unlike shell patterns, regular expressions are not required to match the full path and any substring match is sufficient. It is strongly recommended to anchor patterns to the start ('^'), to the end ('$') or both.</dd> 
<dt><b>Path prefix, selector <b>pp:</b></b></dt> 
<dd>This pattern style is useful to match whole subdirectories. The pattern <b>pp:root/somedir</b> matches <b>root/somedir</b> and everything therein. A leading path separator is always removed.</dd> 
<dt><b>Path full-match, selector <b>pf:</b></b></dt> 
<dd>This pattern style is (only) useful to match full paths. This is kind of a pseudo pattern as it cannot have any variable or unspecified parts - the full path must be given. <b>pf:root/file.ext</b> matches <b>root/file.ext</b> only. A leading path separator is always removed. <p>Implementation note: this is implemented via very time-efficient O(1) hashtable lookups (this means you can have huge amounts of such patterns without impacting performance much). Due to that, this kind of pattern does not respect any context or order. If you use such a pattern to include a file, it will always be included (if the directory recursion encounters it). Other include/exclude patterns that would normally match will be ignored. Same logic applies for exclude.</p> </dd>
</dl><p><b>Note:</b></p> <p><b>re:</b>, <b>sh:</b> and <b>fm:</b> patterns are all implemented on top of the Python SRE engine. It is very easy to formulate patterns for each of these types which requires an inordinate amount of time to match paths. If untrusted users are able to supply patterns, ensure they cannot supply <b>re:</b> patterns. Further, ensure that <b>sh:</b> and <b>fm:</b> patterns only contain a handful of wildcards at most.</p><p><b>Note:</b></p> <p><b>Windows path handling</b>: All paths in Borg archives use forward slashes (<b>/</b>) as path separators, regardless of the platform. When creating archives on Windows, backslashes from filesystem paths are automatically converted to forward slashes.</p><p><b>Note:</b></p> <p><b>Windows reserved characters</b>: On Windows, when extracting archives created on POSIX systems, paths may contain characters that are reserved from being used in file or directory names (like: <b>&lt; &gt; : &quot; \ | ? *</b>). These are replaced by characters in the unicode private use area (<b>U+F0xx</b>) like the CIFS mapchars feature also does it. It won't be pretty, but at least it works.</p><p>Exclusions can be passed via the command line option <b>--exclude</b>. When used from within a shell, the patterns should be quoted to protect them from expansion.</p>
<p>Patterns matching special characters, e.g. whitespace, within a shell may require adjustments, such as putting quotation marks around the arguments. Example: Using bash, the following command line option would match and exclude &quot;item name&quot;: <b>--pattern='-path/item name'</b> Note that when patterns are used within a pattern file directly read by borg, e.g. when using <b>--exclude-from</b> or <b>--patterns-from</b>, there is no shell involved and thus no quotation marks are required.</p>
<p>The <b>--exclude-from</b> option permits loading exclusion patterns from a text file with one pattern per line. Lines empty or starting with the hash sign '#' after removing whitespace on both ends are ignored. The optional style selector prefix is also supported for patterns loaded from a file. Due to whitespace removal, paths with whitespace at the beginning or end can only be excluded using regular expressions.</p>
<p>To test your exclusion patterns without performing an actual backup you can run <b>borg create --list --dry-run ...</b>.</p>
<p>Examples:</p> 
<pre># Exclude a directory anywhere in the tree named steamapps/common
# (and everything below it), regardless of where it appears:
$ borg create -e 'sh:**/steamapps/common/**' archive /
# Exclude the contents of /home/user/.cache:
$ borg create -e 'sh:home/user/.cache/**' archive /home/user
$ borg create -e home/user/.cache/ archive /home/user
# The file '/home/user/.cache/important' is *not* backed up:
$ borg create -e home/user/.cache/ archive / /home/user/.cache/important
# Exclude '/home/user/file.o' but not '/home/user/file.odt':
$ borg create -e '*.o' archive /
# Exclude '/home/user/junk' and '/home/user/subdir/junk' but
# not '/home/user/importantjunk' or '/etc/junk':
$ borg create -e 'home/*/junk' archive /
# The contents of directories in '/home' are not backed up when their name
# ends in '.tmp'
$ borg create --exclude 're:^home/[^/]+\.tmp/' archive /
# Load exclusions from file
$ cat &gt;exclude.txt &lt;&lt;EOF
# Comment line
home/*/junk
*.tmp
fm:aa:something/*
re:^home/[^/]+\.tmp/
sh:home/*/.thumbnails
# Example with spaces, no need to escape as it is processed by borg
some file with spaces.txt
EOF
$ borg create --exclude-from exclude.txt archive /
</pre>
<p>A more general and easier to use way to define filename matching patterns exists with the <b>--pattern</b> and <b>--patterns-from</b> options. Using these, you may specify the backup roots, default pattern styles and patterns for inclusion and exclusion.</p> <dl> 
<dt><b>Root path prefix <b>R</b></b></dt> 
<dd>A recursion root path starts with the prefix <b>R</b>, followed by a path (a plain path, not a file pattern). Use this prefix to have the root paths in the patterns file rather than as command line arguments.</dd> 
<dt><b>Pattern style prefix <b>P</b> (only useful within patterns files)</b></dt> 
<dd>To change the default pattern style, use the <b>P</b> prefix, followed by the pattern style abbreviation (<b>fm</b>, <b>pf</b>, <b>pp</b>, <b>re</b>, <b>sh</b>). All patterns following this line in the same patterns file will use this style until another style is specified or the end of the file is reached. When the current patterns file is finished, the default pattern style will reset.</dd> 
<dt><b>Exclude pattern prefix <b>-</b></b></dt> 
<dd>Use the prefix <b>-</b>, followed by a pattern, to define an exclusion. Borg still recurses into a directory excluded this way, so a later include pattern can still match files below it.</dd> 
<dt><b>Exclude no-recurse pattern prefix <b>!</b></b></dt> 
<dd>Use the prefix <b>!</b>, followed by a pattern, to define an exclusion that does not recurse into subdirectories. This saves time, but prevents include patterns to match any files in subdirectories. The <b>--exclude</b> option and the patterns in an <b>--exclude-from</b> file give this kind of exclusion, not the recursing one of <b>-</b>.</dd> 
<dt><b>Include pattern prefix <b>+</b></b></dt> 
<dd>Use the prefix <b>+</b>, followed by a pattern, to define inclusions. This is useful to include paths that are covered in an exclude pattern and would otherwise not be backed up.</dd>
</dl><p>The first matching pattern is used, so if an include pattern matches before an exclude pattern, the file is backed up. Note that a no-recurse exclude stops examination of subdirectories so that potential includes will not match - use normal excludes for such use cases.</p>
<p>Example:</p> 
<pre># Define the recursion root
R /
# Exclude all iso files in any directory
- **/*.iso
# Explicitly include all inside etc and root
+ etc/**
+ root/**
# Exclude a specific directory under each user's home directories
- home/*/.cache
# Explicitly include everything in /home
+ home/**
# Explicitly exclude some directories without recursing into them
! re:^(dev|proc|run|sys|tmp)
# Exclude all other files and directories
# that are not specifically included earlier.
- **
</pre>
<p><b>Tip: You can easily test your patterns with --dry-run and --list</b>:</p> 
<pre>$ borg create --dry-run --list --patterns-from patterns.txt archive
</pre>
<p>This will list the considered files one per line, prefixed with a character that indicates the action (e.g. 'x' for excluding, see <b>Item flags</b> in <i>borg create</i> usage docs).</p>
<p><b>Note:</b></p> <p>It is possible that a subdirectory or file is matched while its parent directories are not. In that case, parent directories are not backed up and thus their user, group, permission, etc. cannot be restored.</p><p><b>--pattern</b>, <b>--patterns-from</b>, <b>--exclude</b> and <b>--exclude-from</b> all feed the same single list of patterns, in the order in which they appear on the command line. The patterns of a pattern file resp. exclude file are inserted where the option naming that file stands, in the order of the lines in that file.</p>
<p>Examples:</p> 
<pre># back up pics, but not the ones from 2018, except the good ones:
# note: using = is essential to avoid cmdline argument parsing issues.
borg create --pattern=+pics/2018/good --pattern=-pics/2018 archive pics
# back up only JPG/JPEG files (case insensitive) in all home directories:
borg create --pattern '+ re:\.jpe?g(?i)$' archive /home
# back up homes, but exclude big downloads (like .ISO files) or hidden files:
borg create --exclude 're:\.iso(?i)$' --exclude 'sh:home/**/.*' archive /home
# use a file with patterns (recursion root '/' via command line):
borg create --patterns-from patterns.lst archive /
</pre>
<p>The patterns.lst file could look like that:</p> 
<pre># &quot;sh:&quot; pattern style is the default
# exclude caches
- home/*/.cache
# include susans home
+ home/susan
# also back up this exact file
+ pf:home/bobby/specialfile.txt
# don't back up the other home directories
- home/*
# don't even look in /dev, /proc, /run, /sys, /tmp (note: would exclude files like /device, too)
! re:^(dev|proc|run|sys|tmp)
</pre>
<p>You can specify recursion roots either on the command line or in a patternfile:</p> 
<pre># these two commands do the same thing
borg create --exclude home/bobby/junk archive /home/bobby /home/susan
borg create --patterns-from patternfile.lst archive
</pre>
<p>patternfile.lst:</p> 
<pre># note that excludes use fm: by default and patternfiles use sh: by default.
# therefore, we need to specify fm: to have the same exact behavior.
P fm
R /home/bobby
R /home/susan
- home/bobby/junk
</pre>
<p>This allows you to share the same patterns between multiple repositories without needing to specify them on the command line.</p> <h2>Author</h2>
<p>The Borg Collective</p>
