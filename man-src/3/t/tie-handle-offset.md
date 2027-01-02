---
title: "Tie::Handle::Offset(3)"
name: "tie-handle-offset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-handle-offset/"
description: "Tie::Handle::Offset – Tied handle that hides the beginning of a file"
---

<p>Tie::Handle::Offset – Tied handle that hides the beginning of a file</p> <h2>VERSION</h2>
<p>version 0.004</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tie::Handle::Offset;
  tie *FH, 'Tie::Handle::Offset', "&lt;", $filename, { offset =&gt; 20 };</code></pre><h2>DESCRIPTION</h2>
<p>This modules provides a file handle that hides the beginning of a file. After opening, the file is positioned at the offset location. &quot;seek()&quot; and &quot;tell()&quot; calls are modified to preserve the offset.</p>
<p>For example, &quot;tell($fh)&quot; will return 0, though the actual file position is at the offset. Likewise, &quot;seek($fh,80,0)&quot; will seek to 80 bytes from the offset instead of 80 bytes from the actual start of the file.</p> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/tie-handle-offset/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/tie-handle-offset&gt;</p>

<pre>  git clone https://github.com/dagolden/tie-handle-offset.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
