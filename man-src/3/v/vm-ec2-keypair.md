---
title: "VM::EC2::KeyPair(3)"
name: "vm-ec2-keypair"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-keypair/"
description: "VM::EC2::KeyPair – Object describing an Amazon EC2 ssh key pair"
---

<p>VM::EC2::KeyPair – Object describing an Amazon EC2 ssh key pair</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2     = VM::EC2-&gt;new(...);
  @pairs   = $ec2-&gt;describe_key_pairs();
  foreach (@pairs) {
      $fingerprint = $_-&gt;keyFingerprint;
      $name        = $_-&gt;keyName;
  }
  $newkey = $ec2-&gt;create_key_pair("fred's key");
  print $newkey-&gt;privateKey;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 ssh key pair, and is returned by VM::EC2-&gt;<b>describe_key_pairs()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> keyName         -- Name of the key, e.g. &quot;fred-default&quot;
 name            -- Shorter version of keyName()
 keyFingerprint  -- Key's fingerprint
 fingerprint     -- Shorter version of keyFingerprint()
 keyMaterial     -- PEM encoded RSA private key (only available when
                    creating a new key)
 privateKey      -- More intuitive version of keyMaterial()
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the keyName.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
