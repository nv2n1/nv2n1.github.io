---
title: "Object::Signature(3)"
name: "object-signature"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-signature/"
description: "Object::Signature – Generate cryptographic signatures for objects"
---

<p>Object::Signature – Generate cryptographic signatures for objects</p> <h2>SYNOPSIS</h2>
<pre><code>  # In your module
  package My::Module
  use base 'Object::Signature';
  
  # In outside code
  my $Object = My::Module-&gt;new;  
  print "Object Signature: " . $Object-&gt;signature;</code></pre><h2>DESCRIPTION</h2>
<p>Object::Signature is an abstract base class that you can inherit from in order to allow your objects to generate unique cryptographic signatures.</p>
<p>The method used to generate the signature is based on Storable and Digest::MD5. The object is fed to &quot;Storable::nfreeze&quot; to get a string, which is then passed to Digest::MD5::md5_hex to get a unique 32 character hexadecimal signature.</p> <h2>METHODS</h2> <h3>signature</h3>
<p>The &quot;signature&quot; method is the only method added to your class, and will generate a unique 32 hexadecimal signature for any object it is called on.</p> <h2>SUPPORT</h2>
<p>All bugs should be filed via the bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Object-Signature&gt;</p>
<p>For other issues, or commercial enhancement or support, contact the author.</p> <h2>TO DO</h2> <h3>Incremental Generation</h3>
<p>Currently has to generate the entire Storable string before digesting it. Would be nice if there was a way to incrementally Storablise and Digest in one pass so that it becomes much more memory efficient for large objects.</p> <h3>Strengthen the Digest Algorithm</h3>
<p>Once the current (as of 2005) hashing controversy settles down, consider selecting a newer and more powerful hashing algorithm to replace MD5. Or offer alternatives depending on how important the security situation is, as MD5 is <b>very</b> fast (90 meg a second) and many more-secure ones are a lot slower (more than 10 times slower in some cases).</p>
<p>On our side is the fact we use Storable. It should be <b>much</b> harder to create collisions when you don't control the string, only the structure <b>before</b> it goes through Storable.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Object::Signature::File, &lt;http://ali.as/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
