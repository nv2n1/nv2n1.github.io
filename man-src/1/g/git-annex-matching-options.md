---
title: "git-annex-matching-options(1)"
name: "git-annex-matching-options"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-matching-options/"
description: "git-annex-matching-options – specifying what to act on"
---

<p>git-annex-matching-options – specifying what to act on</p> <h2>DESCRIPTION</h2>
<p>Many git-annex commands support using these options to specify which files they act on. Some of these options can also be used by commands to specify which keys they act on.</p>
<p>Arbitrarily complicated expressions can be built using these options. For example:</p>
<p> <br/> --include='*.mp3' --and -( --in=usbdrive --or --in=archive -)</p>
<p>The above example makes git-annex work on only mp3 files that are present in either of two repositories.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--exclude=glob</b></dt> 
 
 
<dd>Skips files matching the glob pattern. The glob is matched relative to the current directory. For example:</dd> 
 
<dd>git annex get --exclude='*.mp3' --exclude='subdir/*'</dd> 
 
<dd>Note that this will not match anything when using --all or --unused.</dd> 
<dt><b>--include=glob</b></dt> 
<dd>Skips files not matching the glob pattern. (Same as <b>--not --exclude</b>.) For example, to include only mp3 and ogg files:</dd> 
 
<dd>git annex get --include='*.mp3' --or --include='*.ogg'</dd> 
 
<dd>Note that this will not skip anything when using --all or --unused.</dd> 
<dt><b>--excludesamecontent=glob</b></dt> 
<dd>Skips a file when there is another file with the same content, whose name matches the glob. The glob is matched relative to the current directory.</dd> 
 
<dd>For example, to drop files in the archive directory, but not when the same content is used by a file in the work directory:</dd> 
 
<dd>git annex drop archive/ --excludesamecontent='work/*'</dd> 
<dt><b>--includesamecontent=glob</b></dt> 
<dd>Skips files when there is no other file with the same content whose name matches the glob. (Same as <b>--not --excludesamecontent</b>)</dd> 
 
<dd>For example, if you have inbox and outbox directories, and want to find anything in the inbox that has the same content as something in the outbox:</dd> 
 
<dd>git annex find inbox --includesamecontent='outbox/*'</dd> 
<dt><b>--in=repository</b></dt> 
<dd>Matches only when git-annex believes that the content is present in a repository.</dd> 
 
<dd>The repository should be specified using the name of a configured remote, or the UUID or description of a repository. For the current repository, use <b>--in=here</b></dd> 
 
<dd>Note that this does not check remote repositories to verify that content is still present on them. However, when checking the current repository, it does verify that content is present in it.</dd> 
<dt><b>--in=repository@{date}</b></dt> 
<dd>Matches only when the content was present in a repository on the given date.</dd> 
 
<dd>The date is specified in the same syntax documented in <a href="/docs/linux/man/7-gitrevisions/">gitrevisions</a>(7). Note that this uses the reflog, so dates far in the past cannot be queried.</dd> 
 
<dd>For example, you might need to run <b>git annex drop .</b> to temporarily free up disk space. The next day, you can get back the files you dropped using <b>git annex get . --in=here@{yesterday}</b></dd> 
<dt><b>--expected-present</b></dt> 
<dd>Matches only when git-annex believes that the content is present in the local repository.</dd> 
 
<dd>This is like <b>--in=here</b>, except it does not verify that the content is actually present. So it can be used in situations where the location tracking information is known to be out of date.</dd> 
 
<dd>For example, if a repository is being restored from a backup that did not include the git-annex objects, this could be used to get back all files that were expected to be in it: <b>git-annex get --expected-present</b></dd> 
<dt><b>--copies=number</b></dt> 
<dd>Matches only when git-annex believes there are the specified number of copies, or more. Note that it does not check remotes to verify that the copies still exist.</dd> 
<dt><b>--copies=trustlevel:number</b></dt> 
<dd>Matches only when git-annex believes there are the specified number of copies, on remotes with the specified trust level. For example, <b>--copies=trusted:2</b></dd> 
 
<dd>To match any trust level at or higher than a given level, use 'trustlevel+'. For example, <b>--copies=semitrusted+:2</b></dd> 
<dt><b>--copies=groupname:number</b></dt> 
<dd>Matches only when git-annex believes there are the specified number of copies, on remotes in the specified group. For example, <b>--copies=archive:2</b></dd> 
<dt><b>--lackingcopies=number</b></dt> 
<dd>Matches only when git-annex believes that the specified number or more additional copies need to be made in order to satisfy numcopies settings.</dd> 
<dt><b>--approxlackingcopies=number</b></dt> 
<dd>Like lackingcopies, but does not look at .gitattributes annex.numcopies settings. This makes it significantly faster.</dd> 
<dt><b>--inbackend=name</b></dt> 
<dd>Matches only when content is stored using the specified key-value backend.</dd> 
<dt><b>--securehash</b></dt> 
<dd>Matches only when content is hashed using a cryptographically secure function.</dd> 
<dt><b>--inallgroup=groupname</b></dt> 
<dd>Matches only when git-annex believes content is present in all repositories in the specified group.</dd> 
<dt><b>--onlyingroup=groupname</b></dt> 
<dd>Matches only when git-annex believes content is present in at least one repository that is in the specified group, and is not present in any repositories that are not in the specified group.</dd> 
<dt><b>--smallerthan=size</b></dt> 
 
