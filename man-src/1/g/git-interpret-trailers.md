---

title: "git-interpret-trailers(1)"
name: "git-interpret-trailers"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-interpret-trailers/"
description: "git-interpret-trailers – Add or parse structured information in commit messages"
---

<p>git-interpret-trailers – Add or parse structured information in commit messages</p> <h2>SYNOPSIS</h2>
<pre><code>git interpret-trailers [--in-place] [--trim-empty]
                        [(--trailer (&lt;key&gt;|&lt;key-alias&gt;)[(=|:)&lt;value&gt;])...]
                        [--parse] [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Add or parse <i>trailer</i> lines that look similar to RFC 822 e-mail headers, at the end of the otherwise free-form part of a commit message. For example, in the following commit message</p>
 <pre>subject
Lorem ipsum dolor sit amet, consectetur adipiscing elit.
Signed-off-by: Alice &lt;alice@example.com&gt;
Signed-off-by: Bob &lt;bob@example.com&gt;</pre> 
<p>the last two lines starting with <b>Signed-off-by</b> are trailers.</p>
<p>This command reads commit messages from either the <i>&lt;file&gt;</i> arguments or the standard input if no <i>&lt;file&gt;</i> is specified. If <b>--parse</b> is specified, the output consists of the parsed trailers coming from the input, without influencing them with any command line options or configuration variables.</p>
<p>Otherwise, this command applies <b>trailer.</b><i>&lt;key-alias&gt;</i> configuration variables (which could potentially add new trailers, as well as reposition them), as well as any command line arguments that can override configuration variables (such as <b>--trailer=.</b>.. which could also add new trailers), to each input file. The result is emitted on the standard output.</p>
<p>This command can also operate on the output of <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1), which is more elaborate than a plain commit message. Namely, such output includes a commit message (as above), a <b>---</b> divider line, and a patch part. For these inputs, the divider and patch parts are not modified by this command and are emitted as is on the output, unless <b>--no-divider</b> is specified.</p>
<p>Some configuration variables control the way the <b>--trailer</b> arguments are applied to each input and the way any existing trailer in the input is changed. They also make it possible to automatically add some trailers.</p>
<p>By default, a <i>&lt;key&gt;</i><b>=</b><i>&lt;value&gt;</i> or <i>&lt;key&gt;</i><b>:</b><i>&lt;value&gt;</i> argument given using <b>--trailer</b> will be appended after the existing trailers only if the last trailer has a different (<i>&lt;key&gt;</i>, <i>&lt;value&gt;</i>) pair (or if there is no existing trailer). The <i>&lt;key&gt;</i> and <i>&lt;value&gt;</i> parts will be trimmed to remove starting and trailing whitespace, and the resulting trimmed <i>&lt;key&gt;</i> and <i>&lt;value&gt;</i> will appear in the output like this:</p>
 <pre>key: value</pre> 
<p>This means that the trimmed <i>&lt;key&gt;</i> and <i>&lt;value&gt;</i> will be separated by &quot;<b>:</b> &quot; (one colon followed by one space).</p>
<p>For convenience, a <i>&lt;key-alias&gt;</i> can be configured to make using <b>--trailer</b> shorter to type on the command line. This can be configured using the <b>trailer.</b><i>&lt;key-alias&gt;</i><b>.key</b> configuration variable. The <i>&lt;key-alias&gt;</i> must be a prefix of the full <i>&lt;key&gt;</i> string, although case sensitivity does not matter. For example, if you have</p>
 <pre>trailer.sign.key &quot;Signed-off-by: &quot;</pre> 
