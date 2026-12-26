---

title: "git-show-ref(1)"
name: "git-show-ref"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-show-ref/"
description: "git-show-ref – List references in a local repository"
---

<p>git-show-ref – List references in a local repository</p> <h2>SYNOPSIS</h2>
<pre><code>git show-ref [--head] [-d | --dereference]
             [-s | --hash[=&lt;n&gt;]] [--abbrev[=&lt;n&gt;]] [--branches] [--tags]
             [--] [&lt;pattern&gt;...]
git show-ref --verify [-q | --quiet] [-d | --dereference]
             [-s | --hash[=&lt;n&gt;]] [--abbrev[=&lt;n&gt;]]
             [--] [&lt;ref&gt;...]
git show-ref --exclude-existing[=&lt;pattern&gt;]
git show-ref --exists &lt;ref&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Displays references available in a local repository along with the associated commit IDs. Results can be filtered using a pattern and tags can be dereferenced into object IDs. Additionally, it can be used to test whether a particular ref exists.</p>
<p>By default, shows the tags, heads, and remote refs.</p>
<p>The <b>--exclude-existing</b> form is a filter that does the inverse. It reads refs from stdin, one ref per line, and shows those that don’t exist in the local repository.</p>
<p>The <b>--exists</b> form can be used to check for the existence of a single references. This form does not verify whether the reference resolves to an actual object.</p>
<p>Use of this utility is encouraged in favor of directly accessing files under the <b>.git</b> directory.</p> <h2>OPTIONS</h2>
<p>--head</p>
<p>Show the HEAD reference, even if it would normally be filtered out.</p>
<p>--branches, --tags</p>
<p>Limit to local branches and local tags, respectively. These options are not mutually exclusive; when given both, references stored in &quot;refs/heads&quot; and &quot;refs/tags&quot; are displayed. Note that <b>--heads</b> is a deprecated synonym for <b>--branches</b> and may be removed in the future.</p>
<p>-d, --dereference</p>
<p>Dereference tags into object IDs as well. They will be shown with <b>^</b>{} appended.</p>
<p>-s, --hash[=&lt;n&gt;]</p>
<p>Only show the OID, not the reference name. When combined with <b>--dereference</b>, the dereferenced tag will still be shown after the OID.</p>
<p>--verify</p>
<p>Enable stricter reference checking by requiring an exact ref path. Aside from returning an error code of 1, it will also print an error message if <b>--quiet</b> was not specified.</p>
<p>--exists</p>
<p>Check whether the given reference exists. Returns an exit code of 0 if it does, 2 if it is missing, and 1 in case looking up the reference failed with an error other than the reference being missing.</p>
<p>--abbrev[=&lt;n&gt;]</p>
<p>Abbreviate the object name. When using <b>--hash</b>, you do not have to say <b>--hash</b> <b>--abbrev</b>; <b>--hash=n</b> would do.</p>
<p>-q, --quiet</p>
<p>Do not print any results to stdout. Can be used with <b>--verify</b> to silently check if a reference exists.</p>
<p>--exclude-existing[=&lt;pattern&gt;]</p>
<p>Make <b>git</b> <b>show-ref</b> act as a filter that reads refs from stdin of the form <b>^</b>(?:<i>&lt;anything&gt;</i><b>\s</b>)?<i>&lt;refname&gt;</i>(?:\^{})?$ and performs the following actions on each: (1) strip <b>^</b>{} at the end of line if any; (2) ignore if pattern is provided and does not head-match refname; (3) warn if refname is not a well-formed refname and skip; (4) ignore if refname is a ref that exists in the local repository; (5) otherwise output the line.</p>
<p>&lt;pattern&gt;...</p>
<p>Show references matching one or more patterns. Patterns are matched from the end of the full name, and only complete parts are matched, e.g. <i>master</i> matches <i>refs/heads/master</i>, <i>refs/remotes/origin/master</i>, <i>refs/tags/jedi/master</i> but not <i>refs/heads/mymaster</i> or <i>refs/remotes/master/jedi</i>.</p> <h2>OUTPUT</h2>
<p>The output is in the format:</p>
 <pre>&lt;oid&gt; SP &lt;ref&gt; LF</pre> 
<p>For example,</p>
 <pre>$ git show-ref --head --dereference
832e76a9899f560a90ffd62ae2ce83bbeff58f54 HEAD
832e76a9899f560a90ffd62ae2ce83bbeff58f54 refs/heads/master
832e76a9899f560a90ffd62ae2ce83bbeff58f54 refs/heads/origin
3521017556c5de4159da4615a39fa4d5d2c279b5 refs/tags/v0.99.9c
6ddc0964034342519a87fe013781abf31c6db6ad refs/tags/v0.99.9c^{}
055e4ae3ae6eb344cbabf2a5256a49ea66040131 refs/tags/v1.0rc4
423325a2d24638ddcc82ce47be5e40be550f4507 refs/tags/v1.0rc4^{}
...</pre> 
<p>When using <b>--hash</b> (and not <b>--dereference</b>), the output is in the format:</p>
 <pre>&lt;oid&gt; LF</pre> 
<p>For example,</p>
 <pre>$ git show-ref --branches --hash
2e3ba0114a1f52b47df29743d6915d056be13278
185008ae97960c8d551adcd9e23565194651b5d1
03adf42c988195b50e1a1935ba5fcbc39b2b029b
...</pre>  <h2>EXAMPLES</h2>
<p>To show all references called &quot;master&quot;, whether tags or heads or anything else, and regardless of how deep in the reference naming hierarchy they are, use:</p>
 <pre>        git show-ref master</pre> 
<p>This will show &quot;refs/heads/master&quot; but also &quot;refs/remote/other-repo/master&quot;, if such references exist.</p>
<p>When using the <b>--verify</b> flag, the command requires an exact path:</p>
 <pre>        git show-ref --verify refs/heads/master</pre> 
<p>will only match the exact branch called &quot;master&quot;.</p>
<p>If nothing matches, <b>git</b> <b>show-ref</b> will return an error code of 1, and in the case of verification, it will show an error message.</p>
<p>For scripting, you can ask it to be quiet with the <b>--quiet</b> flag, which allows you to do things like</p>
 <pre>        git show-ref --quiet --verify -- &quot;refs/heads/$headname&quot; ||
                echo &quot;$headname is not a valid branch&quot;</pre> 
<p>to check whether a particular branch exists or not (notice how we don’t actually want to show any results, and we want to use the full refname for it in order to not trigger the problem with ambiguous partial matches).</p>
<p>To show only tags, or only proper branch heads, use <b>--tags</b> and/or <b>--branches</b> respectively (using both means that it shows tags and branches, but not other random references under the refs/ subdirectory).</p>
<p>To do automatic tag object dereferencing, use the <b>-d</b> or <b>--dereference</b> flag, so you can do</p>
 <pre>        git show-ref --tags --dereference</pre> 
<p>to get a listing of all tags together with what they dereference.</p> <h2>FILES</h2>
<p><b>.git/refs/*</b>, <b>.git/packed-refs</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-for-each-ref/">git-for-each-ref</a></b>(1), <b><a href="/docs/linux/man/1-git-ls-remote/">git-ls-remote</a></b>(1), <b><a href="/docs/linux/man/1-git-update-ref/">git-update-ref</a></b>(1), <b><a href="/docs/linux/man/5-gitrepository-layout/">gitrepository-layout</a></b>(5)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
