---

title: "exempi(1)"
name: "exempi"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exempi/"
description: "exempi – command line tool to manipulate XMP metadata"
---

<p>exempi – command line tool to manipulate XMP metadata</p>
 <h2>SYNTAX</h2>
<p>exempi { -h | [ -R ] [ -X ] [ -x [ -p ] ] [ { -w | -o &lt;file&gt; } ] [ { -g &lt;prop_name&gt; | -s &lt;prop_name&gt; -v &lt;value&gt; } ] } &lt;files&gt;</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-h: show this help</dt> 
 
<dt>-R: don't reconcile</dt> 
 
<dt>-x: dump XML</dt> 
 
<dt>-p: wrap XML packet wrapper. Only for -x.</dt> 
 
<dt>-X: file(s) is XMP</dt> 
 
<dt>-w: write in place. Only for -s. Not compatible with -o.</dt> 
 
<dt>-o &lt;file&gt;: file to write the output to.</dt> 
 
<dt>-n &lt;ns&gt; &lt;prefix&gt;: set the prefix for a namespace.</dt> 
 
<dt>-g &lt;prop_name&gt;: retrieve the value with prop_name.</dt> 
 
<dt>-s &lt;prop_name&gt; -v &lt;value&gt;: retrieve or get the value.</dt> 
 
<dt>&lt;files&gt; the files to read from.</dt> 

</dl> <h2>SECURITY</h2>
<p>The source code hasn't been audited for security. The command line tool doesn't have a strong input sanity checking easier.</p>
<p>Be careful not to run the tool as super-user. Be careful if you decide to use it in an online (web) application.</p>
<p>Patches and suggestions welcome.</p>
 <h2>AUHTORS</h2>
<p>Exempi is written by Hubert Figuiere</p>
<p>It contains the XMP SDK written by Adobe Systems Inc.</p>
 <h2>LICENSE</h2>
<p>Exempi is licensed under the BSD license.</p>
