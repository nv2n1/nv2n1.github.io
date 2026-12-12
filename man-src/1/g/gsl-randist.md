---

title: "gsl-randist(1)"
name: "gsl-randist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsl-randist/"
description: "gsl-randist – generate random samples from various distributions"
---

<p> gsl-randist &#8211; generate random samples from various distributions</p>
<h2>SYNOPSYS</h2>
<p> <code>gsl-randist seed n DIST param1 param2 [..]</code></p>
<h2>DESCRIPTION</h2>
<p> <code>gsl-randist </code> is a demonstration program for the GNU Scientific Library. It generates n random samples from the distribution DIST using the distribution parameters param1, param2, &#8230;</p>
<h2>EXAMPLE</h2>
<p> Here is an example. We generate 10000 random samples from a Cauchy distribution with a width of 30 and histogram them over the range -100 to 100, using 200 bins.<br/>
&nbsp;<br/>
&nbsp;&nbsp;gsl-randist 0 10000 cauchy 30 | gsl-histogram -100 100 200&nbsp;&gt;&nbsp;histogram.dat<br/>
&nbsp; A plot of the resulting histogram will show the familiar shape of the Cauchy distribution with fluctuations caused by the finite sample size. </p>
<p>&nbsp;&nbsp;awk&nbsp;&#8216;{print&nbsp;$1,&nbsp;$3&nbsp;;&nbsp;print&nbsp;$2,&nbsp;$3}&#8217;&nbsp;histogram.dat | graph -T X </p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/3-gsl/">gsl</a>(3)</code>, <code><a href="/docs/linux/man/1-gsl-histogram/">gsl-histogram</a>(1)</code>. </p>
<h2>AUTHOR</h2>
<p> <code>gsl-randist </code> was written by James Theiler and Brian Gough. Copyright 1996-2000; for copying conditions see the GNU General Public Licence. </p>
<p> This manual page was added by the Dirk Eddelbuettel &lt;edd [at] debian.org&gt;, the Debian GNU/Linux maintainer for <code>GSL</code>. </p>
