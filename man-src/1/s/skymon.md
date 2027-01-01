---
title: "skymon(1)"
name: "skymon"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skymon/"
description: "skymon – \"moncmd\" interface to a SkyTel 2-way pager"
---

<p>skymon – &quot;moncmd&quot; interface to a SkyTel 2-way pager</p> <h2>DESCRIPTION</h2>
<p><b>skymon</b> This is a &quot;moncmd&quot; interface to a SkyTel 2-way pager.</p>
<p>It utilizes procmail filters and password authentication to do its trick. I would not call this a &quot;secure&quot; authentication mechanism, but in Marcus Ranum-speak it is &quot;really nice&quot;. Use at your own risk.</p>
<p>It would be even more &quot;really nice&quot; if this did SecureID or S/Key.</p>
<p>Also keep in mind that all queries and all results pass through the Great Wide Internet to get back to your pager.</p>
 <h2>OPERATION</h2>
<p>Commands are sent via email with the following format:</p>
<p>/password:command</p>
<p>Commands are the following, and can only be used if they exist in the &quot;allow&quot; file:</p>

<dl> 
<dt><b>eh</b></dt> 
<dd>Enable host</dd> 
<dt><b>es</b></dt> 
<dd>Enable service</dd> 
<dt><b>ew</b></dt> 
<dd>Enable watch</dd> 
<dt><b>dh host reason</b></dt> 
<dd>Disable host</dd> 
<dt><b>ds watch service reason</b></dt> 
<dd>Disable service</dd> 
<dt><b>dw watch reason</b></dt> 
<dd>Disable watch</dd> 
<dt><b>lf</b></dt> 
<dd>List failures</dd> 
<dt><b>ld</b></dt> 
<dd>List disabled  </dd>
</dl>
<p>The idea behind the brevity is that it's a pain to compose messages on that silly little keypad.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mon/">mon</a></b>(8), <b><a href="/docs/linux/man/1-moncmd/">moncmd</a></b>(1), <b><a href="/docs/linux/man/1-monshow/">monshow</a></b>(1)</p> <h2>AUTHOR</h2>
<p>skymon was written by Jim Trocki, &lt;trockij@transmeta.com&gt;</p>
<p>This manual page was written by Dario Minnucci &lt;midget@debian.org&gt;, for the Debian project (but may be used by others).</p>
