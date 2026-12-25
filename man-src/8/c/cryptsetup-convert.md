---
title: "cryptsetup-convert(8)"
name: "cryptsetup-convert"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-convert/"
description: "cryptsetup-convert – converts the device between LUKS1 and LUKS2 format"
---

<p>cryptsetup-convert – converts the device between LUKS1 and LUKS2 format</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup convert --type &lt;format&gt;
    [&lt;options&gt;] &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Converts the device between LUKS1 and LUKS2 format (if possible). The conversion will not be performed if there is an additional LUKS2 feature or LUKS1 has an unsupported header size.</p>
<p>For conversion from LUKS2 to LUKS1, all active keyslots must use the PBKDF2 key-derivation function. The PBKDF2 and anti-forensic filter (AF) hash must be the same as the hash used in the digest. All keyslot numbers must be lower than 8 (LUKS1 maximum slot number). There must be at least one active keyslot and no unbound or reencryption keyslots.</p>
<p>Conversion (both directions) must be performed on an inactive device. There must not be an active dm-crypt mapping established for the LUKS header requested for conversion.</p>
<p>The <b>--type</b> option is mandatory with the following accepted values: <i>luks1</i> or <i>luks2</i>.</p>
<p><b>WARNING:</b> The <i>convert</i> action can destroy the LUKS header in the case of a crash during conversion or if a media error occurs. Always create a header backup before performing this operation!</p>
<p><b>&lt;options&gt;</b> can be [--header, --type, --disable-locks].</p> <h2>OPTIONS</h2>
<p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--disable-locks</b></p>
<p>Disable lock protection for metadata on disk. This option is valid only for LUKS2 and is ignored for other formats.</p><p><b>WARNING:</b> Do not use this option unless you run cryptsetup in a restricted environment where locking is impossible to perform (where /run directory cannot be used).</p> <p><b>--header</b> <i>&lt;device or file storing the LUKS header&gt;</i></p>
<p>Use a detached (separated) metadata device or file where the LUKS header is stored. This option allows one to store the ciphertext and LUKS header on different devices.</p><p>For commands that change the LUKS header (e.g., <i>luksAddKey</i>), specify the device or file with the LUKS header directly as the LUKS device.</p> <p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--type</b> <i>type</i></p>
<p>Specifies required device type, for more info, read the <i>BASIC ACTIONS</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8).</p>
<p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
