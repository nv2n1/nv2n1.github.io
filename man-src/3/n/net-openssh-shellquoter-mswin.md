---
title: "Net::OpenSSH::ShellQuoter::MSWin(3)"
name: "net-openssh-shellquoter-mswin"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh-shellquoter-mswin/"
description: "Net::OpenSSH::ShellQuoter::MSWin – Quoter for Win32::CreateProcess"
---

<p>Net::OpenSSH::ShellQuoter::MSWin – Quoter for Win32::CreateProcess</p> <h2>DESCRIPTION</h2>
<p>This quoter is intended for interaction with SSH servers running on Windows which use the &quot;Win32::CreateProcess&quot; system call to launch the requested command.</p>
<p>Because of &quot;Win32::CreateProcess&quot; not doing wildcard expansion, glob quoting just quotes everything.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2014 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
