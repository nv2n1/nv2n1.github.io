---
title: "cdist-type__rvm_gem(7)"
name: "cdist-type__rvm_gem"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__rvm_gem/"
description: "cdist-type__rvm_gemset – Manage Ruby gems through rvm"
---

<p>cdist-type__rvm_gemset – Manage Ruby gems through rvm</p> <h2>DESCRIPTION</h2>
<p>RVM is the Ruby enVironment Manager for the Ruby programming language.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>user</b></dt> 
<dd>The remote user account to use</dd> 
<dt><b>gemset</b></dt> 
<dd>The gemset to use</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>default</b></dt> 
<dd>Make the selected gemset the default</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Install the rails gem in gemset ruby-1.9.3-p0@myset for user bill
__rvm_gemset rails --gemset ruby-1.9.3-p0@myset --user bill --state present
# Do the same and also make ruby-1.9.3-p0@myset the default gemset
__rvm_gemset rails --gemset ruby-1.9.3-p0@myset --user bill \
                   --state present --default
# Remove it
__rvm_ruby rails --gemset ruby-1.9.3-p0@myset --user bill --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__rvm</b>(7), <b>cdist-type__rvm_gemset</b>(7), <b>cdist-type__rvm_ruby</b>(7)</p> <h2>AUTHORS</h2>
<p>Evax Software &lt;&lt;contact@evax.fr&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Evax Software. Free use of this software is granted under the terms of the GNU General Public License version 3 (GPLv3).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
