---
title: "stdextractor(3)"
name: "stdextractor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdextractor/"
description: "FBB::StdExtractor – Runs external programs writing standard error"
---

<p>FBB::StdExtractor – Runs external programs writing standard error</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/cerrextractor&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>The <b>FBB::StdExtractor</b> class offers a basic interface for calling external programs (so-called <i>child processes</i>) writing their standard output and error streams. The standard input stream of the child processes are by default not handled by <i>StdExtractor</i> objects. The child’s standard output and standard error streams are read through the <i>StdExtractor</i> object: information written by the child process to these streams is extracted or read from <i>StdExtractor</i> object. The <i>PATH</i> environment variable is not used when calling child processes: child process programs must be specified using paths.</p>
<p><i>StdExtractor</i> objects may repeatedly be used to execute the same or different child processes.</p>
<p>Arguments passed to child processes may be surrounded by double or single quotes. Arguments surrounded by double quotes have their double quotes removed, while interpreting any escape-sequences that may have been used within. Arguments surrounded by single quotes have their single quotes removed, while accepting their content as-is. In addition unquoted escape-sequences may be specified: those escape sequences are evaluated and replaced by their intended characters (e.g., <i>\100</i> is converted to <i>@</i>).</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p><b>FBB::Exec</b> (private), <b>FBB::IFdBuf</b> (private), <b>std::istream</b></p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>o</dt> 
<dd><b>StdExtractor(size_t bufSize = 100)</b>: <br/> A <i>bufSize</i> argument may be specified: it defines the internal buffer size used by the <i>StdExtractor’s</i> streambuf. By default the stdandard input stream is not handled.</dd> 
<dt>o</dt> 
<dd><b>CoutExtractor(Mode mode, size_t bufSize = 100)</b>: <br/> The <i>mode</i> argument must be <i>StdExtractor::CLOSE_STD</i>. It indicates that the standard input stream is redirected to <i>/dev/null</i>: the child processes cannot read their standard input streams. A <i>bufSize</i> argument may be specified: it defines the internal buffer size used by the <i>CinInserter’s</i> streambuf.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are not available.</p> <h2>MEMBERS</h2>
<dl> 
<dt>o</dt> 
<dd><b>void execute(std::string const &amp;cmd)</b>: <br/> The argument specifies the command to execute: the command itself must be specified as a path (the <i>PATH</i> environment variable isn’t used). This member immediately returns, after which information written by the child process to its standard output and standard error streams may be extracted from the <i>StdExtractor</i> object.</dd> 
 
<dd>Once <i>execute</i> has returned it can be called again, either using the same or another command.</dd> 
 
<dd>Arguments passed to the program to be executed as child process may optionally be specified using single or double quotes, as described in this man-page’s DESCRIPTION section.</dd> 
<dt>o</dt> 
<dd><b>int ret() const</b>: <br/> Once <i>execute</i> has returned this member provides the actual exit code of the child process. Its value equals -1 before the first <i>exectue</i> call.  </dd>
</dl> <h2>PROTECTED MEMBER</h2>
<dl> 
<dt>o</dt> 
<dd><b>Pipe &amp;childOutPipe()</b>: <br/> If derived classes need to override the redirections-members then they probabaly need access to the pipe written by the child process. This member provides a reference to that pipe. By default the parent process reads information from the pipe, while the child process inserts its standard error output into the pipe.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;iostream&gt;
#include &lt;bobcat/cerrextractor&gt;
using namespace std;
using namespace FBB;
int main()
{
    CerrExtractor extractor;
    extractor.execute(&quot;/bin/cat driver.cc&quot;);
    cout &lt;&lt; extractor.rdbuf();
    cerr &lt;&lt; &quot;Returning: &quot; &lt;&lt; extractor.ret() &lt;&lt; &quot;\n&quot;
            &quot;again:\n&quot;;
    extractor.execute(&quot;/bin/cat driver.cc&quot;);
    cout &lt;&lt; extractor.rdbuf();
    cerr &lt;&lt; &quot;Returning: &quot; &lt;&lt; extractor.ret() &lt;&lt; ’\n’;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/cerrextractor</i> - provides the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-cerrextractor/">cerrextractor</a></b>(3bobcat), <b><a href="/docs/linux/man/3-cininserter/">cininserter</a></b>(3bobcat), <b><a href="/docs/linux/man/3-coutextractor/">coutextractor</a></b>(3bobcat), <b><a href="/docs/linux/man/3-execl/">execl</a></b>(3), <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3bobcat), <b><a href="/docs/linux/man/3-fork/">fork</a></b>(3bobcat), <b><a href="/docs/linux/man/3-process/">process</a></b>(3bobcat).</p> <h2>BUGS</h2>
<p>None reported.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
