---
title: "Git::Raw::Cred(3)"
name: "git-raw-cred"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-cred/"
description: "Git::Raw::Cred – Git credentials class"
---

<p>Git::Raw::Cred – Git credentials class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Cred object is used to store credentials.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>userpass( $user, $pass )</h3>
<p>Create a new credential object with the given username and password.</p> <h3>sshkey( $user, $public, $private [, $pass ] )</h3>
<p>Create a new credential object given a SSH public and private key files, and optionall the password of the private key. If the SSH support has not been enabled at build-time, this method will always return &quot;undef&quot;.</p> <h3>sshagent( $user )</h3>
<p>Create a new credential object used for querying an ssh-agent. If the SSH support has not been enabled at build-time, this method will always return &quot;undef&quot;.</p> <h3>sshinteractive( $user, $callback )</h3>
<p>Create a new credential object based on interactive authentication. The callback $callback will be invoked when the remote-side issues a challenge. It receives the following parameters: $name, $instruction and @prompts. Any of the parameters passed to the callback may be undefined. Each $prompt entry in @prompts is a hash reference that may contain:</p>
<ul> <li>&quot;text&quot; <p>Text for the prompt.</p> </li> <li>&quot;echo&quot; <p>Parameter indicating whether the response of the challenge is safe to be echoed.</p> </li>
</ul>
<p>The callback should return a list of responses, one for each prompt. If the SSH support has not been enabled at build-time, this method will always return &quot;undef&quot;.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
