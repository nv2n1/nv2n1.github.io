---
title: "XML::Grove::Sub(3)"
name: "xml-grove-sub"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grove-sub/"
description: "XML::Grove::Sub – run a filter sub over a grove"
---

<p>XML::Grove::Sub – run a filter sub over a grove</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Grove::Sub;
 # Using filter method on XML::Grove::Document or XML::Grove::Element:
 @results = $grove_object-&gt;filter(\&amp;sub [, ...]);
 # Using an XML::Grove::Sub instance:
 $filterer = XML::Grove::Sub-&gt;new();
 @results = $grove_object-&gt;accept($filterer, \&amp;sub [, ...]);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Grove::Sub&quot; executes a sub, the filter, over all objects in a grove and returns a list of all the return values from the sub. The sub is called with the grove object as it's first parameter and passing the rest of the arguments to the call to `&quot;filter()&quot;' or `&quot;accept()&quot;'.</p> <h2>EXAMPLE</h2>
<p>The following filter will return a list of all `&quot;foo&quot;' or `&quot;bar&quot;' elements with an attribute `&quot;widget-no&quot;' beginning with `&quot;A&quot;' or `&quot;B&quot;'.</p>

<pre>  @results = $grove_obj-&gt;filter(sub {
      my $obj = shift;
      if ($obj-&gt;isa('XML::Grove::Element')
          &amp;&amp; (($obj-&gt;{Name} eq 'foo')
              || ($obj-&gt;{Name} eq 'bar'))
          &amp;&amp; ($obj-&gt;{Attributes}{'widget-no'} =~ /^[AB]/)) {
          return ($obj);
      }
      return ();
  });
</pre> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Grove</b>(3), <b>Data::Grove::Visitor</b>(3)</p>
<p>Extensible Markup Language (XML) &lt;http://www.w3c.org/XML&gt;</p>