<dt><b>--largerthan=size</b></dt> 
<dd>Matches only when the content is is smaller than, or larger than the specified size.</dd> 
 
<dd>The size can be specified with any commonly used units, for example, &quot;0.5 gb&quot; or &quot;100 KiloBytes&quot;</dd> 
<dt><b>--metadata field=glob</b></dt> 
<dd>Matches only when there is a metadata field attached with a value that matches the glob. The values of metadata fields are matched case insensitively.</dd> 
<dt><b>--metadata field&lt;value</b> / <b>--metadata field&gt;value</b></dt> 
 
<dt><b>--metadata field&lt;=value</b> / <b>--metadata field&gt;=value</b></dt> 
<dd>Matches only when there is a metadata field attached with a value that is less then or greater than the specified value, respectively.</dd> 
 
<dd>When both values are numbers, the comparison is done numerically. When one value is not a number, the values are instead compared lexicographically.</dd> 
 
<dd>(Note that you will need to quote the second parameter to avoid the shell doing redirection.)</dd> 
<dt><b>--url=glob</b></dt> 
<dd>Matches when the content is recorded as being present in an url that matches the glob.</dd> 
<dt><b>--want-get</b></dt> 
<dd>Matches only when the preferred content settings for the local repository make it want to get content. Note that this will match even when the content is already present, unless limited with e.g., <b>--not --in=here</b></dd> 
<dt><b>--want-drop</b></dt> 
<dd>Matches only when the preferred content settings for the local repository make it want to drop content. Note that this will match even when the content is not present, unless limited with e.g., <b>--not --in=here</b></dd> 
 
<dd>Things that this matches will not necessarily be dropped by <b>git-annex drop --auto</b>. This does not check that there are enough copies to drop. Also the same content may be used by a file that is not wanted to be dropped.</dd> 
<dt><b>--want-get-by=repository</b></dt> 
<dd>Matches only when the preferred content settings for the specified repository make it want to get content. Note that this will match even when the content is already present in that repository, unless limited with e.g., <b>--not --in=repository</b></dd> 
 
<dd>The repository should be specified using the name of a configured remote, or the UUID or description of a repository. <b>--want-get-by=here</b> is the same as <b>--want-get</b>.</dd> 
<dt><b>--want-drop-by=repository</b></dt> 
<dd>Matches only when the preferred content settings for the specificed repository make it want to drop content. Note that this will match even when the content is not present, unless limited with e.g., <b>--not --in=repository</b></dd> 
 
<dd>The repository should be specified using the name of a configured remote, or the UUID or description of a repository. <b>--want-drop-by=here</b> is the same as <b>--want-drop</b>.</dd> 
<dt><b>--accessedwithin=interval</b></dt> 
<dd>Matches when the content was accessed recently, within the specified time interval.</dd> 
 
<dd>The interval can be in the form &quot;5m&quot; or &quot;1h&quot; or &quot;2d&quot; or &quot;1y&quot;, or a combination such as &quot;1h5m&quot;.</dd> 
 
<dd>So for example, <b>--accessedwithin=1d</b> matches when the content was accessed within the past day.</dd> 
 
<dd>If the OS or filesystem does not support access times, this will not match anything.</dd> 
<dt><b>--unlocked</b></dt> 
<dd>Matches annexed files that are unlocked.</dd> 
<dt><b>--locked</b></dt> 
<dd>Matches annexed files that are locked.</dd> 
<dt><b>--mimetype=glob</b></dt> 
<dd>Looks up the MIME type of a file, and checks if the glob matches it.</dd> 
 
<dd>For example, <b>--mimetype=&quot;text/*&quot;</b> will match many varieties of text files, including &quot;text/plain&quot;, but also &quot;text/x-shellscript&quot;, &quot;text/x-makefile&quot;, etc.</dd> 
 
<dd>The MIME types are the same that are displayed by running <b>file --mime-type</b></dd> 
 
<dd>If the file's annexed content is not present, the file will not match.</dd> 
 
<dd>This is only available to use when git-annex was built with the MagicMime build flag.</dd> 
<dt><b>--mimeencoding=glob</b></dt> 
<dd>Looks up the MIME encoding of a file, and checks if the glob matches it.</dd> 
 
<dd>For example, <b>--mimeencoding=binary</b> will match many kinds of binary files.</dd> 
 
<dd>The MIME encodings are the same that are displayed by running <b>file --mime-encoding</b></dd> 
 
<dd>If the file's annexed content is not present, the file will not match.</dd> 
 
<dd>This is only available to use when git-annex was built with the MagicMime build flag.</dd> 
<dt><b>--anything</b></dt> 
<dd>Always matches. One way this can be useful is <b>git-annex find --anything</b> will list all annexed files, whether their content is present or not.</dd> 
<dt><b>--nothing</b></dt> 
<dd>Never matches. (Same as <b>--not --anything</b>)</dd> 
<dt><b>--not</b></dt> 
<dd>Inverts the next matching option. For example, to match when there are less than 3 copies, use <b>--not --copies=3</b></dd> 
<dt><b>--and</b></dt> 
<dd>Requires that both the previous and the next matching option matches. The default.</dd> 
<dt><b>--or</b></dt> 
<dd>Requires that either the previous, or the next matching option matches.</dd> 
<dt><b>-(</b></dt> 
<dd>Opens a group of matching options.</dd> 
<dt><b>-)</b></dt> 
<dd>Closes a group of matching options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
