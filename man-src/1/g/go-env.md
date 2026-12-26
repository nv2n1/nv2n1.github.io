---

title: "go-env(1)"
name: "go-env"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-env/"
description: "go-env – print Go environment information"
---

<p>go-env – print Go environment information</p> <h2>SYNOPSIS</h2>
<pre><code>go env [-json] [-changed] [-u]
    [-w] [var ...]</code></pre><h2>DESCRIPTION</h2>
<p>Env prints Go environment information.</p>
<p>By default env prints information as a shell script (on Windows, a batch file). If one or more variable names is given as arguments, env prints the value of each named variable on its own line.</p>
<p>The <b>-json</b> flag prints the environment in JSON format instead of as a shell script.</p>
<p>The <b>-u</b> flag requires one or more arguments and unsets the default setting for the named environment variables, if one has been set with `go env <b>-w</b>'.</p>
<p>The <b>-w</b> flag requires one or more arguments of the form NAME=VALUE and changes the default settings of the named environment variables to the given values.</p>
<p>The <b>-changed</b> flag prints only those settings whose effective value differs from the default value that would be obtained in an empty environment with no prior uses of the <b>-w</b> flag.</p>
<p>For more about environment variables, see `go help environment'.</p> <h2>AUTHOR</h2>
<p>This manual page was created using help2man and afterwards updating the output. It is maintained by the Debian Go Compiler Team &lt;team+go-compiler@tracker.debian.org&gt; for the Debian project (and may be used by others).</p>
