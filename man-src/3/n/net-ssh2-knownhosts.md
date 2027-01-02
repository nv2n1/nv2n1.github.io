---
title: "Net::SSH2::KnownHosts(3)"
name: "net-ssh2-knownhosts"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssh2-knownhosts/"
description: "Net::SSH2::KnownHosts – SSH 2 knownhosts object"
---

<p>Net::SSH2::KnownHosts – SSH 2 knownhosts object</p> <h2>SYNOPSIS</h2>
<pre><code>  #####################################################################
  #                                                                   #
  # WARNING: The API provided by Net::SSH2::KnownHosts is             #
  # experimental and could change in future versions of the module!!! #
  #                                                                   #
  #####################################################################
  my $kh = $ssh2-&gt;known_hosts;
  my $n_ent = $kh-&gt;readfile($known_hosts_path);
  # a non-existent known_hosts file usually is not an error...
  unless (defined $n_ent) {
      if ($ssh2-&gt;error != LIBSSH2_ERROR_FILE or -f $known_hosts_path) {
          die; # propagate error;
      }
  }
  my ($key, $type) = $ssh2-&gt;remote_hostkey;
  my $flags = ( LIBSSH2_KNOWNHOST_TYPE_PLAIN |
                LIBSSH2_KNOWNHOST_KEYENC_RAW |
                (($type + 1) &lt;&lt; LIBSSH2_KNOWNHOST_KEY_SHIFT) );
  my $check = $kh-&gt;check($hostname, $port, $key, $flags);
  if ($check == LIBSSH2_KNOWNHOST_CHECK_MATCH) {
      # ok!
  }
  elsif ($check == LIBSSH2_KNOWNHOST_CHECK_MISMATCH) {
      die "host verification failed, the key has changed!";
  }
  elsif ($check == LIBSSH2_KNOWNHOST_CHECK_NOTFOUND) {
      die "host verification failed, key not found in known_hosts file"
          if $strict_host_key_checking;
      # else, save new key to file:
      unless ( $kh-&gt;add($hostname, '', $key, "Perl added me", $flags) and
               $kh-&gt;writefile($known_hosts_path) ) {
          warn "unable to save known_hosts file: " . ($ssh2-&gt;error)[1];
      }
  }
  else {
      die "host key verification failed, unknown reason";
  }</code></pre><h2>DESCRIPTION</h2>
<pre>  #####################################################################
  #                                                                   #
  # WARNING: The API provided by Net::SSH2::KnownHosts is             #
  # experimental and could change in future versions of the module!!! #
  #                                                                   #
  #####################################################################
</pre>
<p>The &quot;knownhosts&quot; object allows one to manipulate the entries in the &quot;known_host&quot; file usually located at &quot;~/.ssh/known_hosts&quot; and which contains the public keys of the already known hosts.</p>
<p>The methods currently supported are as follows:</p> <h3>readfile (filename)</h3>
<p>Populates the object with the entries in the given file.</p>
<p>It returns the number or entries read or undef on failure.</p> <h3>writefile (filename)</h3>
<p>Saves the known host entries to the given file.</p> <h3>add (hostname, salt, key, comment, key_type|host_format|key_format)</h3>
<p>Add a host and its associated key to the collection of known hosts.</p>
<p>The &quot;host_format&quot; argument specifies the format of the given host:</p>

<pre>    LIBSSH2_KNOWNHOST_TYPE_PLAIN  - ascii &quot;hostname.domain.tld&quot;
    LIBSSH2_KNOWNHOST_TYPE_SHA1   - SHA1(salt, host) base64-encoded!
    LIBSSH2_KNOWNHOST_TYPE_CUSTOM - another hash
</pre>
<p>If &quot;SHA1&quot; is selected as host format, the salt must be provided to the salt argument in base64 format.</p>
<p>The SHA-1 hash is what OpenSSH can be told to use in known_hosts files. If a custom type is used, salt is ignored and you must provide the host pre-hashed when checking for it in the &quot;check&quot; method.</p>
<p>The available key formats are as follow:</p>

<pre>    LIBSSH2_KNOWNHOST_KEYENC_RAW
    LIBSSH2_KNOWNHOST_KEYENC_BASE64
</pre>
<p>Finally, the available key types are as follow:</p>

<pre>    LIBSSH2_KNOWNHOST_KEY_RSA1
    LIBSSH2_KNOWNHOST_KEY_SSHRSA
    LIBSSH2_KNOWNHOST_KEY_SSHDSS
</pre>
<p>The comment argument may be undef.</p> <h3>check (hostname, port, key, key_type|host_format|key_format)</h3>
<p>Checks a host and its associated key against the collection of known hosts.</p>
<p>The &quot;key_type|host_format|key_format&quot; argument has the same meaning as in the &quot;add&quot; method.</p>
<p>&quot;undef&quot; may be passed as the port argument.</p>
<p>Returns:</p>

<pre>    LIBSSH2_KNOWNHOST_CHECK_MATCH    (0)
    LIBSSH2_KNOWNHOST_CHECK_MISMATCH (1)
    LIBSSH2_KNOWNHOST_CHECK_NOTFOUND (2)
    LIBSSH2_KNOWNHOST_CHECK_FAILURE  (3)
</pre> <h3>readline (string)</h3>
<p>Read a known_hosts entry from the given string.</p>
<p>For instance, the following piece of code is more or less equivalent to the readfile method:</p>

<pre>  my $kh = $ssh2-&gt;known_hosts;
  if (open my $fh, '&lt;', $known_hosts_path) {
      while (&lt;&gt;) {
          eval { $kh-&gt;readline($_) }
             or warn &quot;unable to parse known_hosts entry $_&quot;;
      }
  }
</pre> <h3>writeline (hostname, port, key, key_type|host_format|key_format)</h3>
<p>Searches the entry matching the given parameters (as described in the &quot;check&quot; method) and formats it into a line in the known_hosts format.</p>
<p>This method returns undef when some error happens.</p>
<p>This method should be considered experimental, the interface may change.</p> <h2>SEE ALSO</h2>
<p>Net::SSH2, <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8).</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2013-2015 Salvador Fandiño; all rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.0 or, at your option, any later version of Perl 5 you may have available.</p>
<p>The documentation on this file is based on the comments inside &quot;libssh2.h&quot; file from the libssh2 distribution which has the following copyright and license:</p>
<p>Copyright (c) 2004-2009, Sara Golemon &lt;sarag@libssh2.org&gt; Copyright (c) 2009-2012 Daniel Stenberg Copyright (c) 2010 Simon Josefsson &lt;simon@josefsson.org&gt; All rights reserved.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<p>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</p>
<p>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</p>
<p>Neither the name of the copyright holder nor the names of any other contributors may be used to endorse or promote products derived from this software without specific prior written permission.</p>
