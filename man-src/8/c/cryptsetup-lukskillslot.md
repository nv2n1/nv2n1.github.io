---
title: "cryptsetup-luksKillSlot(8)"
name: "cryptsetup-lukskillslot"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-lukskillslot/"
description: "cryptsetup-luksKillSlot – wipe a keyslot from the LUKS device"
---

<p>cryptsetup-luksKillSlot – wipe a keyslot from the LUKS device</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup luksKillSlot [&lt;options&gt;]
    &lt;device&gt; &lt;number&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Wipe the keyslot with the number from the LUKS device.</p>
<p>Except running in batch-mode (-q), a remaining passphrase must be supplied, either interactively or via --key-file. This command can remove the last remaining keyslot, but requires an interactive confirmation when doing so. Removing the last passphrase makes a LUKS container permanently inaccessible.</p>
<p>If you read the passphrase from stdin (without further argument or with '-' as an argument to --key-file), batch-mode (-q) will be implicitly switched on and no warning will be given when you remove the last remaining passphrase from a LUKS container. Removing the last passphrase makes the LUKS container permanently inaccessible.</p>
<p>If no passphrase is provided (on stdin or through --key-file argument) and batch-mode (-q) is active, the keyslot is removed without any other warning.</p>
<p>This operation removes only the key in a particular keyslot; it does not wipe any encrypted data.</p>
<p><b>&lt;options&gt;</b> can be [--key-file, --keyfile-offset, --keyfile-size, --header, --disable-locks, --type, --verify-passphrase, --timeout].</p> <h2>OPTIONS</h2>
<p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--disable-locks</b></p>
<p>Disable lock protection for metadata on disk. This option is valid only for LUKS2 and is ignored for other formats.</p><p><b>WARNING:</b> Do not use this option unless you run cryptsetup in a restricted environment where locking is impossible to perform (where /run directory cannot be used).</p> <p><b>--header</b> <i>&lt;device or file storing the LUKS header&gt;</i></p>
<p>Use a detached (separated) metadata device or file where the LUKS header is stored. This option allows one to store the ciphertext and LUKS header on different devices.</p><p>For commands that change the LUKS header (e.g., <i>luksAddKey</i>), specify the device or file with the LUKS header directly as the LUKS device.</p> <p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--key-file</b>, <b>-d</b> <i>file</i></p>
<p>Read the passphrase from the file.</p><p>If the name given is &quot;-&quot;, then the passphrase will be read from stdin. In this case, reading will not stop at newline characters.</p>
<p>See section <i>NOTES ON PASSPHRASE PROCESSING</i> in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more information.</p> <p><b>--keyfile-offset</b> <i>value</i></p>
<p>Skip <i>value</i> bytes at the beginning of the key file.</p>
<p><b>--keyfile-size</b>, <b>-l</b> <i>value</i></p>
<p>Read a maximum of <i>value</i> bytes from the key file. The default is to read the whole file up to the compiled-in maximum that can be queried with --help. Supplying more data than the compiled-in maximum aborts the operation.</p><p>This option is useful to cut trailing newlines, for example. If --keyfile-offset is also given, the size count starts after the offset.</p> <p><b>--timeout</b>, <b>-t</b> <i>seconds</i></p>
<p>The number of seconds to wait before a timeout on passphrase input via terminal. It is relevant every time a passphrase is asked. It has no effect if used in conjunction with --key-file.</p><p>This option is useful when the system should not stall if the user does not input a passphrase, e.g., during boot. The default is a value of 0 seconds, which means to wait forever.</p> <p><b>--type</b> <i>type</i></p>
<p>Specifies required device type, for more info, read the <i>BASIC ACTIONS</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8).</p>
<p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--verify-passphrase</b>, <b>-y</b></p>
<p>When interactively asking for a passphrase, ask for it twice and complain if both inputs do not match. Ignored on input from file or stdin.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
