---
title: "dgit-nmu-simple(7)"
name: "dgit-nmu-simple"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dgit-nmu-simple/"
description: "dgit-nmu-simple – tutorial for DDs wanting to NMU with git"
---

<p>dgit-nmu-simple – tutorial for DDs wanting to NMU with git</p> <h2>INTRODUCTION AND SCOPE</h2>
<p>This tutorial describes how a Debian Developer can do a straightforward NMU of a package in Debian, working (only) in git.</p>
<p>This document won't help you decide whether an NMU is a good idea or whether it be well received. The Debian Developers' Reference has some (sometimes questionable) guidance on this.</p>
<p>Conversely, you do not need to know anything about the usual maintainer's git workflow. If appropriate, you can work on many different packages, making similar changes, without worrying about the individual maintainers' git practices.</p>
<p>This tutorial only covers changes which can sensibly be expressed as a reasonably small number of linear commits (whether to Debian packaging or to upstream files or both).</p>
<p>If you want to do a new upstream version, you probably want to do as the maintainer would have done. You'll need to find out what the maintainer's git practices are and consult the appropriate &quot;dgit-maint-*(7)&quot; workflow tutorial,</p> <h2>SUMMARY</h2>
<pre>    % dgit clone glibc bookworm
    % cd glibc
    % git am ~/glibc-security-fix.diff
    % dch --nmu &quot;Apply upstream's fix for foo bug.&quot;
    % git add debian/changelog &amp;&amp; git commit -m&quot;NMU changelog entry&quot;
    % dpkg-buildpackage -uc -b
    [ run your tests ]
    % dch -r &amp;&amp; git add debian/changelog &amp;&amp; git commit -m&quot;Finalise NMU&quot;
    % dgit -wgf sbuild -A -d trixie
    [ any final tests on generated .debs ]
    % dgit -wgf [--delayed=5] push-source bookworm
    [ enter your gnupg passphrase as prompted ]
    [ see that push and upload are successful ]
    [ prepare and email NMU diff (git-diff, git-format-patch) ]
</pre> <h2>WHAT KIND OF CHANGES AND COMMITS TO MAKE</h2>
<p>When preparing an NMU, the git commits you make on the dgit branch should be simple linear series of commits with good commit messages. The commit messages will be published in various ways, including perhaps being used as the cover messages for generated quilt patches.</p>
<p>Do not make merge commits. Do not try to rebase to drop existing patches - if you need to revert a change which is actually a Debian patch, use git-revert.</p>
<p>If you need to modify a Debian patch, make a new commit which fixes what needs fixing, and explain in the commit message which patch it should be squashed with (perhaps by use of a commit message in &quot;git rebase --autosquash -i&quot; format).</p>
<p>(Of course if you have specific instructions from the maintainer, you can follow those instead. But the procedure in this tutorial is legitimate for any maintainer, in the sense that it should generate an upload to which the maintainer cannot reasonably object.)</p> <h2>PREPARING AND REVISING THE LOCAL BRANCH</h2>
<p>The dgit/sid branch is a normal local git branch tracking a (synthetic) upstream branch. So you can freely rewrite any commits that you have made locally and haven't pushed anywhere, as normal,</p>
<p>The one thing that's weird is the &quot;quilt fixup&quot; commits (that turn up if you do eg dgit sbuild). If you're rebasing them at all, you can and should just drop them; dgit will then regenerate them as needed.</p>
<p>All of this follows from one underlying fact:</p>
<p>dgit doesn't have invisible git state somewhere. So if you rebase away the quilt fixup, and rework your branch, your branch is still good because it looks just like it would do, if you'd just made those commits straight off. (NB git-debrebase <b>does</b> have weird off-branch state.)</p> <h2>RELEVANT BRANCHES</h2>
<p>dgit clone will put you on a branch like &quot;dgit/sid&quot;. There is a pseudo-remote called &quot;dgit&quot; which also contains a branch like &quot;dgit/sid&quot;, so you do things like &quot;git diff dgit/dgit/sid&quot; to see what changes you have made.</p> <h2>KEEPING YOUR WORKING TREE TIDY</h2>
<p>Don't forget to &quot;git add&quot; any new files you create. Otherwise git clean (which is requested with the &quot;-wgf&quot; option in the recipe above) will delete them.</p>
<p>Many package builds leave dirty git trees. So, commit before building. That way you can use &quot;git reset --hard&quot;.</p>
<p>If you follow this approach you don't need to care about the build dirtying the tree. It also means you don't care about the package clean target, which is just as well because many package clean targets are broken.</p> <h2>OTHER GIT BRANCHES</h2>
<p>The dgit git history (visible in gitk and git log) is not necessarily related to the maintainer's or upstream's git history (if any).</p>
<p>If the maintainer has advertised a git repo with Vcs-Git dgit will set up a remote for it, so you can do</p>

<pre>    % git fetch vcs-git
</pre>
<p>You can cherry pick changes from there, for example. Note that the maintainer's git history may not be suitable for use with dgit. For example, it might be a patches-unapplied branch or even contain only a debian/ directory.</p> <h2>UPLOADING TO DELAYED</h2>
<p>You can use dgit's <i>--delayed</i> option to upload to the DELAYED queue. However, you should read the warning about this option in <b>dgit</b>(1).</p> <h2>WHAT ABOUT GIT-DEBPUSH/TAG2UPLOAD?</h2>
<p>Uploading with <b>git-debpush</b> is not usually a good fit for NMUs because an NMUer usually does not want to, or cannot, push to the maintainer's git repository on <b>salsa.debian.org</b>.</p> <h2>SEE ALSO</h2>
<p><b>dgit</b>(1), <b>dgit</b>(7), dgit-maint-*(7)</p>
