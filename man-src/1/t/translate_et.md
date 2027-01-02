---
title: "translate_et(1)"
name: "translate_et"
section: "1"
letter: "t"
url: "/docs/linux/man/1-translate_et/"
description: "translate_et – Translates numbered error codes into text messages"
---

<p>translate_et – Translates numbered error codes into text messages</p> <h2>SYNOPSIS</h2>
<pre><code>translate_et &lt;error number&gt;+</code></pre><h2>DESCRIPTION</h2>
<p>The <b>translate_et</b> command translates each specified error number into a text message.</p>
<p>This command does not use the syntax conventions of the AFS command suites. Provide the command name in full.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&lt;<i>error number</i>&gt;+</dt> 
<dd>Specifies each error number to translate.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command translates the error numbers 1 and 4:</p>

<pre>   % translate_et 1 4
   1 ().1 = Not owner
   4 ().4 = Interrupted system call
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>None</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
