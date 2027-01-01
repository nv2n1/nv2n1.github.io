---
title: "Finance::Quote::TSP(3)"
name: "finance-quote-tsp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-tsp/"
description: "Finance::Quote::TSP – Obtain fund prices for US Federal Government Thrift Savings Plan"
---

<p>Finance::Quote::TSP – Obtain fund prices for US Federal Government Thrift Savings Plan</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %info = $q-&gt;fetch('tsp','c');       #get value of C - Common Stock Index Investment Fund
    %info = $q-&gt;fetch('tsp','l2040');   #get value of the L2040 Lifecycle Fund
    %info = $q-&gt;fetch('tsp','lincome'); #get value of the LINCOME Lifecycle Fund</code></pre><h2>DESCRIPTION</h2>
<p>This module fetches fund information from the &quot;Thrift Savings Plan&quot;</p>

<pre>    http://www.tsp.gov
</pre>
<p>The quote symbols are</p>

<pre>    C          common stock fund
    F          fixed income fund
    G          government securities fund
    I          international stock fund
    S          small cap stock fund
    LX         lifecycle fund X (eg 2050 or INCOME)
</pre> <h2>LABELS RETURNED</h2>
<p>The following labels are returned by Finance::Quote::TSP :</p>

<pre>    date        latest date, eg. &quot;21/02/10&quot;
    isodate     latest date, eg. &quot;2010-02-21&quot;
    last        latest available price, eg. &quot;16.1053&quot;
    currency    &quot;USD&quot;
    method      &quot;tsp&quot;
    source      TSP URL
</pre> <h2>SEE ALSO</h2>
<p>Thrift Savings Plan, http://www.tsp.gov</p>
