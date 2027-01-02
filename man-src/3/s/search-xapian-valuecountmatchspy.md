---
title: "Search::Xapian::ValueCountMatchSpy(3)"
name: "search-xapian-valuecountmatchspy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-valuecountmatchspy/"
description: "Search::Xapian::ValueCountMatchSpy – Class for counting the frequencies of values in the matching documents."
---

<p>Search::Xapian::ValueCountMatchSpy – Class for counting the frequencies of values in the matching documents.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Search::Xapian qw(:all);
  my $db = Search::Xapian::Database-&gt;new( '[DATABASE DIR]' );
  my $enq = $db-&gt;enquire( '[QUERY TERM]' );
  my $spy = Search::Xapian::ValueCountMatchSpy-&gt;new(0);
  $enq-&gt;add_matchspy($spy);
  my $mset = $enq-&gt;get_mset(0, 10, 10000);
  print "Match spy registered " . $spy-&gt;get_total() . " documents\n";
  my $end = $spy-&gt;values_end();
  for (my $it = $spy-&gt;values_begin(); $it != $end; $it++) {
    print $it-&gt;get_termname() . " - " . $it-&gt;get_termfreq();
  }</code></pre><h2>DESCRIPTION</h2>
<p>Class for counting the frequencies of values in the matching documents. Wraps Xapian::ValueCountMatchSpy</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Constructor. Either takes no parameters, or a single valueno parameter identifying the slot.</dd> 
<dt>get_total</dt> 
<dd>Return the total number of documents tallied.</dd> 
<dt>values_begin</dt> 
<dd>Get an iterator over the values seen in the slot.</dd> 
<dt>values_end</dt> 
<dd>End iterator corresponding to <b>values_begin()</b>.</dd> 
<dt>top_values_begin &lt;maxvalues&gt;</dt> 
<dd>Get an iterator over the most frequent values seen in the slot.</dd> 
<dt>top_values_end &lt;maxvalues&gt;</dt> 
<dd>End iterator corresponding to <b>top_values_begin()</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Search::Xapian, Search::Xapian::MatchSpy</p>
