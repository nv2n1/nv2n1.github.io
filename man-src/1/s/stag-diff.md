---
title: "stag-diff(1)"
name: "stag-diff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-diff/"
description: "stag-diff – finds the difference between two stag files"
---

<p>stag-diff – finds the difference between two stag files</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-diff -ignore foo-id -ignore bar-id file1.xml file2.xml</code></pre><h2>DESCRIPTION</h2>
<p>Compares two data trees and reports whether they match. If they do not match, the mismatch is reported.</p> <h3>ARGUMENTS</h3>
<dl> 
<dt>-help|h</dt> 
<dd>shows this document</dd> 
<dt>-ignore|i ELEMENT</dt> 
<dd>these nodes are ignored for the purposes of comparison. Note that attributes are treated as elements, prefixed by the containing element id. For example, if you have  <pre>  &lt;foo ID=&quot;wibble&quot;&gt;
    </pre> <p>And you wish to ignore the ID attribute, then you would use the switch</p>  <pre>  -ignore foo-ID
    </pre> <p>You can specify multiple elements to ignore like this</p>  <pre>  -i foo -i bar -i baz
    </pre> <p>You can also specify paths</p>  <pre>  -i foo/bar/bar-id
    </pre> </dd> 
<dt>-parser|p FORMAT</dt> 
<dd>which parser to use. The default is XML. This can also be autodetected by the file suffix. Other alternatives are <b>sxpr</b> and <b>itext</b>. See Data::Stag for details.</dd> 
<dt>-report|r ELEMENT</dt> 
<dd>report mismatches as they occur on each element of type ELEMENT <p>multiple elements can be specified</p> </dd> 
<dt>-verbose|v</dt> 
<dd>used in conjunction with the <b>-report</b> switch <p>shows the tree of the mismatching element</p> </dd>
</dl> <h3>OUTPUT</h3>
<p>If a mismatch is reported, a report is generated displaying the subpart of the tree that could not be matched. This will look like this:</p>
<p>REASON: no_matching_node: annotation <br/> no_matching_node: feature_set <br/> no_matching_node: feature_span <br/> no_matching_node: evidence <br/> no_matching_node: evidence-id <br/> data_mismatch(:15077290 ne :15077291): evidence-id AND evidence-id</p>
<p>Due to the nature of tree matching, it can be difficult to specify exactly how trees do not match. To investigate this, you may need to use the <b>-r</b> and <b>-v</b> options. For the above output, I would recommend using</p>

<pre>  stag-diff -r feature_span -v
</pre> <h3>ALGORITHM</h3>
<p>Both trees are recursively traversed... see the actual code for how this works</p>
<p>The order of elements is not important; eg</p>

<pre>  &lt;foo&gt;
    &lt;bar&gt;
      &lt;baz&gt;1&lt;/baz&gt;
    &lt;/bar&gt;
    &lt;bar&gt;
      &lt;baz&gt;2&lt;/baz&gt;
    &lt;/bar&gt;
  &lt;/foo&gt;
</pre>
<p>matches</p>

<pre>  &lt;foo&gt;
    &lt;bar&gt;
      &lt;baz&gt;2&lt;/baz&gt;
    &lt;/bar&gt;
    &lt;bar&gt;
      &lt;baz&gt;1&lt;/baz&gt;
    &lt;/bar&gt;
  &lt;/foo&gt;
</pre>
<p>The recursive nature of this algorithm means that certain tree comparisons will explode wrt time and memory. I think this will only happen with very deep trees where nodes high up in the tree can only be differentiated by nodes low down in the tree.</p>
<p>Both trees are loaded into memory to begin with, so it may thrash with very large documents</p> <h3>AUTHOR</h3>
<p>Chris Mungall cjm at fruitfly dot org</p> <h2>SEE ALSO</h2>
<p>Data::Stag</p>
