---

title: "kf5kross(1)"
name: "kf5kross"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kf5kross/"
description: "kf5kross – KDE application to run kross scripts."
---

<p>kf5kross – KDE application to run kross scripts.</p> <h2>SYNOPSIS</h2>
<pre><code>kf5kross [-h, --help] [-v, --version] [--author] [--license] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>kf5kross</b> executes kross scripts written in KDE JavaScript, Python, Ruby, Java(TM) and Falcon.</p>
<p>This command line tool is used for any non-GUI scripts, e.g. Calligra Sheets has some of these.</p> <h2>OPTIONS</h2>
<p><b>-h</b><b>--help</b></p>
<p>Show help about options.</p>
<p><b>-v</b><b>--version</b></p>
<p>Show version information.</p>
<p><b>--author</b></p>
<p>Show author information.</p>
<p><b>--license</b></p>
<p>Show license information.</p>
<p><b>file</b>...</p>
<p>The files with the scripts to run.</p> <h2>USAGE</h2>
<p><b>kf5kross</b> <i>file</i> runs the script in <i>file</i> after loading the interpreter plugin for the script language (detected by filename suffix).</p>
<p>To interpret other languages than KDE JavaScript, <i>kdebindings</i> must be installed.</p> <h2>SEE ALSO</h2>
<p><i>kf5options</i>(7), <i>qt5options</i>(7), <i><a href="/docs/linux/man/1-python/">python</a></i>(1), <i><a href="/docs/linux/man/1-ruby/">ruby</a></i>(1), <i><a href="/docs/linux/man/1-kjs5/">kjs5</a></i>(1), <i><a href="/docs/linux/man/1-java/">java</a></i>(1), <i><a href="/docs/linux/man/1-falcon/">falcon</a></i>(1)</p>
<p>Look at <i>http://kross.dipe.org/solution.html</i> for more information and tutorials.</p> <h2>BUGS</h2>
<p>Please use <b>KDE's bugtracker</b>[1] to report bugs.</p> <h2>AUTHOR</h2>
<p><b>Sebastian Sauer</b> &lt;mail@dipe.org&gt;</p>
<p>Author.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>KDE's bugtracker</dd>
</dl>
<p>https://bugs.kde.org</p>
