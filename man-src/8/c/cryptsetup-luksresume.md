---
title: "cryptsetup-luksResume(8)"
name: "cryptsetup-luksresume"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-luksresume/"
description: "cryptsetup-luksResume – resume a suspended device and reinstate the key"
---

<p>cryptsetup-luksResume – resume a suspended device and reinstate the key</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup luksResume [&lt;options&gt;]
    &lt;name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Resumes a suspended device and reinstates the encryption key. Prompts interactively for a passphrase if no token is usable (LUKS2 only) or --key-file is not given.</p>
<p><b>&lt;options&gt;</b> can be [--key-file, --keyfile-size, --keyfile-offset, --key-slot, --header, --disable-keyring, --disable-locks, --token-id, --token-only, --token-type, --disable-external-tokens, --type, --tries, --timeout, --verify-passphrase, --volume-key-keyring, --link-vk-to-keyring, --external-tokens-path].</p> <h2>OPTIONS</h2>
<p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--disable-external-tokens</b></p>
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
<p>For LUKS operations that add key material, this option allows you to specify which keyslot is selected for the new key.</p><p>The maximum number of keyslots depends on the LUKS version. LUKS1 can have up to 8 keyslots. LUKS2 can have up to 32 keyslots based on keyslot area size and key size, but a valid keyslot ID can always be between 0 and 31 for LUKS2.</p> <p><b>--link-vk-to-keyring</b> <i>&lt;keyring description&gt;::&lt;key description&gt;</i></p>
<p>Link the volume key in a keyring with the specified key name. The volume key is linked only if the requested action is successfully finished (with --test-passphrase, the verified volume key is linked in a keyring without taking further action).</p><p>The <i>&lt;keyring description&gt;</i> string has to contain the existing kernel keyring description. The keyring name may be optionally prefixed with &quot;%:&quot; or &quot;%keyring:&quot; type descriptions. Or, the keyring may also be specified directly by numeric key id. Also, special keyring notations starting with &quot;@&quot; may be used to select existing predefined kernel keyrings.</p>
<p>The string &quot;::&quot; is a delimiter used to separate the keyring description and key description.</p>
<p><i>&lt;key description&gt;</i> part describes key type and key name of volume key linked in the keyring described in <i>&lt;keyring description&gt;</i>. The type may be specified by adding a &quot;%&lt;type_name&gt;:&quot; prefix in front of the key name. If the type is missing, the default <i>user</i> type is applied. If the key of the same name and type already exists (already linked in the keyring), it will get replaced in the process.</p>
<p>See also the <b>KEY IDENTIFIERS</b> section of <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1).</p> <p><b>--timeout</b>, <b>-t</b> <i>seconds</i></p>
<p>The number of seconds to wait before a timeout on passphrase input via terminal. It is relevant every time a passphrase is asked. It has no effect if used in conjunction with --key-file.</p><p>This option is useful when the system should not stall if the user does not input a passphrase, e.g., during boot. The default is a value of 0 seconds, which means to wait forever.</p> <p><b>--token-id</b></p>
<p>Specify what token to use and allow the token PIN prompt to take precedence over the interactive keyslot passphrase prompt. If omitted, all available tokens (not protected by PIN) will be checked before proceeding further with the passphrase prompt.</p>
<p><b>--token-only</b></p>
<p>Do not proceed further with the action if the token-based keyslot unlock failed. Without the option, the action asks for a passphrase to proceed further.</p><p>It allows LUKS2 tokens protected by PIN to take precedence over the interactive keyslot passphrase prompt.</p> <p><b>--token-type</b> <i>type</i></p>
<p>Restrict tokens eligible for operation to a specific token <i>type</i>. Mostly useful when no --token-id is specified.</p><p>It allows LUKS2 <i>type</i> tokens protected by PIN to take precedence over the interactive keyslot passphrase prompt.</p> <p><b>--tries</b>, <b>-T</b></p>
<p>How often the input of the passphrase shall be retried. The default is 3 tries.</p>
<p><b>--type</b> <i>type</i></p>
<p>Specifies required device type, for more info, read the <i>BASIC ACTIONS</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8).</p>
<p><b>--usage</b></p>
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
