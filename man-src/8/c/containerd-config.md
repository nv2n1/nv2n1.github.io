---
title: "containerd-config(8)"
name: "containerd-config"
section: "8"
letter: "c"
url: "/docs/linux/man/8-containerd-config/"
description: "containerd-config – information on the containerd config"
---

<p>containerd-config – information on the containerd config</p>
 <h2>SYNOPSIS</h2>
<pre><code>containerd config [command]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>containerd config</i> command has one subcommand, named <i>default</i>, which will display on standard output the default containerd config for this version of the containerd daemon.</p>

<p>This output can be piped to a <b><a href="/docs/linux/man/5-containerd-config-toml/">containerd-config.toml</a>(5)</b> file and placed in <b>/etc/containerd</b> to be used as the configuration for containerd on daemon startup. The configuration can be placed in any filesystem location and used with the <b>--config</b> option to the containerd daemon as well.</p>

<p>See <b><a href="/docs/linux/man/5-containerd-config-toml/">containerd-config.toml</a>(5)</b> for more information on the containerd configuration options.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>default</b></dt> 
<dd>This subcommand will output the TOML formatted containerd configuration to standard output  </dd>
</dl> <h2>BUGS</h2>
<p>Please file any specific issues that you encounter at https://github.com/containerd/containerd.</p>
 <h2>AUTHOR</h2>
<p>Phil Estes estesp@gmail.com ⟨mailto:estesp@gmail.com⟩</p>
 <h2>SEE ALSO</h2>
<p>ctr(8), containerd(8), <a href="/docs/linux/man/5-containerd-config-toml/">containerd-config.toml</a>(5)</p>
