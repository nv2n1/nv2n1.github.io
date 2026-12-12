---

title: "pskctool(1)"
name: "pskctool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pskctool/"
description: "pskctool – Portable Symmetric Key Container (PSKC) tool"
---

<p> pskctool &#8211; Portable Symmetric Key Container (PSKC) tool</p>
<h2>SYNOPSIS</h2>
<p> <code>pskctool</code> [<i>OPTIONS</i>]&#8230; [<i>FILE</i>]&#8230;</p>
<h2>DESCRIPTION</h2>
<p> pskctool 2.4.1 </p>
<p> Manipulate Portable Symmetric Key Container (PSKC) data. </p>
<p> This tool allows you to parse, print, validate, sign and verify PSKC data. The input is provided in FILE or on standard input.</p>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> Print help and exit</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> Print version and exit</dd>
<dt><code>--strict</code></dt>
<dd> Fail hard on PSKC parse error (default=off)</dd>
<dt><code>-d</code>, <code>--debug</code></dt>
<dd> Show debug mesages on stderr (default=off)</dd>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd> Quiet operation (default=off)</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> Produce more output (default=off)</dd></dl>
<p> Selecting one of the following modes is required:</p>
<dl>
<dd> Mode: info</dd>
<dt><code>-i</code>, <code>--info</code></dt>
<dd> Parse and print human readable summary of PSKC input (default=off)</dd>
<dd> Mode: validate</dd>
<dt><code>-e</code>, <code>--validate</code></dt>
<dd> Validate PSKC input against XML Schema (default=off)</dd>
<dd> Mode: sign</dd>
<dd> Digitally sign PSKC data</dd>
<dt><code>--sign</code></dt>
<dd> Sign PSKC input (default=off)</dd>
<dt><code>--sign-key</code>=<i>FILE</i></dt>
<dd> Private key to sign with</dd>
<dt><code>--sign-crt</code>=<i>FILE</i></dt>
<dd> X.509 certificate to sign with</dd>
<dd> Mode: verify</dd>
<dd> Verify digitally signed PSKC data</dd>
<dt><code>--verify</code></dt>
<dd> Verify signed PSKC input (default=off)</dd>
<dt><code>--verify-crt</code>=<i>FILE</i></dt>
<dd> Trusted X.509 certificate for verification</dd></dl>
<h2>EXAMPLES</h2>
<p> See &lt;<a rel="nofollow" href="http://www.nongnu.org/oath-toolkit/libpskc-api/pskc-tutorial-pskctool.html">http://www.nongnu.org/oath-toolkit/libpskc-api/pskc-tutorial-pskctool.html</a>&gt;.</p>
<h2>AUTHOR</h2>
<p> Written by Simon Josefsson.</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to: oath-toolkit-help [at] nongnu.org pskctool home page: &lt;<a rel="nofollow" href="http://www.nongnu.org/oath-toolkit/">http://www.nongnu.org/oath-toolkit/</a>&gt;<br/>
 General help using GNU software: &lt;<a rel="nofollow" href="http://www.gnu.org/gethelp/">http://www.gnu.org/gethelp/</a>&gt;</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2013 Simon Josefsson. License GPLv3+: GNU GPL version 3 or later &lt;<a rel="nofollow" href="http://gnu.org/licenses/gpl.html">http://gnu.org/licenses/gpl.html</a>&gt;.<br/>
 This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law. </p>
