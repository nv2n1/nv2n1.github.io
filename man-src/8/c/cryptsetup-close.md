---
title: "cryptsetup-close(8)"
name: "cryptsetup-close"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-close/"
description: "cryptsetup-close – removes the existing mapping <name> (and the associated key)"
---

<p>cryptsetup-close – removes the existing mapping &lt;name&gt; (and the associated key)</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup close [&lt;options&gt;]
    &lt;name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Removes the existing mapping &lt;name&gt; and wipes the key from kernel memory.</p>
<p>For backward compatibility, there are <b>close</b> command aliases: <b>remove</b>, <b>plainClose</b>, <b>luksClose</b>, <b>loopaesClose</b>, <b>tcryptClose</b>, <b>bitlkClose</b> (all behave the same, device type is determined automatically from the active device).</p>
<p><b>&lt;options&gt;</b> can be [--deferred, --cancel-deferred, --header, --disable-locks].</p> <h2>OPTIONS</h2>
<p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--cancel-deferred</b></p>
<p>Removes a previously configured deferred device removal in the <i>close</i> command.</p>
<p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--deferred</b></p>
<p>Defers device removal in the <i>close</i> command until the last user closes it.</p>
<p><b>--disable-locks</b></p>
<p>Disable lock protection for metadata on disk. This option is valid only for LUKS2 and is ignored for other formats.</p><p><b>WARNING:</b> Do not use this option unless you run cryptsetup in a restricted environment where locking is impossible to perform (where /run directory cannot be used).</p> <p><b>--header</b> <i>&lt;device or file storing the LUKS header&gt;</i></p>
<p>Use a detached (separated) metadata device or file where the LUKS header is stored. This option allows one to store the ciphertext and LUKS header on different devices.</p><p>For commands that change the LUKS header (e.g., <i>luksAddKey</i>), specify the device or file with the LUKS header directly as the LUKS device.</p> <p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
