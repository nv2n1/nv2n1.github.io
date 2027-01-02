---
title: "Object::Remote::Connection(3)"
name: "object-remote-connection"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-remote-connection/"
description: "Object::Remote::Connection – An underlying connection for Object::Remote"
---

<p>Object::Remote::Connection – An underlying connection for Object::Remote</p>

<pre>  use Object::Remote;
  my $local = Object::Remote-&gt;connect('-');
  my $remote = Object::Remote-&gt;connect('myserver');
  my $remote_user = Object::Remote-&gt;connect('user@myserver');
  my $local_sudo = Object::Remote-&gt;connect('user@');
  #$remote can be any other connection object
  my $hostname = Sys::Hostname-&gt;can::on($remote, 'hostname');
</pre> <h2>DESCRIPTION</h2>
<p>This is the class that supports connections to remote objects.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>&quot;Object::Remote::Role::Connector::PerlInterpreter&quot;</dt> 
 
<dt>&quot;Object::Remote&quot;</dt> 

</dl>
