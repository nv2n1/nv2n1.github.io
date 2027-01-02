---
title: "HTML::Mason::MethodMaker(3)"
name: "html-mason-methodmaker"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-methodmaker/"
description: "HTML::Mason::MethodMaker – Used to create simple get & get/set methods in other classes"
---

<p>HTML::Mason::MethodMaker – Used to create simple get &amp; get/set methods in other classes</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Mason::MethodMaker
     ( read_only =&gt; 'foo',
       read_write =&gt; [
                      [ bar =&gt; { type =&gt; SCALAR } ],
                      [ baz =&gt; { isa =&gt; 'HTML::Mason::Baz' } ],
                      'quux', # no validation
                     ],
       read_write_contained =&gt; { other_object =&gt;
                                 [
                                  [ 'thing1' =&gt; { isa =&gt; 'Thing1' } ],
                                  'thing2', # no validation
                                 ]
                               },
     );</code></pre><h2>DESCRIPTION</h2>
<p>This automates the creation of simple accessor methods.</p> <h2>USAGE</h2>
<p>This module creates methods when it is &quot;use&quot;'d by another module. There are three types of methods: 'read_only', 'read_write', 'read_write_contained'.</p>
<p>Attributes specified as 'read_only' get an accessor that only returns the value of the attribute. Presumably, these attributes are set via more complicated methods in the class or as a side effect of one of its methods.</p>
<p>Attributes specified as 'read_write' will take a single optional parameter. If given, this parameter will become the new value of the attribute. This value is then returned from the method. If no parameter is given, then the current value is returned.</p>
<p>If you want the accessor to use &quot;Params::Validate&quot; to validate any values passed to the accessor (and you _do_), then the the accessor specification should be an array reference containing two elements. The first element is the accessor name and the second is the validation spec.</p>
<p>The 'read_write_contained' parameter is used to create accessor for delayed contained objects. A <i>delayed</i> contained object is one that is <b>not</b> created in the containing object's accessor, but rather at some point after the containing object is constructed. For example, the Interpreter object creates Request objects after the Interpreter itself has been created.</p>
<p>The value of the 'read_write_contained' parameter should be a hash reference. The keys are the internal name of the contained object, such as &quot;request&quot; or &quot;compiler&quot;. The values for the keys are the same as the parameters given for 'read_write' accessors.</p>
