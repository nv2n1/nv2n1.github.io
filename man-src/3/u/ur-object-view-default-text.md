---
title: "UR::Object::View::Default::Text(3)"
name: "ur-object-view-default-text"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-view-default-text/"
description: "UR::Object::View::Default::Text – object views in text format"
---

<p>UR::Object::View::Default::Text – object views in text format</p> <h2>SYNOPSIS</h2>
<pre><code>  $o = Acme::Product-&gt;get(1234);
  # generates a UR::Object::View::Default::Text object:
  $v = $o-&gt;create_view(
      toolkit =&gt; 'text',
      aspects =&gt; [
        'id',
        'name',
        'qty_on_hand',
        'outstanding_orders' =&gt; [   
          'id',
          'status',
          'customer' =&gt; [
            'id',
            'name',
          ]
        ],
      ],
  );
  $txt1 = $v-&gt;content;
  $o-&gt;qty_on_hand(200);
  
  $txt2 = $v-&gt;content;</code></pre><h2>DESCRIPTION</h2>
<p>This class implements basic text views of objects. It is used for command-line tools, and is the base class for other specific text formats like XML, HTML, JSON, etc.</p> <h2>WRITING A SUBCLASS</h2>
<pre>  # In Acme/Product/View/OutstandingOrders/Text.pm
  package Acme::Product::View::OutstandingOrders::Text;
  use UR;
  class Acme::Product::View::OutstandingOrders::Text { 
    is =&gt; 'UR::Object::View::Default::Text' 
  };
  sub _initial_aspects {
    return (
      'id',
      'name',
      'qty_on_hand',
      'outstanding_orders' =&gt; [   
        'id',
        'status',
        'customer' =&gt; [
          'id',
          'name',
        ]
      ],
    );
  }
  $v = $o-&gt;create_view(perspective =&gt; 'outstanding orders', toolkit =&gt; 'text');
  print $v-&gt;content;
</pre> <h2>SEE ALSO</h2>
<p>UR::Object::View, UR::Object::View::Toolkit::Text, UR::Object</p>
