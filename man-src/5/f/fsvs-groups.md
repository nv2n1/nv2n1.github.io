---
title: "fsvs-groups(5)"
name: "fsvs-groups"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fsvs-groups/"
description: "Using grouping patterns –"
---

<p>Using grouping patterns –</p>
<p>Patterns are used to define groups for new entries; a group can be used to ignore the given entries, or to automatically set properties when the entry is taken on the entry list. Patterns are used to define groups for new entries; a group can be used to ignore the given entries, or to automatically set properties when the entry is taken on the entry list.</p>
<p>So the auto-props are assigned when the entry gets put on the internal list; that happens for the <b>add</b>, <b>prop-set</b> or <b>prop-del</b>, and of course <b>commit</b> commands. <br/> To override the auto-props of some new entry just use the property commands.</p> <h2>Overview</h2>
<p>When FSVS<b> walks through your working copy it tries to find </b><b>new</b><b> (ie. not yet versioned) entries. Every </b><b>new</b><b> entry gets tested against the defined grouping patterns (in the given order!); if a pattern matches, the corresponding group is assigned to the entry, and no further matching is done.</b></p>
<p>See also <b>entry statii</b>.</p> <h3>Predefined group 1: 'ignore'</h3>
<p>If an entry gets a group named 'ignore'<b> assigned, it will not be considered for versioning.</b></p>
<p>This is the only <b>really</b> special group name.</p> <h3>Predefined group 2: 'take'</h3>
<p>This group mostly specifies that no further matching is to be done, so that later <b>ignore</b> patterns are not tested.</p>
<p>Basically the 'take'<b> group is an ordinary group like all others; it is just predefined, and available with a </b><b>short-hand notation</b><b>.</b></p> <h2>Why should I ignore files?</h2>
<p>Ignore patterns are used to ignore certain directory entries, where versioning makes no sense. If you're versioning the complete installation of a machine, you wouldn't care to store the contents of /proc<b> (see man 5 proc</b>), or possibly because of security reasons you don't want /etc/shadow<b> , /etc/sshd/ssh_host_*key</b> , and/or other password- or key-containing files.</p>
<p>Ignore patterns allow you to define which directory entries (files, subdirectories, devices, symlinks etc.) should be taken, respectively ignored.</p> <h2>Why should I assign groups?</h2>
<p>The grouping patterns can be compared with the auto-props<b> feature of subversion; it allows automatically defining properties for new entries, or ignoring them, depending on various criteria.</b></p>
<p>For example you might want to use encryption for the files in your users' <b>.ssh directory, to secure them against unauthorized access in the repository, and completely ignore the private key files:</b></p>
<p>Grouping patterns:</p>

