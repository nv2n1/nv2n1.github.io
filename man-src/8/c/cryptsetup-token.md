---
title: "cryptsetup-token(8)"
name: "cryptsetup-token"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-token/"
description: "cryptsetup-token – manage LUKS2 tokens"
---

<p>cryptsetup-token – manage LUKS2 tokens</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup token
    &lt;add|remove|import|export|unassign&gt; [&lt;options&gt;]
    &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Action <i>add</i> creates a new keyring token to enable auto-activation of the device. For the auto-activation, the passphrase must be stored in the keyring with the specified description. Usually, the passphrase should be stored in the <i>user</i> or <i>user-session</i> keyring. The <i>token</i> command is supported only for LUKS2.</p>
<p>For adding a new keyring token, the option --key-description is mandatory. Also, a new token is assigned to the keyslot specified with --key-slot option or to all active keyslots if the --key-slot option is omitted.</p>
<p>To remove an existing token, specify the token ID that should be removed with --token-id option.</p>
<p><b>WARNING:</b> The action <i>token remove</i> removes any token type, not just <i>keyring</i> type from token slot specified by --token-id option.</p>
<p>Action <i>import</i> can store an arbitrary valid JSON data in the LUKS2 token. It may be passed via standard input or a file passed in --json-file option. If you specify --key-slot, a successfully imported token is also assigned to the keyslot.</p>
<p>Action <i>export</i> writes requested token JSON to a file passed with --json-file or to standard output.</p>
<p>Action <i>unassign</i> removes token binding to specified keyslot. Both token and keyslot must be specified by --token-id and --key-slot parameters.</p>
<p>If --token-id is used with action <i>add</i> or action <i>import</i> and a token with that ID already exists, option --token-replace can replace the existing token.</p>
<p><b>&lt;options&gt;</b> can be [--header, --token-id, --key-slot, --key-description, --disable-external-tokens, --disable-locks, --disable-keyring, --json-file, --token-replace, --unbound, --external tokens-path].</p> <h2>OPTIONS</h2>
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
<p><b>--json-file</b></p>
<p>Read the token JSON from a file or write the token to it. Option --json-file=- reads JSON from standard input or writes it to standard output, respectively.</p>
<p><b>--key-description</b> <i>text</i></p>
<p>Set the key description in the keyring that will be used for passphrase retrieval.</p>
<p><b>--key-slot</b>, <b>-S</b> <i>&lt;0-N&gt;</i></p>
<p>For LUKS operations that add key material, this option allows you to specify which keyslot is selected for the new key.</p><p>The maximum number of keyslots depends on the LUKS version. LUKS1 can have up to 8 keyslots. LUKS2 can have up to 32 keyslots based on keyslot area size and key size, but a valid keyslot ID can always be between 0 and 31 for LUKS2.</p> <p><b>--token-id</b></p>
<p>Specify the token number. If omitted, the first unused token id is used when adding or importing a new token.</p>
<p><b>--token-replace</b></p>
<p>Replace an existing token when adding or importing a token with the --token-id option.</p>
<p><b>--unbound</b></p>
<p>Creates a new LUKS2 keyring token assigned to no keyslot. Usable only with the <i>add</i> action.</p>
<p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
