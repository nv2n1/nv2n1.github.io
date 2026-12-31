---

title: "pskctool(1)"
name: "pskctool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pskctool/"
description: "pskctool – Portable Symmetric Key Container (PSKC) tool"
---

<p>pskctool – Portable Symmetric Key Container (PSKC) tool</p> <h2>SYNOPSIS</h2>
<pre><code>pskctool [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Manipulate Portable Symmetric Key Container (PSKC) data.</p>
<p>This tool allows you to parse, print, validate, sign and verify PSKC data. The input is provided in FILE or on standard input.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>--strict</b></dt> 
<dd>Fail hard on PSKC parse error (default=off)</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Show debug messages on stderr (default=off)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Quiet operation (default=off)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Produce more output (default=off)</dd>
</dl>
<p>Selecting one of the following modes is required:</p>
<dl> 
 
<dd>Mode: info</dd>
</dl>
<dl> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Parse and print human readable summary of PSKC input (default=off)</dd>
<dd>Mode: validate</dd></dl>
<dl> 
<dt><b>-e</b>, <b>--validate</b></dt> 
<dd>Validate PSKC input against XML Schema (default=off)</dd>
<dd>Mode: sign</dd> 
 
<dd>Digitally sign PSKC data</dd></dl>
<dl> 
<dt><b>--sign</b></dt> 
<dd>Sign PSKC input (default=off)</dd> 
<dt><b>--sign-key</b>=<i>FILE</i></dt> 
<dd>Private key to sign with</dd> 
<dt><b>--sign-crt</b>=<i>FILE</i></dt> 
<dd>X.509 certificate to sign with</dd>
<dd>Mode: verify</dd> 
 
<dd>Verify digitally signed PSKC data</dd></dl>
<dl> 
<dt><b>--verify</b></dt> 
<dd>Verify signed PSKC input (default=off)</dd> 
<dt><b>--verify-crt</b>=<i>FILE</i></dt> 
<dd>Trusted X.509 certificate for verification</dd>
</dl> <h2>EXAMPLES</h2>
<p>See &lt;https://oath-toolkit.codeberg.page/libpskc-api/pskc-tutorial-pskctool.html&gt;.</p> <h2>AUTHOR</h2>
<p>Written by Simon Josefsson.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: oath-toolkit-help@nongnu.org <br/> OATH Toolkit home page: &lt;https://oath-toolkit.codeberg.page/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Simon Josefsson. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
