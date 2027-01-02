---
title: "hcxeiutool(1)"
name: "hcxeiutool"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcxeiutool/"
description: "hcxeiutool – hcx tools set"
---

<p>hcxeiutool – hcx tools set</p> <h2>DESCRIPTION</h2>
<p>hcxeiutool 7.1.2 (C) 2026 ZeroBeat usage: hcxeiutool &lt;options&gt;</p>
<p>options: <b>-i</b> &lt;file&gt; : input wordlist <b>-d</b> &lt;file&gt; : output digit wordlist <b>-x</b> &lt;file&gt; : output xdigit wordlist <b>-c</b> &lt;file&gt; : output character wordlist (A-Za-z - other characters removed) <b>-s</b> &lt;file&gt; : output character wordlist (A-Za-z - other characters replaced by 0x0a)</p>
<dl> 
 
<dd>recommended option for processing with rules</dd>
</dl>
<p><b>-h</b> : show this help <b>-v</b> : show version</p>
<p><b>--help</b> : show this help <b>--version</b> : show version</p>
<p>example: $ hcxdumptool <b>-i</b> &lt;interface&gt; <b>-w</b> dump.pcapng $ hcxpcapngtool <b>-o</b> hash.22000 <b>-E</b> elist dump.pcapng $ hcxeiutool <b>-i</b> elist <b>-d</b> digitlist <b>-x</b> xdigitlist <b>-c</b> charlist <b>-s</b> sclist $ cat elist digitlist xdigitlist charlist sclist &gt; wordlisttmp $ hashcat <b>--stdout</b> <b>-r</b> &lt;rule&gt; charlist &gt;&gt; wordlisttmp $ hashcat <b>--stdout</b> <b>-r</b> &lt;rule&gt; sclist &gt;&gt; wordlisttmp $ cat wordlisttmp | sort | uniq &gt; wordlist $ hashcat <b>-m</b> 22000 hash.22000 wordlist</p>
