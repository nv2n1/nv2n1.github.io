---
title: "PPI::Statement::Scheduled(3)"
name: "ppi-statement-scheduled"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-scheduled/"
description: "PPI::Statement::Scheduled – A scheduled code block"
---

<p>PPI::Statement::Scheduled – A scheduled code block</p> <h2>INHERITANCE</h2>
<pre>  PPI::Statement::Scheduled
  isa PPI::Statement::Sub
      isa PPI::Statement
          isa PPI::Node
              isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>A scheduled code block is one that is intended to be run at a specific time during the loading process.</p>
<p>There are five types of scheduled block:</p>

<pre>  BEGIN {
        # Executes as soon as this block is fully defined
        ...
  }
  CHECK {
        # Executes after overall compile-phase in reverse order
        ...
  }
  UNITCHECK {
        # Executes after compile-phase of individual module in reverse order
        ...
  }
  INIT {
        # Executes just before run-time
        ...
  }
  END {
        # Executes as late as possible in reverse order
        ...
  }
</pre>
<p>Technically these scheduled blocks are actually subroutines, and in fact may have 'sub' in front of them.</p> <h2>METHODS</h2> <h3>type</h3>
<p>The &quot;type&quot; method returns the type of scheduled block, which should always be one of 'BEGIN', 'CHECK', 'UNITCHECK', 'INIT' or 'END'.</p> <h2>TO DO</h2>
<p>- Write unit tests for this package</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
