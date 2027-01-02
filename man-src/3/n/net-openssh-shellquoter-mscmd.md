---
title: "Net::OpenSSH::ShellQuoter::MSCmd(3)"
name: "net-openssh-shellquoter-mscmd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh-shellquoter-mscmd/"
description: "Net::OpenSSH::ShellQuoter::MSCmd – Quoter for Windows cmd.exe"
---

<p>Net::OpenSSH::ShellQuoter::MSCmd – Quoter for Windows cmd.exe</p> <h2>DESCRIPTION</h2>
<p>This quoter is intended for interaction with SSH servers running on Windows which invoke the requested commands through the &quot;cmd.exe&quot; shell.</p>
<p>Because of &quot;cmd.exe&quot; not doing wildcard expansion (on Windows this task is left to the final command), glob quoting just quotes everything.</p>
<p>Some Windows servers use &quot;Win32::CreateProcess&quot; to run the &quot;cmd.exe&quot; shell which runs the requested command. In that case, both the &quot;MSCmd&quot; and &quot;MSWin&quot; quoters have to be chained (and BTW, order matters):</p>

<pre>   $ssh = Net::OpenSSH-&gt;new(...,
                            remote_shell =&gt; 'MSCmd,MSWin');
</pre>
<p>Actually, &quot;cmd.exe&quot; may require not quoting at all when the requested command is a builtin (for instance, &quot;echo&quot;).</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2014 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
