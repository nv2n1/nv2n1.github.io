---
title: "tapelist(5)"
name: "tapelist"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tapelist/"
description: "tapelist – The list of Amanda volumes in use"
---

<p>tapelist – The list of Amanda volumes in use</p> <h2>DESCRIPTION</h2>
<p>The <i>tapelist</i> file contains the list of tapes in active use. This file is not ordinarily edited or examined manually. Its format may change, or it may be removed altogether, in future versions of Amanda. It contains lines of the form:</p>

<pre>YYYYMMDDHHMMSS label flags [BARCODE:barcode] [META:meta] [BLOCKSIZE:blocksize] [POOL:pool] [STORAGE:storage] [CONFIG:config] [#comment]</pre>
<p>Where <i>YYYYMMDDHHMMSS</i> is the time the tape was written, <i>label</i> is a label for the tape as written by <b>amlabel</b> and <i>flags</i> is one of &quot;reuse&quot; or &quot;no-reuse&quot; and tells Amanda whether the tape may be reused. A non-reusable tape will not be overwritten, even if it is older than <b>dumpcycle</b> dumps. See the <b>reuse</b> options of <b><a href="/docs/linux/man/8-amadmin/">amadmin</a></b>(8).</p>
<p>The optional barcode is prefixed with 'BARCODE' if the volume have a barcode.</p>
<p>The optional meta label is prefixed with 'META' if the volume is on a meta volume.</p>
<p>The optional blocksize is prefixed with 'BLOCKSIZE'.</p>
<p>The optional pool is prefixed with 'POOL', it is the name of the tape-pool.</p>
<p>The optional storage is prefixed with 'STORAGE', it is the name of the storage.</p>
<p>The optional config is prefixed with 'CONFIG', it is name of the config that</p>
<p>is using that volume. This is useful to share the tapelist across multiple config.</p>
<p>The optional comment is prefixed with a '#' and continues to the end of the line.</p>
<p>Amanda will maintain this comment until the tape is overwritten. Note that comments are not allowed on blank lines.</p>
<p>An entry without POOL is in the tape-pool with the name of config running name.</p>
<p>A new labelled volume have a timestamp of &quot;0&quot; and have no STORAGE and CONFIG.</p>
<p>A used volume with timestamp != &quot;0&quot; without STORAGE is in the storage with the name of the running config</p>
<p>A used volume with timestamp != &quot;0&quot; without CONFIG is in the running config.</p>
<p>It is possible to share the same tapelist across multiple config If the POOL, STORAGE and CONFIG are correctly set.</p>
<p>The file is sorted such that the most-recently used tape appears on the first line, and the oldest tape appears on the last line.</p>
<p><b>Amdump</b> and <b>amflush</b> will by default refuse to write to an unlabeled tape, or to a labeled tape that is considered active or marked &quot;no-reuse&quot;. There must be more tapes in active rotation (see the <b>tapecycle</b> option) than there are runs in the backup cycle (see the <b>dumpcycle</b> option) to prevent overwriting a backup image that would be needed to do a full recovery.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>James da Silva</b> &lt;jds@amanda.org&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
