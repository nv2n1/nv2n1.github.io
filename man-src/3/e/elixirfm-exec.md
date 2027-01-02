---
title: "ElixirFM::Exec(3)"
name: "elixirfm-exec"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elixirfm-exec/"
description: "ElixirFM::Exec – Interface to the ElixirFM executable"
---

<p>ElixirFM::Exec – Interface to the ElixirFM executable</p> <h2>REVISION</h2>
<pre>    $Revision: 946 $        $Date: 2010-04-12 21:27:23 +0200 (Mon, 12 Apr 2010) $
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use ElixirFM::Exec;                         #   'elixir' will be tried out
    use ElixirFM::Exec '.';                     #   './elixir' will be invoked
    use ElixirFM::Exec './elixir';              #   './elixir' will be invoked
    use ElixirFM::Exec 'some/other';            #   'some/other/elixir' unless
                                                #   'some/other' is executable
    ElixirFM::Exec::elixir 'help';
    import ElixirFM::Exec 'other/elixir';       #   switching to 'other/elixir'
    ElixirFM::Exec::elixir 'inflect', ['(1320,1)'], "V[PI]---3MS--", "N------P-[IRD]";
    ElixirFM::Exec::inflect           ['(1320,1)'], "V[PI]---3MS--", "N------P-[IRD]";</code></pre><h2>DESCRIPTION</h2>
<p>The ElixirFM::Exec module provides a simple interface for invoking the ElixirFM executable, which you need to install on your system yourself.</p>
<p>The download and further information are at &lt;http://sourceforge.net/projects/elixir-fm/&gt;.</p> <h2>AUTHOR</h2>
<p>Otakar Smrz &quot;&lt;otakar smrz mff cuni cz&gt;&quot;, &lt;http://ufal.mff.cuni.cz/~smrz/&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2005-2010 Otakar Smrz</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 3.</p>
