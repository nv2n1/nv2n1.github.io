---
title: "maildirwatch.courier(1)"
name: "maildirwatch-courier"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maildirwatch-courier/"
description: "maildirwatch – wait for changes to a maildir"
---

<p>maildirwatch – wait for changes to a maildir</p> <h2>SYNOPSIS</h2>
<pre><code>maildirwatch {maildir} {command} [argument...]</code></pre><h2>DESCRIPTION</h2>
<p><b>maildirwatch</b> repeatedly invokes the <b></b><i>command</i>, with any optional <b></b><i>argument</i>s, an external command, as follows:</p>

<p>•The first time the <b></b><i>command</i> gets executed is immediately after <b>maildirwatch</b> starts.</p>

<p>•Subsequent invocatons of <b></b><i>command</i> occur whenever there <i>may</i> be some kind of a change to the contents of the <i>maildir</i>.</p><p><b>maildirwatch</b> does not determine what, if anything, changed in the <i>maildir</i>. <b>maildirwatch</b> might occasionally raise a false alarm and run the <b></b><i>command</i> even though nothing changed, but that's rare. It's also possible that by the time <b></b><i>command</i> actually runs, then whatever was changed in the <i>maildir</i> is no longer changed; it became what it was before it was changed (a mystery that will remain unsolved forever). It's up to the <b></b><i>command</i> to intelligently figure out if it needs to do something about whatever it finds in the <i>maildir</i>.</p> <p><b>maildirwatch</b> is a rudimentary mechanism for writing shell scripts that deal with newly-delivered mail, in some form or fashion.</p> <h2>EXIT CODE</h2>
<p>A non-zero exit code indicates that the specified <i>maildir</i> does not exist or is corrupted.</p>
<p>Otherwise <b>maildirwatch</b> runs until the <b></b><i>command</i> exits with a non-zero exit code. <b>maildirwatch</b> prints <b></b><i>command</i>'s exit code on standard output, and terminates with an exit code of 0.</p> <h2>SEE ALSO</h2>
<p><b></b><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)[1].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/maildirmake.html</p>
