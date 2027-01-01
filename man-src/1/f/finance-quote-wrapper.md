---
title: "finance-quote-wrapper(1)"
name: "finance-quote-wrapper"
section: "1"
letter: "f"
url: "/docs/linux/man/1-finance-quote-wrapper/"
description: "finance-quote-wrapper – internal interface between gnucash and Finance::Quote"
---

<p>finance-quote-wrapper – internal interface between gnucash and Finance::Quote</p> <h2>SYNOPSIS</h2>
<pre><code>finance-quote-wrapper</code></pre><h2>DESCRIPTION</h2>
<p>Input: a JSON encoded hash of namespaces and commodities to query prices for. Currencies all go under the &quot;currency' namespace, other commodities are grouped according to the quotes source they should be queried from There should also be a &quot;defaultcurrency&quot; key with the currency to be used as base currency for currency quotes.</p>
<p>{ <br/> &quot;defaultcurrency&quot;: &quot;EUR&quot;, <br/> &quot;currency&quot;: { <br/> &quot;XAG&quot;: &quot;&quot;, <br/> &quot;HKD&quot;: &quot;&quot;, <br/> &quot;USD&quot;: &quot;&quot; <br/> }, <br/> &quot;yahoo_json&quot;: { <br/> &quot;CSCO&quot;: &quot;&quot; <br/> } }</p>
<p>Output (on standard output):</p>
<p>The retrieved quotes in JSON format for further processing. These are the raw values returned by Finance::Quote. The caller is responsible for parsing and interpreting the results.</p>
<p>If there are program failures, an error message will be printed on standard error.</p>
<p>Exit status</p>
<p>0 - success non-zero - failure</p>
