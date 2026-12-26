---

title: "git-am(1)"
name: "git-am"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-am/"
description: "git-am – Apply a series of patches from a mailbox"
---

<p>git-am – Apply a series of patches from a mailbox</p> <h2>SYNOPSIS</h2>
<pre><code>git am [--signoff] [--keep] [--[no-]keep-cr] [--[no-]utf8] [--[no-]verify]
         [--[no-]3way] [--interactive] [--committer-date-is-author-date]
         [--ignore-date] [--ignore-space-change | --ignore-whitespace]
         [--whitespace=&lt;action&gt;] [-C&lt;n&gt;] [-p&lt;n&gt;] [--directory=&lt;dir&gt;]
         [--exclude=&lt;path&gt;] [--include=&lt;path&gt;] [--reject] [-q | --quiet]
         [--[no-]scissors] [-S[&lt;key-id&gt;]] [--patch-format=&lt;format&gt;]
         [--quoted-cr=&lt;action&gt;]
         [--empty=(stop|drop|keep)]
         [(&lt;mbox&gt; | &lt;Maildir&gt;)...]
git am (--continue | --skip | --abort | --quit | --retry | --show-current-patch[=(diff|raw)] | --allow-empty)</code></pre><h2>DESCRIPTION</h2>
<p>Splits mail messages in a mailbox into commit log messages, authorship information, and patches, and applies them to the current branch. You could think of it as a reverse operation of <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) run on a branch with a straight history without merges.</p> <h2>OPTIONS</h2>
<p>(<i>&lt;mbox&gt;</i>|<i>&lt;Maildir&gt;</i>)...</p>
<p>The list of mailbox files to read patches from. If you do not supply this argument, the command reads from the standard input. If you supply directories, they will be treated as Maildirs.</p>
<p><b>-s</b>, <b>--signoff</b></p>
<p>Add a <b>Signed-off-by</b> trailer to the commit message (see <b><a href="/docs/linux/man/1-git-interpret-trailers/">git-interpret-trailers</a></b>(1)), using the committer identity of yourself. See the signoff option in <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1) for more information.</p>
<p><b>-k</b>, <b>--keep</b></p>
<p>Pass <b>-k</b> flag to <b><a href="/docs/linux/man/1-git-mailinfo/">git-mailinfo</a></b>(1).</p>
<p><b>--keep-non-patch</b></p>
<p>Pass <b>-b</b> flag to <b><a href="/docs/linux/man/1-git-mailinfo/">git-mailinfo</a></b>(1).</p>
<p><b>--keep-cr</b>, <b>--no-keep-cr</b></p>
<p>With <b>--keep-cr</b>, call <b><a href="/docs/linux/man/1-git-mailsplit/">git-mailsplit</a></b>(1) with the same option, to prevent it from stripping CR at the end of lines. <b>am.keepcr</b> configuration variable can be used to specify the default behaviour. <b>--no-keep-cr</b> is useful to override <b>am.keepcr</b>.</p>
<p><b>-c</b>, <b>--scissors</b></p>
<p>Remove everything in body before a scissors line (see <b><a href="/docs/linux/man/1-git-mailinfo/">git-mailinfo</a></b>(1)). Can be activated by default using the <b>mailinfo.scissors</b> configuration variable.</p>
<p><b>--no-scissors</b></p>
<p>Ignore scissors lines (see <b><a href="/docs/linux/man/1-git-mailinfo/">git-mailinfo</a></b>(1)).</p>
<p><b>--quoted-cr=</b><i>&lt;action&gt;</i></p>
<p>This flag will be passed down to <b><a href="/docs/linux/man/1-git-mailinfo/">git-mailinfo</a></b>(1).</p>
<p><b>--empty=</b>(<b>drop</b>|<b>keep</b>|<b>stop</b>)</p>
<p>How to handle an e-mail message lacking a patch:</p><p><b>drop</b></p>
<p>The e-mail message will be skipped.</p>
<p><b>keep</b></p>
<p>An empty commit will be created, with the contents of the e-mail message as its log.</p>
<p><b>stop</b></p>
<p>The command will fail, stopping in the middle of the current <b>am</b> session. This is the default behavior.</p> <p><b>-m</b>, <b>--message-id</b></p>
<p>Pass the <b>-m</b> flag to <b><a href="/docs/linux/man/1-git-mailinfo/">git-mailinfo</a></b>(1), so that the <b>Message-ID</b> header is added to the commit message. The <b>am.messageid</b> configuration variable can be used to specify the default behaviour.</p>
<p><b>--no-message-id</b></p>
<p>Do not add the Message-ID header to the commit message. <b>--no-message-id</b> is useful to override <b>am.messageid</b>.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Be quiet. Only print error messages.</p>
<p><b>-u</b>, <b>--utf8</b></p>
<p>Pass <b>-u</b> flag to <b><a href="/docs/linux/man/1-git-mailinfo/">git-mailinfo</a></b>(1). The proposed commit log message taken from the e-mail is re-coded into UTF-8 encoding (configuration variable <b>i18n.commitEncoding</b> can be used to specify the project’s preferred encoding if it is not UTF-8).</p><p>This was optional in prior versions of git, but now it is the default. You can use <b>--no-utf8</b> to override this.</p> <p><b>--no-utf8</b></p>
<p>Pass <b>-n</b> flag to <b><a href="/docs/linux/man/1-git-mailinfo/">git-mailinfo</a></b>(1).</p>
<p><b>-3</b>, <b>--3way</b>, <b>--no-3way</b></p>
<p>When the patch does not apply cleanly, fall back on 3-way merge if the patch records the identity of blobs it is supposed to apply to and we have those blobs available locally. <b>--no-3way</b> can be used to override <b>am.threeWay</b> configuration variable. For more information, see <b>am.threeWay</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--rerere-autoupdate</b>, <b>--no-rerere-autoupdate</b></p>
<p>After the rerere mechanism reuses a recorded resolution on the current conflict to update the files in the working tree, allow it to also update the index with the result of resolution. <b>--no-rerere-autoupdate</b> is a good way to double-check what <b><a href="/docs/linux/man/1-git-rerere/">git-rerere</a></b>(1) did and catch potential mismerges, before committing the result to the index with a separate <b><a href="/docs/linux/man/1-git-add/">git-add</a></b>(1).</p>
<p><b>--ignore-space-change</b>, <b>--ignore-whitespace</b>, <b>--whitespace=</b><i>&lt;action&gt;</i>, <b>-C</b><i>&lt;n&gt;</i>, <b>-p</b><i>&lt;n&gt;</i>, <b>--directory=</b><i>&lt;dir&gt;</i>, <b>--exclude=</b><i>&lt;path&gt;</i>, <b>--include=</b><i>&lt;path&gt;</i>, <b>--reject</b></p>
<p>These flags are passed to the <b><a href="/docs/linux/man/1-git-apply/">git-apply</a></b>(1) program that applies the patch.</p><p>Valid <i>&lt;action&gt;</i> for the <b>--whitespace</b> option are: <b>nowarn</b>, <b>warn</b>, <b>fix</b>, <b>error</b>, and <b>error-all</b>.</p> <p><b>--patch-format</b></p>
<p>By default the command will try to detect the patch format automatically. This option allows the user to bypass the automatic detection and specify the patch format that the patch(es) should be interpreted as. Valid formats are mbox, mboxrd, stgit, stgit-series, and hg.</p>
<p><b>-i</b>, <b>--interactive</b></p>
<p>Run interactively.</p>
<p><b>--verify</b>, <b>-n</b>, <b>--no-verify</b></p>
<p>Run the <b>pre-applypatch</b> and <b>applypatch-msg</b> hooks. This is the default. Skip these hooks with <b>-n</b> or <b>--no-verify</b>. See also <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5).</p><p>Note that <b>post-applypatch</b> cannot be skipped.</p> <p><b>--committer-date-is-author-date</b></p>
<p>By default the command records the date from the e-mail message as the commit author date, and uses the time of commit creation as the committer date. This allows the user to lie about the committer date by using the same value as the author date.</p>
<p><br/>
<b>Warning</b>
<br/>
The history walking machinery assumes that commits have non-decreasing commit timestamps. You should consider if you really need to use this option. Then you should only use this option to override the committer date when applying commits on top of a base which commit is older (in terms of the commit date) than the oldest patch you are applying.</p> <p><b>--ignore-date</b></p>
<p>By default the command records the date from the e-mail message as the commit author date, and uses the time of commit creation as the committer date. This allows the user to lie about the author date by using the same value as the committer date.</p>
<p><b>--skip</b></p>
<p>Skip the current patch. This is only meaningful when restarting an aborted patch.</p>
<p><b>-S</b>[<i>&lt;key-id&gt;</i>], <b>--gpg-sign</b>[<b>=</b><i>&lt;key-id&gt;</i>], <b>--no-gpg-sign</b></p>
<p>GPG-sign commits. The <i>&lt;key-id&gt;</i> is optional and defaults to the committer identity; if specified, it must be stuck to the option without a space. <b>--no-gpg-sign</b> is useful to countermand both <b>commit.gpgSign</b> configuration variable, and earlier <b>--gpg-sign</b>.</p>
<p><b>--continue</b>, <b>-r</b>, <b>--resolved</b></p>
<p>After a patch failure (e.g. attempting to apply conflicting patch), the user has applied it by hand and the index file stores the result of the application. Make a commit using the authorship and commit log extracted from the e-mail message and the current index file, and continue.</p>
<p><b>--resolvemsg=</b><i>&lt;msg&gt;</i></p>
<p>When a patch failure occurs, <i>&lt;msg&gt;</i> will be printed to the screen before exiting. This overrides the standard message informing you to use <b>--continue</b> or <b>--skip</b> to handle the failure. This is solely for internal use between <b><a href="/docs/linux/man/1-git-rebase/">git-rebase</a></b>(1) and <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1).</p>
<p><b>--abort</b></p>
<p>Restore the original branch and abort the patching operation. Revert the contents of files involved in the am operation to their pre-am state.</p>
<p><b>--quit</b></p>
<p>Abort the patching operation but keep <b>HEAD</b> and the index untouched.</p>
<p><b>--retry</b></p>
<p>Try to apply the last conflicting patch again. This is generally only useful for passing extra options to the retry attempt (e.g., <b>--3way</b>), since otherwise you’ll just see the same failure again.</p>
<p><b>--show-current-patch</b>[<b>=</b>(<b>diff</b>|<b>raw</b>)]</p>
<p>Show the message at which <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1) has stopped due to conflicts. If <b>raw</b> is specified, show the raw contents of the e-mail message; if <b>diff</b>, show the diff portion only. Defaults to <b>raw</b>.</p>
<p><b>--allow-empty</b></p>
<p>After a patch failure on an input e-mail message lacking a patch, create an empty commit with the contents of the e-mail message as its log message.</p> <h2>DISCUSSION</h2>
<p>The commit author name is taken from the &quot;From: &quot; line of the message, and commit author date is taken from the &quot;Date: &quot; line of the message. The &quot;Subject: &quot; line is used as the title of the commit, after stripping common prefix &quot;[PATCH &lt;anything&gt;]&quot;. The &quot;Subject: &quot; line is supposed to concisely describe what the commit is about in one line of text.</p>
<p>&quot;From: &quot;, &quot;Date: &quot;, and &quot;Subject: &quot; lines starting the body override the respective commit author name and title values taken from the headers.</p>
<p>The commit message is formed by the title taken from the &quot;Subject: &quot;, a blank line and the body of the message up to where the patch begins. Excess whitespace at the end of each line is automatically stripped.</p>
<p>The patch is expected to be inline, directly following the message. Any line that is of the form:</p>