<pre>    group:ignore,/home/*/.ssh/id*
    group:encrypt,/home/*/.ssh/**
</pre>
<p> <br/> And the $FSVS_CONF/groups/encrypt<b> file would have a definition for the fsvs:commit-pipe</b> (see the <b>special properties</b>).</p> <h2>Syntax of group files</h2>
<p>A group definition file looks like this:</p>

<ul> <li>Whitespace on the beginning and the end of the line is ignored.</li> <li>Empty lines, and lines with the first non-whitespace character being '#'<b> (comments) are ignored.</b></li> <li>It can have <b>either</b> the keywords ignore<b> or take</b>; if neither is specified, the group ignore<b> has ignore</b> as default (surprise, surprise!), and all others use take<b>.</b></li> <li>An arbitrary (small) number of lines with the syntax <br/> auto-prop <i>property-name</i> <i>property-value</i><i> can be given; </i><i>property-name</i><i> may not include whitespace, as there's no parsing of any quote characters yet.</i></li>
</ul>
<p>An example:</p>

<pre>   # This is a comment
     # This is another
   auto-props    fsvs:commit-pipe    gpg -er admin@my.net
   # End of definition
</pre> <h2>Specification of groups and patterns</h2>
<p>While an ignore pattern just needs the pattern itself (in one of the formats below), there are some modifiers that can be additionally specified:</p>

<pre>   [group:{name},][dir-only,][insens|nocase,][take,][mode:A:C,]pattern
</pre>
<p> <br/> These are listed in the section <b>Modifiers</b> below.</p>
<p>These kinds of ignore patterns are available:</p> <h2>Shell-like patterns</h2>
<p>These must start with ./<b>, just like a base-directory-relative path. </b>? , *<b> as well as character classes </b>[a-z] have their usual meaning, and **<b> is a wildcard for directory levels.</b></p>
<p>You can use a backslash \<b> outside of character classes to match some common special characters literally, eg. \*</b> within a pattern will match a literal asterisk character within a file or directory name. Within character classes all characters except <b>] are treated literally. If a literal </b>] should be included in a character class, it can be placed as the first character or also be escaped using a backslash.</p>
<p>Example for /<b> as the base-directory</b></p>

<pre>     ./[oa]pt
     ./sys
     ./proc/*
     ./home/**~
</pre>
<p>This would ignore files and directories called apt<b> or opt</b> in the root directory (and files below, in the case of a directory), the directory /sys<b> and everything below, the contents of /proc</b> (but take the directory itself, so that upon restore it gets created as a mountpoint), and all entries matching *~<b> in and below /home</b> .</p>
<p><b>Note:</b></p>
<p>The patterns are anchored at the beginning and the end. So a pattern ./sys<b> will match </b><b>only</b><b> a file or directory named sys</b><b>. If you want to exclude a directories' files, but not the directory itself, use something like ./dir/*</b><b> or ./dir/**</b><b></b></p>
<p>If you're deep within your working copy and you'd like to ignore some files with a WC-relative ignore pattern, you might like to use the <b>rel-ignore</b> command.</p> <h3>Absolute shell patterns</h3>
<p>There is another way to specify shell patterns - using absolute paths. <br/> The syntax is similar to normal shell patterns; but instead of the ./<b> prefix the full path, starting with /</b>, is used.</p>

<pre>         /etc/**.dpkg-old
         /etc/**.dpkg-bak
         /**.bak
         /**~</pre>
<p>The advantage of using full paths is that a later dump<b> and load</b> in another working copy (eg. when moving from versioning /etc<b> to /</b>) does simply work; the patterns don't have to be modified.</p>
<p>Internally this simply tries to remove the working copy base directory at the start of the patterns (on loading); then they are processed as usual.</p>
<p>If a pattern does <b>not</b> match the wc base, and neither has the wild-wildcard prefix /**<b>, a </b><b>warning</b><b> is issued.</b></p> <h2>PCRE-patterns</h2>
<p>PCRE stands for Perl Compatible Regular Expressions; you can read about them with man pcre2<b> (if the manpages are installed), and/or perldoc perlre</b> (if perldoc is installed). <br/> If both fail for you, just google it.</p>
<p>These patterns have the form PCRE:{pattern}<b>, with PCRE</b> in uppercase.</p>
<p>An example:</p>

<pre>     PCRE:./home/.*~
</pre>
<p> <br/> This one achieves exactly the same as ./home/**~<b> .</b></p>
<p>Another example:</p>

<pre>     PCRE:./home/[a-s]
</pre>
<p>This would match /home/anthony<b> , /home/guest</b> , /home/somebody<b> and so on, but would not match /home/theodore</b> .</p>
<p>One more:</p>

<pre>     PCRE:./.*(.(tmp|bak|sik|old|dpkg-96
</pre>
<p>Note that the pathnames start with <b>./ , just like above, and that the patterns are anchored at the beginning. To additionally anchor at the end you could use a $</b> at the end.</p> <h2>Ignoring all files on a device</h2>
<p>Another form to discern what is needed and what not is possible with DEVICE:[&lt;|&lt;=|&gt;|&gt;=]major[:minor]<b>.</b></p>
<p>This takes advantage of the major and minor device numbers of inodes (see man 1 stat<b> and man 2 stat</b>).</p>
<p>The rule is as follows:</p>
<ul> <li>Directories have their parent matched against the given string</li> <li>All other entries have their own device matched.</li>
</ul>
<p>This is because mount-points (ie. directories where other filesystems get attached) show the device of the mounted device, but should be versioned (as they are needed after restore); all entries (and all binding mounts) below should not.</p>
<p>The possible options &lt;=<b> or &gt;=</b> define a less-or-equal-than respective bigger-or-equal-than relationship, to ignore a set of device classes.</p>
<p>Examples:</p>

<pre>     tDEVICE:3
     ./*
</pre>
<p> <br/> This patterns would define that all filesystems on IDE-devices (with major number 3) are <i>taken</i> , and all other files are ignored.</p>

<pre>    DEVICE:0</pre>
<p> <br/> This would ignore all filesystems with major number 0 - in linux these are the <i>virtual</i> filesystems ( proc<i> , sysfs</i> , devpts<i> , etc.; see /proc/filesystems</i> , the lines with nodev<i> ).</i></p>
<p>Mind NFS and smb-mounts, check if you're using <i>md</i> , <i>lvm</i> and/or <i>device-mapper</i> !</p>
<p>Note: The values are parsed with strtoul()<i> , so you can use decimal, hexadecimal (by prepending '0x'</i>, like '0x102'<i>) and octal ('0'</i>, like '0777'<i>) notation.</i></p> <h2>Ignoring a single file, by inode</h2>
<p>At last, another form to ignore entries is to specify them via the device they are on and their inode:</p>

<pre>     INODE:major:minor:inode
</pre>
<p> <br/> This can be used if a file can be hardlinked to many places, but only one copy should be stored. Then one path can be marked as to <i>take</i> , and other instances can get ignored.</p>
<p><b>Note:</b></p>
<p>That's probably a bad example. There should be a better mechanism for handling hardlinks, but that needs some help from subversion.</p> <h2>Modifiers</h2>
<p>All of these patterns can have one or more of these modifiers <b>before</b> them, with (currently) optional ','<b> as separators; not all combinations make sense.</b></p>
<p>For patterns with the m<b> (mode match) or d</b> (dironly) modifiers the filename pattern gets optional; so you don't have to give an all-match wildcard pattern (./**<b>) for these cases.</b></p> <h3>'take': Take pattern</h3>
<p>This modifier is just a short-hand for assigning the group <b>take</b>.</p> <h3>'ignore': Ignore pattern</h3>
<p>This modifier is just a short-hand for assigning the group <b>ignore</b>.</p> <h3>'insens' or 'nocase': Case insensitive</h3>
<p>With this modifier you can force the match to be case-insensitive; this can be useful if other machines use eg. samba<b> to access files, and you cannot be sure about them leaving '.BAK'</b> or '.bak'<b> behind.</b></p> <h3>'dironly': Match only directories</h3>
<p>This is useful if you have a directory tree in which only certain files should be taken; see below.</p> <h3>'mode': Match entries' mode</h3>
<p>This expects a specification of two octal values in the form m:<i>and_value</i>:<i>compare_value</i><i>, like m:04:00</i>; the bits set in and_value<i> get isolated from the entries' mode, and compared against compare_value</i>.</p>
<p>As an example: the file has mode 0750<i>; a specification of</i></p>

<ul> <li>m:0700:0700<i> matches,</i></li> <li>m:0700:0500<i> doesn't; and</i></li> <li>m:0007:0000<i> matches, but</i></li> <li>m:0007:0007<i> doesn't.</i></li>
</ul>
<p>A real-world example: m:0007:0000<i> would match all entries that have </i><b>no</b><i> right bits set for </i><i>'others'</i><i>, and could be used to exclude private files (like /etc/shadow</i><i>). (Alternatively, the </i><i>others-read</i><i> bit could be used: m:0004:0000</i><i>.</i></p>
<p>FSVS will reject invalid specifications, ie. when bits in compare_value<i> are set that are cleared in and_value:</i> these patterns can never match. <br/> An example would be m:0700:0007<i>.</i></p> <h3>Examples</h3>
<pre>     take,dironly,./var/vmail/**
     take,./var/vmail/**/.*.sieve
     ./var/vmail/**</pre>
<p> <br/> This would take all '.*.sieve'<i> files (or directories) below /var/vmail</i>, in all depths, and all directories there; but no other files.</p>
<p>If your files are at a certain depth, and you don't want all other directories taken, too, you can specify that exactly:</p>

<pre>     take,dironly,./var/vmail/*
     take,dironly,./var/vmail/*/*
     take,./var/vmail/*/*/.*.sieve
     ./var/vmail/**
</pre>

<pre>     mode:04:0
     take,./etc/
     ./**</pre>
<p> <br/> This would take all files from /etc<i>, but ignoring the files that are not world-readable (other-read</i> bit cleared); this way only 'public' files would get taken.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for fsvs from the source code.</p>
