---
title: "dgit-sponsorship(7)"
name: "dgit-sponsorship"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dgit-sponsorship/"
description: "dgit-sponsorship – tutorial for Debian upload sponsorship, using git"
---

<p>dgit-sponsorship – tutorial for Debian upload sponsorship, using git</p> <h2>INTRODUCTION AND SCOPE</h2>
<p>This tutorial describes how a Debian sponsored contributor and a sponsoring DD (or DM) can collaborate and publish using git.</p>
<p>The sponsor must be intending to use dgit for the upload, or have push access to the sponsee's repository in order to use <b>git-debpush</b> (If the sponsor does not use dgit or git-debpush, it is not possible to properly publish a sponsee's git branch.)</p>
<p>It is best if the sponsee also uses dgit; but also covered (later on) is the case where the sponsee provides a proposed upload in source package form, but the sponsor would like to work in git.</p>
<p>This tutorial does not provide a checklist for the sponsor's review. Both contributors are expected to be familiar with Debian packaging and Debian's processes, and with git.</p> <h2>SPONSEE WORKFLOW</h2>
<p>This section is addressed to the sponsee:</p> <h3>General</h3>
<p>You should prepare the package as if you were going to upload it with &quot;git debpush&quot; or &quot;dgit push-built&quot; yourself.</p>
<p>For a straightforward NMU, consult <b>dgit-nmu-simple</b>(7).</p>
<p>If you are the (prospective) maintainer, you can adopt any suitable (dgit/tag2upload-compatible) git workflow. The <b>dgit-maint-*</b>(7) tutorials describe some of the possibilities.</p> <h3>Upload preparation</h3>
<p>You should go through all of the steps a self-uploading maintainer would do, including building for ad hoc tests, and checking via a formal build (eg using &quot;dgit sbuild&quot;) that the package builds on sid (or the target release).</p>
<p>At the point where you would, if you were a DD, do the actual upload by running dgit push, you hand off to your sponsor.</p>
<p>If you were going to use one of the &quot;--quilt=&quot;, &quot;--gbp&quot; or &quot;--dpm&quot; options to dgit or git-debpush, you must specify that in your handoff email - see below.</p> <h3>git+origs based handoff</h3>
<p>The elements of the handoff consists of:</p>
<ul> <li>The git branch.</li> <li>Any .orig tarballs which will be needed, or sample <b>git-deborig</b>(1), <b><a href="/docs/linux/man/1-git-archive/">git-archive</a></b>(1) or <b>gbp-buildpackage</b>(1) command(s) to generate them.</li> <li>Either a sample <b>dgit push-source</b> command, containing any dgit --quilt=, --gbp or --dpm option needed or, if your sponsor can push to your git branch, a sample <b>git debpush</b> command.</li> <li>Plus of course all the usual information about the state of the package, any caveats or areas you would like the sponsor to focus their review, constraints about upload timing, etc.</li>
</ul>
<p>If the handoff is done by email, the elements above should be a in a single, signed, message. This could be an RFS submission against the sponsorship-requests pseudo-package.</p>
<p><i>git branch</i></p>

<p>The sponsee should push their HEAD as a git branch to any suitable git server. They can use their own git server; salsa is another possibility.</p><p>The branch names used by the sponsee on their local machine, and on the server, do not matter.</p>
<p>Instead, the sponsee should include the git commit id of their HEAD in their handover email.</p> <p><i>orig tarballs</i></p>

<p>If there are any .origs that are not in the archive already, and the sponsor will not use <b>git-debpush</b>(1), the sponsor will need them as part of the upload. (When using a native source package format, no origs are needed.)</p><p>If the sponsee generated these tarballs with <b>git-deborig</b>(1), <b><a href="/docs/linux/man/1-git-archive/">git-archive</a></b>(1) or <b>gbp-buildpackage</b>(1), they can simply include a sample invocation of <b>git-deborig</b>(1) or <b><a href="/docs/linux/man/1-git-archive/">git-archive</a></b>(1) or ensure that a suitable gbp.conf is present in the source package to generate the tarball.</p>
<p>Otherwise, the simplest approach is to commit the orig tarballs with <b>pristine-tar</b>(1), e.g.</p>

<pre>    % pristine-tar commit ../foo_1.2.3.orig.tar.xz upstream/1.2.3
</pre> <p>and be sure to push the pristine-tar branch. If you are using <b>git-buildpackage</b>(1), just pass <i>--git-pristine-tar</i> and <i>--git-pristine-tar-commit</i>.</p>
<p>Alternatively, the sponsee can put them on a suitable webserver, or attach to the e-mail, if they are small.</p>
<p>The sponsee should quote sha256sums of the .origs in their handoff email, unless they supplied commands to generate them.</p> <p><i>quilt options</i></p>

<p>Some workflows involve git branches which are not natively dgit-compatible. Normally dgit will convert them as needed, during push.</p><p>Supply a sample &quot;git debpush&quot; or &quot;dgit push-source&quot; command including any &quot;--gbp&quot; (aka &quot;--quilt=gbp&quot;), &quot;--dpm&quot; (aka &quot;--quilt=dpm&quot;), or other &quot;--quilt=&quot; option they need to use. e.g.</p>

