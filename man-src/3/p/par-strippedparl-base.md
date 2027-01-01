---
title: "PAR::StrippedPARL::Base(3)"
name: "par-strippedparl-base"
section: "3"
letter: "p"
url: "/docs/linux/man/3-par-strippedparl-base/"
description: "PAR::StrippedPARL::Base – Base class for the PARL data packages"
---

<p>PAR::StrippedPARL::Base – Base class for the PARL data packages</p> <h2>SYNOPSIS</h2>
<pre><code>  # Please use one of the siblings of this class instead.
  use base 'PAR::StrippedPARL::Base';</code></pre><h2>DESCRIPTION</h2>
<p>This class is internal to PAR. Do not use it outside of PAR.</p>
<p>This class is basically just a container for a static binary PAR loader which doesn't include the PAR code like the <i>parl</i> or <i>parl.exe</i> you are used to. If you're really curious, I'll tell you it is just a copy of the <i>myldr/static</i> (or <i>myldr/static.exe</i>) file.</p>
<p>The data is appended during the &quot;make&quot; phase of the PAR build process.</p>
<p>If the binary data isn't appended during the build process, the two class methods will return the empty list.</p> <h2>CLASS METHODS</h2> <h3>write_parl</h3>
<p>Takes a file name as argument. Writes the raw binary data in the package to the specified file and embeds the core modules to produce a complete PAR loader (<i>parl</i>).</p>
<p>Returns true on success or the empty list on failure.</p> <h3>get_raw</h3>
<p>Returns the binary data attached to the data package.</p>
<p>Returns the empty list on failure.</p> <h3>write_raw</h3>
<p>Takes a file name as argument and writes the binary data to the file.</p>
<p>Returns true on success and the empty list on failure.</p> <h2>SUBCLASSING</h2>
<p>Subclasses need to implement the &quot;_data_pos&quot; class method which returns the value of &quot;tell DATA&quot; as it was after the class was loaded.</p> <h2>AUTHORS</h2>
<p>Steffen Mueller &lt;smueller@cpan.org&gt;, Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2009 by Steffen Mueller &lt;smueller@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>LICENSE</i>.</p>
