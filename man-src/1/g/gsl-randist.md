---

title: "gsl-randist(1)"
name: "gsl-randist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsl-randist/"
description: "gsl-randist – generate random samples from various distributions"
---

<p>gsl-randist – generate random samples from various distributions</p> <h2>SYNOPSYS</h2>
<p><b>gsl-randist seed n DIST param1 param2 [..]</b></p> <h2>DESCRIPTION</h2>
<p><b>gsl-randist</b> is a demonstration program for the GNU Scientific Library. It generates n random samples from the distribution DIST using the distribution parameters param1, param2, ...</p> <h2>EXAMPLE</h2>
<p>Here is an example. We generate 10000 random samples from a Cauchy distribution with a width of 30 and histogram them over the range -100 to 100, using 200 bins.</p>
<p> <br/> gsl-randist 0 10000 cauchy 30 | gsl-histogram -- -100 100 200 &gt; histogram.dat</p>
<p>A plot of the resulting histogram will show the familiar shape of the Cauchy distribution with fluctuations caused by the finite sample size.</p>
<p> <br/> awk '{print $1, $3 ; print $2, $3}' histogram.dat | graph -T X</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-gsl/">gsl</a>(3)</b>, <b><a href="/docs/linux/man/1-gsl-histogram/">gsl-histogram</a>(1)</b>.</p>
 <h2>AUTHOR</h2>
<p><b>gsl-randist</b> was written by James Theiler and Brian Gough. Copyright 1996-2000; for copying conditions see the GNU General Public Licence.</p>
<p>This manual page was added by the Dirk Eddelbuettel &lt;edd@debian.org&gt;, the Debian GNU/Linux maintainer for <b>GSL</b>.</p>
