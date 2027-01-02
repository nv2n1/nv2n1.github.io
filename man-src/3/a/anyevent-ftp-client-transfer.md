---
title: "AnyEvent::FTP::Client::Transfer(3)"
name: "anyevent-ftp-client-transfer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-ftp-client-transfer/"
description: "AnyEvent::FTP::Client::Transfer – Transfer class for asynchronous ftp client"
---

<p>AnyEvent::FTP::Client::Transfer – Transfer class for asynchronous ftp client</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyEvent::FTP::Client;
 my $client = AnyEvent::FTP::Client;
 $client-&gt;connect('ftp://ftp.cpan.org')-&gt;cb(sub {
 
   # $upload_transfer and $download_transfer are instances of
   # AnyEvent::FTP::Client::Transfer
   my $upload_transfer = $client-&gt;stor('remote_filename.txt', 'content');
 
   my $buffer;
   my $download_transfer = $client-&gt;retr('remote_filename.txt', \$buffer);
 
 });</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a file transfer with a remote server. Transfers may be initiated between a remote file name and a local object. The local object may be a regular scalar, reference to a scalar or a file handle, for details, see the &quot;stor&quot;, &quot;stou&quot;, &quot;appe&quot; and &quot;retr&quot; methods in AnyEvent::FTP::Client.</p>
<p>This documentation covers what you can do with the transfer object once it has been initiated.</p> <h2>ROLES</h2>
<p>This class consumes these roles:</p>
<dl> 
<dt>•</dt> 
<dd>AnyEvent::FTP::Role::Event</dd>
</dl> <h2>EVENTS</h2>
<p>This class provides these events:</p> <h3>open</h3>
<p>Emitted when the data connection is opened, and passes in as its first argument the AnyEvent::Handle instance used to transfer the file.</p>

<pre> $xfer-&gt;on_open(sub {
   my($handle) = @_;
   # $handle isa AnyEvent::Handle
 });
</pre> <h3>close</h3>
<p>Emitted when the transfer is complete, either due to a successful transfer or the server returned a failure status. Passes in the final AnyEvent::FTP::Client::Response message associated with the transfer.</p>

<pre> $xfer-&gt;on_close(sub {
   my($res) = @_;
   # $res isa AnyEvent::FTP::Client::Response
 });
</pre> <h3>eof</h3>
<p>Emitted when the data connection closes.</p>

<pre> $xfer-&gt;on_eof(sub {
   # no args passed in
 });
</pre> <h2>METHODS</h2> <h3>cb</h3>
<p>Register a callback with the transfer to be executed when the transfer successfully completes, or fails. Works exactly like the AnyEvent condition variable &quot;cb&quot; method.</p> <h3>ready</h3>
<p>Returns true if the transfer has completed (either successfully or not). If true, then it is safe to call &quot;recv&quot; to retrieve the response (Some event loops do not support calling &quot;recv&quot; before there is a message waiting).</p> <h3>recv</h3>
<p>Retrieve the AnyEvent::FTP::Client::Response object.</p> <h3>remote_name</h3>
<p>For &quot;STOU&quot; transfers ONLY, this returns the remote file name.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Ryo Okamoto</p>
<p>Shlomi Fish</p>
<p>José Joaquín Atria</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
