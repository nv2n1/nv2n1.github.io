---
title: "fittedbondcurve(1)"
name: "fittedbondcurve"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fittedbondcurve/"
description: "FittedBondCurve – Example of using QuantLib to fit discount curves"
---

<p>FittedBondCurve – Example of using QuantLib to fit discount curves</p> <h2>SYNOPSIS</h2>
<pre><code>FittedBondCurve</code></pre><h2>DESCRIPTION</h2>
<p><b>FittedBondCurve</b> is an example of using <i>QuantLib</i>.</p>
<p>For a given set of coupons and terms to maturity, it computes the value of a bond by fitting the yields to a curve using different methods.</p>
<p>The fitting methods are exponential splines, simple polynomials, Nelson-Siegel, and cubic B-splines. It then shifts the evaluation date into the future to compute implied forward par rates. It also computes yields after small price shifts.</p>
 <h2>SEE ALSO</h2>
<p>The source code <i>FittedBondCurve.cpp</i>, <b><a href="/docs/linux/man/1-bermudanswaption/">BermudanSwaption</a></b>(1), <b>Bonds</b>(1), <b><a href="/docs/linux/man/1-callablebonds/">CallableBonds</a></b>(1), <b><a href="/docs/linux/man/1-cds/">CDS</a></b>(1), <b><a href="/docs/linux/man/1-convertiblebonds/">ConvertibleBonds</a></b>(1), <b><a href="/docs/linux/man/1-discretehedging/">DiscreteHedging</a></b>(1), <b><a href="/docs/linux/man/1-equityoption/">EquityOption</a></b>(1), <b><a href="/docs/linux/man/1-fra/">FRA</a></b>(1), <b>MarketModels</b>(1), <b>MulticurveBootstrapping</b>(1), <b><a href="/docs/linux/man/1-replication/">Replication</a></b>(1), <b><a href="/docs/linux/man/1-repo/">Repo</a></b>(1), the QuantLib documentation and website at <i>https://www.quantlib.org</i>.</p>
 <h2>AUTHORS</h2>
<p>The QuantLib Group (see <i>Contributors.txt</i>).</p>
<p>This manual page was added by Dirk Eddelbuettel &lt;edd@debian.org&gt;, the Debian GNU/Linux maintainer for <b>QuantLib</b>.</p>
