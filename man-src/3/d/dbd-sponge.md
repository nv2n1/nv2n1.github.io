---
title: "DBD::Sponge(3)"
name: "dbd-sponge"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-sponge/"
description: "DBD::Sponge – Create a DBI statement handle from Perl data"
---

<p>DBD::Sponge – Create a DBI statement handle from Perl data</p> <h2>SYNOPSIS</h2>
<pre><code>  my $sponge = DBI-&gt;connect("dbi:Sponge:","","",{ RaiseError =&gt; 1 });
  my $sth = $sponge-&gt;prepare($statement, {
          rows =&gt; $data,
          NAME =&gt; $names,
          %attr
      }
  );</code></pre><h2>DESCRIPTION</h2>
<p>DBD::Sponge is useful for making a Perl data structure accessible through a standard DBI statement handle. This may be useful to DBD module authors who need to transform data in this way.</p> <h2>METHODS</h2> <h3><b>connect()</b></h3>
<pre>  my $sponge = DBI-&gt;connect(&quot;dbi:Sponge:&quot;,&quot;&quot;,&quot;&quot;,{ RaiseError =&gt; 1 });
</pre>
<p>Here's a sample syntax for creating a database handle for the Sponge driver. No username and password are needed.</p> <h3><b>prepare()</b></h3>
<pre>  my $sth = $sponge-&gt;prepare($statement, {
          rows =&gt; $data,
          NAME =&gt; $names,
          %attr
      }
  );
</pre>
<ul> <li>The $statement here is an arbitrary statement or name you want to provide as identity of your data. If you're using DBI::Profile it will appear in the profile data. <p>Generally it's expected that you are preparing a statement handle as if a &quot;select&quot; statement happened.</p> </li> <li>$data is a reference to the data you are providing, given as an array of arrays.</li> <li>$names is a reference an array of column names for the $data you are providing. The number and order should match the number and ordering of the $data columns.</li> <li>%attr is a hash of other standard DBI attributes that you might pass to a prepare statement. <p>Currently only NAME, TYPE, and PRECISION are supported. TYPE defaults to SQL_VARCHAR. PRECISION will be lazily computed if not supplied.</p> </li>
</ul> <h2>BUGS</h2>
<p>Using this module to prepare INSERT-like statements is not currently documented.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>This module is Copyright (c) 2003 Tim Bunce</p>
<p>Documentation initially written by Mark Stosberg</p>
<p>The DBD::Sponge module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. In particular permission is granted to Tim Bunce for distributing this as a part of the DBI.</p> <h2>SEE ALSO</h2>
<p>DBI</p>
