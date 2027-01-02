---
title: "Net::DPAP::Client(3)"
name: "net-dpap-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dpap-client/"
description: "Net::DPAP::Client – Connect to iPhoto shares (DPAP)"
---

<p>Net::DPAP::Client – Connect to iPhoto shares (DPAP)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::DPAP::Client;
  my $client = Net::DPAP::Client-&gt;new;
  $client-&gt;hostname($hostname);
  my @albums = $client-&gt;connect;
  foreach my $album (@albums) {
    print $album-&gt;name, "\n";
    foreach my $image (@{$album-&gt;images}) {
      print "  ", $image-&gt;name, "\n";
      my $thumbnail = $image-&gt;thumbnail;
      my $hires = $image-&gt;hires;
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a DPAP client. DPAP is the Digital Photo Access Protocol and is the protocol that Apple iPhoto uses to share photos. This allows you to browse shared albums, and download thumbnail and hires versions of shared photos.</p>
<p>It currently doesn't support password-protected shares.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor:</p>

<pre>  my $client = Net::DPAP::Client-&gt;new;
  $client-&gt;hostname($hostname);
</pre> <h3>connect</h3>
<p>Connect to the hostname:</p>

<pre>  my @albums = $client-&gt;connect;
</pre> <h2>SEE ALSO</h2>
<p>Net::DPAP::Client::Album, Net::DPAP::Client::Image.</p> <h2>AUTHOR</h2>
<p>Leon Brocard &lt;acme@astray.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-6, Leon Brocard</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
