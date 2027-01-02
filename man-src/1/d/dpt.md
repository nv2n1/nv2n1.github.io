---
title: "dpt(1)"
name: "dpt"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt/"
description: "dpt – Debian Perl module packaging Tool"
---

<p>dpt – Debian Perl module packaging Tool</p> <h2>SYNOPSIS</h2>
<pre><code> dpt [I&lt;global option&gt;...] I&lt;command&gt; [I&lt;command option...&gt;]
 dpt --help</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt</b> is a helper tool for maintaining Perl module packages in Debian. All of the functions are implemented as sub-commands.</p> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><b>--help|-h</b></dt> 
<dd>Show this documentation.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>alioth-repo</b> - clone newly created repository to alioth.debian.org</dt> 
<dd>Removed. Please use &quot;dpt salsa pushrepo&quot; as a successor. See <b>dpt-salsa</b>(1).</dd> 
<dt><b>cd</b> - change directory to a package working directory</dt> 
<dd>See <b>dpt-cd</b>(1)</dd> 
<dt><b>ci-failures</b> - query ci.debian.net for autopkgtest failures</dt> 
<dd>See <b>dpt-ci-failures</b>(1).</dd> 
<dt><b>clean-mr-repos</b> - remove local repos which are gone from salsa.debian.org</dt> 
<dd>See <b>dpt-clean-mr-repos</b>(1).</dd> 
<dt><b>checkout</b> - work on pkg-perl package</dt> 
 
<dt>(also available as <b>co</b>)</dt> 
<dd>See <b>dpt-checkout</b>(1).</dd> 
<dt><b>dch-note</b> - add notes/TODO items to <i>debian/changelog</i></dt> 
<dd>See <b>dpt-dch-note</b>(1).</dd> 
<dt><b>debian-upstream</b> - create debian/upstream/metadata file from META.{json,yml}</dt> 
<dd>See <b>dpt-debian-upstream</b>(1).</dd> 
<dt><b>fixup</b> - apply some automatic fixes to packaging</dt> 
<dd>See <b>dpt-fixup</b>(1).</dd> 
<dt><b>forward</b> - forward a bug or a patch upstream</dt> 
<dd>See <b>dpt-forward</b>(1).</dd> 
<dt><b>gc</b> - swipe pkg-perl working directories</dt> 
<dd>See <b>dpt-gc</b>(1).</dd> 
<dt><b>gen-itp</b> - aid for creating ITP bug reports</dt> 
<dd>See <b>dpt-gen-itp</b>(1).</dd> 
<dt><b>get-ubuntu-packages</b> - list Ubuntu packages maintained by the group</dt> 
<dd>See <b>dpt-get-ubuntu-packages</b>(1).</dd> 
<dt><b>import-orig</b> - &quot;gbp import-orig&quot; wrapper with upstream tracking support</dt> 
<dd>See <b>dpt-import-orig</b>(1).</dd> 
<dt><b>invite-github</b> - Invite someone to GitHub team</dt> 
<dd>See <b>dpt-invite-github</b>(1).</dd> 
<dt><b>lp-mass-subscribe</b> - subscribes the Ubuntu group to a list of packages</dt> 
<dd>See <b>dpt-lp-mass-subscribe</b>(1).</dd> 
<dt><b>missing-pristine-tar</b> - remedy missing pristine-tar information</dt> 
<dd>See <b>dpt-missing-pristine-tar</b>(1).</dd> 
<dt><b>missing-upload</b> - remedy upload done outside of Git</dt> 
<dd>See <b>dpt-missing-upload</b>(1).</dd> 
<dt><b>missing-upstream</b> - remedy missing upstream branch/tags</dt> 
<dd>See <b>dpt-missing-upstream</b>(1).</dd> 
<dt><b>never-uploaded</b> - list packages in Git which are not in the archive</dt> 
<dd>See <b>dpt-never-uploaded</b>(1).</dd> 
<dt><b>new-upstream</b> - list packages with newer upstream versions</dt> 
<dd>See <b>dpt-new-upstream</b>(1).</dd> 
<dt><b>packagecheck</b> - various package consistency checks</dt> 
<dd>See <b>dpt-packagecheck</b>(1).</dd> 
<dt><b>prepare</b> - prepare yourself and a source code directory before working on a package</dt> 
<dd>See <b>dpt-prepare</b>(1).</dd> 
<dt><b>push</b> - push relevant refs to &quot;origin&quot; remote</dt> 
<dd>See <b>dpt-push</b>(1).</dd> 
<dt><b>ready-for-upload</b> - list packages in Git which need an upload</dt> 
<dd>See <b>dpt-ready-for-upload</b>(1).</dd> 
<dt><b>rename-uploader</b> - mass-change of uploaded name/email</dt> 
<dd>See <b>dpt-rename-uploader</b>(1).</dd> 
<dt><b>repack.sh</b> - repackaging helper</dt> 
<dd>See <b>dpt-repack.sh</b>(1).</dd> 
<dt><b>salsa</b> - manage repositories and members on salsa.debian.org</dt> 
<dd>See <b>dpt-salsa</b>(1).</dd> 
<dt><b>shell-lib</b> - shell integration</dt> 
<dd>See <b>dpt-shell-lib</b>(1)</dd> 
<dt><b>takeover</b> - take over package maintenance</dt> 
<dd>See <b>dpt-takeover</b>(1).</dd> 
<dt><b>upstreamvcs</b> - add upstream Git repository as git remote upstreamvcs</dt> 
<dd>See <b>dpt-upstreamvcs</b>(1).</dd>
</dl>
<p>For each command, see its manual page for more details.</p> <h2>FILES</h2>
<p><i>.dpt.conf</i> and <i>.config/dpt.conf</i> are sourced (in this order) and all variables starting with &quot;DPT_&quot; are exported to the environment before the command script is run.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2013 Damyan Ivanov &lt;dmn@debian.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
