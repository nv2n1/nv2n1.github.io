---
title: "App::Pinto::Command::delete(3)"
name: "app-pinto-command-delete"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-pinto-command-delete/"
description: "App::Pinto::Command::delete – permanently remove an archive"
---

<p>App::Pinto::Command::delete – permanently remove an archive</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT delete [OPTIONS] TARGET ...</code></pre><h2>DESCRIPTION</h2>
<p>!! THIS COMMAND IS EXPERIMENTAL !!</p>
<p><b>IMPORTANT:</b> This command is dangerous. If you just want to remove packages or distributions from a stack, then you should probably be looking at the unregister command instead.</p>
<p>This command permanently removes an archive from the repository, thereby unregistering it from all stacks and wiping it from all history (as if it had never been put in the repository). Beware that once an archive is deleted it cannot be recovered. There will be no record that the archive was ever added or deleted, and this change cannot be undone.</p>
<p>To merely remove packages from a stack (while preserving the archive), use the unregister command.</p> <h2>COMMAND ARGUMENTS</h2>
<p>Arguments are the targets that you want to delete. Targets are specified as &quot;AUTHOR/FILENAME&quot;. For example:</p>

<pre>  SHAKESPEARE/King-Lear-1.2.tar.gz
</pre>
<p>You can also pipe arguments to this command over STDIN. In that case, blank lines and lines that look like comments (i.e. starting with &quot;#&quot; or ';') will be ignored.</p> <h2>COMMAND OPTIONS</h2>
<dl> 
<dt>--force</dt> 
<dd>Deletes the archive even if its packages are pinned to a stack. Take care when deleting pinned packages, as it usually means that particular package is important to someone.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
