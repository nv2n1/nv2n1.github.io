---
title: "cryptsetup-refresh(8)"
name: "cryptsetup-refresh"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-refresh/"
description: "cryptsetup-refresh – refresh parameters of an active mapping"
---

<p>cryptsetup-refresh – refresh parameters of an active mapping</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup refresh [&lt;options&gt;]
    &lt;name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Refreshes parameters of active mapping &lt;name&gt;.</p>
<p>Update parameters of active device &lt;name&gt; without the need to deactivate the device (and unmount the filesystem). Currently, it supports parameter refresh on the following devices: LUKS1, LUKS2 (including authenticated encryption), plain crypt and loop-AES.</p>
<p>Mandatory parameters are identical to those of an open action for the respective device type.</p>
<p>You may change the following parameters on all devices --perf-same_cpu_crypt, --perf-submit_from_crypt_cpus, --perf-no_read_workqueue, --perf-no_write_workqueue and --allow-discards.</p>
<p>Refreshing the device without any optional parameter will refresh the device with the default setting (respective to device type).</p>
<p><b>LUKS2 only:</b></p>
<p>The --integrity-no-journal parameter affects only LUKS2 devices with the underlying dm-integrity device.</p>
<p>Adding option --persistent stores any combination of device parameters above in LUKS2 metadata (only after successful refresh operation).</p>
<p>The --disable-keyring parameter refreshes a device with the volume key passed in the dm-crypt driver.</p>
<p><b>&lt;options&gt;</b> can be [--allow-discards, --perf-same_cpu_crypt, --perf-submit_from_crypt_cpus, --perf-no_read_workqueue, --perf-no_write_workqueue, --header, --disable-keyring, --disable-locks, --persistent, --integrity-no-journal].</p> <h2>OPTIONS</h2>
<p><b>--allow-discards</b></p>
<p>Allow the use of discard (TRIM) requests for the device. This is also not supported for LUKS2 devices with data integrity protection.</p><p><b>WARNING:</b> This command can have a negative security impact because it can make filesystem-level operations visible on the physical device. For example, information leaking filesystem type, used space, etc., may be extractable from the physical device if the discarded blocks can be located later. If in doubt, do not use it.</p>
<p>A kernel version of 3.1 or later is needed. For earlier kernels, this option is ignored.</p> <p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--disable-keyring</b></p>
<p>Do not load the volume key in the kernel keyring; store it directly in the dm-crypt target instead. This option is supported only for the LUKS2 type.</p>
<p><b>--disable-locks</b></p>
<p>Disable lock protection for metadata on disk. This option is valid only for LUKS2 and is ignored for other formats.</p><p><b>WARNING:</b> Do not use this option unless you run cryptsetup in a restricted environment where locking is impossible to perform (where /run directory cannot be used).</p> <p><b>--header</b> <i>&lt;device or file storing the LUKS header&gt;</i></p>
<p>Use a detached (separated) metadata device or file where the LUKS header is stored. This option allows one to store the ciphertext and LUKS header on different devices.</p><p>For commands that change the LUKS header (e.g., <i>luksAddKey</i>), specify the device or file with the LUKS header directly as the LUKS device.</p> <p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--integrity-no-journal</b></p>
<p>Activate device with integrity protection without using data journal (direct write of data and integrity tags). Note that without a journal, a power failure can cause non-atomic writes and data corruption. Use only if journaling is performed on a different storage layer.</p>
<p><b>--perf-high_priority</b></p>
<p>Set dm-crypt workqueues and the writer thread to high priority. This improves throughput and latency of dm-crypt while degrading the general responsiveness of the system.</p><p>This option is available only for low-level dm-crypt performance tuning, use only if you need a change to the default dm-crypt behaviour. Needs kernel 6.10 or later.</p> <p><b>--perf-no_read_workqueue</b>, <b>--perf-no_write_workqueue</b></p>
<p>Bypass dm-crypt internal workqueue and process read or write requests synchronously.</p><p>These options are available only for low-level dm-crypt performance tuning, use only if you need a change to the default dm-crypt behaviour. Needs kernel 5.9 or later.</p> <p><b>--perf-same_cpu_crypt</b></p>
<p>Perform encryption using the same CPU on which that IO was submitted. The default is to use an unbound workqueue so that encryption work is automatically balanced between available CPUs.</p><p>This option is available only for low-level dm-crypt performance tuning, use only if you need a change to the default dm-crypt behaviour.</p> <p><b>--perf-submit_from_crypt_cpus</b></p>
<p>Disable offloading writes to a separate thread after encryption. There are some situations where offloading write bios from the encryption threads to a single thread degrades performance significantly. The default is to offload write bios to the same thread.</p><p>This option is available only for low-level dm-crypt performance tuning, use only if you need a change to the default dm-crypt behaviour.</p> <p><b>--persistent</b></p>
<p>If used with LUKS2 devices and activation commands like <i>open</i> or <i>refresh</i>, the specified activation flags are persistently written into metadata and used next time automatically, even for normal activation. (No need to use cryptab or other system configuration files.)</p><p>If you need to remove a persistent flag, use --persistent without the flag you want to remove (e.g., to disable the persistently stored discard flag, use --persistent without --allow-discards).</p>
<p>Only --allow-discards, --perf-same_cpu_crypt, --perf-submit_from_crypt_cpus, --perf-no_read_workqueue, --perf-no_write_workqueue and --integrity-no-journal can be stored persistently.</p> <p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
