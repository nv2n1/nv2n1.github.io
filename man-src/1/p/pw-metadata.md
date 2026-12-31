---

title: "pw-metadata(1)"
name: "pw-metadata"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-metadata/"
description: "pw-metadata – The PipeWire metadata"
---

<p>pw-metadata – The PipeWire metadata</p>
 <h2>SYNOPSIS</h2>
<pre><code>pw-metadata [options] [id [key [value [type ] ] ] ]</code></pre><h2>DESCRIPTION</h2>
<p>Monitor, set and delete metadata on PipeWire objects.</p>

<p>Metadata are key/type/value triplets attached to objects identified by <i>id</i>. The metadata is shared between all applications binding to the same metadata object. When an object is destroyed, all its metadata is automatically removed.</p>

<p>When no <i>value</i> is given, <b>pw-metadata</b> will query and log the metadata matching the optional arguments <i>id</i> and <i>key</i>. Without any arguments, all metadata is displayed.</p>

<p>When <i>value</i> is given, <b>pw-metadata</b> will set the metadata for <i>id</i> and <i>key</i> to <i>value</i> and an optional <i>type</i>.</p>
 <h2>OPTIONS</h2>
<p><b>-r | --remote=NAME</b></p>
<p>The name the remote instance to use. If left unspecified, a connection is made to the default PipeWire instance.</p>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>--version</b></p>
<p>Show version information.</p>
<p><b>-l | --list</b></p>
<p>List available metadata objects</p>
<p><b>-m | --monitor</b></p>
<p>Keeps running and log the changes to the metadata.</p>
<p><b>-d | --delete</b></p>
<p>Delete all metadata for <i>id</i> or for the specified <i>key</i> of object <i>id</i>. Without any option, all metadata is removed.</p>
<p><b>-n | --name</b></p>
<p>Metadata name (Default: &quot;default&quot;).</p> <h2>EXAMPLES</h2>
<p><b>pw-metadata</b></p>

<p>Show metadata in default name.</p>

<p><b>pw-metadata</b> -n settings 0</p>

<p>Display settings.</p>

<p><b>pw-metadata</b> -n settings 0 clock.quantum 1024</p>

<p>Change clock.quantum to 1024.</p>
 <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-mon/">pw-mon</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-cli/">pw-cli</a>(1)</b>,</p>
