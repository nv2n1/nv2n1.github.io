---
title: "dpt-upstream-repo(1)"
name: "dpt-upstream-repo"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-upstream-repo/"
description: "dpt-upstreamvcs – add upstream Git repository as git remote upstreamvcs"
---

<p>dpt-upstreamvcs – add upstream Git repository as git remote upstreamvcs</p> <h2>SYNOPSIS</h2>
<pre><code>dpt upstreamvcs [-g|-u]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt upstreamvcs</b> adds the upstream Git repository as a <b>git remote</b> named <i>upstreamvcs</i>. The URL for the repository is read from <i>debian/upstream/metadata</i>'s <i>Repository</i> field.</p>
<p>In case <i>debian/upstream/metadata</i> doesn't exist, it is created with <b>dpt-debian-upstream</b>(1).</p>
<p>In case a Git remote called <i>upstream-repo</i> exists, it is renamed to <i>upstreamvcs</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b></dt> 
<dd>Don't create <i>debian/upstream/metadata</i>. <p>Used for initial cloning, e.g. with <b>mr up</b>: We want the upstream repo being added if debian/upstream/metadata exists.</p> <p>The letter <b>g</b> is used for historical reasons because initially this option only suppressed the automatic committing to the <b>g</b>it repository.</p> </dd> 
<dt><b>-u</b></dt> 
<dd>Update the URL of the <i>upstreamvcs</i> <b>git remote</b>. The value is read from the same places as for the initial creation. <p><b>-u</b> implies <b>-g</b>, i.e. we also don't create <i>debian/upstream/metadata</i> on updates.</p> </dd>
</dl>
<p><b>dpt upstream-repo</b> (the old name of this subcommand) is an alias for <b>dpt</b> <b>upstreamvcs</b>.</p> <h2>SEE ALSO</h2>
<p><b>dpt-debian-upstream</b>(1)</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright 2013-2025 gregor herrmann gregoa@debian.org</dt> 
 
<dt>Copyright 2014 David Bremner bremner@debian.org</dt> 
 
<dt>Copyright 2015 Axel Beckert abe@debian.org</dt> 
 
<dt>Copyright 2016 Alex Muntada alexm@alexm.org</dt> 

</dl>
<p>This program is free software, licensed under the same terms as perl.</p>
