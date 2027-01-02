---
title: "gcli-config(1)"
name: "gcli-config"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-config/"
description: "gcli config – Git Forge Configuration"
---

<p><code>gcli config</code> – Git Forge Configuration</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli config</code></td> <td><code>ssh</code></td> </tr>
</table><table> <tr> <td><code>gcli config</code></td> <td><code>ssh add</code> <code>-t</code> <var>title</var> <code>-k</code> <var>keypath</var></td> </tr>
</table><table> <tr> <td><code>gcli config</code></td> <td><code>ssh delete</code> <code>-i</code> <var>id</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gcli config</code> is used to change the settings of the Git Forge Account. You can use it to e.g. add or delete SSH Public Keys used to push to forges.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-t</code>, <code>--title</code> <var>title</var></dt> 
<dd>Set the title of the SSH Key to be added. This is a short description of the key.</dd> 
<dt><code>-k</code>, <code>--key</code> key-path</dt> 
<dd>Path to the file containing the SSH public key.</dd> 
<dt><code>-i</code>, <code>--id</code> <var>id</var></dt> 
<dd>ID of the public key to delete.</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt><code>ssh</code></dt> 
<dd>List SSH public keys for the current user.</dd> 
<dt><code>ssh add</code></dt> 
<dd>Add an SSH public key for the current user.</dd> 
<dt><code>ssh delete</code></dt> 
<dd>Delete an SSH public key for the current user.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Print a list of registered SSH public keys:</p> <pre>$ gcli config ssh</pre> <p>Register ~/.ssh/id_rsa.pub on the default forge:</p> <pre>$ gcli config ssh add \
      -t &quot;Key for $(hostname)&quot; \
      -k ~/.ssh/id_rsa.pub</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>When using this feature to manage SSH keys on GitHub be aware that you need the “read:public_key” scope enabled on your access token. You will receive HTTP 404 errors otherwise.</p>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
