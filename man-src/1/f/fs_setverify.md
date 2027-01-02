---
title: "fs_setverify(1)"
name: "fs_setverify"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_setverify/"
description: "fs_setverify – Enables or disables data verification for AFS store data operations [Windows only]"
---

<p>fs_setverify – Enables or disables data verification for AFS store data operations [Windows only]</p> <h2>SYNOPSIS</h2>
<pre><code>fs setverify [-verify] &lt;on/off&gt; [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fs setverify</b> command sets the status of data verification for store data operations in the AFS client. When enabled, each store data operation is followed by a matching fetch data request. If the data does not match, the operation is repeated. The complement of this command is <b>fs getverify</b>, which shows the status of data verification in the client.</p>
<p>The default data verification status is disabled.</p>
<p>This is a global setting and applies to all subsequent connections to an AFS File Server from this Cache Manager. There is no way to enable or disable enverifyion for specific connections.</p> <h2>CAUTIONS</h2>
<p>The <b>fs setverify</b> command is only available on Microsoft Windows. There is no equivalent for other platforms.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-verify</b> &lt;<i>on/off</i>&gt;</dt> 
<dd>This is the only option to <b>fs setverify</b>. The <b>-verify</b> option takes either &quot;on&quot; or &quot;off&quot;. &quot;on&quot; enables data verification. &quot;off&quot; disables data verification. Since this is the only option, the &quot;-verify&quot; flag may be omitted. <p>0 and 1 or &quot;true&quot; and &quot;false&quot; are not supported as replacements for &quot;on&quot; and &quot;off&quot;.</p> </dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>This command produces no output other than error messages.</p> <h2>EXAMPLES</h2>
<p>There are only four ways to invoke <b>fs setverify</b>. Either of:</p>

<pre>   % fs setverify -verify on
   % fs setverify on
</pre>
<p>will enable data verification and:</p>

<pre>   % fs setverify -verify off
   % fs setverify off
</pre>
<p>will disable data verification.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>fs_getverify</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 Jeffrey Altman &lt;jaltman@your-file-system.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jeffrey Altman for OpenAFS.</p>
