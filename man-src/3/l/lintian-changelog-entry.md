---
title: "Lintian::Changelog::Entry(3)"
name: "lintian-changelog-entry"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-changelog-entry/"
description: "Lintian::Changelog::Entry – represents one entry in a Debian changelog"
---

<p>Lintian::Changelog::Entry – represents one entry in a Debian changelog</p>  <h2>DESCRIPTION</h2> <h3>Methods</h3>
<p><i>init</i></p>
<p>Creates a new object, no options.</p>
<p><i>new</i></p>
<p>Alias for init.</p>
<p><i>is_empty</i></p>
<p>Checks if the object is actually initialized with data. Due to limitations in Parse::DebianChangelog this currently simply checks if one of the fields Source, Version, Maintainer, Date, or Changes is initialized.</p> <h3>Accessors</h3>
<p>The following fields are available via accessor functions (all fields are string values unless otherwise noted):</p>
<dl> 
<dt>Source</dt> 
 
<dt>Version</dt> 
 
<dt>Distribution</dt> 
 
<dt>Urgency</dt> 
 
<dt>Urgency_Comment</dt> 
 
<dt>&quot;Urgency_LC&quot;</dt> 
 
<dt>&quot;ExtraFields&quot;</dt> 
<dd>Extra_Fields (all fields except for urgency as hash; POD spelling forces the underscore)</dd> 
<dt>Header</dt> 
<dd>Header (the whole header in verbatim form)</dd> 
<dt>Changes</dt> 
<dd>Changes (the actual content of the bug report, in verbatim form)</dd> 
<dt>Trailer</dt> 
<dd>Trailer (the whole trailer in verbatim form)</dd> 
<dt>Closes</dt> 
<dd>Closes (Array of bug numbers)</dd> 
<dt>Maintainer</dt> 
 
<dt>&quot;MaintainerEmail&quot;</dt> 
 
<dt>Date</dt> 
 
<dt>Timestamp</dt> 
<dd>Timestamp (Date expressed in seconds since the epoch)</dd> 
<dt>ERROR</dt> 
<dd>Last parse error related to this entry in the format described at Parse::DebianChangelog::get_parse_errors.</dd> 
<dt>position</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Originally based on Parse::DebianChangelog by Frank Lichtenheld, &lt;frank@lichtenheld.de&gt;</p> <h2>AUTHOR</h2>
<p>Written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian in response to #933134.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Please see in the code; FSF's standard short text triggered a POD spelling error here.</p>
