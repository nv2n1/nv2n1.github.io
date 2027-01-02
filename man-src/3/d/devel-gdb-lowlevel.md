---
title: "Devel::GDB::LowLevel(3)"
name: "devel-gdb-lowlevel"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-gdb-lowlevel/"
description: "Devel::GDB::LowLevel – Low-level interface for communicating with GDB"
---

<p>Devel::GDB::LowLevel – Low-level interface for communicating with GDB</p> <h2>DESCRIPTION</h2>
<p>This module is used internally by Devel::GDB. It handles the low-level I/O of communicating with the GDB process.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
<dd>Spawns a GDB process. Because this class only facilitates communication with GDB (<i>not</i> with the inferior process being debugged), you have to decide what to do with the &quot;STDIN&quot;, &quot;STDOUT&quot;, and &quot;STDERR&quot; of that process. There are a few options available:</dd>
</dl> <ul> <li>If STDIN is a tty, we can have the inferior process communicate directly with the controlling tty (emulating the default behavior of gdb):  <pre>    $gdb = new Devel::GDB::LowLevel( '-execfile' =&gt; $path_to_gdb,
                                     '-params'   =&gt; $extra_gdb_params );
    </pre> </li> <li>Or, we can create an &quot;Expect&quot; object to communicate with the inferior process:  <pre>    $gdb = new Devel::GDB::LowLevel( '-create-expect' =&gt; 1 );
    $expect = $gdb-&gt;get_expect_obj();
    </pre> </li> <li>Or, we can create our own tty and use that:  <pre>    $gdb = new Devel::GDB::LowLevel( '-use-tty' =&gt; '/dev/pts/123' );
    </pre> </li>
</ul>  <h2>METHODS</h2>
<dl> 
<dt>send</dt> 
<dd>Sends a raw line of text to GDB. This should not contain any newlines (they will be stripped). This method only sends a request, and does not wait for a response.</dd> 
<dt>get_reader</dt> 
<dd>Returns the file handle from which to read GDB responses.</dd> 
<dt>get_expect_obj</dt> 
<dd>Returns the &quot;Expect&quot; object created in the constructor. Dies if '-create-expect' was not passed to &quot;new&quot;.</dd> 
<dt>interrupt</dt> 
<dd>Send SIGINT to the GDB session, interrupting the inferior process (if any).</dd>
</dl> <h2>SEE ALSO</h2>
<p>IPC::Open2</p> <h2>AUTHORS</h2>
<p>Antal Novak &lt;afn@cpan.org&gt;, Josef Ezra &lt;jezra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007 by Antal Novak &amp; Josef Ezra</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
