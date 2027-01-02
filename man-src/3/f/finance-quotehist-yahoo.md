---
title: "Finance::QuoteHist::Yahoo(3)"
name: "finance-quotehist-yahoo"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quotehist-yahoo/"
description: "Finance::QuoteHist::Yahoo – Site-specific subclass for retrieving historical stock quotes."
---

<p>Finance::QuoteHist::Yahoo – Site-specific subclass for retrieving historical stock quotes.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Finance::QuoteHist::Yahoo;
  $q = new Finance::QuoteHist::Yahoo
     (
      symbols    =&gt; [qw(IBM UPS AMZN)],
      start_date =&gt; '01/01/2009',
      end_date   =&gt; 'today',
     );
  # Values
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
  }</code></pre><h2>DESCRIPTION</h2>
<p>Finance::QuoteHist::Yahoo is a subclass of Finance::QuoteHist::Generic, specifically tailored to read historical quotes, dividends, and splits from the Yahoo web site (<i>http://table.finance.yahoo.com/</i>).</p>
<p>For quotes and dividends, Yahoo can return data quickly in CSV format. Both of these can also be extracted from HTML tables. Splits are extracted from the HTML of the 'Basic Chart' page for that ticker.</p>
<p>There are no date range restrictions on CSV queries for quotes and dividends.</p>
<p>For HTML queries, Yahoo takes arbitrary date ranges as arguments, but breaks results into pages of 66 entries.</p>
<p>Please see <b>Finance::QuoteHist::Generic</b>(3) for more details on usage and available methods. If you just want to get historical quotes and are not interested in the details of how it is done, check out <b>Finance::QuoteHist</b>(3).</p> <h2>METHODS</h2>
<p>The basic user interface consists of three methods, as seen in the example above. Those methods are:</p>
<dl> 
<dt><b>quotes()</b></dt> 
<dd>Returns a list of rows (or a reference to an array containing those rows, if in scalar context). Each row contains the <b>Symbol</b>, <b>Date</b>, <b>Open</b>, <b>High</b>, <b>Low</b>, <b>Close</b>, and <b>Volume</b> for that date.</dd> 
<dt><b>dividends()</b></dt> 
<dd>Returns a list of rows (or a reference to an array containing those rows, if in scalar context). Each row contains the <b>Symbol</b>, <b>Date</b>, and amount of the <b>Dividend</b>, in that order.</dd> 
<dt><b>splits()</b></dt> 
<dd>Returns a list of rows (or a reference to an array containing those rows, if in scalar context). Each row contains the <b>Symbol</b>, <b>Date</b>, <b>Post</b> split shares, and <b>Pre</b> split shares, in that order.</dd>
</dl>
<p>The following methods override methods provided by the Finance::QuoteHist::Generic module; more of this was necessary than is typical for a basic query site due to the variety of query types and data formats available on Yahoo.</p>
<dl> 
<dt><b>url_maker()</b></dt> 
<dd>Returns a subroutine reference tailored for the current target mode and parsing mode. The routine is an iterator that will produce all necessary URLs on repeated invocations necessary to complete a query.</dd> 
<dt><b>extractors()</b></dt> 
<dd>Returns a hash of subroutine references that attempt to extract embedded values (dividends or splits) within the results from a larger query.</dd> 
<dt><b>labels()</b></dt> 
<dd>Includes the 'adj' column.</dd>
</dl> <h2>REQUIRES</h2>
<p>Finance::QuoteHist::Generic</p> <h2>DISCLAIMER</h2>
<p>The data returned from these modules is in no way guaranteed, nor are the developers responsible in any way for how this data (or lack thereof) is used. The interface is based on URLs and page layouts that might change at any time. Even though these modules are designed to be adaptive under these circumstances, they will at some point probably be unable to retrieve data unless fixed or provided with new parameters. Furthermore, the data from these web sites is usually not even guaranteed by the web sites themselves, and oftentimes is acquired elsewhere.</p>
<p>If you would like to know more, check out the terms of service from Yahoo!, which can be found here:</p>

<pre>  http://docs.yahoo.com/info/terms/
</pre>
<p>If you still have concerns, then use another site-specific historical quote instance, or none at all.</p>
<p>Above all, play nice.</p> <h2>AUTHOR</h2>
<p>Matthew P. Sisk, &lt;<i>sisk@mojotoad.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2021 Matthew P. Sisk. All rights reserved. All wrongs revenged. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Finance::QuoteHist::Generic</b>(3), <b>Finance::QuoteHist</b>(3), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
