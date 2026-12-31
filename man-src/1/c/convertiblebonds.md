---
title: "convertiblebonds(1)"
name: "convertiblebonds"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convertiblebonds/"
description: "ConvertibleBonds – Example of using QuantLib to value convertible bonds"
---

<p>ConvertibleBonds – Example of using QuantLib to value convertible bonds</p> <h2>SYNOPSIS</h2>
<pre><code>ConvertibleBonds</code></pre><h2>DESCRIPTION</h2>
<p><b>ConvertibleBonds</b> is an example of using <i>QuantLib</i>.</p>
<p>For a given set of option parameters, it computes the value of a convertible bond with an embedded put option for two different equity options types (with european and american exercise features) using the Tsiveriotis-Fernandes method with different implied tree algorithms.</p>
<p>The tree types are Jarrow-Rudd, Cox-Ross-Rubinstein, Additive equiprobabilities, Trigeorgis, Tian and Leisen-Reimer.</p>
 <h2>SEE ALSO</h2>
<p>The source code <i>ConvertibleBonds.cpp</i>, <b><a href="/docs/linux/man/1-bermudanswaption/">BermudanSwaption</a></b>(1), <b>Bonds</b>(1), <b><a href="/docs/linux/man/1-callablebonds/">CallableBonds</a></b>(1), <b><a href="/docs/linux/man/1-cds/">CDS</a></b>(1), <b><a href="/docs/linux/man/1-discretehedging/">DiscreteHedging</a></b>(1), <b><a href="/docs/linux/man/1-equityoption/">EquityOption</a></b>(1), <b><a href="/docs/linux/man/1-fittedbondcurve/">FittedBondCurve</a></b>(1), <b><a href="/docs/linux/man/1-fra/">FRA</a></b>(1), <b>MarketModels</b>(1), <b>MulticurveBootstrapping</b>(1), <b><a href="/docs/linux/man/1-replication/">Replication</a></b>(1), <b><a href="/docs/linux/man/1-repo/">Repo</a></b>(1), the QuantLib documentation and website at <i>https://www.quantlib.org</i>.</p>
 <h2>AUTHORS</h2>
<p>The QuantLib Group (see <i>Contributors.txt</i>).</p>
<p>This manual page was added by Dirk Eddelbuettel &lt;edd@debian.org&gt;, the Debian GNU/Linux maintainer for <b>QuantLib</b>.</p>
