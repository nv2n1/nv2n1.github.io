---
title: "yaz-record-conv(1)"
name: "yaz-record-conv"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yaz-record-conv/"
description: "yaz-record-conv – YAZ Record Conversion Utility"
---

<p>yaz-record-conv – YAZ Record Conversion Utility</p> <h2>SYNOPSIS</h2>
<pre><code>yaz-record-conv [-v loglevel] [config] [fname...]</code></pre><h2>DESCRIPTION</h2>
<p><b>yaz-record-conv</b> is a program that exercises the record conversion sub system. Refer to record_conv.h header.</p> <h2>OPTIONS</h2>
<p>-v <i>level</i></p>
<p>Sets the LOG level to <i>level</i>. Level is a sequence of tokens separated by comma. Each token is a integer or a named LOG item - one of fatal, debug, warn, log, malloc, all, none.</p> <h2>EXAMPLES</h2>
<p>The following backend configuration converts MARC records (ISO2709) to Dublin-Core XML.</p>
 <pre>    &lt;backend name=&quot;F&quot; syntax=&quot;usmarc&quot;&gt;
      &lt;marc inputcharset=&quot;marc-8&quot; inputformat=&quot;marc&quot; outputformat=&quot;marcxml&quot;/&gt;
      &lt;xslt stylesheet=&quot;../etc/MARC21slim2DC.xsl&quot;/&gt;
    &lt;/backend&gt;
    
 </pre> <p>We can convert one of the sample records from YAZ' test directory with:</p>
 <pre>$ ../util/yaz-record-conv record-conv-conf.xml marc6.marc
&lt;?xml version=&quot;1.0&quot;?&gt;
&lt;dc:dc xmlns:dc=&quot;http://purl.org/dc/elements/1.1/&quot;&gt;
  &lt;dc:title&gt;How to program a computer&lt;/dc:title&gt;
  &lt;dc:creator&gt;
    Jack Collins
  &lt;/dc:creator&gt;
  &lt;dc:type&gt;text&lt;/dc:type&gt;
  &lt;dc:publisher&gt;Penguin&lt;/dc:publisher&gt;
  &lt;dc:language&gt;eng&lt;/dc:language&gt;
&lt;/dc:dc&gt;
 </pre>  <h2>FILES</h2>
<p>record_conv.h</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-yaz/">yaz</a>(7)</p> <h2>AUTHORS</h2>
<p><b>Index Data</b></p>
