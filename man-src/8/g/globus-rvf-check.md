---
title: "globus-rvf-check(8)"
name: "globus-rvf-check"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-rvf-check/"
description: "globus-rvf-check – Edit a GRAM5 RSL validation file"
---

<p>globus-rvf-check – Edit a GRAM5 RSL validation file</p> <h2>SYNOPSIS</h2>
<pre><code>globus-rvf-check -h | -help | --help | -d</code></pre><h2>DESCRIPTION</h2>
<p>The <b>globus-rvf-check</b> command is a utility which checks the syntax of a RSL validation file, and prints out parse errors when encountered. It can also parse the RVF file contents and then dump file’s contents to stdout, after canonicalizing values and quoting. The exit code of command is a utility which checks the syntax of a RSL validation file, and prints out parse errors when encountered. It can also parse the RVF file contents and then dump file’s contents to stdout, after canonicalizing values and quoting. The exit code of <b>globus-rvf-check</b> is 0 if all files specified on the command line exist and have no parse errors. is 0 if all files specified on the command line exist and have no parse errors.</p>
<p>The full set of command-line options to <b>globus-rvf-check</b> consists of: consists of:</p>
<p><b>-h, -help, --help</b></p>
<p>Print command-line option summary and exit</p>
<p><b>-d</b></p>
<p>Dump the RVF contents to stdout. In the output, Each file which is parsed will be prefixed by an RVF comment which contains the input filename. If not specified, <b>globus-rvf-check</b> just prints a diagnostic message to standard output indicating whether the file could be parsed. just prints a diagnostic message to standard output indicating whether the file could be parsed.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-globus-rvf-edit/">globus-rvf-edit</a>(8)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
