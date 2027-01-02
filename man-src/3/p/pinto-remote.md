---
title: "Pinto::Remote(3)"
name: "pinto-remote"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-remote/"
description: "Pinto::Remote – Interact with a remote Pinto repository"
---

<p>Pinto::Remote – Interact with a remote Pinto repository</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<p>See pinto to create and manage a Pinto repository.</p><p>See pintod to allow remote access to your Pinto repository.</p><p>See Pinto::Manual for more information about the Pinto tools.</p><h2>DESCRIPTION</h2>
<p>Pinto::Remote is the cousin of Pinto. It provides the same API, but instead of running Actions against a local repository, it just sends the Action parameters to a pintod server that invokes Pinto on the remote host.</p>
<p>If you are using the pinto application, it will automatically load either Pinto or Pinto::Remote depending on whether your repository root looks like a local directory path or a remote URI.</p> <h2>METHODS</h2> <h3>run( $action_name =&gt; %action_args )</h3>
<p>Loads the Action subclass for the given $action_name and constructs an object using the given $action_args. If the subclass &quot;Pinto::Remote::Action::$action_name&quot; does not exist, then it falls back to the Pinto::Remote::Action base class.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
