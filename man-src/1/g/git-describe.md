---

title: "git-describe(1)"
name: "git-describe"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-describe/"
description: "git-describe – Give an object a human readable name based on an available ref"
---

<p>git-describe – Give an object a human readable name based on an available ref</p> <h2>SYNOPSIS</h2>
<pre><code>git describe [--all] [--tags] [--contains] [--abbrev=&lt;n&gt;] [&lt;commit-ish&gt;...]
git describe [--all] [--tags] [--contains] [--abbrev=&lt;n&gt;] --dirty[=&lt;mark&gt;]
git describe &lt;blob&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The command finds the most recent tag that is reachable from a commit. If the tag points to the commit, then only the tag is shown. Otherwise, it suffixes the tag name with the number of additional commits on top of the tagged object and the abbreviated object name of the most recent commit. The result is a &quot;human-readable&quot; object name which can also be used to identify the commit to other git commands.</p>
<p>By default (without <b>--all</b> or <b>--tags</b>) <b>git</b> <b>describe</b> only shows annotated tags. For more information about creating annotated tags see the <b>-a</b> and <b>-s</b> options to <b><a href="/docs/linux/man/1-git-tag/">git-tag</a></b>(1).</p>
<p>If the given object refers to a blob, it will be described as <i>&lt;commit-ish&gt;</i><b>:</b><i>&lt;path&gt;</i>, such that the blob can be found at <i>&lt;path&gt;</i> in the <i>&lt;commit-ish&gt;</i>, which itself describes the first commit in which this blob occurs in a reverse revision walk from <b>HEAD</b>.</p> <h2>OPTIONS</h2>
<p><i>&lt;commit-ish&gt;</i>...</p>
<p>Commit-ish object names to describe. Defaults to <b>HEAD</b> if omitted.</p>
<p><b>--dirty</b>[<b>=</b><i>&lt;mark&gt;</i>], <b>--broken</b>[<b>=</b><i>&lt;mark&gt;</i>]</p>
<p>Describe the state of the working tree. When the working tree matches <b>HEAD</b>, the output is the same as <b>git</b> <b>describe</b> <b>HEAD</b>. If the working tree has local modification, <b>-dirty</b> is appended to it. If a repository is corrupt and Git cannot determine if there is local modification, Git will error out, unless <b>--broken</b> is given, which appends the suffix <b>-broken</b> instead.</p>
<p><b>--all</b></p>
<p>Instead of using only the annotated tags, use any ref found in <b>refs/</b> namespace. This option enables matching any known branch, remote-tracking branch, or lightweight tag.</p>
<p><b>--tags</b></p>
<p>Instead of using only the annotated tags, use any tag found in <b>refs/tags</b> namespace. This option enables matching a lightweight (non-annotated) tag.</p>
<p><b>--contains</b></p>
<p>Instead of finding the tag that predates the commit, find the tag that comes after the commit, and thus contains it. Automatically implies <b>--tags</b>.</p>
<p><b>--abbrev=</b><i>&lt;n&gt;</i></p>
<p>Instead of using the default number of hexadecimal digits (which will vary according to the number of objects in the repository with a default of 7) of the abbreviated object name, use <i>&lt;n&gt;</i> digits, or as many digits as needed to form a unique object name. An <i>&lt;n&gt;</i> of 0 will suppress long format, only showing the closest tag.</p>
<p><b>--candidates=</b><i>&lt;n&gt;</i></p>
<p>Instead of considering only the 10 most recent tags as candidates to describe the input commit-ish consider up to <i>&lt;n&gt;</i> candidates. Increasing <i>&lt;n&gt;</i> above 10 will take slightly longer but may produce a more accurate result. An <i>&lt;n&gt;</i> of 0 will cause only exact matches to be output.</p>
<p><b>--exact-match</b></p>
<p>Only output exact matches (a tag directly references the supplied commit). This is a synonym for <b>--candidates=0</b>.</p>
<p><b>--debug</b></p>
<p>Verbosely display information about the searching strategy being employed to standard error. The tag name will still be printed to standard out.</p>
<p><b>--long</b></p>
<p>Always output the long format (the tag, the number of commits and the abbreviated commit name) even when it matches a tag. This is useful when you want to see parts of the commit object name in &quot;describe&quot; output, even when the commit in question happens to be a tagged version. Instead of just emitting the tag name, it will describe such a commit as v1.2-0-gdeadbee (0th commit since tag v1.2 that points at object deadbee....).</p>
<p><b>--match</b> <i>&lt;pattern&gt;</i></p>
<p>Only consider tags matching the given <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) pattern, excluding the &quot;refs/tags/&quot; prefix. If used with <b>--all</b>, it also considers local branches and remote-tracking references matching the pattern, excluding respectively &quot;refs/heads/&quot; and &quot;refs/remotes/&quot; prefix; references of other types are never considered. If given multiple times, a list of patterns will be accumulated, and tags matching any of the patterns will be considered. Use <b>--no-match</b> to clear and reset the list of patterns.</p>
<p><b>--exclude</b> <i>&lt;pattern&gt;</i></p>
<p>Do not consider tags matching the given <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) pattern, excluding the &quot;refs/tags/&quot; prefix. If used with <b>--all</b>, it also does not consider local branches and remote-tracking references matching the pattern, excluding respectively &quot;<b>refs/heads/</b>&quot; and &quot;<b>refs/remotes/</b>&quot; prefix; references of other types are never considered. If given multiple times, a list of patterns will be accumulated and tags matching any of the patterns will be excluded. When combined with <b>--match</b> a tag will be considered when it matches at least one <b>--match</b> pattern and does not match any of the <b>--exclude</b> patterns. Use <b>--no-exclude</b> to clear and reset the list of patterns.</p>
<p><b>--always</b></p>
<p>Show uniquely abbreviated commit object as fallback.</p>
<p><b>--first-parent</b></p>
<p>Follow only the first parent commit upon seeing a merge commit. This is useful when you wish to not match tags on branches merged in the history of the target commit.</p> <h2>EXAMPLES</h2>
<p>With something like git.git current tree, I get:</p>
 <pre>[torvalds@g5 git]$ git describe parent
