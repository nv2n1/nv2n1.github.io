---
title: "dpt-dch-note(1)"
name: "dpt-dch-note"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-dch-note/"
description: "dpt-dch-note – add notes/TODO items to debian/changelog"
---

<p>dpt-dch-note – add notes/TODO items to debian/changelog</p> <h2>SYNOPSIS</h2>
<p>dpt dch-note [option...] [text]</p><p>dpt dch-note --unreleased 'TODO: fill debian/copyright'</p><p>dpt dch-note --waits-for libtemplate-perl 1.03 needed for tests</p><h2>DESCRIPTION</h2>
<p><b>dpt dch-note</b> is a helper program for adding notes to <i>debian/changelog</i> file. These can be useful for keeping track of TODO items or signaling PET to ignore new upstream releases.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--ignore</b></dt> 
 
<dt><b>--ignore-version</b></dt> 
<dd>Add an &quot;IGNORE-VERSION: <i>version</i>&quot; comment. This is useful for instructing PET that this upstream release contains no changes that warrant an upload, for example changes in META files or fixes concerning only non-UNIX platforms.</dd> 
<dt><b>--waits</b> <i>package</i> <i>version</i></dt> 
 
<dt><b>--waits-for</b> <i>package</i> <i>version</i></dt> 
<dd>Add a &quot;WAITS-FOR: <i>package</i> <i>version</i>&quot; comment. This is useful to indicate that uploading of this package needs another package to be uploaded first. This also instructs PET not to show this package as ready for uploading until the required package version is available in the archive.</dd> 
<dt><b>--unreleased</b></dt> 
<dd>Change distribution in <i>debian/changelog</i> to &quot;unreleased&quot;. This is done to indicate that the package needs more work and is not ready for reviewing/uploading.</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright: 2009, Ryan Niebur ryan@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
