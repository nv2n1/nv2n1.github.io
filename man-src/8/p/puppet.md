---
title: "puppet(8)"
name: "puppet"
section: "8"
letter: "p"
url: "/docs/linux/man/8-puppet/"
description: "puppet – an automated configuration management tool"
---

<p><b>puppet</b> - an automated configuration management tool</p> <h2>SYNOPSIS</h2>
<pre><code>puppet subcommand [options] action [options]</code></pre><h2>DESCRIPTION</h2>
<p>Puppet, an automated administrative engine for your Linux, Unix, and Windows systems, performs administrative tasks (such as adding users, installing packages, and updating server configurations) based on a centralized specification.</p> <h2>COMMANDS</h2> <h3>Common</h3>
<p><b>apply</b> <br/>     Apply Puppet manifests locally</p>
<p><b>agent</b> <br/>     The puppet agent daemon</p>
<p><b>config</b> <br/>     Interact with Puppet's settings.</p>
<p><b>help</b> <br/>     Display Puppet help.</p>
<p><b>lookup</b> <br/>     Interactive Hiera lookup</p>
<p><b>module</b> <br/>     Creates, installs and searches for modules on the Puppet Forge.</p>
<p><b>resource</b> <br/>     The resource abstraction layer shell</p> <h3>Specialized</h3>
<p><b>catalog</b> <br/>     Compile, save, view, and convert catalogs.</p>
<p><b>describe</b> <br/>     Display help about resource types</p>
<p><b>device</b> <br/>     Manage remote network devices</p>
<p><b>doc</b> <br/>     Generate Puppet references</p>
<p><b>epp</b> <br/>     Interact directly with the EPP template parser/renderer.</p>
<p><b>facts</b> <br/>     Retrieve and store facts.</p>
<p><b>filebucket</b> <br/>     Store and retrieve files in a filebucket</p>
<p><b>generate</b> <br/>     Generates Puppet code from Ruby definitions.</p>
<p><b>node</b> <br/>     View and manage node definitions.</p>
<p><b>parser</b> <br/>     Interact directly with the parser.</p>
<p><b>plugin</b> <br/>     Interact with the Puppet plugin system.</p>
<p><b>script</b> <br/>     Run a puppet manifests as a script without compiling a catalog</p>
<p><b>ssl</b> <br/>     Manage SSL keys and certificates for puppet SSL clients</p> <h2>SEE ALSO</h2>
<p>See <b>puppet help &lt;subcommand&gt;</b> for help on a specific subcommand.</p>
<p>See <b>puppet help &lt;subcommand&gt; &lt;action&gt;</b> for help on a specific subcommand action.</p>
