---
title: "MsOffice::Word::Surgeon::Revision(3)"
name: "msoffice-word-surgeon-revision"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msoffice-word-surgeon-revision/"
description: "MsOffice::Word::Surgeon::Revision – generate XML markup for MsWord revisions"
---

<p>MsOffice::Word::Surgeon::Revision – generate XML markup for MsWord revisions</p> <h2>DESCRIPTION</h2>
<p>This class implements the XML markup generation algorithm for the method &quot;new_revision&quot; in MsOffice::Word::Surgeon. See that method for a description of the API.</p> <h2>INTERNALS</h2>
<p>The constructor requires an integer &quot;rev_id&quot; argument. The &quot;rev_id&quot; is fed by the surgeon object which generates a fresh value at each call. This is inserted as &quot;w:id&quot; attribute to the &quot;&lt;w:del&gt;&quot; and &quot;&lt;w:ins&gt;&quot; nodes -- but I don't really know why, since it doesn't seem to be used for any purpose by MsWord.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2019-2024 by Laurent Dami.</p>
<p>This program is free software, you can redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p>
