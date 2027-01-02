---
title: "toolbox.conf(5)"
name: "toolbox-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-toolbox-conf/"
description: "toolbox.conf – Toolbox configuration file"
---

<p>toolbox.conf – Toolbox configuration file</p>
 <h2>DESCRIPTION</h2>
<p>Persistently overrides the default behaviour of <b>toolbox(1)</b>. The syntax is TOML and the names of the options match their command line counterparts. Currently, the only supported section is <i>general</i>.</p>
 <h2>OPTIONS</h2>
<p><b>distro</b> = &quot;DISTRO&quot;</p>

<p>Create a toolbox container for a different operating system DISTRO than the host. Cannot be used with <b>image</b>.</p>

<p><b>image</b> = &quot;NAME&quot;</p>

<p>Change the NAME of the image used to create the toolbox container. This is useful for creating containers from custom-built images. Cannot be used with <b>distro</b> and <b>release</b>.</p>

<p>If NAME does not contain a registry, the local image storage will be consulted, and if it's not present there then it will be pulled from a suitable remote registry.</p>

<p><b>release</b> = &quot;RELEASE&quot;</p>

<p>Create a toolbox container for a different operating system RELEASE than the host. Cannot be used with <b>image</b>.</p>
 <h2>FILES</h2>
<p>The following locations are looked up in increasing order of priority:</p>

<p><b>/etc/containers/toolbox.conf</b></p>

<p>This is meant to be provided by the operating system distributor or the system administrator, and affects all users on the host.</p>

<p>Fields specified here can be overridden by any of the files below.</p>

<p><b>$XDG_CONFIG_HOME/containers/toolbox.conf</b></p>

<p>This is meant for user-specific changes. Fields specified here override any of the files above.</p>
 <h2>EXAMPLES</h2> <h3>Override the default operating system distro:</h3>
<pre>[general]
distro = &quot;fedora&quot;
release = &quot;36&quot;
</pre>
 <h3>Override the default image:</h3>
<pre>[general]
image = &quot;registry.fedoraproject.org/fedora-toolbox:36&quot;
</pre>
 <h2>SEE ALSO</h2>
<p><b>toolbox(1)</b>, <b>toolbox-create(1)</b></p>
