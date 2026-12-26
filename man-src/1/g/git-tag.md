---

title: "git-tag(1)"
name: "git-tag"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-tag/"
description: "git-tag – Create, list, delete or verify tags"
---

<p>git-tag – Create, list, delete or verify tags</p> <h2>SYNOPSIS</h2>
<pre><code>git tag [-a | -s | -u &lt;key-id&gt;] [-f] [-m &lt;msg&gt; | -F &lt;file&gt;] [-e]
        [(--trailer &lt;token&gt;[(=|:)&lt;value&gt;])...]
        &lt;tagname&gt; [&lt;commit&gt; | &lt;object&gt;]
git tag -d &lt;tagname&gt;...
git tag [-n[&lt;num&gt;]] -l [--contains &lt;commit&gt;] [--no-contains &lt;commit&gt;]
        [--points-at &lt;object&gt;] [--column[=&lt;options&gt;] | --no-column]
        [--create-reflog] [--sort=&lt;key&gt;] [--format=&lt;format&gt;]
        [--merged &lt;commit&gt;] [--no-merged &lt;commit&gt;] [&lt;pattern&gt;...]
git tag -v [--format=&lt;format&gt;] &lt;tagname&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Add a tag reference in <b>refs/tags/</b>, unless <b>-d</b>/<b>-l</b>/<b>-v</b> is given to delete, list or verify tags.</p>
<p>Unless <b>-f</b> is given, the named tag must not yet exist.</p>
<p>If one of <b>-a</b>, <b>-s</b>, or <b>-u</b> <i>&lt;key-id&gt;</i> is passed, the command creates a <i>tag</i> object, and requires a tag message. Unless <b>-m</b> <i>&lt;msg&gt;</i> or <b>-F</b> <i>&lt;file&gt;</i> is given, an editor is started for the user to type in the tag message.</p>
<p>If <b>-m</b> <i>&lt;msg&gt;</i> or <b>-F</b> <i>&lt;file&gt;</i> or <b>--trailer</b> <i>&lt;token&gt;</i>[<b>=</b><i>&lt;value&gt;</i>] is given and <b>-a</b>, <b>-s</b>, and <b>-u</b> <i>&lt;key-id&gt;</i> are absent, <b>-a</b> is implied.</p>
<p>Otherwise, a tag reference that points directly at the given object (i.e., a lightweight tag) is created.</p>
<p>A cryptographically signed tag object will be created when <b>-s</b> or <b>-u</b> <i>&lt;key-id&gt;</i> is used. The signing backend (GPG, X.509, SSH, etc.) is controlled by the <b>gpg.format</b> configuration variable, defaulting to OpenPGP. When <b>-u</b> <i>&lt;key-id&gt;</i> is not used, the committer identity for the current user is used to find the key for signing. The configuration variable <b>gpg.program</b> is used to specify a custom signing binary.</p>
<p>Tag objects (created with <b>-a</b>, <b>-s</b>, or <b>-u</b>) are called &quot;annotated&quot; tags; they contain a creation date, the tagger name and e-mail, a tagging message, and an optional cryptographic signature. Whereas a &quot;lightweight&quot; tag is simply a name for an object (usually a commit object).</p>
<p>Annotated tags are meant for release while lightweight tags are meant for private or temporary object labels. For this reason, some git commands for naming objects (like <b>git</b> <b>describe</b>) will ignore lightweight tags by default.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--annotate</b></p>
<p>Make an unsigned, annotated tag object</p>
<p><b>-s</b>, <b>--sign</b></p>
<p>Make a cryptographically signed tag, using the default signing key. The signing backend used depends on the <b>gpg.format</b> configuration variable. The default key is determined by the backend. For GPG, it’s based on the committer’s email address, while for SSH it may be a specific key file or agent identity. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--no-sign</b></p>
<p>Override <b>tag.gpgSign</b> configuration variable that is set to force each and every tag to be signed.</p>
<p><b>-u</b> <i>&lt;key-id&gt;</i>, <b>--local-user=</b><i>&lt;key-id&gt;</i></p>
<p>Make a cryptographically signed tag using the given key. The format of the &lt;key-id&gt; and the backend used depend on the <b>gpg.format</b> configuration variable. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Replace an existing tag with the given name (instead of failing)</p>
<p><b>-d</b>, <b>--delete</b></p>
<p>Delete existing tags with the given names.</p>
<p><b>-v</b>, <b>--verify</b></p>
<p>Verify the cryptographic signature of the given tags.</p>
<p><b>-n</b><i>&lt;num&gt;</i></p>
<p><i>&lt;num&gt;</i> specifies how many lines from the annotation, if any, are printed when using <b>-l</b>. Implies <b>--list</b>.</p><p>The default is not to print any annotation lines. If no number is given to <b>-n</b>, only the first line is printed. If the tag is not annotated, the commit message is displayed instead.</p> <p><b>-l</b>, <b>--list</b></p>
<p>List tags. With optional <i>&lt;pattern&gt;</i>..., e.g. <b>git</b> <b>tag</b> <b>--list</b> 'v-*', list only the tags that match the pattern(s).</p><p>Running <b>git</b> <b>tag</b> without arguments also lists all tags. The pattern is a shell wildcard (i.e., matched using <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3)). Multiple patterns may be given; if any of them matches, the tag is shown.</p>
<p>This option is implicitly supplied if any other list-like option such as <b>--contains</b> is provided. See the documentation for each of those options for details.</p> <p><b>--sort=</b><i>&lt;key&gt;</i></p>
<p>Sort based on the key given. Prefix <b>-</b> to sort in descending order of the value. You may use the <b>--sort=</b><i>&lt;key&gt;</i> option multiple times, in which case the last <i>&lt;key&gt;</i> becomes the primary key. Also supports &quot;<b>version:refname</b>&quot; or &quot;<b>v:refname</b>&quot; (tag names are treated as versions). The &quot;<b>version:refname</b>&quot; sort order can also be affected by the &quot;<b>versionsort.suffix</b>&quot; configuration variable. The keys supported are the same as those in <b>git</b> <b>for-each-ref</b>. Sort order defaults to the value configured for the <b>tag.sort</b> variable if it exists, or lexicographic order otherwise. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p>
<p><b>--color</b>[<b>=</b><i>&lt;when&gt;</i>]</p>
<p>Respect any colors specified in the <b>--format</b> option. The <i>&lt;when&gt;</i> field must be one of <b>always</b>, <b>never</b>, or <b>auto</b> (if <i>&lt;when&gt;</i> is absent, behave as if <b>always</b> was given).</p>
<p><b>-i</b>, <b>--ignore-case</b></p>
<p>Sorting and filtering tags are case insensitive.</p>
<p><b>--omit-empty</b></p>
<p>Do not print a newline after formatted refs where the format expands to the empty string.</p>
<p><b>--column</b>[<b>=</b><i>&lt;options&gt;</i>], <b>--no-column</b></p>
<p>Display tag listing in columns. See configuration variable <b>column.tag</b> for option syntax. <b>--column</b> and <b>--no-column</b> without options are equivalent to <b>always</b> and <b>never</b> respectively.</p><p>This option is only applicable when listing tags without annotation lines.</p> <p><b>--contains</b> [<i>&lt;commit&gt;</i>]</p>
<p>Only list tags which contain <i>&lt;commit&gt;</i> (<b>HEAD</b> if not specified). Implies <b>--list</b>.</p>
<p><b>--no-contains</b> [<i>&lt;commit&gt;</i>]</p>
<p>Only list tags which don’t contain <i>&lt;commit&gt;</i> (<b>HEAD</b> if not specified). Implies <b>--list</b>.</p>
<p><b>--merged</b> [<i>&lt;commit&gt;</i>]</p>
<p>Only list tags whose commits are reachable from <i>&lt;commit&gt;</i> (<b>HEAD</b> if not specified).</p>
<p><b>--no-merged</b> [<i>&lt;commit&gt;</i>]</p>
<p>Only list tags whose commits are not reachable from <i>&lt;commit&gt;</i> (<b>HEAD</b> if not specified).</p>
<p><b>--points-at</b> [<i>&lt;object&gt;</i>]</p>
<p>Only list tags of <i>&lt;object&gt;</i> (<b>HEAD</b> if not specified). Implies <b>--list</b>.</p>
<p><b>-m</b> <i>&lt;msg&gt;</i>, <b>--message=</b><i>&lt;msg&gt;</i></p>
<p>Use <i>&lt;msg&gt;</i> (instead of prompting). If multiple <b>-m</b> options are given, their values are concatenated as separate paragraphs. Implies <b>-a</b> if none of <b>-a</b>, <b>-s</b>, or <b>-u</b> <i>&lt;key-id&gt;</i> is given.</p>
<p><b>-F</b> <i>&lt;file&gt;</i>, <b>--file=</b><i>&lt;file&gt;</i></p>
<p>Take the tag message from <i>&lt;file&gt;</i>. Use <b>-</b> to read the message from the standard input. Implies <b>-a</b> if none of <b>-a</b>, <b>-s</b>, or <b>-u</b> <i>&lt;key-id&gt;</i> is given.</p>
<p><b>--trailer</b> <i>&lt;token&gt;</i>[(<b>=</b>|<b>:</b>)<i>&lt;value&gt;</i>]</p>
<p>Specify a (<i>&lt;token&gt;</i>, <i>&lt;value&gt;</i>) pair that should be applied as a trailer. (e.g. <b>git</b> <b>tag</b> <b>--trailer</b> &quot;Custom-Key: <b>value</b>&quot; will add a &quot;Custom-Key&quot; trailer to the tag message.) The <b>trailer.*</b> configuration variables (<b><a href="/docs/linux/man/1-git-interpret-trailers/">git-interpret-trailers</a></b>(1)) can be used to define if a duplicated trailer is omitted, where in the run of trailers each trailer would appear, and other details. The trailers can be extracted in <b>git</b> <b>tag</b> <b>--list</b>, using <b>--format=</b>&quot;%(<b>trailers</b>)&quot; placeholder.</p>
<p><b>-e</b>, <b>--edit</b></p>
<p>Let further edit the message taken from file with <b>-F</b> and command line with <b>-m</b>.</p>
<p><b>--cleanup=</b><i>&lt;mode&gt;</i></p>
<p>Set how the tag message is cleaned up. The <i>&lt;mode&gt;</i> can be one of <b>verbatim</b>, <b>whitespace</b> and <b>strip</b>. The <b>strip</b> mode is default. The <b>verbatim</b> mode does not change message at all, <b>whitespace</b> removes just leading/trailing whitespace lines and <b>strip</b> removes both whitespace and commentary.</p>
<p><b>--create-reflog</b></p>
<p>Create a reflog for the tag. To globally enable reflogs for tags, see <b>core.logAllRefUpdates</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). The negated form <b>--no-create-reflog</b> only overrides an earlier <b>--create-reflog</b>, but currently does not negate the setting of <b>core.logAllRefUpdates</b>.</p>
<p><b>--format=</b><i>&lt;format&gt;</i></p>
<p>A string that interpolates <b>%</b>(<b>fieldname</b>) from a tag ref being shown and the object it points at. The format is the same as that of <b><a href="/docs/linux/man/1-git-for-each-ref/">git-for-each-ref</a></b>(1). When unspecified, defaults to <b>%</b>(<b>refname:strip=2</b>).</p>
<p><i>&lt;tagname&gt;</i></p>
<p>The name of the tag to create, delete, or describe. The new tag name must pass all checks defined by <b><a href="/docs/linux/man/1-git-check-ref-format/">git-check-ref-format</a></b>(1). Some of these checks may restrict the characters allowed in a tag name.</p>
<p><i>&lt;commit&gt;</i>, <i>&lt;object&gt;</i></p>
<p>The object that the new tag will refer to, usually a commit. Defaults to <b>HEAD</b>.</p> <h2>CONFIGURATION</h2>
<p>By default, <b>git</b> <b>tag</b> in sign-with-default mode (<b>-s</b>) will use your committer identity (of the form <b>Your</b> <b>Name</b> &lt;your@email.address&gt;) to find a key. If you want to use a different default key, you can specify it in the repository configuration as follows:</p>
 <pre>[user]
    signingKey = &lt;key-id&gt;</pre> 
