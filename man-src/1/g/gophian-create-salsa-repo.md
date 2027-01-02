---
title: "gophian-create-salsa-repo(1)"
name: "gophian-create-salsa-repo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gophian-create-salsa-repo/"
description: "gophian-create-salsa-repo – Create a Salsa repo within the Debian Go Package Team"
---

<p>gophian-create-salsa-repo – Create a Salsa repo within the Debian Go Package Team</p> <h2>SYNOPSIS</h2>
<pre><code>gophian create-salsa-repo [OPTIONS] [PROJECT]</code></pre><h2>DESCRIPTION</h2>
<p>This subcommand helps you create a Salsa repo within the Debian Go package Team under the correct namespace (go-team/packages) and with the correct repository CI configuration and description. Using this does not require any form of authentication.</p> <h2>ARGUMENTS</h2>
<p><b>PROJECT</b> - The name of repository to be created. When not specified, gophian will check for a debian/control file in the current working directory, and if found, will use the value of the &quot;Source&quot; field.</p> <h2>OPTIONS</h2>
<p><b>--help</b> - Show help message and exit.</p>
