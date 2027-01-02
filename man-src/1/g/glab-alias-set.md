---
title: "glab-alias-set(1)"
name: "glab-alias-set"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glab-alias-set/"
description: "glab-alias-set – Set an alias for a longer command."
---

<p>glab-alias-set – Set an alias for a longer command.</p>

 <h2>SYNOPSIS</h2>
<pre><code>glab alias set '' [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Declare a word as an alias for a longer command.</p>

<p>Your expansion might include arguments and flags. If your expansion includes positional placeholders such as '$1' or '$2', any extra arguments that follow the invocation of an alias are inserted appropriately.</p>

<p>Specify '--shell' in your alias to run it through 'sh', a shell converter. Shell conversion enables you to compose commands with &quot;|&quot; or redirect with &quot;&gt;&quot;, with these caveats:</p>
<ul> <li>Any extra arguments following the alias are not passed to the expanded expression arguments by default.</li> <li>You must explicitly accept the arguments using '$1', '$2', and so on.</li> <li>Use '$@' to accept all arguments.  </li>
</ul>
<p>For Windows users only:</p>
<ul> <li>On Windows, shell aliases are executed with 'sh' as installed by Git For Windows. If you installed Git in some other way in Windows, shell aliases might not work for you.</li> <li>Always use quotation marks when defining a command, as in the examples.   </li>
</ul> <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--shell</b>[=false] 	Declare an alias to be passed through a shell interpreter.</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--help</b>[=false] 	Show help for this command.</p>

 <h2>EXAMPLE</h2>
<pre>$ glab alias set mrv 'mr view'
$ glab mrv -w 123
# glab mr view -w 123
$ glab alias set createissue 'glab create issue --title &quot;$1&quot;'
$ glab createissue &quot;My Issue&quot; --description &quot;Something is broken.&quot;
# =&gt; glab create issue --title &quot;My Issue&quot; --description &quot;Something is broken.&quot;
$ glab alias set --shell igrep 'glab issue list --assignee=&quot;$1&quot; | grep $2'
$ glab igrep user foo
# glab issue list --assignee=&quot;user&quot; | grep &quot;foo&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>glab-alias(1)</b></p>