<p>The signing backend can be chosen via the <b>gpg.format</b> configuration variable, which defaults to <b>openpgp</b>. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for a list of other supported formats.</p>
<p>The path to the program used for each signing backend can be specified with the <b>gpg.</b><i>&lt;format&gt;</i><b>.program</b> configuration variable. For the <b>openpgp</b> backend, <b>gpg.program</b> can be used as a synonym for <b>gpg.openpgp.program</b>. See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for details.</p>
<p><b>pager.tag</b> is only respected when listing tags, i.e., when <b>-l</b> is used or implied. The default is to use a pager.</p>
<p>See <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for more details and other configuration variables.</p> <h2>DISCUSSION</h2> <h3>On Re-tagging</h3>
<p>What should you do when you tag a wrong commit and you would want to re-tag?</p>
<p>If you never pushed anything out, just re-tag it. Use <b>-f</b> to replace the old one. And you’re done.</p>
<p>But if you have pushed things out (or others could just read your repository directly), then others will have already seen the old tag. In that case you can do one of two things:</p>

<p>1.The sane thing. Just admit you screwed up, and use a different name. Others have already seen one tag-name, and if you keep the same name, you may be in the situation that two people both have &quot;version X&quot;, but they actually have <i>different</i> &quot;X&quot;'s. So just call it &quot;X.1&quot; and be done with it.</p>

