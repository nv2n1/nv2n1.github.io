---
title: "kw-config(1)"
name: "kw-config"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-config/"
description: "kw-config – Manage kw configuration files -"
---

<p>kw-config - Manage kw configuration files -</p> <h2>SYNOPSIS</h2>
<pre><code>kw (g | config)
kw (g | config) [--verbose] [(-g | --global)] &lt;config.option value&gt;
kw (g | config) [--verbose] [(-l | --local)] &lt;config.option value&gt;
kw (g | config) (-s | --show) [&lt;config_target&gt;]...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>kw config</i> feature is an interface to manipulate the configuration files used by kw. This option provides a local and global reference, and it follows the following syntax to identify the target configuration:</p> 
<pre>&lt;config file name&gt;.&lt;valid option for specific config file&gt; &lt;value&gt;
</pre>
<p>You can also use <i>kw config</i> to show all or some of the current configurations displayed in a similar fashion to the <i>git config --list</i> command:</p> 
<pre>kw (g | config) [(-s | \--show)]                    # show all configurations
kw (g | config) (-s | \--show) &lt;config_target&gt;...   # show configurations of target(s)
</pre>
<h2>OPTIONS</h2> <dl> 
<dt><b>-g, --global:</b></dt> 
<dd>Set the <i>&lt;config.option value&gt;</i> to the global configuration.</dd> 
<dt><b>-l, --local:</b></dt> 
<dd>This is the default option, and it sets <i>&lt;config.option value&gt;</i> to the local configuration.</dd> 
<dt><b>-s, --show:</b></dt> 
<dd>Display current configurations.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Display commands executed under the hood.</dd>
</dl><h2>EXAMPLES</h2>
<p>Suppose that you want to enable llvm compilation for your local kernel; you can use:</p> 
<pre>cd &lt;kernel-path&gt;
kw config build.use_llvm yes
</pre>
<p>Let's say you want to enable the visual and sonorous alert (vs). You can use:</p> 
<pre>kw config notification.alert vs
</pre>
<p>If you want to display all configurations you could use:</p> 
<pre>kw config
</pre>
<p>If you want to display deploy configurations you could use:</p> 
<pre>kw config -s deploy
</pre>
<p>In case of any issue, you can try to enable the verbose option:</p> 
<pre>kw config --verbose notification.alert vs
</pre>
