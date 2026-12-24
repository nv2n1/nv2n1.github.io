---
title: "sane-as6e(5)"
name: "sane-as6e"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-as6e/"
description: "sane-as6e – SANE backend for using the Artec AS6E parallel port interface scanner."
---

<p>sane-as6e – SANE backend for using the Artec AS6E parallel port interface scanner.</p>
 <h2>DESCRIPTION</h2>
<p>The <b>sane-as6e</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to Artec AS6E flatbed scanner. It requires the <b>as6edriver</b> program in order to operate. The <b>as6edriver</b> program is not included with the SANE package. It can be found at <i>http://as6edriver.sourceforge.net</i>. See the as6edriver documentation for technical information.</p>
<p>The <b>as6edriver</b> program must be in the path for executables (<b>$PATH</b>). Especially if you run <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8) (the SANE network scanning daemon), take care to setup the path for <b>inetd</b>(8) or <b><a href="/docs/linux/man/8-xinetd/">xinetd</a></b>(8) correctly or place the program in a directory that is in the path.</p>
 <h2>FILES</h2>
<p><b>as6edriver</b> - driver program that controls the scanner.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b>as6edriver</b>(5), <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8), <b>inetd</b>(8), <b><a href="/docs/linux/man/8-xinetd/">xinetd</a></b>(8) <br/> <i>http://as6edriver.sourceforge.net</i></p>
 <h2>AUTHOR</h2>
<p>Eugene S. Weiss</p>
 <h2>EMAIL-CONTACT</h2>
<p><i>yossarian@users.sourceforge.net</i></p>
