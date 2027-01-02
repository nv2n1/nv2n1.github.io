---
title: "Finance::QuoteHist(3)"
name: "finance-quotehist"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quotehist/"
description: "Finance::QuoteHist – Perl module for fetching historical stock quotes."
---

<p>Finance::QuoteHist – Perl module for fetching historical stock quotes.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Finance::QuoteHist;
  $q = Finance::QuoteHist-&gt;new
     (
      symbols    =&gt; [qw(IBM UPS AMZN)],
      start_date =&gt; '01/01/2009', # or '1 year ago', see Date::Manip
      end_date   =&gt; 'today',
     );
  # Quotes
  foreach $row ($q-&gt;quotes()) {
    ($symbol, $date, $open, $high, $low, $close, $volume) = @$row;
    ...
  }
  # Splits
  foreach $row ($q-&gt;splits()) {
     ($symbol, $date, $post, $pre) = @$row;
  }
  # Dividends
  foreach $row ($q-&gt;dividends()) {
     ($symbol, $date, $dividend) = @$row;
  }
  # Culprit
  $fetch_class = $q-&gt;quote_source('IBM');</code></pre><h2>DESCRIPTION</h2>
<p>Finance::QuoteHist is a top level interface for fetching historical stock quotes from the web.</p>
<p>It is actually a front end to modules based on Finance::QuoteHist::Generic, the main difference being that it has a default <i>lineup</i> of web sites from which to attempt quote retrieval. If the prospect of mixing data from multiple sites seems scary to you, then use one of the site-specific modules directly.</p>
<p>Unless otherwise defined via the <i>lineup</i> attribute, this module will select a <i>lineup</i> for you, the default being:</p>

<pre>    Finance::QutoeHist::Yahoo
    Finance::QutoeHist::Google
</pre>
<p>Once instantiated, this module behaves identically to the first module in the <i>lineup</i>, sharing all of that module's methods.</p>
<p>Most queries will likely be handled by the first module in the lineup. If the site is down for some reason, or perhaps that site does not provide quotes for defunct ticker symbols, then the other sites in the lineup will be attempted.</p>
<p>See <b>Finance::QuoteHist::Generic</b>(3) for gory details on all of the parameters and methods this module accepts. The basic interface is noted below.</p> <h2>METHODS</h2>
<p>The basic user interface consists of several methods, as seen in the example above. Those methods are:</p>
<dl> 
<dt><b>quotes()</b></dt> 
<dd>Returns a list of rows (or a reference to an array containing those rows, if in scalar context). Each row contains the <b>Symbol</b>, <b>Date</b>, <b>Open</b>, <b>High</b>, <b>Low</b>, <b>Close</b>, and <b>Volume</b> for that date. Optionally, if non-adjusted values were requested, their will be an extra element at the end of the row for the <b>Adjusted</b> closing price.</dd> 
<dt><b>dividends()</b></dt> 
<dd>Returns a list of rows (or a reference to an array containing those rows, if in scalar context). Each row contains the <b>Date</b> and amount of the <b>Dividend</b>, in that order.</dd> 
<dt><b>splits()</b></dt> 
<dd>Returns a list of rows (or a reference to an array containing those rows, if in scalar context). Each row contains the <b>Date</b>, <b>Post</b> split shares, and <b>Pre</b> split shares, in that order.</dd> 
<dt>source($ticker, $target)</dt> 
<dd>Each of these methods displays which site-specific class actually retrieved the information, if any, for a particular ticker symbol and target such as 'quote' (default), 'dividend', or 'split'.</dd>
</dl> <h2>DISCLAIMER</h2>
<p>The data returned from these modules is in no way guaranteed, nor are the developers responsible in any way for how this data (or lack thereof) is used. The interface is based on URLs and page layouts that might change at any time. Even though these modules are designed to be adaptive under these circumstances, they will at some point probably be unable to retrieve data unless fixed or provided with new parameters. Furthermore, the data from these web sites is usually not even guaranteed by the web sites themselves, and oftentimes is acquired elsewhere. See the documentation for each site-specific module for more information regarding the disclaimer for that site.</p> <h2>AUTHOR</h2>
<p>Matthew P. Sisk, &lt;<i>sisk@mojotoad.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2021 Matthew P. Sisk. All rights reserved. All wrongs revenged. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Finance::QuoteHist::Generic</b>(3), <b>Finance::QuoteHist::Yahoo</b>(3), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
