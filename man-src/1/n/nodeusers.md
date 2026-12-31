---

title: "nodeusers(1)"
name: "nodeusers"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nodeusers/"
description: "nodeusers – URONode user information lookup program"
---

<p>nodeusers – URONode user information lookup program</p> <h2>SYNOPSIS</h2>
<pre><code>nodeusers [-a] [-i] [-l]</code></pre><h2>DESCRIPTION</h2>
<p><b>Nodeusers</b> displays information about current URONode users.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Tells nodeusers to use a plain &lt;CR&gt; as end-of-line. This is useful if nodeusers is called from ax25d.</dd> 
<dt><b>-i</b></dt> 
<dd>Tells nodeusers to use a &lt;CR&gt;&lt;LF&gt; pair as end-of-line sequence and also to wait for one line of input before sending the user data. This should be used if nodeusers is used in an internet environment (eg. as a fingerd replacement).</dd> 
<dt><b>-l</b></dt> 
<dd>Enables logging of errors to the system logging facility.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/var/ax25/node/loggedin</b></dt> 
<dd>Database of current users.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>uronode</b>(8)</p> <h2>AUTHOR</h2>
<p>Brian Rogers N1URO &lt;n1uro@n1uro.com&gt; <br/> Stefano Noferi IZ5AWZ &lt;iz5awz@radio-ge.cnuce.cnr.it&gt; <br/> Tomi Manninen OH2BNS &lt;tpmannin@cc.hut.fi&gt;</p>
