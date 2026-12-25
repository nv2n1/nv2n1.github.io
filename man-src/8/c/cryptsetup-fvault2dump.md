---
title: "cryptsetup-fvault2Dump(8)"
name: "cryptsetup-fvault2dump"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-fvault2dump/"
description: "cryptsetup-fvault2Dump – dump the header information of a FVAULT2 (FileVault2 compatible) device"
---

<p>cryptsetup-fvault2Dump – dump the header information of a FVAULT2 (FileVault2 compatible) device</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup fvault2Dump [&lt;options&gt;]
    &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Dump the header information of a FVAULT2 (FileVault2 compatible) device.</p>
<p>If the --dump-volume-key option is used, the FVAULT2 device volume key is dumped instead of header information. You have to provide a password or keyfile to dump the volume key.</p>
<p>Beware that the volume key can be used to decrypt the data stored in the container without a passphrase. This means that if the volume key is compromised, the whole device has to be erased to prevent further access. Use this option carefully.</p>
<p><b>&lt;options&gt;</b> can be [--dump-volume-key, --volume-key-file, --key-file, --keyfile-offset, --keyfile-size, --timeout].</p> <h2>OPTIONS</h2>
<p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--dump-volume-key</b>, --dump-master-key (OBSOLETE alias)</p>
<p>Print the volume key in the displayed information. Use with care, as the volume key can be used to bypass the passphrases, see also option --volume-key-file.</p>
<p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--key-file</b>, <b>-d</b> <i>file</i></p>
<p>Read the passphrase from the file.</p><p>If the name given is &quot;-&quot;, then the passphrase will be read from stdin. In this case, reading will not stop at newline characters.</p>
<p>See section <i>NOTES ON PASSPHRASE PROCESSING</i> in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more information.</p> <p><b>--keyfile-offset</b> <i>value</i></p>
<p>Skip <i>value</i> bytes at the beginning of the key file.</p>
<p><b>--keyfile-size</b>, <b>-l</b> <i>value</i></p>
<p>Read a maximum of <i>value</i> bytes from the key file. The default is to read the whole file up to the compiled-in maximum that can be queried with --help. Supplying more data than the compiled-in maximum aborts the operation.</p><p>This option is useful to cut trailing newlines, for example. If --keyfile-offset is also given, the size count starts after the offset.</p> <p><b>--timeout</b>, <b>-t</b> <i>seconds</i></p>
<p>The number of seconds to wait before a timeout on passphrase input via terminal. It is relevant every time a passphrase is asked. It has no effect if used in conjunction with --key-file.</p><p>This option is useful when the system should not stall if the user does not input a passphrase, e.g., during boot. The default is a value of 0 seconds, which means to wait forever.</p> <p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p>
<p><b>--volume-key-file</b> <i>file</i>, --master-key-file file (OBSOLETE alias)</p>
<p>Use a volume key stored in a file.</p><p>The volume key is stored in a file instead of being printed out to standard output.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