v1.0.4-14-g2414721</pre> <p>i.e. the current head of my &quot;parent&quot; branch is based on v1.0.4, but since it has a few commits on top of that, describe has added the number of additional commits (&quot;14&quot;) and an abbreviated object name for the commit itself (&quot;2414721&quot;) at the end.</p>
<p>The number of additional commits is the number of commits which would be displayed by <b>git</b> <b>log</b> <b>v1.0.4</b><b>..</b><b>parent</b>. The hash suffix is &quot;<b>-g</b>&quot; + an unambiguous abbreviation for the tip commit of parent (which was <b>2414721b194453f058079d897d13c4e377f92dc6</b>). The length of the abbreviation scales as the repository grows, using the approximate number of objects in the repository and a bit of math around the birthday paradox, and defaults to a minimum of 7. The &quot;g&quot; prefix stands for &quot;git&quot; and is used to allow describing the version of a software depending on the SCM the software is managed with. This is useful in an environment where people may use different SCMs.</p>
<p>Doing a <b>git</b> <b>describe</b> on a tag-name will just show the tag name:</p>
 <pre>[torvalds@g5 git]$ git describe v1.0.4
v1.0.4</pre> <p>With <b>--all</b>, the command can use branch heads as references, so the output shows the reference path as well:</p>
 <pre>[torvalds@g5 git]$ git describe --all --abbrev=4 v1.0.5^2
tags/v1.0.0-21-g975b</pre>  <pre>[torvalds@g5 git]$ git describe --all --abbrev=4 HEAD^
heads/lt/describe-7-g975b</pre> <p>With <b>--abbrev</b> set to 0, the command can be used to find the closest tagname without any suffix:</p>
 <pre>[torvalds@g5 git]$ git describe --abbrev=0 v1.0.5^2
tags/v1.0.0</pre> <p>Note that the suffix you get if you type these commands today may be longer than what Linus saw above when he ran these commands, as your Git repository may have new commits whose object names begin with 975b that did not exist back then, and &quot;-g975b&quot; suffix alone may not be sufficient to disambiguate these commits.</p> <h2>SEARCH STRATEGY</h2>
<p>For each commit-ish supplied, <b>git</b> <b>describe</b> will first look for a tag which tags exactly that commit. Annotated tags will always be preferred over lightweight tags, and tags with newer dates will always be preferred over tags with older dates. If an exact match is found, its name will be output and searching will stop.</p>
<p>If an exact match was not found, <b>git</b> <b>describe</b> will walk back through the commit history to locate an ancestor commit which has been tagged. The ancestor’s tag will be output along with an abbreviation of the input commit-ish’s SHA-1. If <b>--first-parent</b> was specified then the walk will only consider the first parent of each commit.</p>
<p>If multiple tags were found during the walk then the tag which has the fewest commits different from the input commit-ish will be selected and output. Here fewest commits different is defined as the number of commits which would be shown by <b>git</b> <b>log</b> <b>tag</b><b>..</b><b>input</b> will be the smallest number of commits possible.</p> <h2>BUGS</h2>
<p>Tree objects as well as tag objects not pointing at commits, cannot be described. When describing blobs, the lightweight tags pointing at blobs are ignored, but the blob is still described as <i>&lt;commit-ish&gt;</i><b>:</b><i>&lt;path&gt;</i> despite the lightweight tag being favorable.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
