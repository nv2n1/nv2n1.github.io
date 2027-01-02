---
title: "ifupdown-executor(7)"
name: "ifupdown-executor"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ifupdown-executor/"
description: "/usr/libexec/ifupdown-ng/program – ifupdown executor protocol"
---

<p><b>/usr/libexec/ifupdown-ng/program</b> - ifupdown executor protocol</p> <h2>DESCRIPTION</h2>
<p>The ifupdown executors are programs that are typically installed into the ifupdown-ng executor path. They follow a specific protocol documented in this man page.</p> <h2>PHASES</h2>
<p>Executors are run to react to nine different phases and are not required to take any specific action. These phases are:</p>
<p><b>depend</b></p>
<p>Called to determine if the executor wishes to change the dependency graph. The executor should write a space-delimited list of interface names it is dependent upon to <i>stdout</i>. Those interface names will be merged into the dependency graph. If an executor does not have any dependencies, it may simply exit 0 without doing anything.</p>
<p><b>create</b></p>
<p>Called before <b>pre-up</b>, to explicitly allow for interface creation if necessary.</p>
<p><b>pre-up</b></p>
<p>Called before the interface is going to be brought up.</p>
<p><b>up</b></p>
<p>Called when the interface is being brought up.</p>
<p><b>post-up</b></p>
<p>Called after the interface was successfully brought up.</p>
<p><b>pre-down</b></p>
<p>Called before the interface is going to be taken down.</p>
<p><b>down</b></p>
<p>Called when the interface is being taken down.</p>
<p><b>post-down</b></p>
<p>Called after the interface was successfully taken down.</p>
<p><b>destroy</b></p>
<p>Called after <b>post-down</b> to allow for explicitly destroying an interface if necessary.</p> <h2>ENVIRONMENT</h2>
<p>Executors are guaranteed to run with a core set of environment variables:</p>
<p><b>IFACE</b></p>
<p>The name of the interface being configured.</p>
<p><b>INTERFACES_FILE</b></p>
<p>The path to the interfaces database file being used.</p>
<p><b>MODE</b></p>
<p>Either <i>start</i>, <i>stop</i> or <i>depend</i> depending on phase. This environment variable is present for compatibility with legacy ifupdown scripts and should not be used in ifupdown-ng executors.</p>
<p><b>PHASE</b></p>
<p>The phase being executed. See the phases section for more information about phases.</p>
<p><b>VERBOSE</b></p>
<p>If present, verbose output is expected from the executor.</p>
<p>Additionally, the properties associated with an interface are provided to executors. The keys are rewritten to begin with IF_ and are capitalized with dashes converted to underscores. For example, the property <i>bridge-ports</i> will be rewritten as <i>IF_BRIDGE_PORTS</i>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ifup/">ifup</a>(8) <br/> <a href="/docs/linux/man/8-ifdown/">ifdown</a>(8) <br/> <a href="/docs/linux/man/5-interfaces/">interfaces</a>(5)</p> <h2>AUTHORS</h2>
<p>Ariadne Conill &lt;ariadne@dereferenced.org&gt;</p>
