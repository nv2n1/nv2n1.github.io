---
title: "fapolicyd-cli(8)"
name: "fapolicyd-cli"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fapolicyd-cli/"
description: "fapolicyd-cli – Fapolicyd CLI Tool"
---

<p>fapolicyd-cli – Fapolicyd CLI Tool</p> <h2>SYNOPSIS</h2>
<pre><code>fapolicyd-cli [options]</code></pre><h2>DESCRIPTION</h2>
<p>The fapolicyd command line utility performs maintenance and troubleshooting tasks for fapolicyd. It can ask the daemon to reload state, inspect the trust database, validate configuration, test filter decisions, and manage administrator-defined trust entries. Normally the daemon learns about package changes through integration such as the dnf plugin, but manual package installation or direct edits to trust files still require explicit administrator action.</p> <h2>PRIVILEGES</h2>
<p>The CLI checks command privilege requirements before accessing protected files or contacting the daemon. The following commands require root because they modify administrator-owned trust files or use daemon controls restricted to a privileged signal sender: <b>--file</b>, <b>--check-status</b>, <b>--check-metrics</b>, <b>--reset-metrics</b>, <b>--timing-start</b>, and <b>--timing-stop</b>.</p>
<p>Commands that read the installed configuration, rules, or trust database, and commands that use the daemon update FIFO, accept either root or a caller in the group that owns <i>/etc/fapolicyd</i>. These include <b>--check-config</b>, <b>--check-path</b>, <b>--check-trustdb</b>, <b>--check-watch_fs</b>, <b>--check-ignore_mounts</b>, <b>--list</b>, <b>--dump-db</b>, <b>--delete-db</b>, <b>--update</b>, <b>--reload-rules</b>, <b>--compact-trustdb</b>, and <b>--test-filter</b>. Checking the active rules with <b>--check-rules</b> has the same requirement. An unprivileged caller may still check an explicitly named readable rules file, classify a readable file with <b>--ftype</b>, or display help.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Prints a list of command line options.</dd> 
<dt><b>--check-config</b></dt> 
<dd>Opens fapolicyd.conf and parses it to see if there are any syntax errors in the file.</dd> 
<dt><b>--check-path</b></dt> 
<dd>Check the PATH environmental variable against the trustdb to look for file not in the trustdb which could cause problems at run time.</dd> 
<dt><b>--check-status</b></dt> 
<dd>Dump the daemon's health and configuration state. This report is for checking whether the daemon is healthy and configured as expected. It includes operating mode, startup-sized resources, current resource utilization, headline allow and deny activity, health indicators, and watched mounts. Runtime counters, attribute lookup tables, cache effectiveness metrics, and rule hit counts are reported by <b>--check-metrics</b>. See <b>fapolicyd.state</b>(5) for the state report fields. This command requests a plain state report and does not ask the daemon to reset runtime metric counters.</dd> 
<dt><b>--check-metrics</b></dt> 
<dd>Dump the daemon's runtime metrics report from <i>/run/fapolicyd/fapolicyd.metrics</i>. The report starts with <b>Last metrics reset ,</b> <b>Config generation ,</b> <b>Ruleset generation ,</b> <b>Trust database generation ,</b> and <b>LMDB environment generation</b> headers so the counter window, active decision configuration generation, active policy generation, trust content generation, and physical LMDB storage generation are explicit. It then prints decision outcome counters, subject and object cache effectiveness, rule hit counts, subject and object attribute lookup tables, and queue and defer activity. See <b>fapolicyd.metrics</b>(5) for the metrics report fields.</dd> 
<dt><b>--check-trustdb</b></dt> 
<dd>Check the trustdb against the files on disk to look for mismatches that will cause problems at run time.</dd> 
<dt><b>--compact-trustdb</b></dt> 
<dd>Request controlled trust database LMDB compaction. The daemon refreshes backend snapshots, builds a replacement LMDB environment in a temporary directory, validates it, then briefly blocks new trust database readers, closes the live environment, and swaps in the replacement. The previous environment is kept or restored on failure. This command is intended for administrator maintenance when <b>fapolicyd-cli --check-status</b> reports that trust database compaction is recommended; ordinary trust database updates should use <b>--update</b>.</dd> 
<dt><b>--check-watch_fs</b></dt> 
<dd>Check the mounted file systems against the watch_fs daemon config entry to determine if any file systems need to be added to the configuration.</dd> 
<dt><b>--check-ignore_mounts[=mount-point]</b></dt> 
<dd>Inspect the ignore_mounts list or the provided mount point for potentially executable content. The command verifies that each mount exists, confirms the presence of the <b>noexec</b> option, and scans the directory tree for files matching risk categories that fapolicyd cannot see on an ignored mount. The summary reports counts for executable regular files, ELF/shared objects, archives/JARs/ZIPs, bytecode caches, plugin/runtime directories, and files matching the <b>%languages</b> macro. A non-zero status is returned when risky entries are found so automated workflows can gate changes.</dd> 
<dt><b>--check-rules [path]</b></dt> 
<dd>Parse the rules file with the daemon policy parser without loading it into the daemon. If <i>path</i> is omitted, the command checks the active rules file, using <i>/etc/fapolicyd/fapolicyd.rules</i> when present and <i>/etc/fapolicyd/compiled.rules</i> otherwise. If both installed rules files exist, the command reports a path configuration error unless <b>--lint</b> is also used. A zero exit status means the file is valid. Values with the explicit <b>glob:</b> prefix are accepted only for <b>exe</b> and <b>path</b>, and the pattern after the prefix must be an absolute path. This command reports violations of those requirements, including patterns supplied through named sets. It does not expand valid patterns or simulate which concrete paths they match.</dd> 
<dt><b>--lint</b></dt> 
<dd>When used with <b>--check-rules</b>, also emit policy-shape warnings for executable or programmatic content that can reach the default-allow path. The option may be placed before or after <b>--check-rules</b>. A warning causes a non-zero exit status.</dd>
</dl> <p>Examples:</p>
<pre>fapolicyd-cli --check-rules --lint
fapolicyd-cli --check-rules /tmp/proposed.rules --lint</pre>
<p>Warnings include rule numbers and file-line locations where a specific rule is involved. For example:</p>
<pre>Policy lint warning: executable events can fall through; no terminal broad execute deny found after rule 12 at /etc/fapolicyd/compiled.rules:13
Policy lint hint: add a final &quot;deny_audit perm=execute all : all&quot; rule
Policy lint warning: broad open allow rule 17 at /etc/fapolicyd/compiled.rules:18 appears before programmatic-content deny rule 18 at /etc/fapolicyd/compiled.rules:19</pre>
<p>When both <i>/etc/fapolicyd/fapolicyd.rules</i> and <i>/etc/fapolicyd/compiled.rules</i> exist, linting warns that the old rules file shadows <i>compiled.rules</i> and recommends removing or migrating the old file.</p> <dl> 
<dt><b>--reset-metrics</b></dt> 
<dd>Request the metrics to be reset. Runtime metric counters reset after a metrics report is written when the daemon is configured with <b>reset_strategy=manual</b>. Rule hit counters normally reset when a new ruleset generation is loaded, but this command also clears them after reporting so the current rules can be tested from a fresh counter window. The report contains the counter values being reset. A successful reset also updates the <b>Last metrics reset</b> timestamp shown by later metrics reports. If metrics have never been reset since daemon start, the header says <b>never</b>. The CLI checks the on-disk <i>fapolicyd.conf</i> before requesting the metrics to be reset. If the on-disk <b>reset_strategy</b> is not <b>manual</b>, or the setting cannot be verified, the command tells the user and sends a plain <b>--check-metrics</b> request instead. The daemon's active in-memory setting may differ from the file until configuration is reloaded. The command asks for confirmation before sending the reset request unless <b>-y</b> or <b>--yes</b> is used.</dd> 
<dt><b>--timing-start, --timer-start</b></dt> 
<dd>Request a manual decision timing run. The daemon honors the request only when the active configuration has <b>timing_collection=manual</b> and the signal sender is privileged. Starting resets the fixed per-worker timing aggregates and starts collecting timing for subsequent fanotify decisions.</dd> 
<dt><b>--timing-stop, --timer-stop</b></dt> 
<dd>Stop a manual decision timing run and ask the daemon to write <i>/run/fapolicyd/fapolicyd.timing</i>. The command waits for that report and writes it to stdout. If a timing report already exists, the command asks before replacing it. If timing is not armed, the report says so instead of printing timing data. See <b>fapolicyd.timing</b>(5) for the report fields, including the <b>TL;DR</b> summary printed before the detailed latency sections. The daemon honors the request only when the active configuration has <b>timing_collection=manual</b> and the signal sender is privileged.</dd> 
<dt><b>-y, --yes</b></dt> 
<dd>Do not prompt before <b>--reset-metrics</b> sends a reset request.</dd> 
<dt><b>-d, --delete-db</b></dt> 
<dd>Deletes the trust database. Normally this never needs to be done. But if for some reason the trust database becomes corrupted, then the only method of recovery is to run this command.</dd> 
<dt><b>-D, --dump-db</b></dt> 
<dd>Dumps the trust db contents for inspection. This will print the original trust source, path, file size, and recorded hash of the file as known by the trust source the entry came from. The rpm backend may provide SHA256 or SHA512 digests depending on how the package was built.</dd> 
<dt><b>-f, --file add|delete|update [path]</b></dt> 
<dd>Manage the file trust database.</dd>
</dl>
<p>The path is a command-line argument, not a rule-file value. Use the shell's quoting to pass a path containing a space, for example:</p>
<pre><b>fapolicyd-cli --file add /tmp/first last/</b>
<b>fapolicyd-cli --file delete /tmp/first last/</b></pre>
<p>The CLI receives the unquoted path. A literal <b>%20</b> in a command-line path is not decoded to a space.</p> <dl> 
<dt><b>add</b></dt> 
<dd>This command adds the file given by path to the trust database. It gets the size and calculates the required hash (SHA256 by default). If the path is a directory, it will walk the directory tree to the bottom and add every regular file that it finds. By default, the path is appended to the end of the <b>fapolicyd.trust</b> file.</dd> 
<dt><b>delete</b></dt> 
<dd>This command deletes all entries that match from the trust database. It will try to match multiple entries so that entire directories can be deleted in one command. To ensure that you only match a directory and not a partial name, be sure to end with '/'.</dd> 
<dt><b>update</b></dt> 
<dd>This command updates the size and hash of any matching paths in the file trust database. If no path is given, then all files are updated. If an argument is passed, then only matching paths get updated. If the intent is to match against a directory, ensure that it ends with '/'.</dd> 
<dt><b>--filter</b></dt> 
<dd>When used with <b>add</b> or <b>update</b>, evaluate the selected files and directories through the filter configuration (<i>fapolicyd-filter.conf</i>). Paths excluded by the filter are skipped so only allowed entries are added or refreshed.</dd>
</dl> <dl> 
<dt><b>--trust-file trust-file-name</b></dt> 
<dd>Use after <b>file</b> option. Makes every command of <b>file</b> option operate on a single trust file named <b>trust-file-name</b> that is located inside trust.d directory. If a trust file with such a name does not exist inside trust.d directory, it is created.</dd> 
<dt><b>--test-filter /path/to/file</b></dt> 
<dd>Evaluate the filter configuration against the given path and emit a rule-by-rule trace ending with &quot;decision include&quot; or &quot;decision exclude&quot;. Use this to confirm whether a file would be eligible for inclusion in the trust database.</dd> 
<dt><b>-t, --ftype /path/to/file</b></dt> 
<dd>Prints the mime type of the file given. A full path must be specified. This command is intended to help get the ftype parameter of rules correct by seeing how fapolicyd will classify it. Fapolicyd may differ from the <b>file</b> command.</dd> 
<dt><b>-T, --ftype-ext /path/to/file</b></dt> 
<dd>Writes two NUL-terminated fields to standard output: the supplied path followed by the fapolicyd MIME type. Each invocation writes one path/MIME pair. This binary output is intended for scripts; use <b>--ftype</b> for interactive, MIME-only output.</dd>
</dl>
<p>The following Bash example reads one or more path/MIME pairs safely:</p> <pre>for file in &quot;$@&quot;; do
        fapolicyd-cli --ftype-ext=&quot;$file&quot;
