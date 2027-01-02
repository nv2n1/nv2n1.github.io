---
title: "xcas(1)"
name: "xcas"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xcas/"
description: "giac – computer algebra system"
---

<p>giac – computer algebra system</p> <h2>SYNOPSIS</h2>
<pre><code>giac [options] files
icas [options] files
xcas files</code></pre><h2>DESCRIPTION</h2>
<p><b>giac</b> is an advanced symbolic and numeric calculator. The console interface is named <b>icas</b> or equivalently <b>giac</b>. The corresponding GUI program is called <b>xcas</b>.</p>
<p>These programs have extensive documentation. The <i>GIAC/XCAS manual</i> is available in Info format by invoking `info giac`, and in HTML and DVI format in <i>/usr/share/giac/doc</i>. One can also obtain some help about a keyword like this, from inside the program:</p>

<p> <br/> 0&gt;&gt; ?gcd <br/> Returns the greatest common divisor of 2 polynomials of several variables <br/> or of 2 integers or of 2 rationals. <br/> (Intg(a) or Poly),(Intg(b) or Poly) <br/> gcd(45,75); gcd(15/7,50/9); gcd(x^2-2*x+1,x^3-1); gcd(t^2-2*t+1,t^2+t-2); <br/> gcd((x^2-1)*(y^2-1)*z^2,x^3*y^3*z+(-(y^3))*z+x^3*z-z) <br/> lcm,euler,modgcd,ezgcd,psrgcd,heugcd,Gcd</p>
<p>The equivalent output may be retrieved by invoking (e.g.) `cas_help gcd`.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>--texmacs</b></dt> 
<dd>To call giac/icas from inside Texmacs. Users should not need to do this.</dd> 
<dt><b>--emacs</b></dt> 
<dd>To call giac/icas from inside Emacs. Users should not need to do this.</dd> 
<dt><b>--sage</b></dt> 
<dd>To call giac/icas from inside Sage. Users should not need to do this.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cas_help</b>(1)</p>
 <h2>AUTHORS</h2>
<p><b>giac</b> is written by Bernard Parisse. https://www-fourier.ujf-grenoble.fr/~parisse/giac.html</p>
<p>This manual page was written by Carleos Artime &lt;carleos@pinon.ccu.uniovi.es&gt; and Ximin Luo &lt;infinity0@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
 <h2>LICENSE</h2>
<p>GPLv3+</p>
