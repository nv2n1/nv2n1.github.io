---
title: "kas-menu(1)"
name: "kas-menu"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-menu/"
description: "kas-menu – kas menu plugin"
---

<p>kas-menu – kas menu plugin</p> <h2>SYNOPSIS</h2>
<pre><code>kas menu [-h] [kconfig]</code></pre><h2>DESCRIPTION</h2>
<p>Provides a configuration menu and triggers the build of the choices.</p>
<p>This plugin implements the <b>kas menu</b> command.</p>
<p>When this command is executed, kas will open a configuration menu as described by a Kconfig file. It processes any pre-existing configuration file with saved settings, stores the final selections and invokes the build plugin if requested by the user.</p>
<p>To make use of this plugin, a <b>Kconfig</b> file has to be provided. The menu can define these types of configuration variables that the plugin will translate into a kas configuration:</p> <ul> <li>kas configuration files that will be included when building the generated configuration. Those are picked up from Kconfig string variables that have the name prefix <b>KAS_INCLUDE_</b>.</li> <li>bitbake targets that shall be built via the generated configuration. Those are picked up from Kconfig string variables that have the name prefix <b>KAS_TARGET_</b>.</li> <li>The <b>build_system</b> that will used. The static Kconfig string variable <b>KAS_BUILD_SYSTEM</b> defines this value which must be <b>openembedded</b>, <b>oe</b>, <b>isar</b>, <b>isar-privileged</b> or <b>isar-rootless</b> is set.</li> <li>bitbake configuration variables that will be added to the <b>local_conf_header</b> section of the generated configuration. All other active Kconfig string, integer or hex variables are treated as such.</li>
</ul>
<p>See &lt;https://www.kernel.org/doc/html/latest/kbuild/kconfig-language.html&gt; for a complete documentation of the Kconfig language.</p>
<p>The menu plugin writes the selected configuration to a <b>.config.yaml</b> file in the kas work directory and also reads previous selection from such a file if it exists. The <b>.config.yaml</b> both contains the selected configuration in the <b>menu_configuration</b> key and also the effective settings that can be used to invoke <b>kas build</b> or other kas commands.</p> <h2>OPTIONS</h2>
<p><b>Positional Arguments</b></p>
 <dl> 
<dt><b>kconfig='Kconfig'</b></dt> 
<dd>Kconfig file</dd>
</dl><h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
