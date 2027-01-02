---
title: "dgit-maint-native(7)"
name: "dgit-maint-native"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dgit-maint-native/"
description: "dgit – tutorial for package maintainers of Debian-native packages"
---

<p>dgit – tutorial for package maintainers of Debian-native packages</p> <h2>INTRODUCTION</h2>
<p>This document describes elements of a workflow for using <b>dgit</b> and <b>git-debpush</b> to maintain a Debian package that uses one of the native source formats (&quot;1.0&quot; &amp; &quot;3.0 (native)&quot;).</p>
<ul> <li>We expect that your git history is fast-forwarding.</li> <li>You should be prepared to tolerate a small amount of ugliness in your git history in the form of merges which stitch the dgit-generated archive view into your maintainer history. <p>This is to handle uploads that were not made with dgit, such as the uploads you made before switching to this workflow, or NMUs.</p> </li>
</ul> <h3>Benefits</h3>
<ul> <li>Benefit from dgit's safety catches. In particular, ensure that your upload always matches exactly your git HEAD.</li> <li>Provide a better, more detailed history to downstream dgit users.</li> <li>Incorporate an NMU with one command.</li>
</ul> <h2>PUSHES WITH GIT-DEBPUSH</h2>
<p>You do not need to do anything special to your tree to push with git-debpush.</p>
<p>Simply prepare your git tree in the usual way, and then:</p>

<pre>    % git debpush
</pre>
<p>(Do not make any tags yourself: git-debpush will do that.)</p>
<p>You may use <b>dgit pbuilder</b> or <b>dgit cowbuilder</b> instead of <b>dgit sbuild</b>; see <b>dgit</b>(1) for the syntax of those subcommands.</p>
<p>dgit will make a merge commit on your branch but without making any code changes (ie, a pseudo-merge) so that your history, which will be pushed to the dgit git server, is fast forward from the dgit archive view.</p> <h2>INCORPORATING AN NMU</h2>
<pre>    % dgit pull
</pre>
<p>That's it.</p>
<p>Or, if you would prefer to review the changes, you can do this:</p>

<pre>    % dgit fetch
    % dgit diff HEAD..dgit/dgit/sid
</pre> <h2>SEE ALSO</h2>
<p><b>dgit</b>(1), <b>dgit</b>(7)</p>
