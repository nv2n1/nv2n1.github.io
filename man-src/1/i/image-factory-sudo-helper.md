---
title: "image-factory-sudo-helper(1)"
name: "image-factory-sudo-helper"
section: "1"
letter: "i"
url: "/docs/linux/man/1-image-factory-sudo-helper/"
description: "image-factory-sudo-helper – Run certain commands as root"
---

<p>image-factory-sudo-helper – Run certain commands as root</p> <h2>SYNOPSIS</h2>
<pre><code>image-factory-sudo-helper COMMAND</code></pre><h2>DESCRIPTION</h2>
<p><b>image-factory</b> can be run as normal user, but it need root permission for a few operations like chmod, mount, and umount. Since these operations cannot be secured with sudo’s wildcards, <b>image-factory-sudo-helper</b> was introduced to check the commands using regular expression.</p>
<p><b>image-factory-sudo-helper</b> will take a command (including parameters) and checks if it one of the three allowed commands:</p>
<ul> <li>chmod on files or (sub-)directories in /tmp/image-factory</li> <li>mount of loop device in /tmp/image-factory</li> <li>umount in /tmp/image-factory</li>
</ul>
<p>If the given command passes is one of the allowed commands, it will be executed. Otherwise an error message will be printed.</p> <h2>USAGE</h2>
<p>To allow running <b>image-factory</b> as normal user, only <b>image-factory-sudo-helper</b> needs sudo permission for the user. Example sudo configuration for user <i>jenkins</i>:</p>
<dl> 
 
<dd> <pre>jenkins ALL = NOPASSWD:SETENV: /usr/bin/image-factory-sudo-helper
    </pre> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>If the environment variable <b>DRYRUN</b> is set, the given command will not be executed but printed instead.</p> <h2>AUTHOR</h2>
<p>Benjamin Drung <a href="mailto:benjamin.drung@ionos.com">benjamin.drung@ionos.com</a></p>
