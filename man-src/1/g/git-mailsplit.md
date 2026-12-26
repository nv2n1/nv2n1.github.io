---

title: "git-mailsplit(1)"
name: "git-mailsplit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-mailsplit/"
description: "git-mailsplit – Simple UNIX mbox splitter program"
---

<p>git-mailsplit – Simple UNIX mbox splitter program</p> <h2>SYNOPSIS</h2>
<pre><code>git mailsplit [-b] [-f&lt;nn&gt;] [-d&lt;prec&gt;] [--keep-cr] [--mboxrd]
                -o&lt;directory&gt; [--] [(&lt;mbox&gt;|&lt;Maildir&gt;)...]</code></pre><h2>DESCRIPTION</h2>
<p>Splits a mbox file or a Maildir into a list of files: &quot;0001&quot; &quot;0002&quot; .. in the specified directory so you can process them further from there.</p>

<p><br/>
<b>Important</b></p><p>Maildir splitting relies upon filenames being sorted to output patches in the correct order.</p>
 <h2>OPTIONS</h2>
<p>&lt;mbox&gt;</p>
<p>Mbox file to split. If not given, the mbox is read from the standard input.</p>
<p>&lt;Maildir&gt;</p>
<p>Root of the Maildir to split. This directory should contain the cur, tmp and new subdirectories.</p>
<p>-o&lt;directory&gt;</p>
<p>Directory in which to place the individual messages.</p>
<p>-b</p>
<p>If any file doesn’t begin with a From line, assume it is a single mail message instead of signaling an error.</p>
<p>-d&lt;prec&gt;</p>
<p>Instead of the default 4 digits with leading zeros, different precision can be specified for the generated filenames.</p>
<p>-f&lt;nn&gt;</p>
<p>Skip the first &lt;nn&gt; numbers, for example if -f3 is specified, start the numbering with 0004.</p>
<p>--keep-cr</p>
<p>Do not remove <b>\r</b> from lines ending with <b>\r\n</b>.</p>
<p>--mboxrd</p>
<p>Input is of the &quot;mboxrd&quot; format and &quot;^&gt;+From &quot; line escaping is reversed.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
