---

title: "kdesvn(1)"
name: "kdesvn"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kdesvn/"
description: "kdesvn – A Subversion client by KDE (standalone application)"
---

<p>kdesvn – A Subversion client by KDE (standalone application)</p> <h2>SYNOPSIS</h2>
<pre><code>kdesvn [options] exec &lt;command&gt; [URL]</code></pre><h2>DESCRIPTION</h2>
<p>A Subversion client by KDE (standalone application)</p> <h2>OPTIONS</h2> <h3>Arguments:</h3>
<p><i>exec</i> &lt;command&gt;</p>
<p>Execute subversion command (&quot;exec help&quot; for more information, opens KDE Help Center)</p>
<p><i>URL</i></p>
<p>Path to local working copy or a repository.</p> <h3>Options:</h3>
<p><b>-r startrev[:endrev]</b></p>
<p>Execute single subversion command on specific revision(-range)</p>
<p><b>-R</b></p>
<p>Ask for revision when executing single command</p>
<p><b>-f</b></p>
<p>Force operation</p>
<p><b>-o &lt;file&gt;</b></p>
<p>Save output of subversion command (eg “cat”) into file &lt;file&gt;</p>
<p><b>-l &lt;number&gt;</b></p>
<p>Limit log output to &lt;number&gt;</p> <h2>EXAMPLE</h2>
<p>kdesvn file:///<i>path/to/local/working/copy</i></p>
<p>kdesvn http://<i>remote/svn/project/trunk</i></p> <h2>SEE ALSO</h2>
<p>Full user documentation is available through the KHelpCenter. You can also enter the URL <i>help:/kdesvn/</i> directly into Konqueror or you can run <i>`khelpcenter help:/kdesvn/'</i> from the command-line.</p>
<p>kf5options(7)</p>
<p>qt5options(7)</p> <h2>AUTHORS</h2> <pre>Rajko Albrecht &lt;ral@alwins-world.de&gt;</pre> <h2>AUTHOR</h2>
<p><b>Rajko Albrecht</b> &lt;ral@alwins-world.de&gt;</p>
<p>Author.</p>
