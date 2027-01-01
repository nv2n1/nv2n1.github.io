---
title: "pipewire-filter-chain.conf(5)"
name: "pipewire-filter-chain-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pipewire-filter-chain-conf/"
description: "pipewire-filter-chain.conf – filter-chain.conf"
---

<p>pipewire-filter-chain.conf – filter-chain.conf</p> <h2>DESCRIPTION</h2>
<p>PipeWire example configuration for running audio filters.</p>
 <h2>SYNOPSIS</h2>
<p>$XDG_CONFIG_HOME/pipewire/filter-chain.conf</p><p>/etc/pipewire/filter-chain.conf</p><p>/usr/share/pipewire/filter-chain.conf</p><p>/usr/share/pipewire/filter-chain.conf.d/</p><p>/etc/pipewire/filter-chain.conf.d/</p><p>$XDG_CONFIG_HOME/pipewire/filter-chain.conf.d/</p><h2>DESCRIPTION</h2>
<p>When <b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b> is run using this configuration file, pipewire -c filter-chain.conf, it starts a PipeWire client application that publishes nodes that apply various audio filters to their input.</p>

<p>It is a normal PipeWire client application in all respects.</p>

<p>Drop-in configuration files filter-chain.conf.d/*.conf can be used to modify the filter configuration, see <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b>. Some examples are in <i>/usr/share/pipewire/filter-chain/</i></p>
 <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b></p>
