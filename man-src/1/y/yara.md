---

title: "yara(1)"
name: "yara"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yara/"
description: "yara – find files matching patterns and rules written in a special-purpose language."
---

<p>yara – find files matching patterns and rules written in a special-purpose language.</p> <h2>SYNOPSIS</h2>
<pre><code>yara [OPTION]... [NAMESPACE:]RULES_FILE... FILE | DIR | PID</code></pre><h2>DESCRIPTION</h2>
<p>yara scans the given FILE, all files contained in directory DIR, or the process identified by PID looking for matches of patterns and rules provided in a special purpose-language. The rules are read from one or more RULES_FILE.</p>
<p>The options to <i><a href="/docs/linux/man/1-yara/">yara</a></i>(1) are:</p>
<dl> 
<dt><b> --atom-quality-table</b></dt> 
<dd>Path to a file with the atom quality table.</dd> 
<dt><b>-C --compiled-rules</b></dt> 
<dd>RULES_FILE contains rules already compiled with yarac.</dd> 
<dt><b>-c --count</b></dt> 
<dd>Print number of matches only.</dd> 
<dt><b>-d --define</b><i>=identifier=value</i></dt> 
<dd>Define an external variable. This option can be used multiple times.</dd> 
<dt><b> --fail-on-warnings</b></dt> 
<dd>Treat warnings as errors. Has no effect if used with <b>--no-warnings.</b></dd> 
<dt><b>-f --fast-scan</b></dt> 
<dd>Speeds up scanning by searching only for the first occurrence of each pattern.</dd> 
<dt><b>-i</b><i> identifier</i><b> --identifier=</b><i>identifier</i></dt> 
<dd>Print rules named <i>identifier</i> and ignore the rest. This option can be used multiple times.</dd> 
<dt><b> --max-process-memory-chunk=</b><i>size</i></dt> 
<dd>While scanning process memory read data in chunks of the given <i>size</i> in bytes.</dd> 
<dt><b>-l</b><i> number</i><b> --max-rules=</b><i>number</i></dt> 
<dd>Abort scanning after a <i>number</i> of rules matched.</dd> 
<dt><b> --max-strings-per-rule=</b><i>number</i></dt> 
<dd>Set maximum number of strings per rule (default=10000)</dd> 
<dt><b>-x --module-data</b><i>=module=file</i></dt> 
<dd>Pass file's content as extra data to module. This option can be used multiple times.</dd> 
<dt><b>-n --negate</b></dt> 
<dd>Print rules that doesn't apply (negate).</dd> 
<dt><b>-w --no-warnings</b></dt> 
<dd>Disable warnings.</dd> 
<dt><b>-m --print-meta</b></dt> 
<dd>Print metadata associated to the rule.</dd> 
<dt><b>-D --print-module-data</b></dt> 
<dd>Print module data.</dd> 
<dt><b>-M --module-names</b></dt> 
<dd>show module names</dd> 
<dt><b>-e --print-namespace</b></dt> 
<dd>Print namespace associated to the rule.</dd> 
<dt><b>-S --print-stats</b></dt> 
<dd>Print rules' statistics.</dd> 
<dt><b>-s --print-strings</b></dt> 
<dd>Print strings found in the file.</dd> 
<dt><b>-L --print-string-length</b></dt> 
<dd>Print length of strings found in the file.</dd> 
<dt><b>-X --print-xor-key</b></dt> 
<dd>Print xor key of matched strings.</dd> 
<dt><b>-g --print-tags</b></dt> 
<dd>Print the tags associated to the rule.</dd> 
<dt><b>-r --recursive</b></dt> 
<dd>Scan files in directories recursively. It follows symlinks.</dd> 
<dt><b> --scan-list</b></dt> 
<dd>Scan files listed in FILE, one per line.</dd> 
<dt><b>-z</b><i> size</i><b> --skip-larger=</b><i>size</i></dt> 
<dd>Skip files larger than the given <i>size</i> in bytes when scanning a directory.</dd> 
<dt><b>-k</b><i> slots</i><b> --stack-size=</b><i>slots</i></dt> 
<dd>Set maximum stack size to the specified number of <i>slots.</i></dd> 
<dt><b> --strict-escape</b></dt> 
<dd>Print warnings if rules contain ambiguous escape statements.</dd> 
<dt><b>-t</b><i> tag</i><b> --tag=</b><i>tag</i></dt> 
<dd>Print rules tagged as <i>tag</i> and ignore the rest. This option can be used multiple times.</dd> 
<dt><b>-p</b><i> number</i><b> --threads=</b><i>number</i></dt> 
<dd>Use the specified <i>number</i> of threads to scan a directory.</dd> 
<dt><b>-a</b><i> seconds</i><b> --timeout=</b><i>seconds</i></dt> 
<dd>Abort scanning after a number of <i>seconds</i> has elapsed.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Show version information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>$ yara /foo/bar/rules .</p> <p>Apply rules on <i>/foo/bar/rules</i> to all files on current directory. Subdirectories are not scanned.</p> <p>$ yara -t Packer -t Compiler /foo/bar/rules bazfile</p> <p>Apply rules on <i>/foo/bar/rules</i> to <i>bazfile.</i> Only reports rules tagged as <i>Packer</i> or <i>Compiler.</i></p> <p>$ cat /foo/bar/rules | yara -r /foo</p> <p>Scan all files in the <i>/foo</i> directory and its subdirectories. Rules are read from standard input.</p> <p>$ yara -d mybool=true -d myint=5 -d mystring=&quot;my string&quot; /foo/bar/rules bazfile</p> <p>Defines three external variables <i>mybool</i> <i>myint</i> and <i>mystring.</i></p> <p>$ yara -x cuckoo=cuckoo_json_report /foo/bar/rules bazfile</p> <p>Apply rules on <i>/foo/bar/rules</i> to <i>bazfile</i> while passing the content of <i>cuckoo_json_report</i> to the cuckoo module.</p>  <h2>AUTHOR</h2>
<p>Victor M. Alvarez &lt;plusvic@gmail.com&gt;;&lt;vmalvarez@virustotal.com&gt;</p>
