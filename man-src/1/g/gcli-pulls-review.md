---
title: "gcli-pulls-review(1)"
name: "gcli-pulls-review"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-pulls-review/"
description: "gcli pulls review – GCLI Integrated Code Review Tool"
---

<p><code>gcli pulls review</code> – GCLI Integrated Code Review Tool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli pulls review</code></td> <td>[<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] <code>-i</code> <var>id</var> <code>review</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>WARNING!</b> This feature is rather new. Expect bugs and broken features. Please report bugs if you hit any. The same also applies to this manual page. Please suggest improvements that can be made to this feature too. To enable this experimental action you must either set “enable-experimental” in your gcli config file (see gcli(5)) to “yes” or set the environment variable <code>GCLI_ENABLE_EXPERIMENTAL</code> to “yes”.</p>
<p>The <code>gcli pulls review</code> action can be used to perform code review tasks for pull requests on Git forges supported by gcli.</p>
<p>Running this action will drop you into your editor and lets you annotate the diff of the PR. Comments are always above the change they refer to. A change is either a single diff line or multiple lines wrapped in curly braces on the lines surrounding the change. Comments may be prefixed with “&gt;”:</p> <pre>@@ foo.md -0,0 +0,0 @@ hunk starts here
 No change
This is a single line comment
+Foo

&gt; This is is a multiline comment on a multiline diff.
&gt;
&gt; Comment continues here.
{
 not a change
-Removed this line
+Added this line
+Added another line.
}
 this is also not a change</pre> <p>The above example produces two comments, the first referring only to the addition of “Foo” and the second referring to 4 lines surrounded by the curly braces.</p>
<p>Everything leading up to the first diff will be attached as a top-level comment for your review.</p>
<p>After you saved and exited the editor you will be asked what actions to take on your review. This allows you to request changes, approve the changes, leave a plain comment or to postpone the review locally.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>List PRs in the repository of the given owner. This option can only be used in combination with <code>-r</code>.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>List PRs in the given repository. This option can only be used in combination with <code>-o</code>.</dd> 
<dt><code>-i</code>, <code>--id</code> <var>PR</var></dt> 
<dd>Review pull request <var>PR</var>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Review PR #69 in the current inferred forge and remote:</p> <pre>$ gcli pulls -i 69 review</pre> <p>Review PR #12 in curl/curl on Github:</p> <pre>$ gcli -t github pulls -o curl -r curl -i 12 review</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), <a href="/docs/linux/man/1-git-merge/">git-merge</a>(1), <a href="/docs/linux/man/1-git-branch/">git-branch</a>(1), gcli(1), <a href="/docs/linux/man/1-patch/">patch</a>(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>At the moment the diff cache directory is not created automagically. You have to manually create it in case gcli complains.</p>
<p>This feature is not implemented (but in active development) on Gitea.</p>
<p>Please report bugs at https://sr.ht/~herrhotzenplotz/gcli, via E-Mail to https://lists.sr.ht/~herrhotzenplotz/gcli-discuss or on Github.</p>
