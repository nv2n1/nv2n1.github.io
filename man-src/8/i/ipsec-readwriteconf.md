---
title: "ipsec-readwriteconf(8)"
name: "ipsec-readwriteconf"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-readwriteconf/"
description: "ipsec-readwriteconf – validate and output an Libreswan IPsec configuration file"
---

<p>ipsec-readwriteconf – validate and output an Libreswan IPsec configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec readwriteconf  [--config file]
    [--debug] [--verbose] [--rootdir dir]</code></pre><h2>DESCRIPTION</h2>
<p>This program reads the given ipsec.conf style configuration file, interpreting the also= options, and outputs an equivalent ipsec.conf file. The purpose of this program is to validate the input processing. This can also be used to validate the syntax of a configuration file.</p>
<p>The options --debug and --verbose are currently synonyms.</p>
<p>The --rootdir option changes the programs idea of what &quot;/&quot; is when processing include directives. This is useful when validating a configuration that is not installed on a target system yet.</p> <h2>AUTHOR</h2>
<p>Paul Wouters</p>
