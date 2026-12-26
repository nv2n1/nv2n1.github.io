---

title: "git-commit-tree(1)"
name: "git-commit-tree"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-commit-tree/"
description: "git-commit-tree – Create a new commit object"
---

<p>git-commit-tree – Create a new commit object</p> <h2>SYNOPSIS</h2>
<pre><code>git commit-tree &lt;tree&gt; [(-p &lt;parent&gt;)...]
git commit-tree [(-p &lt;parent&gt;)...] [-S[&lt;keyid&gt;]] [(-m &lt;message&gt;)...]
                  [(-F &lt;file&gt;)...] &lt;tree&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This is usually not what an end user wants to run directly. See <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) instead.</p>
<p>Creates a new commit object based on the provided tree object and emits the new commit object id on stdout. The log message is read from the standard input, unless <b>-m</b> or <b>-F</b> options are given.</p>
<p>The <b>-m</b> and <b>-F</b> options can be given any number of times, in any order. The commit log message will be composed in the order in which the options are given.</p>
<p>A commit object may have any number of parents. With exactly one parent, it is an ordinary commit. Having more than one parent makes the commit a merge between several lines of history. Initial (root) commits have no parents.</p>
<p>While a tree represents a particular directory state of a working directory, a commit represents that state in &quot;time&quot;, and explains how to get there.</p>
<p>Normally a commit would identify a new &quot;HEAD&quot; state, and while Git doesn’t care where you save the note about that state, in practice we tend to just write the result to the file that is pointed at by <b>.git/HEAD</b>, so that we can always see what the last committed state was.</p> <h2>OPTIONS</h2>
<p>&lt;tree&gt;</p>
<p>An existing tree object.</p>
<p>-p &lt;parent&gt;</p>
<p>Each <b>-p</b> indicates the id of a parent commit object.</p>
<p>-m &lt;message&gt;</p>
<p>A paragraph in the commit log message. This can be given more than once and each &lt;message&gt; becomes its own paragraph.</p>
<p>-F &lt;file&gt;</p>
<p>Read the commit log message from the given file. Use <b>-</b> to read from the standard input. This can be given more than once and the content of each file becomes its own paragraph.</p>
<p>-S[&lt;keyid&gt;], --gpg-sign[=&lt;keyid&gt;], --no-gpg-sign</p>
<p>GPG-sign commits. The <b>keyid</b> argument is optional and defaults to the committer identity; if specified, it must be stuck to the option without a space. <b>--no-gpg-sign</b> is useful to countermand a <b>--gpg-sign</b> option given earlier on the command line.</p> <h2>COMMIT INFORMATION</h2>
<p>A commit encapsulates:</p>

<p>•all parent object ids</p>

<p>•author name, email and date</p>

<p>•committer name and email and the commit time.</p>
<p>A commit comment is read from stdin. If a changelog entry is not provided via &quot;&lt;&quot; redirection, <i>git commit-tree</i> will just wait for one to be entered and terminated with ^D.</p> <h2>DATE FORMATS</h2>
<p>The <b>GIT_AUTHOR_DATE</b> and <b>GIT_COMMITTER_DATE</b> environment variables support the following date formats:</p>
<p>Git internal format</p>
<p>It is <i>&lt;unix-timestamp&gt;</i> <i>&lt;time-zone-offset&gt;</i>, where <i>&lt;unix-timestamp&gt;</i> is the number of seconds since the UNIX epoch. <i>&lt;time-zone-offset&gt;</i> is a positive or negative offset from UTC. For example CET (which is 1 hour ahead of UTC) is <b>+0100</b>.</p><p>It is safer to prepend the <i>&lt;unix-timestamp&gt;</i> with <b>@</b> (e.g., <b>@0</b> <b>+0000</b>), which forces Git to interpret it as a raw timestamp. This is required for values less than 100,000,000 (which have fewer than 9 digits) to avoid confusion with other date formats like <b>YYYYMMDD</b>.</p> <p>RFC 2822</p>
<p>The standard date format as described by RFC 2822, for example <b>Thu</b>, <b>07</b> <b>Apr</b> <b>2005</b> <b>22:13:13</b> <b>+0200</b>.</p>
<p>ISO 8601</p>
<p>Time and date specified by the ISO 8601 standard, for example <b>2005-04-07T22:13:13</b>. The parser accepts a space instead of the <b>T</b> character as well. Fractional parts of a second will be ignored, for example <b>2005-04-07T22:13:13.019</b> will be treated as <b>2005-04-07T22:13:13</b>.</p>
<p><br/>
<b>Note</b>
<br/>
In addition, the date part is accepted in the following formats: <b>YYYY.MM.DD</b>, <b>MM/DD/YYYY</b> and <b>DD.MM.YYYY</b>.</p> <h2>DISCUSSION</h2>
<p>Git is to some extent character encoding agnostic.</p>

