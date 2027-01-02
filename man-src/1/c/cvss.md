---
title: "cvss(1)"
name: "cvss"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvss/"
description: "cvss – CVSS (Common Vulnerability Scoring System) command line interface"
---

<p>cvss – CVSS (Common Vulnerability Scoring System) command line interface</p> <h2>SYNOPSIS</h2>
<pre><code>    cvss [OPTIONS]...STRING
    cvss [--help|--man|-v]
    Options:
          --help                    Brief help message
          --man                     Full documentation
          -v                        Print version
          --score                   Base score
          --severity                Base severity
          --base-score
          --base-severity
          --temporal-score
          --temporal-severity
          --environmental-score
          --environmental-severity
          --exploitability-score
          --impact-score
          --modified-impact-score
      -0, --null                    Return NULL char instead of new line
          --format=FORMAT           Output format
          --json                    JSON output format (--format=json)
          --xml                     XML output format (--format=xml)
    Examples:
    Decode the provided CVSS vector string:
        cvss CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H --json | jq
    Display the base score:
        cvss CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H --base-score
    Display the base severity:
        cvss CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H --base-severity</code></pre><h2>DESCRIPTION</h2>
<p>&quot;cvss&quot; CVSS (Common Vulnerability Scoring System) command line interface</p> <h2>EXAMPLES</h2>
<p>Decode the provided CVSS vector string and return JSON and send the STDOUT to jq:</p>

<pre>    cvss CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H --json | jq
</pre>
<p>Display the base score:</p>

<pre>    cvss CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H --base-score
</pre>
<p>Display the base severity:</p>

<pre>    cvss CVSS:3.1/AV:A/AC:L/PR:L/UI:R/S:U/C:H/I:H/A:H --base-severity
</pre> <h2>AUTHOR</h2>
<p>Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2023-2026 Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
