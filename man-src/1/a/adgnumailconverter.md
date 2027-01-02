---
title: "adgnumailconverter(1)"
name: "adgnumailconverter"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adgnumailconverter/"
description: "ADGNUMAILCONVERTER – Convert GNUMail addresses to Addresses format"
---

<p>ADGNUMAILCONVERTER – Convert GNUMail addresses to Addresses format</p> <h2>SYNOPSIS</h2>
<pre><code>adgnumailconverter [filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>adgnumailconverter</b> converts old GNUMail addresses to Addresses format.</p>
<p>The program uses the following heuristic to split GNUMail's name field into Addresses's first/last name fields:</p>
<dl> 
<dt>1.</dt> 
<dd>Name contains a &quot;,&quot;: Split it at the &quot;,&quot; and put the first part into last name and the second part into first name.</dd>
</dl>
<p> <br/> &quot;Mueller, Fritz&quot; -&gt; &quot;Mueller&quot;, &quot;Fritz&quot;</p>
<dl> 
<dt>2.</dt> 
<dd>Name doesn't contain a &quot;,&quot;: Split it at spaces and put the last part into last name and everything else into first name.</dd>
</dl>
<p> <br/> &quot;Johnny B. Goode&quot; -&gt; &quot;Goode&quot;, &quot;Johnny B.&quot;</p> <h2>OPTIONS</h2>
<p>adgnumailconverter only takes the filename of the GNUstep address book to convert (usually ~/GNUstep/Library/GNUMail/AddressBook).</p> <h2>SEE ALSO</h2>
<p><b>http://giesler.biz/bjoern/English/Software.html</b> <br/> <b>http://www.gnustep.org/</b></p> <h2>AUTHOR</h2>
<p>Addresses for GNUstep was written by Bjoern Giesler.</p>
<p>This manual page was written by Hubert Chan for the Debian project (but may be used by others).</p>
