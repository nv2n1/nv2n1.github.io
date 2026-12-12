---
title: "bro(8)"
name: "bro"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bro/"
description: "bro – passive network traffic analyzer"
---

<p>bro &#8211; passive network traffic analyzer</p>
<h2>Synopsis</h2>
<p><code>bro</code> / [<i>options</i>] [<i>file</i> &#8230;]</p>
<h2>Description</h2>
<p>Bro is primarily a security monitor that inspects all traffic on a link in depth for signs of suspicious activity. More generally, however, Bro supports a wide range of traffic analysis tasks even outside of the security domain, including performance measurements and helping with trouble-shooting. </p>
<p> Bro comes with built-in functionality for a range of analysis and detection tasks, including detecting malware by interfacing to external registries, reporting vulnerable versions of software seen on the network, identifying popular web applications, detecting SSH brute-forcing, validating SSL certificate chains, among others.</p>
<h2>Options</h2>
<dl>
<dt><code>&lt;file&gt;</code></dt>
<dd>policy file, or read stdin</dd>
<dt><code>-a</code>, --parse-only</dt>
<dd>exit immediately after parsing scripts</dd>
<dt><code>-b</code>, --bare-mode</dt>
<dd>don&#8217;t load scripts from the base/ directory</dd>
<dt><code>-d</code>, --debug-policy</dt>
<dd>activate policy file debugging</dd>
<dt><code>-e</code>, --exec &lt;bro code&gt;</dt>
<dd>augment loaded policies by given code</dd>
<dt><code>-f</code>, --filter &lt;filter&gt;</dt>
<dd>tcpdump filter</dd>
<dt><code>-g</code>, --dump-config</dt>
<dd>dump current config into .state dir</dd>
<dt><code>-h</code>, --help|-?</dt>
<dd>command line help</dd>
<dt><code>-i</code>, --iface &lt;interface&gt;</dt>
<dd>read from given interface</dd>
<dt><code>-p</code>, --prefix &lt;prefix&gt;</dt>
<dd>add given prefix to policy file resolution</dd>
<dt><code>-r</code>, --readfile &lt;readfile&gt;</dt>
<dd>read from given tcpdump file</dd>
<dt><code>-s</code>, --rulefile &lt;rulefile&gt;</dt>
<dd>read rules from given file</dd>
<dt><code>-t</code>, --tracefile &lt;tracefile&gt;</dt>
<dd>activate execution tracing</dd>
<dt><code>-w</code>, --writefile &lt;writefile&gt;</dt>
<dd>write to given tcpdump file</dd>
<dt><code>-v</code>, --version</dt>
<dd>print version and exit</dd>
<dt><code>-x</code>, --print-state &lt;file.bst&gt;</dt>
<dd>print contents of state file</dd>
<dt><code>-z</code>, --analyze &lt;analysis&gt;</dt>
<dd>run the specified policy file analysis</dd>
<dt><code>-C</code>, --no-checksums</dt>
<dd>ignore checksums</dd>
<dt><code>-F</code>, --force-dns</dt>
<dd>force DNS</dd>
<dt><code>-I</code>, --print-id &lt;ID name&gt;</dt>
<dd>print out given ID</dd>
<dt><code>-J</code>, --set-seed &lt;seed&gt;</dt>
<dd>set the random number seed</dd>
<dt><code>-K</code>, --md5-hashkey &lt;hashkey&gt;</dt>
<dd>set key for MD5-keyed hashing</dd>
<dt><code>-N</code>, --print-plugins</dt>
<dd>print available plugins and exit (<code>-NN</code> for verbose)</dd>
<dt><code>-P</code>, --prime-dns</dt>
<dd>prime DNS</dd>
<dt><code>-Q</code>, --time</dt>
<dd>print execution time summary to stderr</dd>
<dt><code>-R</code>, --replay &lt;events.bst&gt;</dt>
<dd>replay events</dd>
<dt><code>-S</code>, --debug-rules</dt>
<dd>enable rule debugging</dd>
<dt><code>-T</code>, --re-level &lt;level&gt;</dt>
<dd>set &#8216;RE_level&#8217; for rules</dd>
<dt><code>-U</code>, --status-file &lt;file&gt;</dt>
<dd>Record process status in file</dd>
<dt><code>-W</code>, --watchdog</dt>
<dd>activate watchdog timer</dd>
<dt><code>-X</code>, --broxygen &lt;cfgfile&gt;</dt>
<dd>generate documentation based on config file</dd>
<dt><code>--pseudo-realtime[=</code>&lt;speedup&gt;]</dt>
<dd>enable pseudo-realtime for performance evaluation (default 1)</dd>
<dt><code>--load-seeds</code> &lt;file&gt;</dt>
<dd>load seeds from given file</dd>
<dt><code>--save-seeds</code> &lt;file&gt;</dt>
<dd>save seeds to given file</dd>
<dt>The following option is available only when Bro is built with the --enable-debug configure option:</dt>
<dt><code>-B</code>, --debug &lt;dbgstreams&gt;</dt>
<dd>Enable debugging output for selected streams (&#8216;-B help&#8217; for help)</dd>
<dt>The following options are available only when Bro is built with gperftools support (use the --enable-perftools and --enable-perftools-debug configure options):</dt>
<dt><code>-m</code>, --mem-leaks</dt>
<dd>show leaks</dd>
<dt><code>-M</code>, --mem-profile</dt>
<dd>record heap</dd></dl>
<h2>Environment</h2>
<dl>
<dt><code>BROPATH</code></dt>
<dd>file search path</dd>
<dt><code>BRO_PLUGIN_PATH</code></dt>
<dd>plugin search path</dd>
<dt><code>BRO_PLUGIN_ACTIVATE</code></dt>
<dd>plugins to always activate</dd>
<dt><code>BRO_PREFIXES</code></dt>
<dd>prefix list</dd>
<dt><code>BRO_DNS_FAKE</code></dt>
<dd>disable DNS lookups</dd>
<dt><code>BRO_SEED_FILE</code></dt>
<dd>file to load seeds from</dd>
<dt><code>BRO_LOG_SUFFIX</code></dt>
<dd>ASCII log file extension</dd>
<dt><code>BRO_PROFILER_FILE</code></dt>
<dd>Output file for script execution statistics</dd>
<dt><code>BRO_DISABLE_BROXYGEN</code></dt>
<dd>Disable Broxygen documentation support</dd></dl>
<h2>Author</h2>
<p><code>bro</code> was written by The Bro Project &lt;info [at] bro.org&gt;.</p>