<p>in your configuration, you only need to specify <b>--trailer=</b>&quot;sign: <b>foo</b>&quot; on the command line instead of <b>--trailer=</b>&quot;Signed-off-by: <b>foo</b>&quot;.</p>
<p>By default the new trailer will appear at the end of all the existing trailers. If there is no existing trailer, the new trailer will appear at the end of the input. A blank line will be added before the new trailer if there isn’t one already.</p>
<p>Existing trailers are extracted from the input by looking for a group of one or more lines that (i) is all trailers, or (ii) contains at least one Git-generated or user-configured trailer and consists of at least 25% trailers. The group must be preceded by one or more empty (or whitespace-only) lines. The group must either be at the end of the input or be the last non-whitespace lines before a line that starts with <b>---</b> (followed by a space or the end of the line).</p>
<p>When reading trailers, there can be no whitespace before or inside the <i>&lt;key&gt;</i>, but any number of regular space and tab characters are allowed between the <i>&lt;key&gt;</i> and the separator. There can be whitespaces before, inside or after the <i>&lt;value&gt;</i>. The <i>&lt;value&gt;</i> may be split over multiple lines with each subsequent line starting with at least one whitespace, like the &quot;folding&quot; in RFC 822. Example:</p>
 <pre>key: This is a very long value, with spaces and
  newlines in it.</pre> 
