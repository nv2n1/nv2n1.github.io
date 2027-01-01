---
title: "PDL::Perldl2::Plugin::PDLCommands(3)"
name: "pdl-perldl2-plugin-pdlcommands"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-perldl2-plugin-pdlcommands/"
description: "PDL::Perldl2::Plugin::PDLCommands – implement perldl aliases/escapes"
---

<p>PDL::Perldl2::Plugin::PDLCommands – implement perldl aliases/escapes</p> <h2>DESCRIPTION</h2>
<p>This plugin implements the various convenience features of the perldl shell which correspond, roughly, to aliases and some structured pre-processing of the command line entered:</p>
<dl> 
<dt>q|x|exit|quit as shortcuts to quit the shell</dt> 
 
<dt>?? as an alias for apropos</dt> 
 
<dt>? as an alias for help</dt> 
 
<dt>Autoquoting for arguments to help|usage|apropos|sig|badinfo|demo</dt> 
 
<dt>$PERLDL::ESCAPE at the start of a command line to escape to the shell, defaults to &quot;#&quot;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>&quot;PDL::Perldl&quot;, &quot;Devel::REPL&quot;</p> <h2>AUTHOR</h2>
<p>Chris Marshall, &quot;&lt;chm at cpan dot org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Christopher Marshall</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
