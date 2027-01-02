---
title: "cdist-type__rvm_gemset(7)"
name: "cdist-type__rvm_gemset"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__rvm_gemset/"
description: "cdist-type__rvm_gemset – Manage gemsets through rvm"
---

<p>cdist-type__rvm_gemset – Manage gemsets through rvm</p> <h2>DESCRIPTION</h2>
<p>RVM is the Ruby enVironment Manager for the Ruby programming language.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>user</b></dt> 
<dd>The remote user account to use</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>default</b></dt> 
<dd>If present, set the given gemset as default.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Install the gemset @myset for user charles on based on ruby-1.9.3-0
__rvm_gemset ruby-1.9.3-p0@myset --user charles --state present
# Do the same and make ruby-1.9.3-p0@myset the default gemset
__rvm_gemset ruby-1.9.3-p0@myset --user charles --state present --default
# Remove the gemset @myset for user john
__rvm_ruby ruby-1.9.3-p0@myset --user john --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__rvm</b>(7), <b>cdist-type__rvm_gem</b>(7), <b>cdist-type__rvm_ruby</b>(7)</p> <h2>AUTHORS</h2>
<p>Evax Software &lt;&lt;contact@evax.fr&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Evax Software. Free use of this software is granted under the terms of the GNU General Public License version 3 (GPLv3).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
