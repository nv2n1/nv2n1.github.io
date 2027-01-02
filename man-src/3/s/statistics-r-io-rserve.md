---
title: "Statistics::R::IO::Rserve(3)"
name: "statistics-r-io-rserve"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-io-rserve/"
description: "Statistics::R::IO::Rserve – Supply object methods for Rserve communication"
---

<p>Statistics::R::IO::Rserve – Supply object methods for Rserve communication</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::IO::Rserve;
    
    my $rserve = Statistics::R::IO::RDS-&gt;new('someserver');
    my $var = $rserve-&gt;eval('1+1');
    print $var-&gt;to_pl;
    $rserve-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Statistics::R::IO::Rserve&quot; provides an object-oriented interface to communicate with the Rserve &lt;http://www.rforge.net/Rserve/&gt; binary R server.</p>
<p>This allows Perl programs to access all facilities of R without the need to have a local install of R or link to an R library.</p> <h2>METHODS</h2> <h3>CONSTRUCTOR</h3>
<dl> 
<dt>new $server</dt> 
<dd>The single-argument constructor can be invoked with a scalar containing the host name of the Rserve server. The method will immediately open a connection to the server using IO::Socket::INET and perform the initial steps prescribed by the protocol. The method will raise an exception if the connection cannot be established or if the remote host does not appear to run the correct version of Rserve.</dd> 
<dt>new $handle</dt> 
<dd>The single-argument constructor can be invoked with an instance of IO::Handle containing the connection to the Rserve server, which becomes the 'fh' attribute. The caller is responsible for ensuring that the connection is established and ready for submitting client requests.</dd> 
<dt>new ATTRIBUTE_HASH_OR_HASH_REF</dt> 
<dd>The constructor's arguments can also be given as a hash or hash reference, specifying values of the object attributes. The caller passing the handle is responsible for ensuring that the connection is established and ready for submitting client requests.</dd> 
<dt>new</dt> 
<dd>The no-argument constructor uses the default server name 'localhost' and port 6311 and immediately opens a connection to the server using IO::Socket::INET, performing the initial steps prescribed by the protocol. The method will raise an exception if the connection cannot be established or if the remote host does not appear to run the correct version of Rserve.</dd>
</dl> <h3>ACCESSORS</h3>
<dl> 
<dt>server</dt> 
<dd>Name of the Rserve server.</dd> 
<dt>port</dt> 
<dd>Port of the Rserve server.</dd> 
<dt>fh</dt> 
<dd>A connection handle (stored as a reference to the IO::Handle) to the Rserve server.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>eval EXPR</dt> 
<dd>Evaluates an R expression, given as text string in REXPR, on an Rserve &lt;http://www.rforge.net/Rserve/&gt; server and returns its result as a Statistics::R::REXP object.</dd> 
<dt>ser_eval EXPR</dt> 
<dd>Evaluates an R expression, given as text string in REXPR, on an Rserve &lt;http://www.rforge.net/Rserve/&gt; server and returns its result as a Statistics::R::REXP object. This method uses the CMD_serEval Rserve command (code 0xf5), which is designated as &quot;internal/special&quot; and &quot;should not be used by clients&quot;. Consequently, it is not recommended to use this method in a production environment, but only to help debug cases where &quot;eval&quot; isn't working as desired.</dd> 
<dt>get_file REMOTE_NAME [, LOCAL_NAME]</dt> 
<dd>Transfers a file named REMOTE_NAME from the Rserve server to the local machine, copying it to LOCAL_NAME if it is specified. The file is transferred in binary mode. Returns the contents of the file as a scalar.</dd> 
<dt>close</dt> 
<dd>Closes the object's filehandle. This method is automatically invoked when the object is destroyed if the connection was opened by the constructor, but not if it was passed in as a pre-opened handle.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Instances of this class are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
