---
title: "Business::EDI(3)"
name: "business-edi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-edi/"
description: "Business::EDI – Top level class for generating U.N. EDI interchange objects and subobjects."
---

<p>Business::EDI – Top level class for generating U.N. EDI interchange objects and subobjects.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::EDI;
  
  my $edi = Business::EDI-new('d09b');      # set the EDI spec version
  my $rtc = $edi-&gt;codelist('ResponseTypeCode', $json) or die "Unrecognized code!";
  printf "EDI response type: %s - %s (%s)\n", $rtc-&gt;code, $rtc-&gt;label, $rtc-&gt;value;
  my $msg = Business::EDI::Message-&gt;new($ordrsp) or die "Failed Message constructor";
  foreach ($msg-&gt;xpath('line_detail/all_LIN') {
      ($_-&gt;part(7143) || '') eq 'EN' or next;
      print $_-&gt;part(7140)-&gt;value, "\n";    # print all the 13-digit (EN) ISBNs
  }</code></pre><h2>DESCRIPTION</h2>
<p>The focus of functionality is to provide object based access to EDI messages and subelements. At present, the EDI input processed by Business::EDI objects is JSON from the <b>edi4r</b> ruby library, and there is no EDI output beyond the perl objects themselves.</p> <h2>NAMESPACE</h2>
<p>When you &quot;use Business::EDI;&quot; the following package namespaces are also loaded: <br/> Business::EDI::Segment_group <br/> Business::EDI::Message</p>
<p>That's why the example message constructor in SYNOPSIS would succeed without having done &quot;use Business::EDI::Message;&quot;</p> <h2>EDI Structure</h2>
<p>Everything depends on the spec. That means you have to have declared a spec version before you can create or parse a given chunk of data. The exception is a whole EDI message, because each message declares its spec version internally.</p>
<p>EDI has a hierachical specification defining data. From top to bottom, it includes:</p>
<dl> 
<dt><b>Communication</b> - containing one or more messages (not yet modeled here)</dt> 
 
<dt><b>Message</b> - containing segment groups and segments</dt> 
 
<dt><b>Segment Group</b> - containing segments</dt> 
 
<dt><b>Segment</b> - containing composites, codelists and data elements</dt> 
 
<dt><b>Composite</b> - containing multiple codelists and/or data elements</dt> 
 
<dt><b>Codelist</b> - enumerated value from a spec-defined set</dt> 
 
<dt><b>Data Element</b> - unenumerated value</dt> 

</dl>
<p>This module handles messages and everything below, but not (yet) communications.</p> <h2>CLASS FUNCTIONS</h2>
<p>Much more documentation needed here...</p> <h3><b>new()</b></h3>
<p>Constructor</p> <h2>OBJECT METHODS (General)</h2> <h3><b>value()</b></h3>
<p>Get/set accessor for the value of the field.</p> <h3><b>code()</b></h3>
<p>The string code designating this node's type. The code is what is what the spec uses to refer to the object's definition. For example, a composite &quot;C504&quot;, segment &quot;RFF&quot;, data element &quot;7140&quot;, etc.</p>
<p>Don't be confused when dealing with CodeList objects. Calling <b>code()</b> gets you the 4-character code of the CodeList field, NOT what that CodeList is currently set to. For that use <b>value()</b>.</p> <h3><b>desc()</b></h3>
<p>English description of the element.</p> <h2>METHODS (for Traversal)</h2> <h3><b>part_keys()</b></h3>
<p>This method returns strings that can be fed to <b>part()</b> like: <br/> foreach ($x-&gt;part_keys) { something($x-&gt;part($_)) }</p>
<p>This is similar to doing: <br/> foreach (keys %x) { something($x{$_}) }</p>
<p>In this way an object can be exhaustively, recursively parsed without further knowledge of it.</p> <h3>part($key)</h3>
<p>Returns subelement(s) of the object. The key can reference any subobject allowed by the spec. If the subobject is repeatable, then prepending &quot;all_&quot; to the key will return an array of all such subobjects. This is the safest and most comprehensive approach. Using part($key) without &quot;all_&quot; to retrieve when there is only one $key subobject will succeed. Using part($key) without &quot;all_&quot; to retrieve when there are multiple $key subobjects will FAIL. Since that difference is only dependent on data, you should always use &quot;all_&quot; when dealing with a repeatable field (or xpath, see below).</p>
<p>Examples:</p>

<pre>    my $qty  = $detail-&gt;part('QTY');      # FAILURE PRONE!
    my @qtys = $detail-&gt;part('all_QTY');  # OK!
</pre> <h3>xpath($path)</h3>
<p>$path can traverse multiple depths in representation via one call. For example:</p>

<pre>    $message-&gt;xpath('all_SG26/all_QTY/6063')
</pre>
<p>is like this function <b>foo()</b>:</p>

<pre>    sub foo {
        my @x;
        for my $sg ($message-&gt;part-&gt;('all_SG26') {
            for ($sg-&gt;part('all_QTY') {
                push @x, $-&gt;part('6063');
            }
        }
        return @x;
    }
</pre>
<p>The xpath version is much nicer! However this is nowhere near as fully featured as W3C xpath for XML. This is more like a multple-depth <b>part()</b>.</p>
<p>Examples: <br/> my @obj_1154 = $message-&gt;xpath('line_detail/SG31/RFF/C506/1154');</p> <h3>xpath_value($path)</h3>
<p>Returns value(s) instead of object(s).</p>
<p>Examples: <br/> 'ORDRSP' eq $ordrsp-&gt;xpath_value('UNH/S009/0065') or die &quot;Wrong Message Type!&quot;;</p> <h2>WARNINGS</h2>
<p>This code is experimental. EDI is a big spec with many revisions.</p>
<p>At the lower levels, all data elements, codelists, composites and segments from the most recent spec (D09B) are present.</p> <h2>SEE ALSO</h2>
<pre> Business::EDI::Spec
 edi4r - http://edi4r.rubyforge.org
</pre> <h2>AUTHOR</h2>
<p>Joe Atzberger</p>
