---
title: "pw-config(1)"
name: "pw-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-config/"
description: "pw-config – Debug PipeWire Config parsing"
---

<p>pw-config – Debug PipeWire Config parsing</p>
 <h2>SYNOPSIS</h2>
<p>pw-config [options] paths</p><p>pw-config [options] list [SECTION]</p><p>pw-config [options] merge SECTION</p><h2>DESCRIPTION</h2>
<p>List config paths and config sections and display the parsed output.</p>

<p>This tool can be used to get an overview of the config file that will be parsed by the PipeWire server and clients.</p>
 <h2>COMMON OPTIONS</h2>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>--version</b></p>
<p>Show version information.</p>
<p><b>-n | --name=NAME</b></p>
<p>Config Name (default 'pipewire.conf')</p>
<p><b>-p | --prefix=PREFIX</b></p>
<p>Config Prefix (default '')</p>
<p><b>-L | --no-newline</b></p>
<p>Omit newlines after values</p>
<p><b>-r | --recurse</b></p>
<p>Reformat config sections recursively</p>
<p><b>-N | --no-colors</b></p>
<p>Disable color output</p>
<p><b>-C | -color[=WHEN]</b></p>
<p>whether to enable color support. WHEN is <i>never</i>, <i>always</i>, or <i>auto</i></p> <h2>LISTING PATHS</h2>
<p>Specify the paths command. It will display all the config files that will be parsed and in what order.</p>
 <h2>LISTING CONFIG SECTIONS</h2>
<p>Specify the list command with an optional <i>SECTION</i> to list the configuration fragments used for <i>SECTION</i>. Without a <i>SECTION</i>, all sections will be listed.</p>

<p>Use the -r options to reformat the sections.</p>
 <h2>MERGING A CONFIG SECTION</h2>
<p>With the merge option and a <i>SECTION</i>, pw-config will merge all config files into a merged config section and dump the results. This will be the section used by the client or server.</p>

<p>Use the -r options to reformat the sections.</p>
 <h2>EXAMPLES</h2>
<p><b>pw-config</b></p>
<p>List all config files that will be used</p>
<p><b>pw-config -n pipewire-pulse.conf</b></p>
<p>List all config files that will be used by the PipeWire pulseaudio server.</p>
<p><b>pw-config -n pipewire-pulse.conf list</b></p>
<p>List all config sections used by the PipeWire pulseaudio server</p>
<p><b>pw-config -n jack.conf list context.properties</b></p>
<p>List the context.properties fragments used by the JACK clients</p>
<p><b>pw-config -n jack.conf merge context.properties</b></p>
<p>List the merged context.properties used by the JACK clients</p>
<p><b>pw-config -n pipewire.conf -r merge context.modules</b></p>
<p>List the merged context.modules used by the PipeWire server and reformat</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b>pw-dump(1)</b>,</p>
