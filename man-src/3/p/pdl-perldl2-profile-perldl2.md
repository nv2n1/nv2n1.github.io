---
title: "PDL::Perldl2::Profile::Perldl2(3)"
name: "pdl-perldl2-profile-perldl2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-perldl2-profile-perldl2/"
description: "PDL::Perldl2::Profile::Perldl2 – profile for Perldl2 shell"
---

<p>PDL::Perldl2::Profile::Perldl2 – profile for Perldl2 shell</p> <h2>SYNOPSIS</h2>
<pre><code>    system&gt; re.pl --profile=PDL::Perldl2::Profile::Perldl2  # unix-ish shell
    system&gt; re    --profile=PDL::Perldl2::Profile::Perldl2  # win32 CMD shell
    Perldl2 Shell v0.008
          PDL comes with ABSOLUTELY NO WARRANTY. For details, see the file
          'COPYING' in the PDL distribution. This is free software and you
          are welcome to redistribute it under certain conditions, see
          the same file for details.
    
    Loaded plugins:
      CleanErrors
      Commands
      Completion
      CompletionDriver::INC
      CompletionDriver::Keywords
      CompletionDriver::LexEnv
      CompletionDriver::Methods
      DDS
      FindVariable
      History
      Interrupt
      LexEnv
      MultiLine::PPI
      NiceSlice
      PDLCommands
      Packages
      PrintControl
      ReadLineHistory
    
    
    Type 'help' for online help
    
    Type Ctrl-D or quit to exit
    
    Loaded PDL v2.006
    
    pdl&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This profile is for development of the new PDL shell (version 2). The preferred method to start the new shell is via the &quot;pdl2&quot; command. This documentation is provided for &quot;Devel::REPL&quot; coders that may wish to use this profile directly for their development.</p> <h2>SEE ALSO</h2>
<p>&quot;Devel::REPL&quot;, &quot;Devel::REPL::Profile&quot;, and &quot;PDL::Perldl&quot;.</p> <h2>AUTHOR</h2>
<p>Chris Marshall, &quot;&lt;chm at cpan dot org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Christopher Marshall</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
