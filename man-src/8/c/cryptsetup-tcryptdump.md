---
title: "cryptsetup-tcryptDump(8)"
name: "cryptsetup-tcryptdump"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-tcryptdump/"
description: "cryptsetup-tcryptDump – dump the header information of a TCRYPT (TrueCrypt or VeraCrypt compatible) device"
---

<p>cryptsetup-tcryptDump – dump the header information of a TCRYPT (TrueCrypt or VeraCrypt compatible) device</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup tcryptDump [&lt;options&gt;]
    &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Dump the header information of a TCRYPT (TrueCrypt or VeraCrypt compatible) device.</p>
<p>If the --dump-volume-key option is used, the TCRYPT device volume key is dumped instead of the TCRYPT header info. Beware that the volume key (or concatenated volume keys if a cipher chain is used) can be used to decrypt the data stored in the TCRYPT container without a passphrase. This means that if the volume key is compromised, the whole device has to be erased to prevent further access. Use this option carefully.</p>
<p>The --key-file option allows a combination of file content with the passphrase The --key-file option can be repeated. Note that using keyfiles differs from LUKS keyfile logic.</p>
<p><b>&lt;options&gt;</b> can be [--dump-volume-key, --key-file, --tcrypt-hidden, --tcrypt-system, --tcrypt-backup, --veracrypt (ignored), --disable-veracrypt, --veracrypt-pim, --veracrypt-query-pim, --cipher, --hash, --header, --verify-passphrase, --timeout].</p> <h2>OPTIONS</h2>
<p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--cipher</b>, <b>-c</b> <i>&lt;cipher-spec&gt;</i></p>
<p>Set the cipher specification string for the <i>plain</i> device type.</p><p>For the <i>tcrypt</i> device type, it restricts checked cipher chains when looking for the header.</p> <p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--disable-veracrypt</b></p>
<p>This option can be used to disable VeraCrypt compatible mode (only TrueCrypt devices are recognized). See the <i>TCRYPT</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more info.</p>
<p><b>--dump-volume-key</b>, --dump-master-key (OBSOLETE alias)</p>
<p>Print the volume key in the displayed information. Use with care, as the volume key can be used to bypass the passphrases, see also option --volume-key-file.</p>
<p><b>--hash</b>, <b>-h</b> <i>&lt;hash-spec&gt;</i></p>
<p>Specifies the passphrase hash. Applies to <i>plain</i> and <i>loopaes</i> device types only.</p><p>For the <i>tcrypt</i> device type, it restricts the checked PBKDF2 variants when looking for the header.</p> <p><b>--header</b> <i>&lt;device or file storing the LUKS header&gt;</i></p>
<p>Use a detached (separated) metadata device or file where the LUKS header is stored. This option allows one to store the ciphertext and LUKS header on different devices.</p><p>For commands that change the LUKS header (e.g., <i>luksAddKey</i>), specify the device or file with the LUKS header directly as the LUKS device.</p> <p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--key-file</b>, <b>-d</b> <i>file</i></p>
<p>Read the passphrase from the file.</p><p>If the name given is &quot;-&quot;, then the passphrase will be read from stdin. In this case, reading will not stop at newline characters.</p>
<p>See section <i>NOTES ON PASSPHRASE PROCESSING</i> in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more information.</p> <p><b>--tcrypt-backup</b>, <b>--tcrypt-hidden</b>, <b>--tcrypt-system</b></p>
<p>Specify which TrueCrypt on-disk header will be used to open the device. See the <i>TCRYPT</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more info.</p><p>Using a system-encrypted device with the --tcrypt-system option requires specific settings to work as expected.</p>
<p>TrueCrypt/VeraCrypt supports full system encryption (only a partition table is not encrypted) or system partition encryption (only a system partition is encrypted). The metadata header then contains the offset and size of the encrypted area. Cryptsetup needs to know the specific partition offset to calculate encryption parameters. To properly map a partition, you must specify a real partition device so cryptsetup can calculate this offset.</p>
<p>While you can use a full device as a parameter (/dev/sdb), always prefer to specify the partition you want to map (/dev/sdb1), as only the system partition mode can be detected this way.</p>
<p>For mapping images (stored in a file), you can use the additional --header option with the real partition device. If the --header is used (and it is different from the data image), cryptsetup expects that the data image contains a snapshot of the data partition only.</p>
<p>If --header is not used (or points to the same image), cryptsetup expects that the image contains a full disk (including the partition table). This can map a full encrypted area that is not directly mountable as a filesystem. Please prefer creating a loop device with partitions (<b>losetup -P</b>, see <b><a href="/docs/linux/man/8-losetup/">losetup</a></b>(8) man page) and use a real partition (/dev/loopXp1) as the device parameter.</p> <p><b>--timeout</b>, <b>-t</b> <i>seconds</i></p>
<p>The number of seconds to wait before a timeout on passphrase input via terminal. It is relevant every time a passphrase is asked. It has no effect if used in conjunction with --key-file.</p><p>This option is useful when the system should not stall if the user does not input a passphrase, e.g., during boot. The default is a value of 0 seconds, which means to wait forever.</p> <p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--veracrypt</b></p>
<p>This option is ignored as VeraCrypt compatible mode is supported by default.</p>
<p><b>--veracrypt-pim</b>, <b>--veracrypt-query-pim</b></p>
<p>Use a custom Personal Iteration Multiplier (PIM) for the VeraCrypt device. See the <i>TCRYPT</i> section in <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8) for more info.</p>
<p><b>--verify-passphrase</b>, <b>-y</b></p>
<p>When interactively asking for a passphrase, ask for it twice and complain if both inputs do not match. Ignored on input from file or stdin.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
