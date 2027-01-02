---
title: "dgit-maint-gbp(7)"
name: "dgit-maint-gbp"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dgit-maint-gbp/"
description: "dgit – tutorial for package maintainers already using git-buildpackage(1)"
---

<p>dgit – tutorial for package maintainers already using git-buildpackage(1)</p> <h2>INTRODUCTION</h2>
<p>This document explains how <b>dgit</b> and <b>git-debpush</b> can be incorporated into a <b>git-buildpackage</b>(1) package-maintenance workflow. This should be read jointly with <b>git-buildpackage</b>(1)'s documentation. Some reasons why you might want to incorporate <b>dgit</b> into your existing workflow:</p>
<ul> <li>Benefit from dgit's safety catches. In particular, ensure that your upload always matches exactly your git HEAD.</li> <li>Provide a better, more detailed git history to downstream dgit users, such as people using dgit to do an NMU (see <b>dgit-nmu-simple</b>(7) and <b>dgit-user</b>(7)).</li>
</ul>
<p>Note that we assume a patches-unapplied repository: the upstream source committed to the git repository is unpatched. <b>git-buildpackage</b>(1) can work with patched-applied repositories, but is normally used with patches-unapplied.</p> <h2>GIT CONFIGURATION</h2>
<p>If you have configured an <i>export-dir</i> in your gbp.conf, you should tell dgit about it:</p>

<pre>    % git config --global dgit.default.build-products-dir /home/spwhitton/build-area
</pre>
<p>If you run</p>

<pre>    % git config dgit.default.quilt-mode gbp
</pre>
<p>in your repository, you can omit <i>--gbp</i> wherever it occurs below.</p>
<p>Note that this does require that you always work from your gbp master branch, never the dgit patches-applied branch.</p> <h2>BUILDING</h2>
<p>You can perform test builds like this:</p>

<pre>    % dgit [--include-dirty] gbp-build [OPTIONS]
</pre>
<p>where <i>--include-dirty</i> is needed for testing uncommitted changes, and <i>OPTIONS</i> are any further options to be passed on to <b>gbp-buildpackage</b>(1).</p>
<p>If you are doing a source-only upload, you do not need to prepare a <i>_source.changes</i>, as <b>dgit push-source</b> or <b>git-debpush</b> will take care of that on your behalf.</p>
<p>If you need to include binaries with your upload, you will probably want to use <b>sbuild</b>(1), <b>pbuilder</b>(1) or <b>cowbuilder</b>(1):</p>

<pre>    % dgit --rm-old-changes --gbp sbuild
</pre>
<p>replacing 'sbuild' with 'pbuilder' or 'cowbuilder' if appropriate.</p>
<p>We use <i>--rm-old-changes</i> to ensure that there is exactly one changes file corresponding to this package, so we can be confident we're uploading what we intend (though <b>dgit push</b> will do some safety checks).</p>
<p>Note that none of the commands in this section are required to upload with dgit. You can invoke <b>gbp-buildpackage</b>(1), <b>pbuilder</b>(1), <b>cowbuilder</b>(1) and <b>sbuild</b>(1) directly. However, the defaults for these tools may leave you with something that dgit will refuse to upload because it doesn't match your git HEAD.</p>
<p>As a general rule, leave all signing and tagging to dgit.</p> <h2>UPLOADING</h2>
<p>Don't use <i>--git-tag</i>: <b>git-debpush</b> or <b>dgit push-built</b> will do this for you. To do a source-only upload:</p>

<pre>    % git debpush
</pre>
<p>If <b>git-debpush</b> says that it can't determine a quilt mode, pass <b>--gbp</b>; this will be required at most once. See <b>git-debpush</b>(1).</p>
<p>If you need to include binaries,</p>

<pre>    % dgit --gbp push-built
</pre>
<p>This will push your git history to the dgit-repos, but you probably want to follow it up with a push to salsa.</p>
<p>You will need to pass <i>--trust-changelog</i> if the previous upload was not performed with dgit.</p>
<p>If this is the first ever dgit push of the package to this suite, consider passing <i>--deliberately-not-fast-forward</i> instead of <i>--trust-changelog</i>. This avoids introducing a new origin commit into the dgit view of your git history. (This origin commit would represent the most recent non-dgit upload of the package, but this should already be represented in your git history.)</p> <h2>INCORPORATING NMUS</h2>
<p><b>dgit pull</b> can't yet incorporate NMUs into patches-unapplied gbp branches. You can just apply the NMU diff the traditional way. The next upload will require <i>--trust-changelog</i>.</p> <h2>SEE ALSO</h2>
<p><b>dgit</b>(1), <b>dgit</b>(7)</p> <h2>AUTHOR</h2>
<p>The original author of this manpage is Sean Whitton &lt;spwhitton@spwhitton.name&gt;. It is now maintained by others.</p>
