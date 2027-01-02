---
title: "UR::Object::View::Default::Xsl(3)"
name: "ur-object-view-default-xsl"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-view-default-xsl/"
description: "UR::Object::View::Default::Xsl – base class for views which use XSL on an XML view to generate content"
---

<p>UR::Object::View::Default::Xsl – base class for views which use XSL on an XML view to generate content</p> <h2>SYNOPSIS</h2>
<pre><code>  #####
  class Acme::Product::View::OrderStatus::Html {
    is =&gt; 'UR::Object::View::Default::Xsl',
  }
  #####
  Acme/Product/View/OrderStatus/Html.pm.xsl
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
  $xml1 = $v-&gt;content;
  $o-&gt;qty_on_hand(200);
  $xml2 = $v-&gt;content;</code></pre><h2>DESCRIPTION</h2>
<p>This class implements basic HTML views of objects. It has standard behavior for all text views.</p> <h2>SEE ALSO</h2>
<p>UR::Object::View::Default::Text, UR::Object::View, UR::Object::View::Toolkit::XML, UR::Object::View::Toolkit::Text, UR::Object</p>
