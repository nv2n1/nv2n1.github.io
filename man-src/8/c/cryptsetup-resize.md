---
title: "cryptsetup-resize(8)"
name: "cryptsetup-resize"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-resize/"
description: "cryptsetup-resize – resize an active mapping"
---

<p>cryptsetup-resize – resize an active mapping</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup resize [&lt;options&gt;]
    &lt;name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Resizes an active mapping &lt;name&gt;.</p>
<p>If --size (in 512-byte sectors) or --device-size is not specified, the size is computed from the underlying device. For LUKS, it is the size of the underlying device without the area reserved for the LUKS header (see data payload offset in the <b>luksDump</b> command). For a plain crypt device, the whole device size is used.</p>
<p>Note that this does not change the raw device geometry; it just changes how many sectors of the raw device are represented in the mapped device.</p>
<p>If cryptsetup detected a volume key for the active device loaded in the kernel keyring service, the resize action would first try to retrieve the key using a token. Only if it failed, it’d ask for a passphrase to unlock a keyslot (LUKS) or to derive a volume key again (plain mode). The kernel keyring is used by default for LUKS2 devices.</p>
<p><b>&lt;options&gt;</b> can be [--size, --device-size, --token-id, --token-only, --token-type, --key-slot, --key-file, --keyfile-size, --keyfile-offset, --timeout, --disable-external-tokens, --disable-locks, --disable-keyring, --volume-key-keyring, --verify-passphrase, --timeout, --external-tokens-path].</p> <h2>OPTIONS</h2>
<p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--device-size</b> <i>size[units]</i></p>
<p>Sets the new size of the device. If unset, the real device size is used.</p><p>If no unit suffix is specified, the size is in bytes.</p>
<p>Unit suffix can be S for 512 byte sectors, K/M/G/T (or KiB, MiB, GiB, TiB) for units with 1024 base or KB/MB/GB/TB for 1000 base (SI scale).</p> <p><b>--disable-external-tokens</b></p>
<p>Disable loading of plugins for external LUKS2 tokens.</p>
<p><b>--disable-keyring</b></p>
<p>Do not load the volume key in the kernel keyring; store it directly in the dm-crypt target instead. This option is supported only for the LUKS2 type.</p>
<p><b>--disable-locks</b></p>
<p>Disable lock protection for metadata on disk. This option is valid only for LUKS2 and is ignored for other formats.</p><p><b>WARNING:</b> Do not use this option unless you run cryptsetup in a restricted environment where locking is impossible to perform (where /run directory cannot be used).</p> <p><b>--external-tokens-path</b> <i>&lt;absolute path&gt;</i></p>
<p>Override the system directory path where cryptsetup searches for external token handlers (or token plugins). It must be an absolute path (starting with '/' character).</p>
<p><b>--header</b> <i>&lt;device or file storing the LUKS header&gt;</i></p>
<p>Use a detached (separated) metadata device or file where the LUKS header is stored. This option allows one to store the ciphertext and LUKS header on different devices.</p><p>For commands that change the LUKS header (e.g., <i>luksAddKey</i>), specify the device or file with the LUKS header directly as the LUKS device.</p> <p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--key-description</b> <i>text</i></p>
<p>Set the key description in the keyring that will be used for passphrase retrieval.</p>
<p><b>--key-file</b>, <b>-d</b> <i>file</i></p>
<p>Read the passphrase from the file.</p><p>If the name given is &quot;-&quot;, then the passphrase will be read from stdin. In this case, reading will not stop at newline characters.</p>
<p>See section <i>NOTES ON PASSPHRASE PROCESSING</i> in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more information.</p> <p><b>--keyfile-offset</b> <i>value</i></p>
<p>Skip <i>value</i> bytes at the beginning of the key file.</p>
<p><b>--keyfile-size</b>, <b>-l</b> <i>value</i></p>
<p>Read a maximum of <i>value</i> bytes from the key file. The default is to read the whole file up to the compiled-in maximum that can be queried with --help. Supplying more data than the compiled-in maximum aborts the operation.</p><p>This option is useful to cut trailing newlines, for example. If --keyfile-offset is also given, the size count starts after the offset.</p> <p><b>--key-slot</b>, <b>-S</b> <i>&lt;0-N&gt;</i></p>
<p>For LUKS operations that add key material, this option allows you to specify which keyslot is selected for the new key.</p><p>The maximum number of keyslots depends on the LUKS version. LUKS1 can have up to 8 keyslots. LUKS2 can have up to 32 keyslots based on keyslot area size and key size, but a valid keyslot ID can always be between 0 and 31 for LUKS2.</p> <p><b>--size</b>, <b>-b</b> <i>&lt;number of 512 byte sectors&gt;</i></p>
<p>Set the size of the device in sectors of 512 bytes.</p>
<p><b>--timeout</b>, <b>-t</b> <i>seconds</i></p>
<p>The number of seconds to wait before a timeout on passphrase input via terminal. It is relevant every time a passphrase is asked. It has no effect if used in conjunction with --key-file.</p><p>This option is useful when the system should not stall if the user does not input a passphrase, e.g., during boot. The default is a value of 0 seconds, which means to wait forever.</p> <p><b>--token-id</b></p>
<p>Specify what token to use and allow the token PIN prompt to take precedence over the interactive keyslot passphrase prompt. If omitted, all available tokens (not protected by PIN) will be checked before proceeding further with the passphrase prompt.</p>
<p><b>--token-only</b></p>
<p>Do not proceed further with the action if the token-based keyslot unlock failed. Without the option, the action asks for a passphrase to proceed further.</p><p>It allows LUKS2 tokens protected by PIN to take precedence over the interactive keyslot passphrase prompt.</p> <p><b>--token-type</b> <i>type</i></p>
<p>Restrict tokens eligible for operation to a specific token <i>type</i>. Mostly useful when no --token-id is specified.</p><p>It allows LUKS2 <i>type</i> tokens protected by PIN to take precedence over the interactive keyslot passphrase prompt.</p> <p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--verify-passphrase</b>, <b>-y</b></p>
<p>When interactively asking for a passphrase, ask for it twice and complain if both inputs do not match. Ignored on input from file or stdin.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p>
<p><b>--volume-key-keyring</b> <i>&lt;key description&gt;</i></p>
<p>Use a volume key stored in a keyring. This allows one to open <i>luks</i> and <i>plain</i> device types without giving a passphrase.</p><p>For LUKS, the key and associated type have to be readable from userspace so that the volume key digest may be verified before activation. For devices in reencryption, the option may be used twice to specify both old and new volume keys.</p>
<p>For PLAIN type, the user must ensure that the key in the keyring is unchanged since activation. Otherwise, reloading the key can cause data corruption after an unexpected key change.</p>
<p>The <i>&lt;key description&gt;</i> uses keyctl-compatible syntax. This can either be a numeric key ID or a string name in the format <i>%&lt;key type&gt;:&lt;key name&gt;</i>. See also the <b>KEY IDENTIFIERS</b> section of <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1). When no <i>%&lt;key type&gt;:</i> prefix is specified, we assume the key type is <i>user</i> (default type).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
