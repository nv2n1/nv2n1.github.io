---
title: "distrobox-generate-entry(1)"
name: "distrobox-generate-entry"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distrobox-generate-entry/"
description: "distrobox-generate-entry will create a desktop icon for one of the available distroboxes."
---

<dl> 
 
<dd> <pre>distrobox generate-entry
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>distrobox-generate-entry will create a desktop icon for one of the available distroboxes. This will be then deleted when you remove the matching distrobox.</p> <h2>SYNOPSIS</h2>
<p>distrobox generate-entry</p><dl> 
 
<dd> <pre>--help/-h:      show this message
--all/-a:       perform for all distroboxes
--delete/-d:        delete the entry
--icon/-i:      specify a custom icon [/path/to/icon] (default auto)
--root/-r:      perform on rootful distroboxes
--verbose/-v:       show more verbosity
--version/-V:       show version
    </pre> </dd>
</dl><h2>EXAMPLES</h2>
<p>Generate an entry for a container</p>
<dl> 
 
<dd> <pre>distrobox generate-entry my-container-name
    </pre> </dd>
</dl>
<p>Specify a custom icon for the entry</p>
<dl> 
 
<dd> <pre>distrobox generate-entry my-container-name --icon /path/to/icon.png
    </pre> </dd>
</dl>
<p>Generate an entry for all distroboxes</p>
<dl> 
 
<dd> <pre>distrobox generate-entry --all
    </pre> </dd>
</dl>
<p>Delete an entry</p>
<dl> 
 
<dd> <pre>distrobox generate-entry container-name --delete
    </pre> </dd>
</dl>
