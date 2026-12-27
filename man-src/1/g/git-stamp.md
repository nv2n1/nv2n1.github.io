---
title: "git-stamp(1)"
name: "git-stamp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-stamp/"
description: "git-stamp – Stamp the last commit message"
---

<p><b>git-stamp</b> - Stamp the last commit message</p> <h2>SYNOPSIS</h2>
<pre><code>git stamp [&lt;options&gt;] &lt;id&gt; [&lt;messages&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Lets you amend the last commit with a stamp message.</p>
<p>The command appends a message with its identifier to the last commit message. <br/> By default all stamps are appended as a new paragraph to the commit message. <br/> You can change this behavior by using the --replace flag. <br/> With this flag, all the related stamps with the same identifier will be removed first before the new one gets appended.</p>
<p><b>WARNING!</b> If a commit message without stamp have a line starting with the same identifier, it will be interpreted as a stamp</p> <h2>OPTIONS</h2>
<p>-r, --replace</p>
<dl> 
 
<dd> <pre>Replace all previous stamps in the last commit message that have the same identifier
The identifier is case insensitive for this replacement</pre> </dd> 
 

</dl> <h2>EXAMPLES</h2>
<p>Commit message is</p>
<dl> 
 
<dd> <pre>| Fix timezone bug</pre> </dd> 
 

</dl>
<p>Reference the issues numbers from your bug tracker</p>
<dl> 
 
<dd> <pre>$ git stamp Issue FOO-123
$ git stamp Issue FOO-456 \#close
| Fix timezone bug
|
| Issue FOO-123
|
| Issue FOO-456 #close</pre> </dd> 
 

</dl>
<p>Link to its review page</p>
<dl> 
 
<dd> <pre>$ git stamp Review https://reviews.foo.org/r/4567/
| Fix timezone bug
|
| Issue FOO-123
|
| Issue FOO-456 #close
|
| Review https://reviews.foo.org/r/4567/</pre> </dd> 
 

</dl>
<p>Replace previous issues with a new one <br/> (Note that the identifier is case insensitive)</p>
<dl> 
 
<dd> <pre>$ git stamp --replace issue BAR-123
| Fix timezone bug
|
| Review https://reviews.foo.org/r/4567/
|
| issue BAR-123</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Damien Tardy-Panis &lt;<i>damien@tardypad.me</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
