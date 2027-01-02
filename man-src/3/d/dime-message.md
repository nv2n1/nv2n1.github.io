---
title: "DIME::Message(3)"
name: "dime-message"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dime-message/"
description: "DIME::Message – this class implements a DIME message"
---

<p>DIME::Message – this class implements a DIME message</p> <h2>SYNOPSIS</h2>
<pre><code>  use DIME::Message;
  use DIME::Payload;
  my $payload = DIME::Payload-&gt;new;
  $payload-&gt;attach(Path =&gt; '/mydata/content.txt');
  $message-&gt;add_payload($payload);
  my $ref_dime_message = $message-&gt;print_data();
  print $$ref_dime_message;</code></pre><h2>DESCRIPTION</h2>
<p>DIME::Message is a collection of DIME::Payloads. To get a valid Message object, you can generate one adding different DIME::Payloads objects, or use DIME::Parser class to parse an existing DIME message.</p> <h2>AUTHOR</h2>
<p>Domingo Alcazar Larrea, &lt;dalcazar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 Domingo Alcázar Larrea</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307</p>
