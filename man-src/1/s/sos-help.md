---
title: "sos-help(1)"
name: "sos-help"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sos-help/"
description: "sos_help – get detailed help information on sos commands and components"
---

<p>sos_help – get detailed help information on sos commands and components</p> <h2>SYNOPSIS</h2>
<pre><code>sos help TOPIC</code></pre><h2>DESCRIPTION</h2>
<p><b>sos help</b> is used to retrieve more detailed information on the various SoS commands and components than is directly available in either other manpages or --help output.</p>
<p>This information could for example be investigating a specific plugin to learn more about its purpose, use case, collections, available plugin options, edge cases, and more.</p>
<p>Most aspects of SoS' operation can be investigated this way - the top level functions such as <b> report, clean,</b> and <b>collect</b>, as well as constructs that allow those functions to work; e.g. <b>transports</b> within <b>sos collect</b> that define how that function connects to remote nodes.</p>
 <h2>REQUIRED ARGUMENTS</h2>
<p><b>TOPIC</b></p>
<dl> 
<dt>The section or topic to retrieve detailed help information for. TOPIC takes the general</dt> 
<dd>form of <b>command.component.entity</b>, with <b>component</b> and <b>entity</b> being optional.</dd>
</dl>
<p>Top-level <b>command</b> help sections will often direct users to <b>component</b> sections which in turn may point to further <b>entity</b> subsections.</p>
<p>Some of the more useful or interesting sections are listed below:</p>
<p> <br/> <b>Topic</b> <b>Description</b></p>
<p> <br/> <b>report</b> The <b>sos report</b> command <br/> <b>report.plugins</b> Information on what report plugins are <br/> <b>report.plugins.$plugin</b> Information on a specific plugin <br/> <b>clean</b> or <b>mask</b> The <b>sos clean|mask</b> command <br/> <b>collect</b> The <b>sos collect</b> command <br/> <b>collect.clusters</b> How <b>collect</b> enumerates nodes in a cluster <br/> <b>policies</b> How SoS behaves on different distributions</p>