<p>•three-dashes and end-of-line, or</p>

<p>•a line that begins with <b>diff</b> <b>-</b>, or</p>

<p>•a line that begins with `Index: `</p>
<p>is taken as the beginning of a patch, and the commit log message is terminated before the first occurrence of such a line.</p>
<p>This means that the contents of the commit message can inadvertently interrupt the processing (see the CAVEATS section below).</p>
<p>When initially invoking <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1), you give it the names of the mailboxes to process. Upon seeing the first patch that does not apply, it aborts in the middle. You can recover from this in one of two ways:</p>

<p>1.skip the current patch by re-running the command with the <b>--skip</b> option.</p>

<p>2.hand resolve the conflict in the working directory, and update the index file to bring it into a state that the patch should have produced. Then run the command with the <b>--continue</b> option.</p>
<p>The command refuses to process new mailboxes until the current operation is finished, so if you decide to start over from scratch, run <b>git</b> <b>am</b> <b>--abort</b> before running the command with mailbox names.</p>
<p>Before any patches are applied, <b>ORIG_HEAD</b> is set to the tip of the current branch. This is useful if you have problems with multiple commits, like running <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1) on the wrong branch or an error in the commits that is more easily fixed by changing the mailbox (e.g. errors in the <b>From:</b> lines).</p> <h2>CAVEATS</h2>
<p>The output from <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) can lead to a different commit message when applied with <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1). The patch that is applied may also be different from the one that was generated, or patch application may fail outright. See the DISCUSSION section above for the syntactic rules.</p>
<p>Note that this is especially problematic for unindented diffs that occur in the commit message; the diff in the commit message might get applied along with the patch section, or the patch application machinery might trip up because the patch target doesn’t apply. This could for example be caused by a diff in a Markdown code block.</p>
<p>The solution for this is to indent the diff or other text that could cause problems.</p>
<p>This loss of fidelity might be simple to notice if you are applying patches directly from a mailbox. However, changes originating from Git could be applied in bulk, in which case this would be much harder to notice. This could for example be a Linux distribution which uses patch files to apply changes on top of the commits from the upstream repositories. This goes to show that this behavior does not only impact email workflows.</p>
<p>Given these limitations, one might be tempted to use a general-purpose utility like <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1) instead. However, <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1) will not only look for unindented diffs (like <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1)) but will try to apply indented diffs as well.</p> <h2>HOOKS</h2>
<p>This command can run <b>applypatch-msg</b>, <b>pre-applypatch</b>, and <b>post-applypatch</b> hooks. See <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5) for more information.</p>
<p>See the <b>--verify</b>/<b>-n</b>/<b>--no-verify</b> options.</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>am.keepcr</b></p>
<p>If true, <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1) will call <b><a href="/docs/linux/man/1-git-mailsplit/">git-mailsplit</a></b>(1) for patches in mbox format with parameter <b>--keep-cr</b>. In this case <b><a href="/docs/linux/man/1-git-mailsplit/">git-mailsplit</a></b>(1) will not remove <b>\r</b> from lines ending with <b>\r\n</b>. Can be overridden by giving <b>--no-keep-cr</b> from the command line.</p>
<p><b>am.threeWay</b></p>
<p>By default, <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1) will fail if the patch does not apply cleanly. When set to true, this setting tells <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1) to fall back on 3-way merge if the patch records the identity of blobs it is supposed to apply to and we have those blobs available locally (equivalent to giving the <b>--3way</b> option from the command line). Defaults to <b>false</b>.</p>
<p><b>am.messageId</b></p>
<p>Add a <b>Message-ID</b> trailer based on the email header to the commit when using <b><a href="/docs/linux/man/1-git-am/">git-am</a></b>(1) (see <b><a href="/docs/linux/man/1-git-interpret-trailers/">git-interpret-trailers</a></b>(1)). See also the <b>--message-id</b> and <b>--no-message-id</b> options.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-apply/">git-apply</a></b>(1), <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
