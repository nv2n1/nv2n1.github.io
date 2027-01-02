---
title: "adnsresfilter(1)"
name: "adnsresfilter"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adnsresfilter/"
description: "adnsresfilter – Asynchronous-capable DNS client utilities"
---

<p>adnsresfilter – Asynchronous-capable DNS client utilities</p> <h2>DESCRIPTION</h2>
<p>usage: adnsresfilter [&lt;options ...&gt;]</p>
<dl> 
<dt>adnsresfilter</dt> 
<dd><b>-h</b>|--help | <b>--version</b></dd>
</dl>
<p>options: <b>-t</b>&lt;milliseconds&gt;|--timeout &lt;milliseconds&gt;</p>
<dl> 
<dt><b>-w</b>|--wait</dt> 
<dd>(always wait for queries to time out or fail)</dd> 
<dt><b>-b</b>|--brackets</dt> 
<dd>(require [...] around IP addresses)</dd> 
<dt><b>-a</b>|--address</dt> 
<dd>(always include [address] in output)</dd> 
<dt><b>-u</b>|--unchecked</dt> 
<dd>(do not forward map for checking)</dd> 
<dt><b>--config</b> &lt;text&gt;</dt> 
<dd>(use this instead of resolv.conf)</dd> 
<dt><b>--debug</b></dt> 
<dd>(turn on adns resolver debugging)</dd>
</dl>
<p>Timeout is the maximum amount to delay any particular bit of output for. Lookups will go on in the background. Default timeout = 1000 (ms).</p> <h2>COPYRIGHT</h2>
<p>Copyright Ian Jackson and contributors <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
