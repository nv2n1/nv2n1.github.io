---
title: "UR::Object::View::Aspect(3)"
name: "ur-object-view-aspect"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-view-aspect/"
description: "UR::Object::View::Aspect – a specification for one aspect of a view"
---

<p>UR::Object::View::Aspect – a specification for one aspect of a view</p> <h2>SYNOPSIS</h2>
<pre><code> my $v = $o-&gt;create_view(
   perspective =&gt; 'default',
   toolkit =&gt; 'xml',
   aspects =&gt; [
     'id',
     'name',
     'title',
     { 
        name =&gt; 'department', 
        perspective =&gt; 'logo'
     },
     { 
        name =&gt; 'boss',
        label =&gt; 'Supervisor',
        aspects =&gt; [
            'name',
            'title',
            { 
              name =&gt; 'subordinates',
              perspective =&gt; 'graph by title'
            }
        ]
     }
   ]
 );</code></pre>