<p>2.The insane thing. You really want to call the new version &quot;X&quot; too, <i>even though</i> others have already seen the old one. So just use <b>git</b> <b>tag</b> <b>-f</b> again, as if you hadn’t already published the old one.</p>
<p>However, Git does <b>not</b> (and it should not) change tags behind users back. So if somebody already got the old tag, doing a <b>git</b> <b>pull</b> on your tree shouldn’t just make them overwrite the old one.</p>
<p>If somebody got a release tag from you, you cannot just change the tag for them by updating your own one. This is a big security issue, in that people MUST be able to trust their tag-names. If you really want to do the insane thing, you need to just fess up to it, and tell people that you messed up. You can do that by making a very public announcement saying:</p>
 <pre>Ok, I messed up, and I pushed out an earlier version tagged as X. I
then fixed something, and retagged the *fixed* tree as X again.
If you got the wrong tag, and want the new one, please delete
the old one and fetch the new one by doing:
        git tag -d X
        git fetch origin tag X
to get my updated tag.
You can test which tag you have by doing
        git rev-parse X
which should return 0123456789abcdef.. if you have the new version.
Sorry for the inconvenience.</pre> 
<p>Does this seem a bit complicated? It <b>should</b> be. There is no way that it would be correct to just &quot;fix&quot; it automatically. People need to know that their tags might have been changed.</p> <h3>On Automatic following</h3>
<p>If you are following somebody else’s tree, you are most likely using remote-tracking branches (eg. <b>refs/remotes/origin/master</b>). You usually want the tags from the other end.</p>
<p>On the other hand, if you are fetching because you would want a one-shot merge from somebody else, you typically do not want to get tags from there. This happens more often for people near the toplevel but not limited to them. Mere mortals when pulling from each other do not necessarily want to automatically get private anchor point tags from the other person.</p>
<p>Often, &quot;please pull&quot; messages on the mailing list just provide two pieces of information: a repo URL and a branch name; this is designed to be easily cut&amp;pasted at the end of a <b>git</b> <b>fetch</b> command line:</p>
 <pre>Linus, please pull from
        git://git..../proj.git master
