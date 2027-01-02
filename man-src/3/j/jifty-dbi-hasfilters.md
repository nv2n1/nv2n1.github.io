---
title: "Jifty::DBI::HasFilters(3)"
name: "jifty-dbi-hasfilters"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jifty-dbi-hasfilters/"
description: "Jifty::DBI::HasFilters – abstract class for objects that has filters"
---

<p>Jifty::DBI::HasFilters – abstract class for objects that has filters</p> <h2>SYNOPSIS</h2>
<pre><code>  my $record = Jifty::DBI::Record-&gt;new(...);
  $record-&gt;input_filters( 'Jifty::DBI::Filter::Truncate',
                          'Jifty::DBI::Filter::utf8'
                        );
  my @filters = $record-&gt;output_filters;</code></pre><h2>DESCRIPTION</h2>
<p>This abstract class provide generic interface for setting and getting input and output data filters for Jifty::DBI objects. You shouldn't use it directly, but Jifty::DBI::Handle, Jifty::DBI::Record and Jifty::DBI::Column classes inherit this interface.</p> <h2>METHODS</h2> <h3>input_filters</h3>
<p>Returns array of the input filters, if arguments list is not empty then set input filter.</p> <h3>output_filters</h3>
<p>Deals similar with list of output filters, but unless you defined own list returns reversed list of the input filters. In common situation you don't need to define own list of output filters, but use this method to get default list based on the input list.</p> <h3>filters FILTERS</h3>
<p>Sets the input and output filters at the same time. Returns a hash, with keys &quot;input&quot; and &quot;output&quot;, whose values are array references to the respective lists.</p> <h2>SEE ALSO</h2>
<p>Jifty::DBI::Filter</p>