<pre>    % git debpush --gbp
</pre>  <h2>SPONSOR WORKFLOW</h2>
<p>This part is addressed to the sponsor:</p> <h3>Receiving and validating the sponsorship request</h3>
<p>You should check the signature on the email.</p>
<p>Use &quot;git fetch&quot; or &quot;git clone&quot; to obtain the git branch prepared by your sponsee, and obtain any .origs mentioned by the sponsee (to extract .origs committed with pristine-tar, you can use <b><a href="/docs/linux/man/1-origtargz/">origtargz</a></b>(1), or use &quot;gbp clone --pristine-tar&quot;.)</p>
<p>Check the git commit ID of the sponsee's branch tip, and the sha256sums of the .origs, against the handoff email.</p>
<p>Now you can check out the branch tip, and do your substantive review.</p> <h3>Dealing with branches that want --quilt=</h3>
<p>If your sponsee mentioned a &quot;--quilt&quot; option, and you don't want to grapple with their preferred tree format, you can convert their tree into the standard dgit view:</p>

<pre>    % dgit -wgf --quilt=foo --dgit-view-save=unquilted quilt-fixup
    % git checkout unquilted
</pre>
<p>You should check that what you're looking at is a descendant of the sponsee's branch.</p> <h3>Some hints which may help the review</h3>
<p>&quot;dgit fetch sid&quot; will get you an up-to-date &quot;refs/remotes/dgit/dgit/sid&quot; showing what's in the archive already.</p>
<p>&quot;dgit -wgf --damp-run push-source&quot; will check that dgit can build an appropriate source package.</p>
<p>There is no need to run debdiff. dgit will not upload anything that doesn't unpack to exactly the git commit you are pushing, so you can rely on what you see in &quot;git diff&quot;.</p> <h3>Doing the upload</h3>
<p>When you have completed your source review, and use &quot;dgit -wgf [--quilt=...] sbuild -A -C&quot; or similar, to to the build, and then &quot;dgit -wgf [--quilt=...] push-source&quot; or &quot;git debpush [--quilt=...]&quot; or &quot;dgit -wgf [--quilt=...] push-built&quot; to do the upload.</p>
<p>Check whether the sponsee made a debian/<i>version</i> tag. If they did, ensure you have their tag in the repository you are pushing from, or pass &quot;--no-dep14tag&quot;; in this case you cannot use <b>git debpush</b>. This avoids identically named, non-identical tags, which can be confusing.</p>
<p>For source-only uploads, whether to use <b>dgit push-source</b> or <b>git debpush</b> depends on whether you have push access to the sponsee's repository and whether or not they already made a debian/<i>version</i> tag. You can always use <b>dgit push-source</b>; if you can push to the repository and the sponsee has not already made a debian/<i>version</i> tag, then you can use <b>git debpush</b> instead.</p>
<p>(It is also possible to upload from the quilt-cache dgit view. If you want to do this, <b>do not</b> pass the &quot;--quilt&quot; or &quot;--gbp&quot; or &quot;--dpm&quot; options again, and <b>do</b> pass &quot;--no-dep14tag&quot;, since the debian/<i>version</i> tag should go on the sponsee's branch.)</p>
<p>If this was the first upload done with dgit, you may need to pass &quot;--trust-changelog&quot; to dgit.</p>
<p>Alternatively, if this was the first ever dgit push of the package to this suite, you can pass &quot;--deliberately-not-fast-forward&quot; instead of &quot;--trust-changelog&quot;. This avoids introducing a new origin commit into the dgit view of the sponsee's git history which is unnecessary and could be confusing.</p> <h2>SPONSORING A NON-GIT-USING SPONSEE</h2>
<p>This part is addressed to the sponsor:</p>
<p>If your sponsee does not use git, you can still do your review with git, and use dgit for the upload.</p>
<p>Your sponsee will provide you with a source package: that is, a .dsc and the files it refers to. Obtain these files, and check signatures as appropriate. Then:</p>

<pre>    % dgit clone PACKAGE
    % cd PACKAGE
    % dgit import-dsc /path/to/sponsee's.dsc +sponsee
    % git checkout sponsee
</pre>
<p>Or for an entirely new package:</p>

<pre>    % mkdir PACKAGE
    % cd PACKAGE
    % git init
    % dgit -pPACKAGE import-dsc /path/to/sponsee's.dsc +sponsee
</pre>
<p>This will leave you looking at the sponsee's package, formatted as a dgit branch.</p>
<p>When you have finished your review and your tests, you can do the dgit push-source (or dgit sbuild and dgit push-built) directly from the &quot;sponsee&quot; branch.</p>
<p>You will need to pass &quot;--trust-changelog&quot; to dgit push for every successive upload. This disables a safety catch which would normally spot situations where changes are accidentally lost. When your sponsee is sending you source packages - perhaps multiple source packages with the same version number - these safety catches are inevitably ineffective.</p> <h2>SEE ALSO</h2>
<p><b>dgit</b>(1), <b>dgit</b>(7), <b>dgit-nmu-simple</b>(7), dgit-maint-*(7)</p>
