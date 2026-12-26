---

title: "git-mailinfo(1)"
name: "git-mailinfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-mailinfo/"
description: "git-mailinfo – Extracts patch and authorship from a single e-mail message"
---

<p>git-mailinfo – Extracts patch and authorship from a single e-mail message</p> <h2>SYNOPSIS</h2>
<pre><code>git mailinfo [-k|-b] [-u | --encoding=&lt;encoding&gt; | -n]
               [--[no-]scissors] [--quoted-cr=&lt;action&gt;]
               &lt;msg&gt; &lt;patch&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Reads a single e-mail message from the standard input, and writes the commit log message in &lt;msg&gt; file, and the patches in &lt;patch&gt; file. The author name, e-mail and e-mail subject are written out to the standard output to be used by <i>git am</i> to create a commit. It is usually not necessary to use this command directly. See <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1) instead.</p> <h2>OPTIONS</h2>
<p>-k</p>
<p>Usually the program removes email cruft from the Subject: header line to extract the title line for the commit log message. This option prevents this munging, and is most useful when used to read back <i>git format-patch -k</i> output.</p><p>Specifically, the following are removed until none of them remain:</p>

<p>•Leading and trailing whitespace.</p>

<p>•Leading <b>Re:</b>, <b>re:</b>, and <b>:</b>.</p>

<p>•Leading bracketed strings (between [ and ], usually [<b>PATCH</b>]).</p>
<p>Finally, runs of whitespace are normalized to a single ASCII space character.</p> <p>-b</p>
<p>When -k is not in effect, all leading strings bracketed with <i>[</i> and <i>]</i> pairs are stripped. This option limits the stripping to only the pairs whose bracketed string contains the word &quot;PATCH&quot;.</p>
<p>-u</p>
<p>The commit log message, author name and author email are taken from the e-mail, and after minimally decoding MIME transfer encoding, re-coded in the charset specified by <b>i18n.commitEncoding</b> (defaulting to UTF-8) by transliterating them. This used to be optional but now it is the default.</p><p>Note that the patch is always used as-is without charset conversion, even with this flag.</p> <p>--encoding=&lt;encoding&gt;</p>
<p>Similar to -u. But when re-coding, the charset specified here is used instead of the one specified by <b>i18n.commitEncoding</b> or UTF-8.</p>
<p>-n</p>
<p>Disable all charset re-coding of the metadata.</p>
<p>-m, --message-id</p>
<p>Copy the Message-ID header at the end of the commit message. This is useful in order to associate commits with mailing list discussions.</p>
<p>--scissors</p>
<p>Remove everything in body before a scissors line (e.g. &quot;-- &gt;8 --&quot;). The line represents scissors and perforation marks, and is used to request the reader to cut the message at that line. If that line appears in the body of the message before the patch, everything before it (including the scissors line itself) is ignored when this option is used.</p><p>This is useful if you want to begin your message in a discussion thread with comments and suggestions on the message you are responding to, and to conclude it with a patch submission, separating the discussion and the beginning of the proposed commit log message with a scissors line.</p>
<p>This can be enabled by default with the configuration option mailinfo.scissors.</p> <p>--no-scissors</p>
<p>Ignore scissors lines. Useful for overriding mailinfo.scissors settings.</p>
<p>--quoted-cr=&lt;action&gt;</p>
<p>Action when processes email messages sent with base64 or quoted-printable encoding, and the decoded lines end with a CRLF instead of a simple LF.</p><p>The valid actions are:</p>

<p>•<b>nowarn</b>: Git will do nothing when such a CRLF is found.</p>

<p>•<b>warn</b>: Git will issue a warning for each message if such a CRLF is found.</p>

<p>•<b>strip</b>: Git will convert those CRLF to LF.</p>
<p>The default action could be set by configuration option <b>mailinfo.quotedCR</b>. If no such configuration option has been set, <b>warn</b> will be used.</p> <p>&lt;msg&gt;</p>
<p>The commit log message extracted from e-mail, usually except the title line which comes from e-mail Subject.</p>
<p>&lt;patch&gt;</p>
<p>The patch extracted from e-mail.</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p>mailinfo.scissors</p>
<p>If true, makes <b><a href="/docs/linux/man/1-git-mailinfo/">git-mailinfo</a></b>(1) (and therefore <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1)) act by default as if the --scissors option was provided on the command-line. When active, this feature removes everything from the message body before a scissors line (i.e. consisting mainly of &quot;&gt;8&quot;, &quot;8&lt;&quot; and &quot;-&quot;).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
