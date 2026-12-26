---
title: "runc-spec(8)"
name: "runc-spec"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-spec/"
description: "runc-spec – create a new specification file"
---

<p><b>runc-spec</b> - create a new specification file</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc spec [option ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>spec</b> command creates the new specification file named <i>config.json</i> for the bundle.</p>

<p>The spec generated is just a starter file. Editing of the spec is required to achieve desired results. For example, the newly generated spec includes an <b>args</b> parameter that is initially set to call the <b>sh</b> command when the container is started. Calling <b>sh</b> may work for an ubuntu container or busybox, but will not work for containers that do not include the <b>sh</b> binary.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--bundle</b>|<b>-b</b> <i>path</i></dt> 
<dd>Set <i>path</i> to the root of the bundle directory.  </dd> 
<dt><b>--rootless</b></dt> 
<dd>Generate a configuration for a rootless container. Note this option is entirely different from the global <b>--rootless</b> option.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>To run a simple &quot;hello-world&quot; container, one needs to set the <b>args</b> parameter in the spec to call hello. This can be done using <b><a href="/docs/linux/man/1-sed/">sed</a></b>(1), <b><a href="/docs/linux/man/1-jq/">jq</a></b>(1), or a text editor.</p>

<p>The following commands will: <br/> - create a bundle for hello-world; <br/> - change the command to run in a container to <b>/hello</b> using <b><a href="/docs/linux/man/1-jq/">jq</a></b>(1); <br/> - run the <b>hello</b> command in a new hello-world container named <b>container1</b>.</p>

<pre>mkdir hello
cd hello
docker pull hello-world
docker export $(docker create hello-world) &gt; hello-world.tar
mkdir rootfs
tar -C rootfs -xf hello-world.tar
runc spec
jq '.process.args |= [&quot;/hello&quot;]' &lt; config.json &gt; new.json
mv -f new.json config.json
runc run container1
</pre>

<p>In the <b>run</b> command above, <b>container1</b> is the name for the instance of the container that you are starting. The name you provide for the container instance must be unique on your host.</p>

<p>An alternative for generating a customized spec config is to use <b>oci-runtime-tool</b>; its sub-command <b>oci-runtime-tool generate</b> has lots of options that can be used to do any customizations as you want. See runtime-tools ⟨https://github.com/opencontainers/runtime-tools⟩ to get more information.</p>

<p>When starting a container through <b>runc</b>, the latter usually needs root privileges. If not already running as root, you can use <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8), for example:</p>

<pre>sudo runc start container1
</pre>

<p>Alternatively, you can start a rootless container, which has the ability to run without root privileges. For this to work, the specification file needs to be adjusted accordingly. You can pass the <b>--rootless</b> option to this command to generate a proper rootless spec file.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc-run/">runc-run</a></b>(8), <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>
