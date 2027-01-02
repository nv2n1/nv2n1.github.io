---
title: "ExtUtils::ModuleMaker::Interactive(3)"
name: "extutils-modulemaker-interactive"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-modulemaker-interactive/"
description: "ExtUtils::ModuleMaker::Interactive – Hold methods used in modulemaker"
---

<p>ExtUtils::ModuleMaker::Interactive – Hold methods used in modulemaker</p> <h2>SYNOPSIS</h2>
<pre><code>    use ExtUtils::ModuleMaker::Interactive;
    $mod = ExtUtils::ModuleMaker::Interactive-&gt;new(%standard_options);
    $mod-&gt;run_interactive() if $mod-&gt;{INTERACTIVE};
    ...  # ExtUtils::ModuleMaker::complete_build() called here
    
    $mod-&gt;closing_message();</code></pre><h2>DESCRIPTION</h2>
<p>This package exists solely to hold declarations of variables and methods used in <i>modulemaker</i>, the command-line utility which is the easiest way of accessing the functionality of Perl extension ExtUtils::ModuleMaker.</p> <h2>METHODS</h2> <h3>&quot;run_interactive()&quot;</h3>
<p>This method drives the menus which make up <i>modulemaker</i>'s interactive mode. Once it has been run, <i>modulemaker</i> calls &quot;ExtUtils::ModuleMaker::complete_build()&quot; to build the directories and files requested.</p> <h3>&quot;closing_message()&quot;</h3>
<p>Prints a closing message after &quot;complete_build()&quot; is run. Can be commented out without problem. Could be subclassed, and -- in a future version -- probably will be with an optional printout of files created.</p> <h2>AUTHOR</h2>
<p>James E Keenan. CPANID: JKEENAN.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005, 2018 James E. Keenan. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p><i>modulemaker</i>, <i>ExtUtils::ModuleMaker</i>.</p>
