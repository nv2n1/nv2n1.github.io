---
title: "function::env_var(3)"
name: "function-env_var"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-env_var/"
description: "function::env_var – Fetch environment variable from current process"
---

<p>function::env_var – Fetch environment variable from current process</p> <h2>SYNOPSIS</h2>
<pre><code>    env_var:string(name:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>name</i></p>
<p>Name of the environment variable to fetch</p> <h2>DESCRIPTION</h2>
<p>Returns the contents of the specified environment value for the current process. If the variable isn't set an empty string is returned.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-envvar</i>(3stap)</p>