to get the following updates...</pre> 
<p>becomes:</p>
 <pre>$ git pull git://git..../proj.git master</pre> 
<p>In such a case, you do not want to automatically follow the other person’s tags.</p>
<p>One important aspect of Git is its distributed nature, which largely means there is no inherent &quot;upstream&quot; or &quot;downstream&quot; in the system. On the face of it, the above example might seem to indicate that the tag namespace is owned by the upper echelon of people and that tags only flow downwards, but that is not the case. It only shows that the usage pattern determines who are interested in whose tags.</p>
<p>A one-shot pull is a sign that a commit history is now crossing the boundary between one circle of people (e.g. &quot;people who are primarily interested in the networking part of the kernel&quot;) who may have their own set of tags (e.g. &quot;this is the third release candidate from the networking group to be proposed for general consumption with 2.6.21 release&quot;) to another circle of people (e.g. &quot;people who integrate various subsystem improvements&quot;). The latter are usually not interested in the detailed tags used internally in the former group (that is what &quot;internal&quot; means). That is why it is desirable not to follow tags automatically in this case.</p>
<p>It may well be that among networking people, they may want to exchange the tags internal to their group, but in that workflow they are most likely tracking each other’s progress by having remote-tracking branches. Again, the heuristic to automatically follow such tags is a good thing.</p> <h3>On Backdating Tags</h3>
<p>If you have imported some changes from another VCS and would like to add tags for major releases of your work, it is useful to be able to specify the date to embed inside of the tag object; such data in the tag object affects, for example, the ordering of tags in the gitweb interface.</p>
<p>To set the date used in future tag objects, set the environment variable GIT_COMMITTER_DATE (see the later discussion of possible values; the most common form is &quot;YYYY-MM-DD HH:MM&quot;).</p>
<p>For example:</p>
 <pre>$ GIT_COMMITTER_DATE=&quot;2006-10-02 10:31&quot; git tag -s v1.0.1</pre>  <h2>DATE FORMATS</h2>
