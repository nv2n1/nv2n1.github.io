---
title: "kw-remote(1)"
name: "kw-remote"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-remote/"
description: "kw-remote – Manage set of tracked test machines -"
---

<p>kw-remote - Manage set of tracked test machines -</p> <h2>SYNOPSIS</h2>
<pre><code>kw remote [-v | --verbose]
kw remote [--global] --add &lt;name&gt; &lt;user&gt;@&lt;remote&gt;[:&lt;port&gt;]
kw remote [--global] --remove &lt;name&gt;
kw remote [--global] --rename &lt;old-name&gt; &lt;new-name&gt;
kw remote [--global] --list
kw remote [--global] -s&lt;name&gt; | --set-default=&lt;name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Manage the set of test machines (&quot;remotes&quot;) you want kw to have easy access. This feature directly interacts with kw configuration for remote available locally at <i>.kw/remote.config</i> or globally at <i>~/.config/kw/remote.config</i>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--add &lt;name&gt; &lt;remote-address&gt;:</b></dt> 
<dd>Adds a remote named &lt;name&gt; for the test machine at &lt;remote-address&gt;. Notice that &lt;remote_address&gt; must follow the pattern <i>&lt;user&gt;@&lt;remote&gt;[:&lt;port&gt;]</i> where <i>remote</i> can be an IP or a name server and <i>:&lt;port&gt;</i> is optional (default port is 22).</dd> 
<dt><b>--remove &lt;name&gt;:</b></dt> 
<dd>Remove the remote named &lt;name&gt;.</dd> 
<dt><b>--rename &lt;old-name&gt; &lt;new-name&gt;:</b></dt> 
<dd>Rename the remote named &lt;old-name&gt; to &lt;new-name&gt;. If you try a name already in use, kw will fail with a message.</dd> 
<dt><b>--list:</b></dt> 
<dd>List all available remotes.</dd> 
<dt><b>--global:</b></dt> 
<dd>Force use global config file instead of the local one.</dd> 
<dt><b>-s&lt;name&gt;, --set-default=&lt;name&gt;:</b></dt> 
<dd>Set default remote to remote named &lt;name&gt;.</dd> 
<dt><b>-v, --verbose:</b></dt> 
<dd>Be a little more verbose and show remote url after name.</dd>
</dl><h2>EXAMPLES</h2>
<p>In case you want <b>kw</b> to track a new test machine, you can use:</p> 
<pre>cd &lt;kernel-path&gt;
kw remote --add origin root@my-test-machine
</pre>
<p>If you do not use port 22, you can use:</p> 
<pre>kw remote --add my-x86-test-system root@my-test-machine:5555
</pre>
<p>If you want to remove some remote:</p> 
<pre>kw remote --remove origin
</pre>
<p>If you want to rename:</p> 
<pre>kw remote --rename origina arm-device
</pre>
<p>You can also list all your available remotes via:</p> 
<pre>kw remote --list
</pre>
<p>If you want to set the default remote:</p> 
<pre>kw remote --set-default=new-default-remote
</pre>