<p>Note that trailers do not follow (nor are they intended to follow) many of the rules for RFC 822 headers. For example they do not follow the encoding rule.</p> <h2>OPTIONS</h2>
<p><b>--in-place</b>, <b>--no-in-place</b></p>
<p>Edit the files in place. The default is <b>--no-in-place</b>.</p>
<p><b>--trim-empty</b>, <b>--no-trim-empty</b></p>
<p>If the <i>&lt;value&gt;</i> part of any trailer contains only whitespace, the whole trailer will be removed from the output. This applies to existing trailers as well as new trailers.</p><p>The default is <b>--no-trim-empty</b>.</p> <p><b>--trailer=</b><i>&lt;key&gt;</i>[(<b>=</b>|<b>:</b>)<i>&lt;value&gt;</i>], <b>--no-trailer</b></p>
<p>Specify a (<i>&lt;key&gt;</i>, <i>&lt;value&gt;</i>) pair that should be applied as a trailer to the inputs. See the description of this command. Can be given multiple times.</p><p>Use <b>--no-trailer</b> to reset the list.</p> <p><b>--where=</b><i>&lt;placement&gt;</i>, <b>--no-where</b></p>
<p>Specify where all new trailers will be added. A setting provided with <b>--where</b> overrides the <b>trailer.where</b> and any applicable <b>trailer.</b><i>&lt;key-alias&gt;</i><b>.where</b> configuration variables and applies to all <b>--trailer</b> options until the next occurrence of <b>--where</b> or <b>--no-where</b>. Possible placements are <b>after</b>, <b>before</b>, <b>end</b> or <b>start</b>.</p><p>Use <b>--no-where</b> to clear the effect of any previous use of <b>--where</b>, such that the relevant configuration variables are no longer overridden.</p> <p><b>--if-exists=</b><i>&lt;action&gt;</i>, <b>--no-if-exists</b></p>
<p>Specify what action will be performed when there is already at least one trailer with the same <i>&lt;key&gt;</i> in the input. A setting provided with <b>--if-exists</b> overrides the <b>trailer.ifExists</b> and any applicable <b>trailer.</b><i>&lt;key-alias&gt;</i><b>.ifExists</b> configuration variables and applies to all <b>--trailer</b> options until the next occurrence of <b>--if-exists</b> or <b>--no-if-exists</b>. Possible actions are <b>addIfDifferent</b>, <b>addIfDifferentNeighbor</b>, <b>add</b>, <b>replace</b> and <b>doNothing</b>.</p><p>Use <b>--no-if-exists</b> to clear the effect of any previous use of <b>--if-exists</b>, such that the relevant configuration variables are no longer overridden.</p> <p><b>--if-missing=</b><i>&lt;action&gt;</i>, <b>--no-if-missing</b></p>
<p>Specify what action will be performed when there is no other trailer with the same <i>&lt;key&gt;</i> in the input. A setting provided with <b>--if-missing</b> overrides the <b>trailer.ifMissing</b> and any applicable <b>trailer.</b><i>&lt;key-alias&gt;</i><b>.ifMissing</b> configuration variables and applies to all <b>--trailer</b> options until the next occurrence of <b>--if-missing</b> or <b>--no-if-missing</b>. Possible actions are <b>doNothing</b> or <b>add</b>.</p><p>Use <b>--no-if-missing</b> to clear the effect of any previous use of <b>--if-missing</b>, such that the relevant configuration variables are no longer overridden.</p> <p><b>--only-trailers</b>, <b>--no-only-trailers</b></p>
<p>Output only the trailers, not any other parts of the input. The default is <b>--no-only-trailers</b>.</p>
<p><b>--only-input</b>, <b>--no-only-input</b></p>
<p>Output only trailers that exist in the input; do not add any from the command-line or by applying <b>trailer.</b><i>&lt;key-alias&gt;</i> configuration variables. The default is <b>--no-only-input</b>.</p>
<p><b>--unfold</b>, <b>--no-unfold</b></p>
<p>If a trailer has a value that runs over multiple lines (aka &quot;folded&quot;), reformat the value into a single line. The default is <b>--no-unfold</b>.</p>
<p><b>--parse</b></p>
<p>A convenience alias for <b>--only-trailers</b> <b>--only-input</b> <b>--unfold</b>. This makes it easier to only see the trailers coming from the input without influencing them with any command line options or configuration variables, while also making the output machine-friendly with <b>--unfold</b>.</p><p>There is no convenience alias to negate this alias.</p> <p><b>--divider</b>, <b>--no-divider</b></p>
<p>Treat <b>---</b> as the end of the commit message. This is the default. Use <b>--no-divider</b> when you know your input contains just the commit message itself (and not an email or the output of <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1)).</p> <h2>CONFIGURATION VARIABLES</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>trailer.separators</b></p>
<p>This option tells which characters are recognized as trailer separators. By default only <b>:</b> is recognized as a trailer separator, except that <b>=</b> is always accepted on the command line for compatibility with other git commands.</p><p>The first character given by this option will be the default character used when another separator is not specified in the config for this trailer.</p>
<p>For example, if the value for this option is <b>%=$</b>, then only lines using the format <i>&lt;key&gt;&lt;sep&gt;&lt;value&gt;</i> with <i>&lt;sep&gt;</i> containing <b>%</b>, <b>=</b> or <b>$</b> and then spaces will be considered trailers. And <b>%</b> will be the default separator used, so by default trailers will appear like: <i>&lt;key&gt;</i><b>%</b> <i>&lt;value&gt;</i> (one percent sign and one space will appear between the key and the value).</p> <p><b>trailer.where</b></p>
<p>This option tells where a new trailer will be added.</p><p>This can be <b>end</b>, which is the default, <b>start</b>, <b>after</b> or <b>before</b>.</p>
<p>If it is <b>end</b>, then each new trailer will appear at the end of the existing trailers.</p>
<p>If it is <b>start</b>, then each new trailer will appear at the start, instead of the end, of the existing trailers.</p>
<p>If it is <b>after</b>, then each new trailer will appear just after the last trailer with the same <i>&lt;key&gt;</i>.</p>
<p>If it is <b>before</b>, then each new trailer will appear just before the first trailer with the same <i>&lt;key&gt;</i>.</p> <p><b>trailer.ifexists</b></p>
<p>This option makes it possible to choose what action will be performed when there is already at least one trailer with the same <i>&lt;key&gt;</i> in the input.</p><p>The valid values for this option are: <b>addIfDifferentNeighbor</b> (this is the default), <b>addIfDifferent</b>, <b>add</b>, <b>replace</b> or <b>doNothing</b>.</p>
<p>With <b>addIfDifferentNeighbor</b>, a new trailer will be added only if no trailer with the same (<i>&lt;key&gt;</i>, <i>&lt;value&gt;</i>) pair is above or below the line where the new trailer will be added.</p>
<p>With <b>addIfDifferent</b>, a new trailer will be added only if no trailer with the same (<i>&lt;key&gt;</i>, <i>&lt;value&gt;</i>) pair is already in the input.</p>
<p>With <b>add</b>, a new trailer will be added, even if some trailers with the same (<i>&lt;key&gt;</i>, <i>&lt;value&gt;</i>) pair are already in the input.</p>
<p>With <b>replace</b>, an existing trailer with the same <i>&lt;key&gt;</i> will be deleted and the new trailer will be added. The deleted trailer will be the closest one (with the same <i>&lt;key&gt;</i>) to the place where the new one will be added.</p>
<p>With <b>doNothing</b>, nothing will be done; that is no new trailer will be added if there is already one with the same <i>&lt;key&gt;</i> in the input.</p> <p><b>trailer.ifmissing</b></p>
<p>This option makes it possible to choose what action will be performed when there is not yet any trailer with the same <i>&lt;key&gt;</i> in the input.</p><p>The valid values for this option are: <b>add</b> (this is the default) and <b>doNothing</b>.</p>
<p>With <b>add</b>, a new trailer will be added.</p>
<p>With <b>doNothing</b>, nothing will be done.</p> <p><b>trailer.</b><i>&lt;key-alias&gt;</i><b>.key</b></p>
<p>Defines a <i>&lt;key-alias&gt;</i> for the <i>&lt;key&gt;</i>. The <i>&lt;key-alias&gt;</i> must be a prefix (case does not matter) of the <i>&lt;key&gt;</i>. For example, in <b>git</b> <b>config</b> <b>trailer.ack.key</b> &quot;Acked-by&quot; the <b>Acked-by</b> is the <i>&lt;key&gt;</i> and the <b>ack</b> is the <i>&lt;key-alias&gt;</i>. This configuration allows the shorter <b>--trailer</b> &quot;ack:<b>...</b>&quot; invocation on the command line using the &quot;ack&quot; <i>&lt;key-alias&gt;</i> instead of the longer <b>--trailer</b> &quot;Acked-by:<b>...</b>&quot;.</p><p>At the end of the <i>&lt;key&gt;</i>, a separator can appear and then some space characters. By default the only valid separator is <b>:</b>, but this can be changed using the <b>trailer.separators</b> config variable.</p>
<p>If there is a separator in the key, then it overrides the default separator when adding the trailer.</p> <p><b>trailer.</b><i>&lt;key-alias&gt;</i><b>.where</b></p>
<p>This option takes the same values as the <b>trailer.where</b> configuration variable and it overrides what is specified by that option for trailers with the specified <i>&lt;key-alias&gt;</i>.</p>
<p><b>trailer.</b><i>&lt;key-alias&gt;</i><b>.ifexists</b></p>
<p>This option takes the same values as the <b>trailer.ifexists</b> configuration variable and it overrides what is specified by that option for trailers with the specified <i>&lt;key-alias&gt;</i>.</p>
<p><b>trailer.</b><i>&lt;key-alias&gt;</i><b>.ifmissing</b></p>
<p>This option takes the same values as the <b>trailer.ifmissing</b> configuration variable and it overrides what is specified by that option for trailers with the specified <i>&lt;key-alias&gt;</i>.</p>
<p><b>trailer.</b><i>&lt;key-alias&gt;</i><b>.command</b></p>
<p>Deprecated in favor of <b>trailer.</b><i>&lt;key-alias&gt;</i><b>.cmd</b>. This option behaves in the same way as <b>trailer.</b><i>&lt;key-alias&gt;</i><b>.cmd</b>, except that it doesn’t pass anything as argument to the specified command. Instead the first occurrence of substring <b>$ARG</b> is replaced by the <i>&lt;value&gt;</i> that would be passed as argument.</p><p>Note that <b>$ARG</b> in the user’s command is only replaced once and that the original way of replacing <b>$ARG</b> is not safe.</p>
<p>When both <b>trailer.</b><i>&lt;key-alias&gt;</i><b>.cmd</b> and <b>trailer.</b><i>&lt;key-alias&gt;</i><b>.command</b> are given for the same <i>&lt;key-alias&gt;</i>, <b>trailer.</b><i>&lt;key-alias&gt;</i><b>.cmd</b> is used and <b>trailer.</b><i>&lt;key-alias&gt;</i><b>.command</b> is ignored.</p> <p><b>trailer.</b><i>&lt;key-alias&gt;</i><b>.cmd</b></p>
<p>This option can be used to specify a shell command that will be called once to automatically add a trailer with the specified <i>&lt;key-alias&gt;</i>, and then called each time a <b>--trailer</b> <i>&lt;key-alias&gt;</i><b>=</b><i>&lt;value&gt;</i> argument is specified to modify the <i>&lt;value&gt;</i> of the trailer that this option would produce.</p><p>When the specified command is first called to add a trailer with the specified <i>&lt;key-alias&gt;</i>, the behavior is as if a special <b>--trailer</b> <i>&lt;key-alias&gt;</i><b>=</b><i>&lt;value&gt;</i> argument was added at the beginning of <b><a href="/docs/linux/man/1-git-interpret-trailers/">git-interpret-trailers</a></b>(1), where <i>&lt;value&gt;</i> is taken to be the standard output of the command with any leading and trailing whitespace trimmed off.</p>
<p>If some <b>--trailer</b> <i>&lt;key-alias&gt;</i><b>=</b><i>&lt;value&gt;</i> arguments are also passed on the command line, the command is called again once for each of these arguments with the same <i>&lt;key-alias&gt;</i>. And the <i>&lt;value&gt;</i> part of these arguments, if any, will be passed to the command as its first argument. This way the command can produce a <i>&lt;value&gt;</i> computed from the <i>&lt;value&gt;</i> passed in the <b>--trailer</b> <i>&lt;key-alias&gt;</i><b>=</b><i>&lt;value&gt;</i> argument.</p> <h2>EXAMPLES</h2>
<p>•Configure a <b>sign</b> trailer with a <b>Signed-off-by</b> key, and then add two of these trailers to a commit message file:</p> <pre>$ git config trailer.sign.key &quot;Signed-off-by&quot;
$ cat msg.txt
subject
body text
$ git interpret-trailers --trailer 'sign: Alice &lt;alice@example.com&gt;' --trailer 'sign: Bob &lt;bob@example.com&gt;' &lt;msg.txt
subject
body text
Signed-off-by: Alice &lt;alice@example.com&gt;
Signed-off-by: Bob &lt;bob@example.com&gt;</pre>  
<p>•Use the <b>--in-place</b> option to edit a commit message file in place:</p> <pre>$ cat msg.txt
subject
body text
Signed-off-by: Bob &lt;bob@example.com&gt;
$ git interpret-trailers --trailer 'Acked-by: Alice &lt;alice@example.com&gt;' --in-place msg.txt
$ cat msg.txt
subject
body text
Signed-off-by: Bob &lt;bob@example.com&gt;
Acked-by: Alice &lt;alice@example.com&gt;</pre>  
<p>•Extract the last commit as a patch, and add a <b>Cc</b> and a <b>Reviewed-by</b> trailer to it:</p> <pre>$ git format-patch -1
0001-foo.patch
$ git interpret-trailers --trailer 'Cc: Alice &lt;alice@example.com&gt;' --trailer 'Reviewed-by: Bob &lt;bob@example.com&gt;' 0001-foo.patch &gt;0001-bar.patch</pre>  
<p>•Configure a <b>sign</b> trailer with a command to automatically add a &quot;<b>Signed-off-by:</b> &quot; with the author information only if there is no &quot;<b>Signed-off-by:</b> &quot; already, and show how it works:</p> <pre>$ cat msg1.txt
subject
body text
$ git config trailer.sign.key &quot;Signed-off-by: &quot;
$ git config trailer.sign.ifmissing add
$ git config trailer.sign.ifexists doNothing
$ git config trailer.sign.cmd 'echo &quot;$(git config user.name) &lt;$(git config user.email)&gt;&quot;'
$ git interpret-trailers --trailer sign &lt;msg1.txt
subject
body text
Signed-off-by: Bob &lt;bob@example.com&gt;
$ cat msg2.txt
subject
body text
Signed-off-by: Alice &lt;alice@example.com&gt;
$ git interpret-trailers --trailer sign &lt;msg2.txt
subject
body text
Signed-off-by: Alice &lt;alice@example.com&gt;</pre>  
<p>•Configure a <b>fix</b> trailer with a key that contains a # and no space after this character, and show how it works:</p> <pre>$ git config trailer.separators &quot;:#&quot;
$ git config trailer.fix.key &quot;Fix #&quot;
$ echo &quot;subject&quot; | git interpret-trailers --trailer fix=42
subject
Fix #42</pre>  
<p>•Configure a <b>help</b> trailer with a cmd use a script <b>glog-find-author</b> which search specified author identity from git log in git repository and show how it works:</p> <pre>$ cat ~/bin/glog-find-author
#!/bin/sh
test -n &quot;$1&quot; &amp;&amp; git log --author=&quot;$1&quot; --pretty=&quot;%an &lt;%ae&gt;&quot; -1 || true
$ cat msg.txt
subject
body text
$ git config trailer.help.key &quot;Helped-by: &quot;
$ git config trailer.help.ifExists &quot;addIfDifferentNeighbor&quot;
$ git config trailer.help.cmd &quot;~/bin/glog-find-author&quot;
$ git interpret-trailers --trailer=&quot;help:Junio&quot; --trailer=&quot;help:Couder&quot; &lt;msg.txt
subject
body text
Helped-by: Junio C Hamano &lt;gitster@pobox.com&gt;
Helped-by: Christian Couder &lt;christian.couder@gmail.com&gt;</pre>  
<p>•Configure a <b>ref</b> trailer with a cmd use a script <b>glog-grep</b> to grep last relevant commit from git log in the git repository and show how it works:</p> <pre>$ cat ~/bin/glog-grep
#!/bin/sh
test -n &quot;$1&quot; &amp;&amp; git log --grep &quot;$1&quot; --pretty=reference -1 || true
$ cat msg.txt
subject
body text
$ git config trailer.ref.key &quot;Reference-to: &quot;
$ git config trailer.ref.ifExists &quot;replace&quot;
$ git config trailer.ref.cmd &quot;~/bin/glog-grep&quot;
$ git interpret-trailers --trailer=&quot;ref:Add copyright notices.&quot; &lt;msg.txt
subject
body text
Reference-to: 8bc9a0c769 (Add copyright notices., 2005-04-07)</pre>  
<p>•Configure a <b>see</b> trailer with a command to show the subject of a commit that is related, and show how it works:</p> <pre>$ cat msg.txt
subject
body text
see: HEAD~2
$ cat ~/bin/glog-ref
#!/bin/sh
git log -1 --oneline --format=&quot;%h (%s)&quot; --abbrev-commit --abbrev=14
$ git config trailer.see.key &quot;See-also: &quot;
$ git config trailer.see.ifExists &quot;replace&quot;
$ git config trailer.see.ifMissing &quot;doNothing&quot;
$ git config trailer.see.cmd &quot;glog-ref&quot;
$ git interpret-trailers --trailer=see &lt;msg.txt
subject
body text
See-also: fe3187489d69c4 (subject of related commit)</pre>  
<p>•Configure a commit template with some trailers with empty values (using sed to show and keep the trailing spaces at the end of the trailers), then configure a commit-msg hook that uses <a href="/docs/linux/man/1-git-interpret-trailers/">git-interpret-trailers</a>(1) to remove trailers with empty values and to add a <b>git-version</b> trailer:</p> <pre>$ cat temp.txt
***subject***
***message***
Fixes: Z
Cc: Z
Reviewed-by: Z
Signed-off-by: Z
$ sed -e 's/ Z$/ /' temp.txt &gt; commit_template.txt
$ git config commit.template commit_template.txt
$ cat .git/hooks/commit-msg
#!/bin/sh
git interpret-trailers --trim-empty --trailer &quot;git-version: \$(git describe)&quot; &quot;\$1&quot; &gt; &quot;\$1.new&quot;
mv &quot;\$1.new&quot; &quot;\$1&quot;
$ chmod +x .git/hooks/commit-msg</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1), <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
