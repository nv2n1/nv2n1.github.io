---
title: "cryptsetup-benchmark(8)"
name: "cryptsetup-benchmark"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cryptsetup-benchmark/"
description: "cryptsetup-benchmark – benchmarks ciphers and KDF"
---

<p>cryptsetup-benchmark – benchmarks ciphers and KDF</p> <h2>SYNOPSIS</h2>
<pre><code>cryptsetup benchmark
  [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Benchmarks, ciphers and KDF (key derivation function). Without parameters, it tries to measure a few common configurations.</p>
<p>To benchmark other ciphers or modes, specify --cipher and --key-size options.</p>
<p>To benchmark PBKDF you need to specify --pbkdf or --hash with optional cost parameters --iter-time, --pbkdf-memory or --pbkdf-parallel.</p>
<p>This benchmark uses memory only and is only informative. You cannot directly predict real storage encryption speed from it.</p>
<p>For testing block ciphers, this benchmark requires the kernel userspace crypto API to be available. If you are configuring the kernel yourself, enable &quot;User-space interface for symmetric key cipher algorithms&quot; in &quot;Cryptographic API&quot; section (CRYPTO_USER_API_SKCIPHER .config option).</p>
<p><b>&lt;options&gt;</b> can be [--cipher, --key-size, --hash, --pbkdf, --iter-time, --pbkdf-memory, --pbkdf-parallel].</p> <h2>OPTIONS</h2>
<p><b>--batch-mode</b>, <b>-q</b></p>
<p>Suppresses all confirmation questions. Use with care!</p><p>If the --verify-passphrase option is not specified, this option also switches off the passphrase verification.</p> <p><b>--cipher</b>, <b>-c</b> <i>&lt;cipher-spec&gt;</i></p>
<p>Set the cipher specification string.</p>
<p><b>--debug</b> or <b>--debug-json</b></p>
<p>Run in debug mode with full diagnostic logs. Debug output lines are always prefixed by <b>#</b>.</p><p>If --debug-json is used, additional LUKS2 JSON data structures are printed.</p> <p><b>--hash</b>, <b>-h</b> <i>&lt;hash-spec&gt;</i></p>
<p>The specified hash is used for PBKDF2 and the AF splitter.</p>
<p><b>--help</b>, <b>-?</b></p>
<p>Show help text and default parameters.</p>
<p><b>--iter-time</b>, <b>-i</b> <i>&lt;number of milliseconds&gt;</i></p>
<p>The number of milliseconds to spend with PBKDF passphrase processing. Specifying 0 as a parameter selects the compiled-in default.</p>
<p><b>--key-size</b>, <b>-s</b> <i>bits</i></p>
<p>Sets key size in <i>bits</i>. The argument has to be a multiple of 8. The possible key sizes are limited by the cipher and mode used.</p><p>See /proc/crypto for more information. Note that the key size in /proc/crypto is stated in bytes.</p>
<p>This option can be used for <i>open --type plain</i> or <i>luksFormat</i>. All other LUKS actions will use the key size specified in the LUKS header. Use <i>cryptsetup --help</i> to show the compiled-in defaults.</p> <p><b>--pbkdf</b> <i>&lt;PBKDF spec&gt;</i></p>
<p>Set Password-Based Key Derivation Function (PBKDF) algorithm for LUKS keyslot. The PBKDF can be: <i>pbkdf2</i> (for PBKDF2 according to RFC2898), <i>argon2i</i> for Argon2i or <i>argon2id</i> for Argon2id (see <i>Argon2</i> &lt;https://www.cryptolux.org/index.php/Argon2&gt; for more info).</p><p>For LUKS1, only PBKDF2 is accepted (no need to use this option). The default PBKDF for LUKS2 is set during compilation time and is available in the <i>cryptsetup --help</i> output.</p>
<p>A PBKDF is used for increasing the dictionary and brute-force attack cost for keyslot passwords. The parameters can be time, memory and parallel cost.</p>
<p>For PBKDF2, only the time cost (number of iterations) applies. For Argon2i/id, there is also memory cost (memory required during the process of key derivation) and parallel cost (number of threads that run in parallel during the key derivation.</p>
<p>Note that increasing memory cost also increases time, so the final parameter values are measured by a benchmark. The benchmark tries to find iteration time (--iter-time) with required memory cost --pbkdf-memory. If it is not possible, the memory cost is decreased as well. The parallel cost --pbkdf-parallel is constant and is checked against available CPU cores.</p>
<p>You can see all PBKDF parameters for a particular LUKS2 keyslot with the <b>cryptsetup-luksDump</b>(8) command.</p>
<p>If you do not want to use benchmark and want to specify all parameters directly, use --pbkdf-force-iterations with --pbkdf-memory and --pbkdf-parallel. This will override the values without benchmarking. Note it can cause extremely long unlocking time or cause out-of-memory conditions with unconditional process termination. Use only in specific cases, for example, if you know that the formatted device will be used on some small embedded system.</p>
<p><b>MINIMAL AND MAXIMAL PBKDF COSTS:</b> For <b>PBKDF2</b>, the minimum iteration count is 1000 and the maximum is 4294967295 (maximum for 32-bit unsigned integer). Memory and parallel costs are not supported for PBKDF2. For <b>Argon2i</b> and <b>Argon2id</b>, the minimum iteration count (CPU cost) is 4, and the maximum is 4294967295 (maximum for a 32-bit unsigned integer). Minimum memory cost is 32 KiB and maximum is 4 GiB. If the memory cost parameter is benchmarked (not specified by a parameter), it is always in the range from 64 MiB to 1 GiB. Memory cost above 1GiB (up to the 4GiB maximum) can be setup only by the --pbkdf-memory parameter. The parallel cost minimum is 1 and maximum 4 (if enough CPU cores are available, otherwise it is decreased by the available CPU cores).</p>
<p><b>WARNING:</b> Increasing PBKDF computational costs above the mentioned limits provides negligible additional security improvement. While elevated costs significantly increase brute-force overhead, they offer negligible protection against dictionary attacks. The marginal cost increase for processing an entire dictionary remains fundamentally insufficient.</p>
<p>The hardcoded PBKDF limits represent engineered trade-offs between cryptographic security and operational usability. LUKS maintains portability and must be used within a reasonable time on resource-constrained systems.</p>
<p>Cryptsetup deliberately restricts maximum memory cost (4 GiB) and parallel cost (4) parameters due to architectural limitations (like embedded and legacy systems).</p>
<p>PBKDF memory cost mandates actual physical RAM allocation with intensive write operations that must remain in physical RAM. Any swap usage results in unacceptable performance degradation. Memory management often overcommits allocations beyond available physical memory, expecting most allocated memory to remain unused. In such situations, as PBKDF always uses all allocated memory, it frequently causes out-of-memory failures that abort cryptsetup operations.</p> <p><b>--pbkdf-memory</b> <i>number</i></p>
<p>Set the memory cost for PBKDF (for Argon2i/id, the number represents kilobytes). Note that it is the maximal value; PBKDF benchmark or available physical memory can decrease it. This option is not available for PBKDF2.</p>
<p><b>--pbkdf-parallel</b> <i>number</i></p>
<p>Set the parallel cost for PBKDF (number of threads, up to 4). Note that it is the maximal value; it is decreased automatically if the CPU online count is lower. This option is not available for PBKDF2.</p>
<p><b>--usage</b></p>
<p>Show short option help.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show the program version.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at <i>cryptsetup mailing list</i> &lt;cryptsetup@lists.linux.dev&gt; or in <i>Issues project section</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/-/issues/new&gt;.</p>
<p>Please attach the output of the failed command with --debug option added.</p> <h2>SEE ALSO</h2>
<p><i>Cryptsetup FAQ</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/wikis/FrequentlyAskedQuestions&gt;</p>
<p><b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/8-integritysetup/">integritysetup</a></b>(8) and <b><a href="/docs/linux/man/8-veritysetup/">veritysetup</a></b>(8)</p> <h2>CRYPTSETUP</h2>
<p>Part of <i>cryptsetup project</i> &lt;https://gitlab.com/cryptsetup/cryptsetup/&gt;.</p>