done |
while IFS= read -r -d '' path &amp;&amp;
      IFS= read -r -d '' mime
do
        printf 'path=%q mime=%q\n' &quot;$path&quot; &quot;$mime&quot;
done</pre> <p>A pathname component may contain every byte except NUL and slash, including spaces, tabs, newlines, quotes, backslashes, glob characters, leading hyphens, colons, and terminal control sequences. NUL field framing prevents those bytes from creating additional output records, but does not make them safe for shell evaluation or terminal display. Do not use command substitution, unquoted expansions, <b>eval</b>, or newline-delimited file lists for these values. Use quoted variables when passing paths to commands, and use <b>find -print0</b> with the same NUL-aware read pattern when discovering paths. The Bash <b>%q</b> conversion in the example renders values safely for a terminal.</p>
<dl> 
<dt><b>-l, --list</b></dt> 
<dd>Prints a listing of the fapolicyd rules file with a rule number to aid in troubleshooting or understanding of the debug messages.</dd> 
<dt><b>-u, --update</b></dt> 
<dd>Notifies fapolicyd to perform an update of the trust database.</dd> 
<dt><b>-r, --reload-rules</b></dt> 
<dd>Notifies fapolicyd to perform a reload of the rules.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable additional output for commands that support it. At present this affects <b>--check-ignore_mounts</b> by printing each file or directory that matched a risk category, the category names, and the detected MIME type when available.</dd>
</dl> <h2>RETURN CODES</h2>
<p>The following exit status values are used for error reporting and scripting:</p>
<dl> 
<dt><b>0 Success</b></dt> 
<dd>Normal completion.</dd> 
<dt><b>1 Generic/unspecified failure</b></dt> 
<dd>Fallback for errors that do not map to a more specific category.</dd> 
<dt><b>2 CLI/usage error</b></dt> 
<dd>Incorrect options or argument counts.</dd> 
<dt><b>3 Path/configuration error</b></dt> 
<dd>Failed <b>realpath</b> lookups, malformed configuration, or invalid mount overrides.</dd> 
<dt><b>4 Database/LMDB error</b></dt> 
<dd>Trust database operations failed (creation, open, cursor traversal, or deletion).</dd> 
<dt><b>5 Rule/filter error</b></dt> 
<dd>Filter initialization or parsing problems, including <b>%languages</b> handling.</dd> 
<dt><b>6 Daemon/IPC error</b></dt> 
<dd>Communication with the daemon failed (FIFO permissions/shape issues, missing PID, or status report timeouts).</dd> 
<dt><b>7 Filesystem/I-O/permission error</b></dt> 
<dd>Problems opening, stat'ing, or writing files (including rule files or the trust database on disk).</dd> 
<dt><b>8 Internal software/OOM</b></dt> 
<dd>Allocation failures or other unexpected internal errors.</dd> 
<dt><b>9 No-op/Not-found/Nothing to do</b></dt> 
<dd>Operations that completed without making changes, such as attempting to update, delete, or add entries that were not present.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>fapolicyd</b>(8), <b>fapolicyd.rules</b>(5), <b>fapolicyd.state</b>(5), <b>fapolicyd.metrics</b>(5), <b>fapolicyd.timing</b>(5), <b>fapolicyd.trust</b>(5), and <b>fapolicyd.conf</b>(5)</p>
 <h2>AUTHOR</h2>
<p>Zoltan Fridrich</p>
