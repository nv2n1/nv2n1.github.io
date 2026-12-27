---
title: "containerd(8)"
name: "containerd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-containerd/"
description: "containerd"
---

<p>containerd</p>

 <h2>SYNOPSIS</h2>
<p>containerd</p><pre><code>[--address|-a]=[value]
[--config|-c]=[value]
[--log-level|-l]=[value]
[--root]=[value]
[--state]=[value]</code></pre><h2>DESCRIPTION</h2>
<p>containerd is a high performance container runtime whose daemon can be started by using this command. If none of the <i>config</i>, <i>publish</i>, <i>oci-hook</i>, or <i>help</i> commands are specified, the default action of the <b>containerd</b> command is to start the containerd daemon in the foreground.</p>

<p>A default configuration is used if no TOML configuration is specified or located at the default file location. The <i>containerd config</i> command can be used to generate the default configuration for containerd. The output of that command can be used and modified as necessary as a custom configuration.</p>

<p><b>Usage</b>:</p>

<pre>containerd [GLOBAL OPTIONS] command [COMMAND OPTIONS] [ARGUMENTS...]
</pre>

 <h2>GLOBAL OPTIONS</h2>
<p><b>--address, -a</b>=&quot;&quot;: Address for containerd's GRPC server</p>

<p><b>--config, -c</b>=&quot;&quot;: Path to the configuration file (default: &quot;/etc/containerd/config.toml&quot;)</p>

<p><b>--log-level, -l</b>=&quot;&quot;: Set the logging level [trace, debug, info, warn, error, fatal, panic]</p>

<p><b>--root</b>=&quot;&quot;: containerd root directory</p>

<p><b>--state</b>=&quot;&quot;: containerd state directory</p>

  <h2>config</h2>
<p>Information on the containerd config</p>
 <h3>default</h3>
<p>See the output of the default config</p>
 <h3>dump</h3>
<p>See the output of the final main config with imported in subconfig files</p>
 <h3>migrate</h3>
<p>Migrate the current configuration file to the latest version (does not migrate subconfig files)</p>
 <h2>publish</h2>
<p>Binary to publish events to containerd</p>

<p><b>--namespace</b>=&quot;&quot;: Namespace to publish to</p>

<p><b>--topic</b>=&quot;&quot;: Topic of the event</p>
 <h2>oci-hook</h2>
<p>Provides a base for OCI runtime hooks to allow arguments to be injected.</p>
