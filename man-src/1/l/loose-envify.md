---

title: "loose-envify(1)"
name: "loose-envify"
section: "1"
letter: "l"
url: "/docs/linux/man/1-loose-envify/"
description: "loose-envify – replace Node.js environment variables with plain strings"
---

<p><b>loose-envify</b> - replace Node.js environment variables with plain strings</p> <h2>SYNOPSIS</h2>
<pre><code>loose-envify &lt;javascript_source_file.js&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Performs a Javascript source-to-source transformation (transpiling), that efficiently replaces Node.js process.env environment variables with plain strings. This makes the environment variable checks faster and easier to optimize out.</p> <h2>EXAMPLES</h2>
<p>Running this source code:</p> <pre>if (process.env.NODE_ENV === &quot;development&quot;) {
  console.log('development only')
}</pre> <p>through loose-envify:</p> <pre>loose-envify index.js &gt; bundle.js</pre> <p>with NODE_ENV set to production results in:</p> <pre>if (&quot;production&quot; === &quot;development&quot;) {
  console.log('development only')
}</pre> <p>which, when run through a minifier, would be stripped out completely.</p>
<p>However, if you run the same script through loose-envify with NODE_ENV set to development it gives:</p> <pre>if (&quot;development&quot; === &quot;development&quot;) {
  console.log('development only')
}</pre> <p>The if statement will evaluate to true, so the code won't be removed.</p> <h2>AUTHOR</h2>
<p>Andres Suarez <b>&lt;zertosh@gmail.com&gt;</b></p> <h2>COPYRIGHT</h2>
<p>This manual page was written by Paolo Greppi <b>&lt;paolo.greppi@libpf.com&gt;</b> for the Debian project (and may be used by others), also based on material from the envify README (https://github.com/hughsk/envify) by Hugh Kennedy <b>&lt;hughskennedy@gmail.com&gt;</b> and the envify contributors.</p>
