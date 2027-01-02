---
title: "makechs(1)"
name: "makechs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makechs/"
description: "makechs – A program that can be used to create additional translation tables for use by JamNNTPd."
---

<p>makechs – A program that can be used to create additional translation tables for use by JamNNTPd.</p> <h2>SYNOPSIS</h2>
<pre><code>makechs &lt;fromchrs&gt; &lt;destchrs&gt; &lt;frommap&gt; [&lt;destmap&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The *.chs files in the &quot;xlat&quot; and &quot;unicode/xlat&quot; directories are character set translation tables in the GoldED+ format. The files were created from mappings files found at this URL:</p>
<dl> 
<dt>http://www.unicode.org/Public/MAPPINGS/</dt> 
 
<dt>Fallback sequences for characters that do not exist in the target charset were taken from Markus Kuhn's transliteration tables found at the URL below:</dt> 
 
<dt>http://www.cl.cam.ac.uk/~mgk25/download/transtab.tar.gz</dt> 
 
<dt>If you want to create additional translation tables, you can easily do so using this utility.</dt> 

</dl> <h2>OPTIONS</h2>
<p>A summary of options is included below:</p>
<dl> 
<dt><b>&lt;fromchrs&gt;</b></dt> 
<dd>The fidonet name of the charset you want to convert from.</dd> 
<dt><b>&lt;destchrs&gt;</b></dt> 
<dd>The fidonet name of the charset you want to convert to.</dd> 
<dt><b>&lt;frommap&gt;</b></dt> 
<dd>The Unicode mappings file for the source charset.</dd> 
<dt><b>&lt;destmap&gt;</b></dt> 
<dd>The Unicode mappings file for the destination charset. If you don't supply a mappings file, makechs will instead create a chs file that converts the source charset to utf-8.</dd> 
<dt>The output of makechs is written to the console and needs to be redirected to the desired file.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>jamnntpd(1).</b></p> <h2>AUTHOR</h2>
<p>makechs was written by Johan Billing &lt;billing@df.lth.se&gt;.</p>
<p>This manual page was written by Robert James Clay &lt;jame@rocasa.us&gt;, for the Debian project (but may be used by others).</p>
