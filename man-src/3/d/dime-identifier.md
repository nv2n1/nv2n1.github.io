---
title: "DIME::Identifier(3)"
name: "dime-identifier"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dime-identifier/"
description: "DIME::Identifier – Class that generate identifiers for DIME payloads"
---

<p>DIME::Identifier – Class that generate identifiers for DIME payloads</p> <h2>SYNOPSIS</h2>
<pre><code>  use DIME::Identifier;
  my $id = DIME::Identifier-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>This class isolates the identifier generation for payloads from DIME::Payload module.</p>
<p>In Win32 platforms UUID module is used and in UNIX, the Data::UUID module.</p> <h2>SEE ALSO</h2>
<p>DIME::Tools</p> <h2>AUTHOR</h2>
<p>Domingo Alcazar Larrea, &lt;dalcazar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 Domingo Alcázar Larrea</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307</p>
