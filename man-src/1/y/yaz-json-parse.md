---
title: "yaz-json-parse(1)"
name: "yaz-json-parse"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaz-json-parse/"
description: "yaz-json-parse – YAZ JSON parser"
---

<p>yaz-json-parse – YAZ JSON parser</p> <h2>SYNOPSIS</h2>
<pre><code>yaz-json-parse [-p]</code></pre><h2>DESCRIPTION</h2>
<p><b>yaz-json-parse</b> is a utility which demonstrates the JSON API of YAZ. (yaz/json.h).</p>
<p>The program attempts to parse a JSON from standard input (stdin). It will return exit code 1 if parsing fails and the parsing error message will be printed to standard error (stderr). The program returns exit code 0 if parsing succeeds, and returns no output unless -p is given (see below).</p> <h2>OPTIONS</h2>
<p>-p</p>
<p>Makes the JSON parser echo the JSON result string to standard output, if parsing from stdin was successful. If -p is given twice, then the output is a multi-line output with indentation (pretty print).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-yaz/">yaz</a></b>(7)</p> <h2>AUTHORS</h2>
<p><b>Index Data</b></p>
