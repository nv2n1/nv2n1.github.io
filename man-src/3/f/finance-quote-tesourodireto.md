---
title: "Finance::Quote::TesouroDireto(3)"
name: "finance-quote-tesourodireto"
section: "3"
letter: "f"
url: "/docs/linux/man/3-finance-quote-tesourodireto/"
description: "Finance::Quote::TesouroDireto – Obtain quotes for Brazilian government bounds"
---

<p>Finance::Quote::TesouroDireto – Obtain quotes for Brazilian government bounds</p> <h2>SYNOPSIS</h2>
<pre><code>    use Finance::Quote;
    $q = Finance::Quote-&gt;new;
    %stockinfo = $q-&gt;fetch("tesouro_direto", "Tesouro IPCA+ 2045");</code></pre><h2>DESCRIPTION</h2>
<p>This module obtains quotes for Brazilian government bounds, obtained from the dataset released by Secretaria do Tesouro Nacional on Tesouro Transparente under the Open Database License (ODbL):</p>
<p>https://www.tesourotransparente.gov.br/ckan/dataset/taxas-dos-titulos-ofertados-pelo-tesouro-direto</p> <h2>LABELS RETURNED</h2>
<p>The following labels may be returned by Finance::Quote::TesouroDireto: exchange, name, symbol, date, price, last, method, currency.</p>
