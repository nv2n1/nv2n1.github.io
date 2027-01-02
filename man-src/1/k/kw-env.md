---
title: "kw-env(1)"
name: "kw-env"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-env/"
description: "kw-env – kw environment manager -"
---

<p>kw-env - kw environment manager -</p> <h2>SYNOPSIS</h2>
<pre><code>kw (env) [(-c | --create) &lt;NAME&gt;]
kw (env) [(-u | --use) &lt;NAME&gt;]
kw (env) [(-d | --destroy &lt;NAME&gt;)]
kw (env) [(-l | --list)]
kw (env) [(-e | --exit-env)]
kw (env) [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p>When working with the Linux kernel, we might want to run different tests to fix some specific issues. One typical example is when a developer works with 64-bit architecture but has to check if the 32-bit compilation works fine; this effort requires changes in the config file and other parts. Another case is when a developer uses the same kernel for a test machine with configuration X, but they also need to check another device with configuration Y. kw env makes the developer's life easier by isolating multiple contexts in their environment.</p>
<p>When you create a new env, kw will isolate:</p>
<p>1. All kw configs per env. This means that you can have one dedicated configuration per env;</p>
<p>2. Associate the kernel config file with the new env. In other words, in the same kernel, you can have different kernel configs file per env;</p> <dl> 
<dt>3.</dt> 
<dd>Isolate compiled file per env.</dd>
</dl><p><b>Note:</b></p> <p>kw does not support the concept of global env. You must have one env per kernel repository.</p><h2>OPTIONS</h2> <dl> 
<dt><b>-c, --create &lt;ENV_NAME&gt;:</b></dt> 
<dd>The create parameter expects a string to be used as an env name. When kw create a new env it instantiates the current kw configurations to the new env.</dd> 
<dt><b>-u, --use &lt;ENV_NAME&gt;:</b></dt> 
<dd>Change from one env to another previously created.</dd> 
<dt><b>-d, --destroy &lt;ENV_NAME&gt;:</b></dt> 
<dd>The destroy parameter expects a string with the name of the env you want to destroy.</dd> 
<dt><b>-l, --list:</b></dt> 
<dd>It shows all envs created via <i>--create</i> option.</dd> 
<dt><b>-e, --exit-env:</b></dt> 
<dd>Allow users to &quot;exit&quot; the env feature. If the user is using a specific env and doesn't want to use it anymore, the <i>--exit-env</i> option will remove all symbolic links and copy the current env's configuration files to the .kw.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode is an option that causes the kw program to display debug messages to track its progress. This functionality is very useful during the debugging process, allowing you to identify possible errors more easily.</dd>
</dl><h2>EXAMPLES</h2>
<p>If you want to create a new env, you can use:</p> 
<pre>cd &lt;kernel-path&gt;
kw env --create MY_NEW_ENV
kw env --create 32-BIT-COMPILATION
</pre>
<p>If you want to create a new env, you can use:</p> 
<pre>kw env --use 32-BIT-COMPILATION
</pre>
<p>If you want to destroy an environment:</p> 
<pre>kw env --destroy MY_NEW_ENV
kw env --destroy 32-BIT-COMPILATION
</pre>
<p>If you want to list the available envs:</p> 
<pre>kw env --list
</pre>
<p>If you want to exit the env feature:</p> 
<pre>kw env --exit-env
</pre>
