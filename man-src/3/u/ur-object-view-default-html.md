---
title: "UR::Object::View::Default::Html(3)"
name: "ur-object-view-default-html"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-view-default-html/"
description: "UR::Object::View::Default::Html – represent object state in HTML format"
---

<p>UR::Object::View::Default::Html – represent object state in HTML format</p> <h2>SYNOPSIS</h2>
<pre><code>  #####
  
  package Acme::Product::View::OrderStatus::Html;
  class Acme::Product::View::OrderStatus::Html {
    is =&gt; 'UR::Object::View::Default::Html',
  };
  sub _generate_content {
    my $self = shift;
    my $subject = $self-&gt;subject;
    my $html = ...
    ....
    return $html;
  }
  #####
  $o = Acme::Product-&gt;get(1234);
  $v = $o-&gt;create_view(
      perspective =&gt; 'order status',
      toolkit =&gt; 'html',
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
  $html1 = $v-&gt;content;
  $o-&gt;qty_on_hand(200);
  
  $html2 = $v-&gt;content;</code></pre><h2>DESCRIPTION</h2>
<p>This class implements basic HTML views of objects. It has standard behavior for all text views.</p> <h2>SEE ALSO</h2>
<p>UR::Object::View::Default::Text, UR::Object::View, UR::Object::View::Toolkit::XML, UR::Object::View::Toolkit::Text, UR::Object</p>
