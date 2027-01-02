---
title: "postal-list(1)"
name: "postal-list"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postal-list/"
description: "postal-list – program to show how postal expands user names"
---

<p>postal-list – program to show how postal expands user names</p>
 <h2>SYNOPSIS</h2>
<pre><code>postal-list user-list-filename conversion-filename</code></pre><h2>DESCRIPTION</h2>
<p>This program shows the expansion that the <b>postal</b> program uses on email addresses. This can be used to make sure that you're configuration files do what you expect them to, and can also be used to produce a list of user-names for an account creation script (in case you want to create a million test accounts in a conveniant fashion).</p>
<p>The <b>user-list-filename</b> is the name of a file which contains a list of user's email addresses. This can be just user-names or fully qualified email addresses.</p>
<p>The <b>conversion-filename</b> parameter will be the name of a file containing the conversions to apply to email addresses. Each line in the file can either be a comment (starting with &quot;#&quot;) or is to contain two parameters. The first parameter is the regular expression. For each email that is to be sent a randomly selected user-name will be checked against all regular expressions, the first match will determine the translation that is to be applied. The translation will be the second parameter on the line. It will contain a number of &quot;.&quot; characters specifying characters in the name that are not to be translated. To specify the translations a range of characters can be specified inside square brackets. For example to have every address starting with &quot;a&quot; have a character from &quot;01234567890abc&quot; as it's second character and a character from &quot;xyz&quot; as it's third character you would have the following: <b>^a .[0-9abc][xyz]</b></p>
 <h2>RETURN CODES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>No Error</dd> 
<dt><b>1</b></dt> 
<dd>Bad Parameters  </dd>
</dl> <h2>AUTHOR</h2>
<p>This program, it's manual page, and the Debian package were written by Russell Coker &lt;russell@coker.com.au&gt;.</p>
 <h2>AVAILABILITY</h2>
<p>The source is available from http://doc.coker.com.au/projects/postal/ .</p>
<p>See http://etbe.coker.com.au/category/benchmark for further information.</p>
 <h2>SEE ALSO</h2>
<p><b>postal</b>(8),<b>rabid</b>(8),<b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)</p>
