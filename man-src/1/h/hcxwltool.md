---
title: "hcxwltool(1)"
name: "hcxwltool"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcxwltool/"
description: "hcxwltool – hcx tools set"
---

<p>hcxwltool – hcx tools set</p> <h2>DESCRIPTION</h2>
<p>hcxwltool 7.1.2 (C) 2026 ZeroBeat usage: hcxwltool &lt;options&gt;</p>
<p>options: <b>-i</b> &lt;file&gt; : input wordlist <b>-o</b> &lt;file&gt; : output wordlist to file <b>-h</b> : show this help <b>-v</b> : show version</p>
<p><b>--straight</b> : output format untouched <b>--digit</b> : output format only digits <b>--xdigit</b> : output format only xdigits <b>--lower</b> : output format only lower <b>--upper</b> : output format only upper <b>--capital</b> : output format only capital <b>--length=</b>&lt;digit&gt; : password length (8...32) <b>--help</b> : show this help <b>--version</b> : show version</p>
<p>examples: hcxwltool <b>-i</b> wordlist <b>--straight</b> | sort | uniq | hashcat <b>-m</b> 22000 hashfile.hc22000 hcxwltool <b>-i</b> wordlist <b>--digit</b> <b>--length</b>=<i>10</i> | sort | uniq | hashcat <b>-m</b> 22000 hashfile.hc22000 hcxwltool <b>-i</b> wordlist <b>--digit</b> | sort | uniq | hashcat <b>-m</b> 22000 hashfile.hc22000 hcxwltool <b>-i</b> wordlist <b>--xdigit</b> | sort | uniq | john <b>--stdin</b> <b>--format</b>=<i>wpapsk-opencl</i> john.hashfile</p>
