---
title: "WWW::Bugzilla::Search(3)"
name: "www-bugzilla-search"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-bugzilla-search/"
description: "WWW::Bugzilla::Search – Handles searching bugzilla bugs via WWW::Mechanize."
---

<p>WWW::Bugzilla::Search – Handles searching bugzilla bugs via WWW::Mechanize.</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Bugzilla::Search;
    # Login
    my $search = WWW::Bugzilla::Search-&gt;new(
        server =&gt; 'bugs.example.com',
        email =&gt; 'user@example.com',
        password =&gt; 'my_passwd',
    );
    $search-&gt;summary('This is my summary');
    my @bugs = $search-&gt;search();</code></pre><h2>DESCRIPTION</h2>
<p>WWW::Bugzilla::Search provides an API to search for bugs in a Bugzilla database. Any resulting bugs will be returned as instances of WWW::Bugzilla bugs.</p> <h2>INTERFACE</h2> <h3>Multiple choice search criteria</h3>
<p>The following fields are multiple choice fields:</p>
<p>classification, component, op_sys, priority, product, resolution, bug_severity, bug_status, target_milestone, version, hardware, rep_platform</p>
<p>Available options can be retrieved via:</p>

<pre>    $search-&gt;field();
</pre>
<p>To choose a given value, use:</p>

<pre>    $search-&gt;field('value');
</pre> <h3>Text search criteria</h3>
<p>The following fields are avaiilable for text searching:</p>
<p>assigned_to, reporter, summary</p>
<p>To searc using a given field, use:</p>

<pre>    $search-&gt;field('value');
</pre> <h3>Methods</h3>
<p><i></i><b><i>search()</i></b><i></i></p>
<p>Searches Bugzilla with the defined criteria. Returns a list of bugs that match the criteria. Each bug is a separate instance of WWW::Bugzilla</p>
<p><i></i><b><i>reset()</i></b><i></i></p>
<p>Resets all search criteria.</p> <h2>BUGS, IMPROVEMENTS</h2>
<p>There may well be bugs in this module. Using it as I have, I just have not run into any. In addition, this module does not support ALL of Bugzilla's features. I will consider any patches or improvements, just send me an email at the address listed below.</p> <h2>AUTHOR</h2>
<p>Written by: <br/> Brian Caswell (bmc@shmoo.com)</p>
<p>Portions taken from WWW::Bugzilla, originally written by: <br/> Matthew C. Vella (the_mcv@yahoo.com)</p> <h2>LICENSE</h2>
<pre>  WWW::Bugzilla::Search - Module providing API to search Bugzilla bugs.
  Copyright (C) 2006 Brian Caswell (bmc@shmoo.com)
  Portions Copyright (C) 2003 Matthew C. Vella (the_mcv@yahoo.com)
                                                                    
  This module is free software; you can redistribute it and/or modify it
  under the terms of either:
                                                                      
  a) the GNU General Public License as published by the Free Software
  Foundation; either version 1, or (at your option) any later version,                                                                      
  or
                                                                      
  b) the &quot;Artistic License&quot; which comes with this module.
                                                                      
  This program is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See either
  the GNU General Public License or the Artistic License for more details.
                                                                      
  You should have received a copy of the Artistic License with this
  module, in the file ARTISTIC.  If not, I'll be glad to provide one.
                                                                      
  You should have received a copy of the GNU General Public License
  along with this program; if not, write to the Free Software
  Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307
  USA
</pre>
