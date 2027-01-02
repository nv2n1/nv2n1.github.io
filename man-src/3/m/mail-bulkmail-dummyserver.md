---
title: "Mail::Bulkmail::DummyServer(3)"
name: "mail-bulkmail-dummyserver"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-bulkmail-dummyserver/"
description: "Mail::Bulkmail::DummyServer – dummy class for dummy server objects"
---

<p>Mail::Bulkmail::DummyServer – dummy class for dummy server objects</p> <h2>AUTHOR</h2>
<p>Jim Thomason, jim@jimandkoka.com</p> <h2>DESCRIPTION</h2>
<p>Mail::Bulkmail::DummyServer is a drop in replacement for Mail::Bulkmail::Server.</p>
<p>Sometimes you just want to test things on your end - make sure your list iterates properly, make sure your mail merge is functioning fine, make sure your logging functions are correct, whatever. And in those cases, you probably don't want to worry about futzing around with your SMTP relay and sending junk messages through it that you don't care about. Not to mention the fact that those probably will need to be inspected and deleted later. A hassle for debugging.</p>
<p>Enter DummyServer. This is a subclass of Mail::Bulkmail::Server that behaves exactly the same except for the fact that it doesn't actually connect to a server. Instead, it sends all data that would be going to the server to a file instead. This file should be specified in the conf file.</p>

<pre> #in your conf file
 define package Mail::Bulkmail::DummyServer
 dummy_file     = ./my.dummy.file
</pre>
<p>Now, instead of sending commands to your SMTP relay, they'll get sent to ./my.dummy.file for easy inspection at a later date.</p> <h2>CLASS ATTRIBUTES</h2>
<dl> 
<dt>dummy_file</dt> 
<dd>Stores the dummy_file that you want to output your data to.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>connect</dt> 
<dd>&quot;connects&quot; to your DummyServer. Actually, internally it ties a filehandle onto this package. Yes, this thing has a (minimal) implementation of a tied handle class to accomplish this feat. <p>This method is known to return</p>  <pre> MBDu001 - server won't say EHLO
    </pre> </dd> 
<dt>disconnect</dt> 
<dd>overloaded disconnect method. Wipes out the internal socket as usual, but doesn't try to say RSET or QUIT to the server. <p>disconnect can also disconnect quietly, i.e., it won't try to issue a RSET and then quit before closing the socket.</p>  <pre> $server-&gt;disconnect();                         #issues RSET and quit
 $server-&gt;disconnect('quietly');        #issues nothing
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::Bulkmail::Server</p> <h2>COPYRIGHT (again)</h2>
<p>Copyright and (c) 2003 James A Thomason III (jim@jimandkoka.com). All rights reserved. Mail::Bulkmail::DummyServer is distributed under the terms of the Perl Artistic License.</p> <h2>CONTACT INFO</h2>
<p>So you don't have to scroll all the way back to the top, I'm Jim Thomason (jim@jimandkoka.com) and feedback is appreciated. Bug reports/suggestions/questions/etc. Hell, drop me a line to let me know that you're using the module and that it's made your life easier. :-)</p>
