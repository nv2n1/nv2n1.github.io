---
title: "borg-patterns(1)"
name: "borg-patterns"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-patterns/"
description: "borg-patterns – Details regarding patterns"
---

<p>borg-patterns - Details regarding patterns</p> <h2>DESCRIPTION</h2>
<p>The path/filenames used as input for the pattern matching start with the currently active recursion root. You usually give the recursion root(s) when invoking borg and these can be either relative or absolute paths.</p>
<p>Be careful, your patterns must match the archived paths:</p> <dl> 
<dt>•</dt> 
<dd>Archived paths never start with a leading slash ('/'), nor with '.', nor with '..'.</dd>
</dl> <ul> <li>When you back up absolute paths like <b>/home/user</b>, the archived paths start with <b>home/user</b>.</li> <li>When you back up relative paths like <b>./src</b>, the archived paths start with <b>src</b>.</li> <li>When you back up relative paths like <b>../../src</b>, the archived paths start with <b>src</b>.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>When using the slashdot hack, patterns match against the unstripped path, i.e., when you back up <b>/this/gets/stripped/./this/gets/archived</b>, patterns must match <b>this/gets/stripped/this/gets/archived</b>.</dd>
</dl><p>A directory exclusion pattern can end either with or without a slash ('/'). If it ends with a slash, such as <i>some/path/</i>, the directory will be included but not its content. If it does not end with a slash, such as <i>some/path</i>, both the directory and content will be excluded.</p>
<p>Borg supports different pattern styles. To define a non-default style for a specific pattern, prefix it with two characters followed by a colon ':' (i.e. <b>fm:path/*</b>, <b>sh:path/**</b>).</p>
<p>The default pattern style for <b>--exclude</b> differs from <b>--pattern</b>, see below.</p> <dl> 
<dt><b>Fnmatch &lt;https://docs.python.org/3/library/fnmatch.html&gt;, selector <i>fm:</i></b></dt> 
<dd>This is the default style for <b>--exclude</b> and <b>--exclude-from</b>. These patterns use a variant of shell pattern syntax, with '*' matching any number of characters, '?' matching any single character, '[...]' matching any single character specified, including ranges, and '[!...]' matching any character not specified. For the purpose of these patterns, the path separator (backslash for Windows and '/' on other systems) is not treated specially. Wrap meta-characters in brackets for a literal match (i.e. <i>[?]</i> to match the literal character <i>?</i>). For a path to match a pattern, the full path must match, or it must match from the start of the full path to just before a path separator. Except for the root path, paths will never end in the path separator when matching is attempted. Thus, if a given pattern ends in a path separator, a '*' is appended before matching is attempted. A leading path separator is always removed.</dd> 
<dt><b>Shell-style patterns, selector <i>sh:</i></b></dt> 
<dd>This is the default style for <b>--pattern</b> and <b>--patterns-from</b>. Like fnmatch patterns these are similar to shell patterns. The difference is that the pattern may include <i>**/</i> for matching zero or more directory levels, <i>*</i> for matching zero or more arbitrary characters with the exception of any path separator. A leading path separator is always removed.</dd> 
<dt><b>Regular expressions, selector <i>re:</i></b></dt> 
<dd>Regular expressions similar to those found in Perl are supported. Unlike shell patterns regular expressions are not required to match the full path and any substring match is sufficient. It is strongly recommended to anchor patterns to the start ('^'), to the end ('$') or both. Path separators (backslash for Windows and '/' on other systems) in paths are always normalized to a forward slash ('/') before applying a pattern. The regular expression syntax is described in the Python documentation for the re module &lt;https://docs.python.org/3/library/re.html&gt;.</dd> 
<dt><b>Path prefix, selector <i>pp:</i></b></dt> 
<dd>This pattern style is useful to match whole sub-directories. The pattern <i>pp:root/somedir</i> matches <i>root/somedir</i> and everything therein. A leading path separator is always removed.</dd> 
<dt><b>Path full-match, selector <i>pf:</i></b></dt> 
<dd>This pattern style is (only) useful to match full paths. This is kind of a pseudo pattern as it can not have any variable or unspecified parts - the full path must be given. <i>pf:root/file.ext</i> matches <i>root/file.ext</i> only. A leading path separator is always removed. <p>Implementation note: this is implemented via very time-efficient O(1) hashtable lookups (this means you can have huge amounts of such patterns without impacting performance much). Due to that, this kind of pattern does not respect any context or order. If you use such a pattern to include a file, it will always be included (if the directory recursion encounters it). Other include/exclude patterns that would normally match will be ignored. Same logic applies for exclude.</p> </dd>
</dl><p><b>Note:</b></p> <p><i>re:</i>, <i>sh:</i> and <i>fm:</i> patterns are all implemented on top of the Python SRE engine. It is very easy to formulate patterns for each of these types which requires an inordinate amount of time to match paths. If untrusted users are able to supply patterns, ensure they cannot supply <i>re:</i> patterns. Further, ensure that <i>sh:</i> and <i>fm:</i> patterns only contain a handful of wildcards at most.</p><p>Exclusions can be passed via the command line option <b>--exclude</b>. When used from within a shell, the patterns should be quoted to protect them from expansion.</p>
<p>Patterns matching special characters, e.g. white space, within a shell may require adjustments, such as putting quotation marks around the arguments. Example: Using bash, the following command line option would match and exclude &quot;item name&quot;: <b>--pattern='-path/item name'</b> Note that when patterns are used within a pattern file directly read by borg, e.g. when using <b>--exclude-from</b> or <b>--patterns-from</b>, there is no shell involved and thus no quotation marks are required.</p>
<p>The <b>--exclude-from</b> option permits loading exclusion patterns from a text file with one pattern per line. Lines empty or starting with the number sign ('#') after removing whitespace on both ends are ignored. The optional style selector prefix is also supported for patterns loaded from a file. Due to whitespace removal, paths with whitespace at the beginning or end can only be excluded using regular expressions.</p>
<p>To test your exclusion patterns without performing an actual backup you can run <b>borg create --list --dry-run ...</b>.</p>
<p>Examples:</p> 
<pre># Exclude a directory anywhere in the tree named ``steamapps/common``
# (and everything below it), regardless of where it appears:
$ borg create -e 'sh:**/steamapps/common/**' backup /
# Exclude the contents of ``/home/user/.cache``:
$ borg create -e 'sh:home/user/.cache/**' backup /home/user
$ borg create -e home/user/.cache/ backup /home/user
# The file '/home/user/.cache/important' is *not* backed up:
$ borg create -e home/user/.cache/ backup / /home/user/.cache/important
# Exclude '/home/user/file.o' but not '/home/user/file.odt':
$ borg create -e '*.o' backup /
# Exclude '/home/user/junk' and '/home/user/subdir/junk' but
# not '/home/user/importantjunk' or '/etc/junk':
$ borg create -e 'home/*/junk' backup /
# The contents of directories in '/home' are not backed up when their name
# ends in '.tmp'
$ borg create --exclude 're:^home/[^/]+\.tmp/' backup /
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
$ borg create --exclude-from exclude.txt backup /
</pre>
<p>A more general and easier to use way to define filename matching patterns exists with the <b>--pattern</b> and <b>--patterns-from</b> options. Using these, you may specify the backup roots, default pattern styles and patterns for inclusion and exclusion.</p> <dl> 
<dt><b>Root path prefix <b>R</b></b></dt> 
<dd>A recursion root path starts with the prefix <b>R</b>, followed by a path (a plain path, not a file pattern). Use this prefix to have the root paths in the patterns file rather than as command line arguments.</dd> 
<dt><b>Pattern style prefix <b>P</b> (only useful within patterns files)</b></dt> 
<dd>To change the default pattern style, use the <b>P</b> prefix, followed by the pattern style abbreviation (<b>fm</b>, <b>pf</b>, <b>pp</b>, <b>re</b>, <b>sh</b>). All patterns following this line in the same patterns file will use this style until another style is specified or the end of the file is reached. When the current patterns file is finished, the default pattern style will reset.</dd> 
<dt><b>Exclude pattern prefix <b>-</b></b></dt> 
<dd>Use the prefix <b>-</b>, followed by a pattern, to define an exclusion. This has the same effect as the <b>--exclude</b> option.</dd> 
<dt><b>Exclude no-recurse pattern prefix <b>!</b></b></dt> 
<dd>Use the prefix <b>!</b>, followed by a pattern, to define an exclusion that does not recurse into subdirectories. This saves time, but prevents include patterns to match any files in subdirectories.</dd> 
<dt><b>Include pattern prefix <b>+</b></b></dt> 
<dd>Use the prefix <b>+</b>, followed by a pattern, to define inclusions. This is useful to include paths that are covered in an exclude pattern and would otherwise not be backed up.</dd>
</dl><p><b>Note:</b></p> <p>Via <b>--pattern</b> or <b>--patterns-from</b> you can define BOTH inclusion and exclusion of files using pattern prefixes <b>+</b> and <b>-</b>. With <b>--exclude</b> and <b>--exclude-from</b> ONLY excludes are defined.</p><p>The first matching pattern is used, so if an include pattern matches before an exclude pattern, the file is backed up. Note that a no-recurse exclude stops examination of subdirectories so that potential includes will not match - use normal excludes for such use cases.</p>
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
<p><b>Note:</b></p> <p>It's possible that a sub-directory/file is matched while parent directories are not. In that case, parent directories are not backed up thus their user, group, permission, etc. can not be restored.</p><p>Note that the default pattern style for <b>--pattern</b> and <b>--patterns-from</b> is shell style (<i>sh:</i>), so those patterns behave similar to rsync include/exclude patterns. The pattern style can be set via the <i>P</i> prefix.</p>
<p>Patterns (<b>--pattern</b>) and excludes (<b>--exclude</b>) from the command line are considered first (in the order of appearance). Then patterns from <b>--patterns-from</b> are added. Exclusion patterns from <b>--exclude-from</b> files are appended last.</p>
<p>Examples:</p> 
<pre># backup pics, but not the ones from 2018, except the good ones:
# note: using = is essential to avoid cmdline argument parsing issues.
borg create --pattern=+pics/2018/good --pattern=-pics/2018 repo::arch pics
# use a file with patterns:
borg create --patterns-from patterns.lst repo::arch
</pre>
<p>The patterns.lst file could look like that:</p> 
<pre># &quot;sh:&quot; pattern style is the default, so the following line is not needed:
P sh
R /
# can be rebuild
- home/*/.cache
# they're downloads for a reason
- home/*/Downloads
# susan is a nice person
# include susans home
+ home/susan
# also back up this exact file
+ pf:home/bobby/specialfile.txt
# don't backup the other home directories
- home/*
# don't even look in /proc
! proc
</pre>
<p>You can specify recursion roots either on the command line or in a patternfile:</p> 
<pre># these two commands do the same thing
borg create --exclude home/bobby/junk repo::arch /home/bobby /home/susan
borg create --patterns-from patternfile.lst repo::arch
</pre>
<p>The patternfile:</p> 
<pre># note that excludes use fm: by default and patternfiles use sh: by default.
# therefore, we need to specify fm: to have the same exact behavior.
P fm
R /home/bobby
R /home/susan
- home/bobby/junk
</pre>
<p>This allows you to share the same patterns between multiple repositories without needing to specify them on the command line.</p> <h2>Author</h2>
<p>The Borg Collective</p>
