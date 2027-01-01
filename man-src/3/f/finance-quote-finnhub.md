---
title: "Finance::Quote::Finnhub(3)"
name: "finance-quote-finnhub"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-finnhub/"
description: "Finance::Quote::Finnhub – Obtain quotes from https://finnhub.io"
---

<p>Finance::Quote::Finnhub – Obtain quotes from https://finnhub.io</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new('Finnhub', finnhub =&gt; {API_KEY =&gt; 'your-finnhub-api-key'});
    %info = $q-&gt;fetch('finnhub', 'AAPL', 'MSFT');</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches information from &lt;https://finnhub.io&gt;.</p>
<p>This module is loaded by default on a Finance::Quote object. It's also possible to load it explicitly by placing &quot;Finnhub&quot; in the argument list to Finance::Quote-&gt;<b>new()</b>.</p>
<p>This module provides the &quot;finnhub&quot;, &quot;usa&quot;, &quot;nyse&quot;, and &quot;nasdaq&quot; fetch methods.</p> <h2>API_KEY</h2>
<p>&lt;https://finnhub.io&gt; requires users to register and obtain an API key (token). A free key is available with no credit card and is intended for personal, non-professional use.</p>
<p>The API key may be set by either providing a module specific hash to Finance::Quote-&gt;new as in the above example, or by setting the environment variable FINNHUB_API_KEY.</p> <h2>RATE LIMITING</h2>
<p>The free tier permits 60 API calls per minute and this module makes one call per requested symbol. Requests are paced with a sliding window so that batches up to 60 symbols run at full speed and larger batches are slowed just enough to stay within the limit. Holders of a paid key may raise the limit by passing &quot;finnhub =&gt; { CALLS_PER_MINUTE =&gt; N }&quot; to Finance::Quote-&gt;new.</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::Finnhub: symbol, last, open, high, low, close, net, p_change, date, isodate, currency, method.</p> <h2>CAVEATS</h2>
<p>The free Finnhub tier covers US listed equities, ETFs, forex, and cryptocurrency. The trade date is derived from the last trade timestamp returned by the quote endpoint, interpreted in the local timezone.</p>
<p>The quote endpoint does not report a currency. Because the free tier only covers US listed securities, this module assumes all prices are in USD. Do not rely on the currency for securities priced in another currency.</p>
<p>Because requests are paced to honour the rate limit, fetching a large list of symbols can take longer than a minute and will block until it completes.</p>