<p>The <b>GIT_AUTHOR_DATE</b> and <b>GIT_COMMITTER_DATE</b> environment variables support the following date formats:</p>
<p>Git internal format</p>
<p>It is <i>&lt;unix-timestamp&gt;</i> <i>&lt;time-zone-offset&gt;</i>, where <i>&lt;unix-timestamp&gt;</i> is the number of seconds since the UNIX epoch. <i>&lt;time-zone-offset&gt;</i> is a positive or negative offset from UTC. For example CET (which is 1 hour ahead of UTC) is <b>+0100</b>.</p><p>It is safer to prepend the <i>&lt;unix-timestamp&gt;</i> with <b>@</b> (e.g., <b>@0</b> <b>+0000</b>), which forces Git to interpret it as a raw timestamp. This is required for values less than 100,000,000 (which have fewer than 9 digits) to avoid confusion with other date formats like <b>YYYYMMDD</b>.</p> <p>RFC 2822</p>
<p>The standard date format as described by RFC 2822, for example <b>Thu</b>, <b>07</b> <b>Apr</b> <b>2005</b> <b>22:13:13</b> <b>+0200</b>.</p>
<p>ISO 8601</p>
<p>Time and date specified by the ISO 8601 standard, for example <b>2005-04-07T22:13:13</b>. The parser accepts a space instead of the <b>T</b> character as well. Fractional parts of a second will be ignored, for example <b>2005-04-07T22:13:13.019</b> will be treated as <b>2005-04-07T22:13:13</b>.</p>
<p><br/>
<b>Note</b>
<br/>
In addition, the date part is accepted in the following formats: <b>YYYY.MM.DD</b>, <b>MM/DD/YYYY</b> and <b>DD.MM.YYYY</b>.</p> <h2>FILES</h2>
<p><b>$GIT_DIR/TAG_EDITMSG</b></p>
<p>This file contains the message of an in-progress annotated tag. If <b>git</b> <b>tag</b> exits due to an error before creating an annotated tag then the tag message that has been provided by the user in an editor session will be available in this file, but may be overwritten by the next invocation of <b>git</b> <b>tag</b>.</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>tag.forceSignAnnotated</b></p>
<p>A boolean to specify whether annotated tags created should be GPG signed. If <b>--annotate</b> is specified on the command line, it takes precedence over this option.</p>
<p><b>tag.sort</b></p>
<p>This variable controls the sort ordering of tags when displayed by <b>git-tag</b>. Without the <b>--sort=</b><i>&lt;value&gt;</i> option provided, the value of this variable will be used as the default.</p>
<p><b>tag.gpgSign</b></p>
<p>A boolean to specify whether all tags should be GPG signed. Use of this option when running in an automated script can result in a large number of tags being signed. It is therefore convenient to use an agent to avoid typing your GPG passphrase several times. Note that this option doesn’t affect tag signing behavior enabled by <b>-u</b> <i>&lt;keyid&gt;</i> or <b>--local-user=</b><i>&lt;keyid&gt;</i> options.</p> <h2>NOTES</h2>
<p>When combining multiple <b>--contains</b> and <b>--no-contains</b> filters, only references that contain at least one of the <b>--contains</b> commits and contain none of the <b>--no-contains</b> commits are shown.</p>
<p>When combining multiple <b>--merged</b> and <b>--no-merged</b> filters, only references that are reachable from at least one of the <b>--merged</b> commits and from none of the <b>--no-merged</b> commits are shown.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-check-ref-format/">git-check-ref-format</a></b>(1). <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
