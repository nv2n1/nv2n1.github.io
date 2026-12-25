---
title: "cryptsetup-repair(8)"
name: "cryptsetup-repair"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-repair/"
description: "cryptsetup-repair – repair the device metadata"
---

<p>cryptsetup-repair – repair the device metadata</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup repair [&lt;options&gt;]
    &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Tries to repair the device metadata if possible. Currently supported only for LUKS device type.</p>
<p>This command is useful for fixing some known benign LUKS metadata header corruptions. Only basic corruptions of unused keyslot are fixable. This command will only change the LUKS header, not any keyslot data. You may enforce LUKS version by adding --type option.</p>
<p>It also repairs (upgrades) LUKS2 reencryption metadata by adding a metadata digest that protects it against malicious changes.</p>
<p>If LUKS2 reencryption was interrupted while writing the reencryption segment, the repair command can perform reencryption recovery so that reencryption can continue later. Repairing reencryption requires verification of the reencryption keyslot, so a passphrase or keyfile is needed.</p>
<p><b>WARNING:</b> Always create a binary backup of the original header before calling this command.</p> <h3>LUKS keyslots corruption detection</h3>
<p>The repair command also checks for detectable corruption of keyslot content. Corruption of a keyslot results in a situation where a known password is no longer accepted. It can happen due to storage media failure or overwriting the keyslot area with other data. Only certain corruptions, usually only a low-entropy area (like zeroed blocks), can be detected.</p>
<p>The detection prints only warnings. It does not modify keyslots. It can also print more specific offsets on the device for detailed manual inspection.</p>
<p>Please note that the warning can be a false positive (no real corruption happened). Conversely, if the keyslot is corrupted, no recovery is possible. You have to use the LUKS header backup.</p>
<p><b>&lt;options&gt;</b> can be [--timeout, --verify-passphrase, --disable-locks, --type, --header, --key-file, --keyfile-size, --keyfile-offset, --key-slot].</p> <h2>OPTIONS</h2>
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
<p>Read a maximum of <i>value</i> bytes from the key file. The default is to read the whole file up to the compiled-in maximum that can be queried with --help. Supplying more data than the compiled-in maximum aborts the operation.</p><p>This option is useful to cut trailing newlines, for example. If --keyfile-offset is also given, the size count starts after the offset.</p> <p><b>--key-slot</b>, <b>-S</b> <i>&lt;0-N&gt;</i></p>
<p>For LUKS operations that add key material, this option allows you to specify which keyslot is selected for the new key.</p><p>The maximum number of keyslots depends on the LUKS version. LUKS1 can have up to 8 keyslots. LUKS2 can have up to 32 keyslots based on keyslot area size and key size, but a valid keyslot ID can always be between 0 and 31 for LUKS2.</p> <p><b>--timeout</b>, <b>-t</b> <i>seconds</i></p>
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
