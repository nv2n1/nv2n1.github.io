---
title: "Net::DNS::Parameters(3)"
name: "net-dns-parameters"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dns-parameters/"
description: "Net::DNS::Parameters – DNS parameter assignments"
---

<p>Net::DNS::Parameters – DNS parameter assignments</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::DNS::Parameters;</code></pre><h2>DESCRIPTION</h2>
<p>Net::DNS::Parameters is a Perl package representing the DNS parameter allocation (key,value) tables as recorded in the definitive registry maintained and published by IANA.</p> <h2>FUNCTIONS</h2> <h3>classbyname, typebyname, opcodebyname, rcodebyname, ednsoptionbyname, dsotypebyname</h3>
<p>Access functions which return the numerical code corresponding to the given mnemonic.</p> <h3>classbyval, typebyval, opcodebyval, rcodebyval, ednsoptionbyval, dsotypebyval</h3>
<p>Access functions which return the canonical mnemonic corresponding to the given numerical code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c)2012,2016 Dick Franks.</p>
<p>Portions Copyright (c)1997 Michael Fuhr.</p>
<p>Portions Copyright (c)2003 Olaf Kolkman.</p>
<p>All rights reserved.</p> <h2>LICENSE</h2>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the original copyright notices appear in all copies and that both copyright notice and this permission notice appear in supporting documentation, and that the name of the author not be used in advertising or publicity pertaining to distribution of the software without specific prior written permission.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>perl, Net::DNS, IANA Registry &lt;http://www.iana.org/assignments/dns-parameters&gt;</p>
