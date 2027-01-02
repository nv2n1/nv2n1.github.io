---
title: "UR::Object::View::Default::Xml(3)"
name: "ur-object-view-default-xml"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-view-default-xml/"
description: "UR::Object::View::Default::Xml – represent object state in XML format"
---

<p>UR::Object::View::Default::Xml – represent object state in XML format</p> <h2>SYNOPSIS</h2>
<pre><code>  $o = Acme::Product-&gt;get(1234);
  $v = $o-&gt;create_view(
      toolkit =&gt; 'xml',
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
<p>This class implements basic XML views of objects. It has standard behavior for all text views.</p> <h2>SEE ALSO</h2>
<p>UR::Object::View::Default::Text, UR::Object::View, UR::Object::View::Toolkit::XML, UR::Object::View::Toolkit::Text, UR::Object</p>
