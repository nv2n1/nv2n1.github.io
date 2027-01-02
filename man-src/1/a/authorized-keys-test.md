---
title: "authorized-keys-test(1)"
name: "authorized-keys-test"
section: "1"
letter: "a"
url: "/docs/linux/man/1-authorized-keys-test/"
description: "authorized-keys-test reads in the keys of an ssh client authorized_keys file and reports any errors."
---

<pre>    authorized-keys-test - Validate a authorized_keys file
</pre> <h2>SYNOPSIS</h2>
<pre><code>    authorized-keys-test ~/.ssh/authorized_keys</code></pre><h2>DESCRIPTION</h2>
<p>authorized-keys-test reads in the keys of an ssh client authorized_keys file and reports any errors.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-v</dt> 
<dd>Verbose mode. Turns on DEBUG instead of INFO.</dd> 
<dt>-s</dt> 
<dd>Strict mode. If on, the test insists on properly formatted authorized_keys files and isn't nearly as lenient as the sshd daemon's parser.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  $ authorized-keys-test ~/.ssh/authorized_keys
  /home/joe/.ssh/authorized_keys ok
  Found 4 keys
    * ssh-2
    * ssh-2
    * ssh-2
    * ssh-2
     # strict mode:
  $ authorized-keys-test -s ~/.ssh/authorized_keys
  AuthorizedKeysFile.pm-69: Key [eme alsdkfj] failed sanity check -- ignored
  AuthorizedKeysFile.pm-71: Strict mode on: Abort
  /home/joe/.ssh/authorized_keys *not* ok
  Found 4 keys
    * ssh-2
    * ssh-2
    * ssh-2
    * ssh-2
</pre> <h2>LEGALESE</h2>
<p>Copyright 2009 by Mike Schilli, all rights reserved. This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>2009, Mike Schilli &lt;cpan@perlmeister.com&gt;</p>
