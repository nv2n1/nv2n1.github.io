---
title: "PDL::Exporter(3)"
name: "pdl-exporter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-exporter/"
description: "PDL::Exporter – PDL export control"
---

<p>PDL::Exporter – PDL export control</p> <h2>DESCRIPTION</h2>
<p>Implements the standard conventions for import of PDL modules in to the namespace</p>
<p>Hopefully will be extended to allow fine control of which namespace is used.</p> <h2>SYNOPSIS</h2>
<pre><code>use PDL::Exporter;
 use PDL::MyModule;       # Import default function list ':Func'
 use PDL::MyModule '';    # Import nothing (OO)
 use PDL::MyModule '...'; # Same behaviour as Exporter</code></pre><h2>SUMMARY</h2>
<p>&quot;PDL::Exporter&quot; is a drop-in replacement for the Exporter module. It confers the standard PDL export conventions to your module. Usage is fairly straightforward and best illustrated by an example. The following shows typical usage near the top of a simple PDL module:</p>

<pre>   package PDL::MyMod;
   use strict;
   
   # For Perl 5.6:
   use vars qw($VERSION @ISA @EXPORT @EXPORT_OK %EXPORT_TAGS);
   # For more modern Perls:
   our ($VERSION, @ISA, @EXPORT, @EXPORT_OK, %EXPORT_TAGS);
   
   require PDL::Exporter;
   
   @ISA = qw(PDL::Exporter);
   @EXPORT_OK = qw(inc myfunc); # these will be exported by default
   %EXPORT_TAGS = (Func=&gt;[@EXPORT_OK],
                   Internal =&gt; [qw/internfunc1 internfunc2/],
                  );
   
    # ... body of your module
   
   1; # end of simple module
</pre> <h2>SEE ALSO</h2>
<p>Exporter</p> <h2>AUTHOR</h2>
<p>Copyright (C) Karl Glazebrook (kgb@aaoepp.aao.gov.au). Some docs by Christian Soeller. All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
