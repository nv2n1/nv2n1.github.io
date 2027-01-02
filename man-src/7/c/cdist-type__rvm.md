---
title: "cdist-type__rvm(7)"
name: "cdist-type__rvm"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__rvm/"
description: "cdist-type__rvm – Install rvm for a given user"
---

<p>cdist-type__rvm – Install rvm for a given user</p> <h2>DESCRIPTION</h2>
<p>RVM is the Ruby enVironment Manager for the Ruby programming language.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Install rvm for user billie
__rvm billie --state present
# Remove rvm
__rvm billie --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__rvm_gem</b>(7), <b>cdist-type__rvm_gemset</b>(7), <b>cdist-type__rvm_ruby</b>(7)</p> <h2>AUTHORS</h2>
<p>Evax Software &lt;&lt;contact@evax.fr&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Evax Software. Free use of this software is granted under the terms of the GNU General Public License version 3 (GPLv3).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
