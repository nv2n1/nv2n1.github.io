---
title: "equityoption(1)"
name: "equityoption"
section: "1"
letter: "e"
url: "/docs/linux/man/1-equityoption/"
description: "EquityOption – Example of using QuantLib to value equity options"
---

<p>EquityOption – Example of using QuantLib to value equity options</p> <h2>SYNOPSIS</h2>
<pre><code>EquityOption</code></pre><h2>DESCRIPTION</h2>
<p><b>EquityOption</b> is an example of using <i>QuantLib</i>.</p>
<p>For a given set of option parameters, it computes the value of three different equity options types (with european, bermudan and american exercise features) using different valuation algorithms.</p>
<p>The calculation methods are Black-Scholes (for european options only), Barone-Adesi/Whaley (american-only), Bjerksund/Stensland (american), Integral (european), Finite differences, Binomial Jarrow-Rudd, Binomial Cox-Ross-Rubinstein, Additive equiprobabilities, Binomial Trigeorgis, Binomial Tian, Binomial Leisen-Reimer, crude Monte Carlo (european-only) and Sobol-sequence Monte Carlo (european-only).</p>
 <h2>SEE ALSO</h2>
<p>The source code <i>EquityOption.cpp</i>, <b><a href="/docs/linux/man/1-bermudanswaption/">BermudanSwaption</a></b>(1), <b>Bonds</b>(1), <b><a href="/docs/linux/man/1-callablebonds/">CallableBonds</a></b>(1), <b><a href="/docs/linux/man/1-cds/">CDS</a></b>(1), <b><a href="/docs/linux/man/1-convertiblebonds/">ConvertibleBonds</a></b>(1), <b><a href="/docs/linux/man/1-discretehedging/">DiscreteHedging</a></b>(1), <b><a href="/docs/linux/man/1-fittedbondcurve/">FittedBondCurve</a></b>(1), <b><a href="/docs/linux/man/1-fra/">FRA</a></b>(1), <b>MarketModels</b>(1), <b>MulticurveBootstrapping</b>(1), <b><a href="/docs/linux/man/1-replication/">Replication</a></b>(1), <b><a href="/docs/linux/man/1-repo/">Repo</a></b>(1), the QuantLib documentation and website at <i>https://www.quantlib.org</i>.</p>
 <h2>AUTHORS</h2>
<p>The QuantLib Group (see <i>Contributors.txt</i>).</p>
<p>This manual page was added by Dirk Eddelbuettel &lt;edd@debian.org&gt;, the Debian GNU/Linux maintainer for <b>QuantLib</b>.</p>
