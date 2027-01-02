---
title: "es_cas_help(1)"
name: "es_cas_help"
section: "1"
letter: "e"
url: "/docs/linux/man/1-es_cas_help/"
description: "cas_help – help for the giac/xcas computer algebra system"
---

<p>cas_help – help for the giac/xcas computer algebra system</p> <h2>SYNOPSIS</h2>
<pre><code>cas_help keyword
en_cas_help keyword
es_cas_help keyword
fr_cas_help keyword</code></pre><h2>DESCRIPTION</h2>
<p>This is the help engine of the symbolic and numeric calculator <b>giac</b> by Bernard Parisse. It is available in some different languages.</p>
 <h2>EXAMPLE</h2>
<p><b>cas_help</b> gcd</p>
<dl> 
<dt>Help for gcd:</dt> 
<dd>gcd((Intg(a) or Poly),(Intg(b) or Poly)) <br/> Returns the greatest common divisor of 2 polynomials of several variables or of 2 integers or of 2 rationals. <br/> See also: 1/ lcm 2/ euler 2/ modgcd 3/ ezgcd 4/ psrgcd 5/ heugcd 6/ Gcd <br/> Ex1:gcd(45,75) <br/> Ex2:gcd(15/7,50/9) <br/> Ex3:gcd(x^2-2*x+1,x^3-1) <br/> Ex4:gcd(t^2-2*t+1,t^2+t-2) <br/> Ex5:gcd((x^2-1)*(y^2-1)*z^2,x^3*y^3*z+(-(y^3))*z+x^3*z-z)  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>icas</b>(1), <b>xcas</b>(1)</p>
 <h2>AUTHORS</h2>
<p><b>giac</b> is written by Bernard Parisse. https://www-fourier.ujf-grenoble.fr/~parisse/giac.html</p>
<p>This manual page was written by Carleos Artime &lt;carleos@pinon.ccu.uniovi.es&gt; and Ximin Luo &lt;infinity0@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
 <h2>LICENSE</h2>
<p>GPLv3+</p>
