---

title: "logcheck-test(1)"
name: "logcheck-test"
section: "1"
letter: "l"
url: "/docs/linux/man/1-logcheck-test/"
description: "logcheck-test – test new logcheck rules easily"
---

<p>logcheck-test – test new logcheck rules easily</p> <h2>SYNOPSIS</h2>
<pre><code>logcheck-test [-q|-i] [-a|-s|-l FILE] [-e] [-P PREFIX] [-S SUFFIX] RULE
logcheck-test [-q|-i] [-a|-s|-l FILE] -r RULEFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>logcheck-test</b> parses a log file for matching lines specified by a single rule or a rule file. If using a single <i>RULE</i> you can set a <i>PREFIX</i> and a <i>SUFFIX</i> to write new rules easily.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show usage information</dd> 
<dt><b>-a, --auth.log</b></dt> 
<dd>Parse /var/log/auth.log for matching lines</dd> 
<dt><b>-s, --syslog</b></dt> 
<dd>Parse /var/log/syslog for matching lines</dd> 
<dt><b>-l, --log-file FILE</b></dt> 
<dd>Parse FILE for matching lines</dd> 
<dt><b>-i, --invert-match</b></dt> 
<dd>Show line that don't match the RULE or the RULEFILE</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress rule summary at the end of output</dd> 
<dt><b>-e, --surround-rule</b></dt> 
<dd>Surround RULE with standard prefix and suffix: <p>^[[:alpha:]]{3} [ :[:digit:]]{11} [._[:alnum:]-]+ <i>RULE</i>$</p> </dd> 
<dt><b>-P, --append-prefix PREFIX</b></dt> 
<dd>Append PREFIX to rule prefix. Option can be given multiple times</dd> 
<dt><b>-S, --prepend-suffix SUFFIX</b></dt> 
<dd>Prepend SUFFIX to rule suffix. Option can be given multiple times</dd> 
<dt><b>-r, --rule-file RULEFILE</b></dt> 
<dd>Use file RULEFILE for rule input</dd>
</dl> <h2>EXAMPLES</h2>
<p>With <b>logcheck-test</b> you can easily write and test new rules.</p>
<p>Test a single rule against /var/log/syslog:</p>
<p>logcheck-test -s &quot;RULE&quot;</p>

<p>Test a single rule against ~/log, surround the rule with standard prefix and suffix and append &quot;kernel &quot; to prefix:</p>
<p>logcheck-test -l ~/log -e -P &quot;kernel &quot; &quot;RULE&quot;</p>

<p>Test the rules in rulefiles/linux/ignore.d.server/kernel against ~/log:</p>
<p>logcheck-test -l ~/log -r rulefiles/linux/ignore.d.server/kernel</p>

<p>Test which lines the rules in rulefiles/linux/ignore.d.server/kernel doesn't match:</p>
<p>logcheck-test -l ~/log -r rulefiles/linux/ignore.d.server/kernel -i</p>
 <h2>EXIT STATUS</h2>
<p>On successful matching <b>logcheck-test</b> will complete with exit code 0. An exit code of 1 indicates no successful matching.</p>
<p>An exit code greater then 1 indicates an error occurred. Textual errors are written to the standard error stream.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-logcheck/">logcheck</a></b>(8)</p> <h2>AUTHOR</h2>
<p>logcheck is developed by Debian logcheck Team at: https://salsa.debian.org/debian/logcheck. This manual was written by Hannes von Haugwitz &lt;hannes@vonhaugwitz.com&gt;.</p>
