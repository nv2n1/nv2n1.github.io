---
title: "debspawn-maintain(1)"
name: "debspawn-maintain"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debspawn-maintain/"
description: "debspawn-maintain – Run various maintenance actions"
---

<p>debspawn-maintain – Run various maintenance actions</p> <h2>SYNOPSIS</h2>
<pre><code>debspawn maintain [-h|--help] [-y|--yes] [--migrate] [--update-all] [--clear-caches] [--purge] [--status]</code></pre><h2>DESCRIPTION</h2>
<p>Perform various maintenance actions on <b>debspawn</b>. Actions this subcommand allows will affect generic settings of <b>debspawn</b> or all of its container images at once. It can also be used to display general, useful information about the system and <b>debspawn</b> installation to help with finding setup issues.</p> <h2>EXAMPLES</h2>
<p>You can update all container images that <b>debspawn</b> knows of in one go:</p>
<p>$ <b>debspawn maintain</b> --update-all</p>
<p>If you want to get information about the current <b>debspawn</b> installation (useful when reporting an issue against it), the <b>--status</b> option will print a status summary and highlight issues:</p>
<p>$ <b>debspawn maintain</b> --status</p>
<p>You can clear all caches for all images to free up disk space (missing data will be downloaded or regenerated again when it is needed):</p>
<p>$ <b>debspawn maintain</b> --clear-caches</p> <h2>OPTIONS</h2>
<p>-h|--help</p>
<p>Print brief help information about available commands.</p>
<p>-y|--yes</p>
<p>Perform dangerous actions without asking twice.</p>
<p>--migrate</p>
<p>Migrate any settings or configuration changes to the current version of debspawn.</p>
<p>--update-all</p>
<p>Update all container images that we know.</p>
<p>--clear-caches</p>
<p>Delete all cached packages for all images.</p>
<p>--purge</p>
<p>Remove all images as well as any data associated with them.</p>
<p>--status</p>
<p>Display a status summary about this installation, highlighting potential issues.</p> <h2>SEE ALSO</h2>
<p>debspawn-build(1), debootstrap(1), <a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthias Klumpp &lt;mak@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2022 Matthias Klumpp</p>
