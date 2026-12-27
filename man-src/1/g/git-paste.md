---
title: "git-paste(1)"
name: "git-paste"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-paste/"
description: "git-paste – Send patches to pastebin for chat conversations"
---

<p><b>git-paste</b> - Send patches to pastebin for chat conversations</p> <h2>SYNOPSIS</h2>
<pre><code>git-paste &lt;git format-patch options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Send patches to pastebin for chat conversations using pastebinit. The syntax highlighting will be set to 'diff'.</p> <h2>OPTIONS</h2>
<p>&lt;git format-patch options&gt;</p>
<p>All options are passed directly to <b>git format-patch</b>. Given no arguments, <b>git-paste</b> passes <b>@{u}</b> to <b>git format-patch</b>.</p> <h2>CONFIGURATION</h2>
<p>The pastebinit software chooses the most appropriate pastebin site for your operating system and the pastebinit documentation <i>https://manpages.debian.org/pastebinit</i> contains details of how to configure it to use a different site.</p> <h2>EXAMPLES</h2>
<p>Pastebin the patches between the current branch and its upstream:</p>
<dl> 
 
<dd> <pre>$ git paste
$ git paste @{u}</pre> </dd> 
 

</dl>
<p>Pastebin the latest commit:</p>
<dl> 
 
<dd> <pre>$ git paste -1</pre> </dd> 
 

</dl>
<p>Pastebin the latest three commits:</p>
<dl> 
 
<dd> <pre>$ git paste -3</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Paul Wise &lt;<i>pabs3@bonedaddy.net</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
