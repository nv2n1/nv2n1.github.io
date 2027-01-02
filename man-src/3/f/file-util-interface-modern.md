---
title: "File::Util::Interface::Modern(3)"
name: "file-util-interface-modern"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-util-interface-modern/"
description: "File::Util::Interface::Modern – Modern call interface to File::Util"
---

<p>File::Util::Interface::Modern – Modern call interface to File::Util</p> <h2>VERSION</h2>
<p>version 4.201720</p> <h2>DESCRIPTION</h2>
<p>Provides a ::Modern-style interface for argument passing to and between the public and private methods of File::Util.</p>
<p>Whereas call syntax used to only work like this:</p>

<pre>   some_method( main_arg =&gt; value, qw/ --opt=value --patern=^foo --flag / )
</pre>
<p>This module allows File::Util to work with calls that are more consistent with current practices in Perl, like this:</p>

<pre>   some_method( main_arg =&gt; { arg =&gt; value, opt =&gt; value, flag =&gt; 1 } );
      -or-
   some_method( '/var/log' =&gt; { match =&gt; [ qr/.*\.log/, qr/access|error/ ] } )
</pre>
<p>Users, don't use this module by itself. It is intended for internal use only.</p>
