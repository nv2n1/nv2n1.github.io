---
title: "pw-container(1)"
name: "pw-container"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-container/"
description: "pw-container – The PipeWire container utility"
---

<p>pw-container – The PipeWire container utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>pw-container [options] [PROGRAM]</code></pre><h2>DESCRIPTION</h2>
<p>Run a program in a new security context [1].</p>

<p><b>pw-container</b> will create a new temporary unix socket and uses the SecurityContext extension API to create a server on this socket with the given properties. Clients created from this server socket will have the security properties attached to them.</p>

<p>This can be used to simulate the behaviour of Flatpak or other containers.</p>

<p>Without any arguments, <b>pw-container</b> simply creates the new socket and prints the address on stdout. Other PipeWire programs can then be run with PIPEWIRE_REMOTE=&lt;socket-address&gt; to connect through this security context.</p>

<p>When <i>PROGRAM</i> is given, the PIPEWIRE_REMOTE env variable will be set and <i>PROGRAM</i> will be passed to system(). Argument to <i>PROGRAM</i> need to be properly quoted.</p>
 <h2>OPTIONS</h2>
<p><b>-P | --properties=VALUE</b></p>
<p>Set extra context properties as a JSON object.</p>
<p><b>-r | --remote=NAME</b></p>
<p>The name the <i>remote</i> instance to connect to. If left unspecified, a connection is made to the default PipeWire instance.</p>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>--version</b></p>
<p>Show version information.</p> <h2>EXIT STATUS</h2>
<p>If the security context was successfully created, <b>pw-container</b> does not exit until terminated with a signal. It exits with status 0 if terminated by SIGINT or SIGTERM in this case.</p>

<p>Otherwise, it exits with nonzero exit status.</p>
 <h2>EXAMPLES</h2>
<p><b>pw-container</b> 'pw-dump i 0'</p>

<p>Run pw-dump of the Core object. Note the difference in the object permissions when running pw-dump with and without <b>pw-container</b>.</p>

<p><b>pw-container</b> 'pw-dump pw-dump'</p>

<p>Run pw-dump of itself. Note the difference in the Client security tokens when running pw-dump with and without <b>pw-container</b>.</p>
 <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p>[1] https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/staging/security-context/security-context-v1.xml - Creating a security context</p>
