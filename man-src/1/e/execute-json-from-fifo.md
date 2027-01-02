---
title: "execute-json-from-fifo(1)"
name: "execute-json-from-fifo"
section: "1"
letter: "e"
url: "/docs/linux/man/1-execute-json-from-fifo/"
description: "execute-json-from-fifo – Read a fifo stream of POSIX commands serialized as JSON and run them."
---

<p>execute-json-from-fifo – Read a fifo stream of POSIX commands serialized as JSON and run them.</p> <h2>SYNOPSIS</h2>
<pre><code>execute-json-from-fifo FIFO</code></pre><h2>DESCRIPTION</h2>
<p>This is a very simple script which executes commands passed as JSON to a given named pipe. This is useful when one needs to create a super-privileged container which is able to run commands on the host system. It can also be used when one needs to give a container the ability to launch commands as a non-privileged user on the host.</p>
<p>To launch this script run:</p>

 <pre>$ execute-json-from-fifo PATH_TO_NAMED_PIPE</pre> 
<p>You can now send commands to the pipe. The protocol is as follows:</p>

 <pre>{&quot;command&quot;:[&quot;echo&quot;, &quot;some&quot;, &quot;command&quot;], &quot;stdin&quot;:&quot;path&quot;, &quot;stdout&quot;:&quot;path&quot;, &quot;stderr&quot;:&quot;path&quot;, &quot;cwd&quot;:&quot;path&quot;, &quot;env&quot;:{&quot;ENVVAR&quot;:&quot;value&quot;}}</pre> 
<p>Note: the protocol is newline delimited. So never include new-lines in the command objects.</p>
<p>stdin, stdout, stderr, cwd and env are all optional.</p>
<p>Passing [&quot;exit&quot;] to command stops the script.</p> <h2>AUTHOR</h2>
<p>Timothy Hobbs (timothy.hobbs.cz)</p>
