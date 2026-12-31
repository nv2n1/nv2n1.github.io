---
title: "puppet-doc(8)"
name: "puppet-doc"
section: "8"
letter: "p"
url: "/docs/linux/man/8-puppet-doc/"
description: "puppet-doc – Generate Puppet references"
---

<p><b>puppet-doc</b> - Generate Puppet references</p> <h2>SYNOPSIS</h2>
<pre><code>Generates a reference for all Puppet types. Largely meant for internal Puppet Inc. use. (Deprecated)</code></pre><h2>USAGE</h2>
<p>puppet doc [-h|--help] [-l|--list] [-r|--reference <i>reference-name</i>]</p> <h2>DESCRIPTION</h2>
<p>This deprecated command generates a Markdown document to stdout describing all installed Puppet types or all allowable arguments to puppet executables. It is largely meant for internal use and is used to generate the reference document available on the Puppet Inc. web site.</p>
<p>For Puppet module documentation (and all other use cases) this command has been superseded by the &quot;puppet-strings&quot; module - see https://github.com/puppetlabs/puppetlabs-strings for more information.</p>
<p>This command (puppet-doc) will be removed once the puppetlabs internal documentation processing pipeline is completely based on puppet-strings.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--help</dt> 
<dd>Print this help message</dd> 
<dt>--reference</dt> 
<dd>Build a particular reference. Get a list of references by running 'puppet doc --list'.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ puppet doc -r type &gt; /tmp/type_reference.markdown</pre> <h2>AUTHOR</h2>
<p>Luke Kanies</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011 Puppet Inc., LLC Licensed under the Apache 2.0 License</p>
