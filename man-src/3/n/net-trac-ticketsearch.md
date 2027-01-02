---
title: "Net::Trac::TicketSearch(3)"
name: "net-trac-ticketsearch"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-trac-ticketsearch/"
description: "Net::Trac::TicketSearch – A ticket search (custom query) in Trac"
---

<p>Net::Trac::TicketSearch – A ticket search (custom query) in Trac</p> <h2>SYNOPSIS</h2>
<pre><code>    my $search = Net::Trac::TicketSearch-&gt;new( connection =&gt; $trac );
    
    $search-&gt;query(
        owner       =&gt; 'hiro',
        status      =&gt; { 'not' =&gt; [qw(new reopened)] },
        summary     =&gt; { 'contains' =&gt; 'yatta!' },
        reporter    =&gt; [qw( foo@example.com bar@example.com )]
    );
    
    print $_-&gt;id, "\n" for @{$search-&gt;results};</code></pre><h2>DESCRIPTION</h2>
<p>This class allows you to run ticket searches on a remote Trac instance.</p> <h2>ACCESSORS</h2> <h3>connection</h3> <h3>limit [NUMBER]</h3>
<p>Get/set the maximum number of results to fetch. Default is 500. This may also be limited by the Trac instance itself.</p> <h3>results</h3>
<p>Returns an arrayref of Net::Trac::Tickets for the current query.</p> <h3>url</h3>
<p>Returns the relative URL for the current query (note the format will be CSV).</p> <h2>METHODS</h2> <h3>query [PARAMHASH]</h3>
<p>Performs a ticket search with the given search conditions. Specify a hash of &quot;column =&quot; value&gt; pairs for which to search. Values may be a simple scalar, a hashref, or an arrayref. Specifying a hashref allows you to select a different operator for comparison (see below for a list). An arrayref allows multiple values to be <b>or</b>'d for the same column. Unfortunately Trac has no way of <b>and</b>ing multiple values for the same column.</p>
<p>Valid operators are &quot;is&quot; (default), &quot;not&quot;, &quot;contains&quot;, &quot;lacks&quot;, &quot;startswith&quot;, and &quot;endswith&quot;.</p>
<p>Returns undef on error and the results otherwise.</p> <h2>LICENSE</h2>
<p>Copyright 2008-2009 Best Practical Solutions.</p>
<p>This package is licensed under the same terms as Perl 5.8.8.</p>
