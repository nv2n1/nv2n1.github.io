---
title: "dh_cligacpolicy(1)"
name: "dh_cligacpolicy"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_cligacpolicy/"
description: "dh_cligacpolicy – creates and installs a CLI policy file for a package"
---

<p>dh_cligacpolicy – creates and installs a CLI policy file for a package</p> <h2>SYNOPSIS</h2>
<pre><code>dh_cligacpolicy [debhelper options] [-n]</code></pre><h2>DESCRIPTION</h2>
<p>dh_cligacpolicy is a debhelper program that is responsible for creating, compiling, and installing policy files for a Debian package. This automatically includes postinst and prerm commands needed to install these policies into the system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--noscripts</b></dt> 
<dd>Do not modify postinst/prerm scripts.</dd>
</dl> <h2>FILE FORMAT</h2>
<p>This file uses the <i>debian/cligacpolicy</i> files (either <i>policyassemblies</i> or <i>debian/packagename.cligacpolicy</i>) to generate the policy file. It supports multiple versions of the policy, including mapping multiple versions to a single file.</p>
<p>The file format of the <i>cligacpolicy</i> file consists of five properties per line, each one separated by whitespace.</p>
<dl> 
<dt><b>Keyfile</b> is a path, from the package root, to the .snk file used to sign the assembly.</dt> 
 
<dt><b>Assembly</b> is the name of the assembly, without the .dll extension. For example, for log4net.dll, use <i>log4net</i>.</dt> 
 
<dt><b>Version Range</b> can be a single four-part version, such as 1.2.3.4, or a full range, such as 1.2.3.4-1.2.6.7. For a single line, the first two numbers must be identical. To have an assembly apply to multiple versions, such as 1.2.0.0 to 2.4.0.0, there needs to be one line for each version range.</dt> 
 
<dt><b>Assembly version</b> is the version of the assembly being =built.</dt> 
 
<dt><b>Priority</b> defines the priority of the policy files. Typically, each version will increase the priority and contains all the policy controls for prior versions.</dt> 

</dl>
<p>The fields can be separated with spaces or tabs. Comments start the line with <i>#</i> characters and blank lines are ignored.</p> <h2>NOTES</h2>
<p>Note that this command is not idempotent. &quot;dh_prep&quot; should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>EXAMPLE</h2>
<p>For the log4net 1.2.10.0 version, a policy file is used to map all versions from 1.2.8.0 to 1.2.9.99 into the current version.</p>
<p>debian/log4net.snk log4net 1.2.8.0-1.2.9.99 1.2.10.0 10</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of cli-common-dev.</p> <h2>AUTHOR</h2>
<p>Dylan R. E. Moonfire &lt;debian@mfgames.com&gt;</p>