<p>•The contents of the blob objects are uninterpreted sequences of bytes. There is no encoding translation at the core level.</p>

<p>•Path names are encoded in UTF-8 normalization form C. This applies to tree objects, the index file, ref names, as well as path names in command line arguments, environment variables and config files (<b>.git/config</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)), <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5), <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) and <b><a href="/docs/linux/man/5-gitmodules/">gitmodules</a></b>(5)).</p><p>Note that Git at the core level treats path names simply as sequences of non-NUL bytes, there are no path name encoding conversions (except on Mac and Windows). Therefore, using non-ASCII path names will mostly work even on platforms and file systems that use legacy extended ASCII encodings. However, repositories created on such systems will not work properly on UTF-8-based systems (e.g. Linux, Mac, Windows) and vice versa. Additionally, many Git-based tools simply assume path names to be UTF-8 and will fail to display other encodings correctly.</p> 
<p>•Commit log messages are typically encoded in UTF-8, but other extended ASCII encodings are also supported. This includes ISO-8859-x, CP125x and many others, but <i>not</i> UTF-16/32, EBCDIC and CJK multi-byte encodings (GBK, Shift-JIS, Big5, EUC-x, CP9xx etc.).</p>
<p>Although we encourage that the commit log messages are encoded in UTF-8, both the core and Git Porcelain are designed not to force UTF-8 on projects. If all participants of a particular project find it more convenient to use legacy encodings, Git does not forbid it. However, there are a few things to keep in mind.</p>

<p>1.<b>git</b> <b>commit</b> and <b>git</b> <b>commit-tree</b> issue a warning if the commit log message given to it does not look like a valid UTF-8 string, unless you explicitly say your project uses a legacy encoding. The way to say this is to have <b>i18n.commitEncoding</b> in <b>.git/config</b> file, like this:</p> <pre>[i18n]
        commitEncoding = ISO-8859-1</pre> <p>Commit objects created with the above setting record the value of <b>i18n.commitEncoding</b> in their <b>encoding</b> header. This is to help other people who look at them later. Lack of this header implies that the commit log message is encoded in UTF-8.</p> 
<p>2.<b>git</b> <b>log</b>, <b>git</b> <b>show</b>, <b>git</b> <b>blame</b> and friends look at the <b>encoding</b> header of a commit object, and try to re-code the log message into UTF-8 unless otherwise specified. You can specify the desired output encoding with <b>i18n.logOutputEncoding</b> in <b>.git/config</b> file, like this:</p> <pre>[i18n]
        logOutputEncoding = ISO-8859-1</pre> <p>If you do not have this configuration variable, the value of <b>i18n.commitEncoding</b> is used instead.</p> <p>Note that we deliberately chose not to re-code the commit log message when a commit is made to force UTF-8 at the commit object level, because re-coding to UTF-8 is not necessarily a reversible operation.</p> <h2>FILES</h2>
<p>/etc/mailname</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-write-tree/">git-write-tree</a></b>(1) <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
