---
title: "hcxpottool(1)"
name: "hcxpottool"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcxpottool/"
description: "hcxpottool – hcx tools set"
---

<p>hcxpottool – hcx tools set</p> <h2>DESCRIPTION</h2>
<p>hcxpottool 7.1.2 (C) 2026 ZeroBeat usage : hcxpottool &lt;options&gt;</p>
<p>short options: <b>-h</b> : show this help <b>-v</b> : show version</p>
<p>long options: <b>--hcpotin=</b>&lt;file&gt; : input potfile in hashcat pot file format</p>
<dl> 
 
<dd>format: PMK*ESSID:PSK</dd>
</dl>
<p><b>--hcoutin=</b>&lt;file&gt; : input outfile in hashcat out file format</p>
<dl> 
<dt>format: MIC/PMKID:MAC_AP:MAC_CLIENT:ESSID:PSK</dt> 
<dd>verify/calculate plain master keys enabled by default</dd>
</dl>
<p><b>--jtrpotin=</b>&lt;file&gt; : input potfile in john pot file format</p>
<dl> 
 
<dd>format: $pbkdf2-hmac-sha1$ESSID$PMK:PSK</dd>
</dl>
<p><b>--hcpotout=</b>&lt;file&gt; : output potfile in hashcat format</p>
<dl> 
<dt>hexified characters &lt; 0x20</dt> 
<dd>hexified characters &gt; 0x7e hexified delimiter :</dd>
</dl>
<p><b>--hcpbkdf2out=</b>&lt;file&gt; : output hashcat hash file format 12000 <b>--jtrpbkdf2out=</b>&lt;file&gt;: output john hash file format PBKDF2-HMAC-SHA1-opencl / PBKDF2-HMAC-SHA1 <b>--tabin=</b>&lt;file&gt; : input tabulator separated file</p>
<dl> 
<dt>format: PMK &lt;tab&gt; ESSID &lt;tab&gt; PSK</dt> 
<dd>verify/calculate plain master keys enabled by default</dd>
</dl>
<p><b>--tabout=</b>&lt;file&gt; : output tabulator separated file</p>
<dl> 
<dt>hexified characters &lt; 0x21</dt> 
<dd>hexified characters &gt; 0x7e</dd>
</dl>
<p><b>--tabspout=</b>&lt;file&gt; : output tabulator separated file</p>
<dl> 
<dt>hexified characters &lt; 0x20</dt> 
<dd>hexified characters &gt; 0x7e</dd>
</dl>
<p><b>--tabnhout=</b>&lt;file&gt; : output tabulator separated file</p>
<dl> 
<dt>hexified characters &lt; 0x20</dt> 
<dd>use with care</dd>
</dl>
<p><b>--faultyout=</b>&lt;file&gt; : output faulty lines file <b>--pmkoff</b> : disable verification/calculation of plain master keyss <b>--help</b> : show this help <b>--version</b> : show version</p>
