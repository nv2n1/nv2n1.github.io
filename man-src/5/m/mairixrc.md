---
title: "mairixrc(5)"
name: "mairixrc"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mairixrc/"
description: "mairixrc – configuration file for mairix(1)"
---

<p>mairixrc – configuration file for <a href="/docs/linux/man/1-mairix/">mairix</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>$HOME/.mairixrc</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mairixrc</i> file tells <b>mairix</b> where your mail folders are located. It also tells <b>mairix</b> where the results of searches are to be written.</p>
<p><b>mairix</b> searches for this file at <i>$HOME/.mairixrc</i> unless the <b>-f</b> option is used.</p>
<p>The directives <b>base</b>, <b>mfolder</b>, and <b>database</b> must always appear in the file. There must also be some folder definitions (using the <b>maildir</b>, <b>mh</b>, or <b>mbox</b>) directives.</p>
 <h3>Comments</h3>
<p>Any line starting with a '#' character is treated as a comment.</p>
 <h3>Directives</h3>
<dl> 
<dt><b>base=</b><i>base-directory</i></dt> 
<dd>This defines the path to the common parent directory of all your maildir folders.  </dd> 
<dt><b>imap_server=</b><i>hostname</i></dt> 
<dd>If any IMAP source folders are specified or the results folder is an IMAP folder, this defines the host name of the IMAP server. The port is currently always 143. This option is mutually exclusive with the 'imap_pipe' option.  </dd> 
<dt><b>imap_pipe=</b><i>shell-command</i></dt> 
<dd>If any IMAP source folders are specified or the results folder is an IMAP folder, this defines a shell command that can be used to connect to the IMAP server and talk to it over UNIX pipes instead of a TCP/IP connection. This option is mutually exclusive with the 'imap_server' option.  </dd> 
<dt><b>imap_username=</b><i>username</i></dt> 
<dd>If any IMAP source folders are specified or the results folder is an IMAP folder, this defines the user name to use to log in to the IMAP server. This parameter is optional, but IMAP servers normally require clients to log in, so it is normally necessary to specify it. One example of a case where it is not required is if the 'imap_pipe' option is in use the the shell command established a connection with an IMAP server in pre-autenticated state.  </dd> 
<dt><b>imap_password=</b><i>password</i></dt> 
<dd>If any IMAP source folders are specified or the results folder is an IMAP folder, this defines the password to use to log in to the IMAP server. This parameter is optional, but IMAP servers normally require clients to log in, so it is normally necessary to specify it.  </dd> 
<dt><b>maildir=</b><i>list-of-folder-specifications</i></dt> 
<dd>This is a colon-separated list of the Maildir folders (relative to `base') that you want indexed. Any entry that ends `...' is recursively scanned to find any Maildir folders underneath it. <p>More than one line starting with `maildir' can be included. In this case, mairix joins the lines together with colons as though a single list of folders had been given on a single very long line.</p> <p>Each colon-separated entry may be a wildcard. See the discussion under mbox (below) for the wildcard syntax. For example</p> </dd>
</dl>
 <pre>maildir=zzz/foo*...</pre> 
<dl> 
 
<dd>will match maildir folders like these (relative to the <i>base-directory</i>)</dd>
</dl>
 <pre>zzz/foobar/xyz
zzz/fooquux
zzz/foo
zzz/fooabc/u/v/w</pre> 
<dl> 
 
<dd> <p>and</p> </dd>
</dl>
 <pre>maildir=zzz/foo[abc]*</pre> 
<dl> 
 
<dd>will match maildir folders like these (relative to the folder_base)</dd>
</dl>
 <pre>zzz/fooa
zzz/fooaaaxyz
zzz/foobcd
zzz/fooccccccc</pre> 
<dl> 
 
<dd>If a folder name contains a colon, you can write this by using the sequence '\:' to escape the colon. Otherwise, the backslash character is treated normally. (If the folder name actually contains the sequence '\:', you're out of luck.)  </dd>
</dl>
<dl> 
<dt><b>mh=</b><i>list-of-folder-specifications</i></dt> 
<dd>This is a colon-separated list of the MH folders (relative to `base') that you want indexed. Any entry that ends '...' is recursively scanned to find any MH folders underneath it. <p>More than one line starting with 'mh' can be included. In this case, mairix joins the lines together with colons as though a single list of folders had been given on a single very long line.</p> <p>Each colon-separated entry may be a wildcard, see the discussion under maildir (above) and mbox (below) for the syntax and semantics of specifying wildcards.</p> <p><b>mairix</b> recognizes the types of MH folders created by the following email applications:</p> </dd>
</dl> <ul> <li>xmh</li> <li>sylpheed</li> <li>claws-mail</li> <li>evolution</li> <li>NNML</li> <li>Mew</li>
</ul> 
<dl> 
<dt><b>mbox=</b><i>list-of-folder-specifications</i></dt> 
<dd>This is a colon-separated list of the mbox folders (relative to `base') that you want indexed. <p>Each colon-separated item in the list can be suffixed by '...'. If the item matches a regular file, that file is treated as a mbox folder and the '...' suffix is ignored. If the item matches a directory, a recursive scan of everything inside that directory is made, and all regular files are initially considered as mbox folders. (Any directories found in this scan are themselves scanned, since the scan is recursive.)</p> <p>Each colon-separated item may contain wildcard operators, but only in its final path component. The wildcard operators currently supported are</p>  </dd> 
<dt>*</dt> 
<dd>Match zero or more characters (each character matched is arbitrary)  </dd> 
<dt>?</dt> 
<dd>Match exactly one arbitrary character  </dd> 
<dt>[abcs-z]</dt> 
<dd>Character class : match a single character from the set a, b, c, s, t, u, v, w, x, y and z. <p>To include a literal ']' in the class, place it immediately after the opening '['. To include a literal '-' in the class, place it immediately before the closing ']'.</p> <p>If these metacharacters are included in non-final path components, they have no special meaning.</p> <p>Here are some examples</p>  </dd> 
<dt>mbox=foo/bar*</dt> 
<dd>matches 'foo/bar', 'foo/bar1', 'foo/barrrr' etc  </dd> 
<dt>mbox=foo*/bar*</dt> 
<dd>matches 'foo*/bar', 'foo*/bar1', 'foo*/barrrr' etc  </dd> 
<dt>mbox=foo/*</dt> 
<dd>matches 'foo/bar', 'foo/bar1', 'foo/barrrr', 'foo/foo', ´foo/x' etc  </dd> 
<dt>mbox=foo...</dt> 
<dd>matches any regular file in the tree rooted at 'foo'  </dd> 
<dt>mbox=foo/*...</dt> 
<dd>same as before  </dd> 
<dt>mbox=foo/[a-z]*...</dt> 
<dd>matches 'foo/a', 'foo/aardvark/xxx', 'foo/zzz/foobar', ´foo/w/x/y/zzz', but not 'foo/A/foobar' <p>Regular files that are mbox folder candidates are examined internally. Only files containing standard mbox 'From ' separator lines will be scanned for messages.</p> <p>If a regular file has a name ending in '.gz', and gzip support is compiled into the <b>mairix</b> binary, the file will be treated as a gzipped mbox.</p> <p>If a regular file has a name ending in '.bz2', and bzip support is compiled into the <b>mairix</b> binary, the file will be treated as a bzip2'd mbox.</p> <p>More than one line starting with 'mbox' can be included. In this case, <b>mairix</b> joins the lines together with colons as though a single list of folders had been given on a single very long line.</p> <p><b>mairix</b> performs no locking of mbox folders when it is accessing them. If a mail delivery program is modifying the mbox at the same time, it is likely that one or messages in the mbox will never get indexed by <b>mairix</b> (until the database is removed and recreated from scratch, anyway.) The assumption is that <b>mairix</b> will be used to index archive folders rather than incoming ones, so this is unlikely to be much of a problem in reality.</p> <p><b>mairix</b> can support a maximum of 65536 separate mboxes, and a maximum of 65536 messages within any one mbox.</p>  </dd> 
<dt><b>imap=</b><i>list-of-folders</i></dt> 
<dd>This is a colon-separated list of the IMAP folders that you want indexed. <p>These folders must all be located on the same account on the same IMAP server. The configuration options imap_server and imap_pipe specify how to connect to the IMAP server.</p> <p>More than one line starting with 'imap' can be included. In this case, <b>mairix</b> joins the lines together with colons as though a single list of folders had been given on a single very long line.</p> </dd> 
<dt><b>omit=</b><i>list-of-glob-patterns</i></dt> 
<dd>This is a colon-separated list of glob patterns for folders to be omitted from the indexing. This allows wide wildcards and recursive elements to be used in the <b>maildir</b>,<b>mh</b>, and<b>mbox</b> directives, with the <b>omit</b> option used to selectively remove unwanted folders from the folder lists. <p>Within the glob patterns, a single '*' matches any sequence of characters other than '/'. However '**' matches any sequence of characters including '/'. This allows glob patterns to be constructed which have a wildcard for just one directory component, or for any number of directory components.</p> <p>The _omit_ option can be specified as many times as required so that the list of patterns doesn't all have to fit on one line.</p> <p>As an example,</p> </dd>
</dl>
 <pre>mbox=bulk...
omit=bulk/spam*</pre> 
<dl> 
 
<dd>will index all mbox folders at any level under the 'bulk' subdirectory of the base folder, except for those folders whose names start 'bulk/spam', e.g. 'bulk/spam', 'bulk/spam2005' etc. <p>In constrast,</p> </dd>
</dl>
 <pre>mbox=bulk...
omit=bulk/spam**</pre> 
<dl> 
 
<dd>will index all mbox folders at any level under the 'bulk' subdirectory of the base folder, except for those folders whose names start 'bulk/spam', e.g. 'bulk/spam', 'bulk/spam2005', ´bulk/spam/2005', 'bulk/spam/2005/jan' etc.  </dd>
</dl>
<dl> 
<dt><b>nochecks</b></dt> 
<dd>This takes no arguments. If a line starting with <b>nochecks is</b> present, it is the equivalent of specifying the <b>-Q</b> flag to every indexing run.  </dd> 
<dt><b>mfolder=</b><i>match-folder-name</i></dt> 
<dd>This defines the name of the folder (within the directory specified by <b>base</b>) into which the search mode writes its output. (If the <b>mformat</b> used is 'raw' or 'excerpt', then this setting is not used and may be omitted.) <p>The <b>mfolder</b> setting may be over-ridden for a particular search by using the <b>-o</b> option to <b>mairix</b>.</p> <p><b>mairix</b> will refuse to output search results to a folder that appears to be amongst those that are indexed. This is to prevent accidental deletion of emails.</p> <p>If the first character of the mfolder value is '/' or '.', it is taken as a pathname in its own right. This allows you to specify absolute paths and paths relative to the current directory where the mfolder should be written. Otherwise, the value of mfolder is appended to the value of base, in the same way as for the source folders.</p>  </dd> 
<dt><b>mformat=</b><i>format</i></dt> 
<dd>This defines the type of folder used for the match folder where the search results go. There are six valid settings for <i>format</i>, namely 'maildir', 'mh', 'mbox', 'imap', 'raw', or 'excerpt'. If the 'raw' setting is used then <b>mairix</b> will just print out the path names of the files that match and no match folder will be created. If the 'excerpt' setting is used, <b>mairix</b> will also print out the To:, Cc:, From:, Subject: and Date: headers of the matching messages. 'maildir' is the default if this option is not defined. The setting is case-insensitive.  </dd> 
<dt><b>database=</b><i>path-to-database</i></dt> 
<dd>This defines the path where <b>mairix</b>'s index database is kept. You can keep this file anywhere you like. <p>Currently, <b>mairix</b> will place a single database file at the location indicated by <i>path-to-database</i>. However, a future version of <b>mairix</b> may instead place a directory containing several files at this location.</p> <p><i>path-to-database</i> should be an absolute pathname (starting with '/'). If a relative pathname is used, it will be interpreted relative to the current directory at the time <b>mairix</b> is run, (<b>not</b> relative to the location of the <i>mairixrc</i> file or anything like that.)</p>  </dd> 
<dt><b>follow_mbox_symlinks</b></dt> 
<dd>This takes no arguments. By default, mairix will skip symlinks to mboxes when indexing. If a line starting with <b>follow_mbox_symlinks</b> is present, mairix will follow them instead of skipping them.  </dd>
</dl> <h3>Expansions</h3>
<p>The part of each line in '.mairixrc' following the equals sign can contain the following types of expansion:</p>

<dl> 
<dt><b>Home directory expansion</b></dt> 
<dd>If the sequence '~/' appears at the start of the text after the equals sign, it is expanded to the user's home directory. Example:</dd>
</dl>
 <pre>database=~/Mail/mairix_database</pre> 
<dl> 
 

</dl>
<dl> 
<dt><b>Environment expansion</b></dt> 
<dd>If a '$' is followed by a sequence of alpha-numeric characters (or ´_'), the whole string is replaced by looking up the corresponding environment variable. Similarly, if '$' is followed by an open brace ('{'), everything up to the next close brace is looked up as an environment variable and the result replaces the entire sequence. <p>Suppose in the shell we do</p> </dd>
</dl>
 <pre>export FOO=bar</pre> 
<dl> 
 
<dd>and the '.mairixrc' file contains</dd>
</dl>
 <pre>maildir=xxx/$FOO
mbox=yyy/a${FOO}b</pre> 
<dl> 
 
<dd>this is equivalent to</dd>
</dl>
 <pre>maildir=xxx/bar
mbox=yyy/abarb</pre> 
<dl> 
 
<dd>If the specified environment variable is not set, the replacement is the empty string.  </dd>
</dl> <h2>NOTES</h2>
<p>An alternative path to the configuration file may be given with the <b>-f</b> option to <a href="/docs/linux/man/1-mairix/">mairix</a>(1).</p>
