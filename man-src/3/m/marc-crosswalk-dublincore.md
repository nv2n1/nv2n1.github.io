---
title: "MARC::Crosswalk::DublinCore(3)"
name: "marc-crosswalk-dublincore"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-crosswalk-dublincore/"
description: "MARC::Crosswalk::DublinCore – Convert data between MARC and Dublin Core"
---

<p>MARC::Crosswalk::DublinCore – Convert data between MARC and Dublin Core</p> <h2>SYNOPSIS</h2>
<pre><code>        my $crosswalk = MARC::Crosswalk::DublinCore-&gt;new;
        
        # Convert a MARC record to Dublin Core (simple)
        my $marc = MARC::Record-&gt;new_from_usmarc( $blob );
        my $dc   = $crosswalk-&gt;as_dublincore( $marc );
        # Convert simple DC to MARC
        $marc = $crosswalk-&gt;as_marc( $dc );
        
        # Convert MARC to qualified DC instead
        $crosswalk-&gt;qualified( 1 );
        $dc = $crosswalk-&gt;as_dublincore( $marc );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an implentation of the LOC's spec on how to convert metadata between MARC and Dublin Core format. The spec for converting MARC to Dublin Core is available at: http://www.loc.gov/marc/marc2dc.html, and from DC to MARC: http://www.loc.gov/marc/dccross.html.</p>
<p>NB: The conversion cannot be done in a round-trip manner. i.e. Doing a conversion from MARC to DC, then trying to go back to MARC will not yield the original record.</p> <h2>INSTALLATION</h2>
<p>To install this module via Module::Build:</p>

<pre>        perl Build.PL
        ./Build         # or `perl Build`
        ./Build test    # or `perl Build test`
        ./Build install # or `perl Build install`
</pre>
<p>To install this module via ExtUtils::MakeMaker:</p>

<pre>        perl Makefile.PL
        make
        make test
        make install
</pre> <h2>METHODS</h2> <h3>new( %options )</h3>
<p>Creates a new crosswalk object. You can pass the &quot;qualified&quot; option (true/false) as well.</p>

<pre>        # DC Simple
        $crosswalk = MARC::Crosswalk::DublinCore-&gt;new;
        # DC Qualified
        $crosswalk = MARC::Crosswalk::DublinCore-&gt;new( qualified =&gt; 1 );
</pre> <h3>qualified( $qualified )</h3>
<p>Allows you to specify if qualified Dublin Core should be used in the input or output. Defaults to false (DC simple).</p>

<pre>        # DC Simple
        $crosswalk-&gt;qualified( 0 );
        # DC Qualified
        $crosswalk-&gt;qualified( 1 );
</pre> <h3>as_dublincore( $marc )</h3>
<p>convert a MARC::Record to a DublinCore::Record.</p> <h3>as_marc( $dublincore )</h3>
<p>convert a DublinCore::Record to a MARC::Record. NB: Not yet implemented.</p> <h2>TODO</h2>
<ul> <li>Implement <b>as_marc()</b></li> <li>add tests</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>http://www.loc.gov/marc/marc2dc.html</li> <li>http://www.loc.gov/marc/dccross.html</li> <li>MARC::Record</li> <li>DublinCore::Record</li>
</ul> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Brian Cassidy &lt;bricas@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2005 by Brian Cassidy</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
