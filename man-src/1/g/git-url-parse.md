---
title: "git-url-parse(1)"
name: "git-url-parse"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-url-parse/"
description: "git-url-parse – Parse and extract git URL components"
---

<p>git-url-parse – Parse and extract git URL components</p> <h2>SYNOPSIS</h2>
<pre><code>git url-parse [-c &lt;component&gt;] [--] &lt;url&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Git supports many ways to specify URLs, some of them non-standard. For example, git supports the scp style [user@]host:[path] format. This command eases interoperability with git URLs by enabling the parsing and extraction of the components of all git URLs.</p>
<p>Any syntactically valid URL is parsed, even if the scheme is not one git supports for fetching or pushing.</p> <h2>OPTIONS</h2>
<p><b>-c</b> <i>&lt;component&gt;</i>, <b>--component</b> <i>&lt;component&gt;</i></p>
<p>Extract the <i>&lt;component&gt;</i> component from the given Git URLs. <i>&lt;component&gt;</i> can be one of: <b>scheme</b>, <b>user</b>, <b>password</b>, <b>host</b>, <b>port</b>, <b>path</b>.</p> <h2>OUTPUT</h2>
<p>When <b>--component</b> is given, the requested component of each URL is printed on its own line, in the order the URLs were given. If the URL has no such component (for example, a port in a URL that does not specify one), an empty line is printed in its place.</p>
<p>When <b>--component</b> is not given, no output is produced. The exit status is zero if every URL parses successfully and non-zero otherwise, allowing the command to be used purely as a validator.</p> <h2>EXAMPLES</h2>
<p>•Print the host name:</p> <pre>$ git url-parse --component host https://example.com/user/repo
example.com</pre>  
<p>•Print the path:</p> <pre>$ git url-parse --component path https://example.com/user/repo
/user/repo
$ git url-parse --component path example.com:~user/repo
~user/repo
$ git url-parse --component path example.com:user/repo
/user/repo</pre>  
<p>•Validate URLs without outputting anything:</p> <pre>$ git url-parse https://example.com/user/repo example.com:~user/repo</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-clone/">git-clone</a></b>(1), <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
