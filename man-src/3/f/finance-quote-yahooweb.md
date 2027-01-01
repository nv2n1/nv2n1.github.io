---
title: "Finance::Quote::YahooWeb(3)"
name: "finance-quote-yahooweb"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-yahooweb/"
description: "Finance::Quote::YahooWeb – Obtain quotes from https://finance.yahoo.com/quote"
---

<p>Finance::Quote::YahooWeb – Obtain quotes from https://finance.yahoo.com/quote</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new('YahooWeb');
    %info = $q-&gt;fetch('yahooweb', "IBM", "AAPL");</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from https://finance.yahoo.com/quote.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;YahooWeb&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides the &quot;yahooweb&quot; fetch method.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::YahooWeb : <br/> symbol name exchange currency isodate last open high low volume</p>
