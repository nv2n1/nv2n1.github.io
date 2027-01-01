---
title: "localsearch-writeback-3(1)"
name: "localsearch-writeback-3"
section: "1"
letter: "l"
url: "/docs/linux/man/1-localsearch-writeback-3/"
description: "localsearch-writeback-3 – Metadata writeback service."
---

<p>localsearch-writeback-3 – Metadata writeback service.</p> <h2>SYNOPSIS</h2>
<pre><code>localsearch-writeback [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>localsearch-writeback</b> is not supposed to be run by the user since it is started by its .desktop file when the user logs in. It can also be started manually of course for debugging purposes. You can not run more than one instance of this at the same time.</p>
<p><b>localsearch-writeback</b> writes RDF metadata back into files. Currently support is limited to XMP metadata (which covers PNG, JPEG, TIFF, MP4 and 3GPP formats), play lists (which covers MPEGURL, SCPLS and IRIVER formats) and taglib supported mime types (which covers MP3, MP4, OGG, WAV, FLAC and some Windows media formats).</p> <h2>OPTIONS</h2>
<p><b>-?, --help</b></p>
<p>Show summary of options.</p>
<p><b>-V, --version</b></p>
<p>Returns the version of this binary.</p>
<p><b>-d, --disable-shutdown</b></p>
<p>Disable shutting down after 30 seconds of inactivity.</p> <h2>SEE ALSO</h2>
<p><b>localsearch-3</b>(1). <b>localsearch-extract</b>(1).</p>
