---
title: "Perl::Critic::Annotation(3)"
name: "perl-critic-annotation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-annotation/"
description: "Perl::Critic::Annotation – A \"## no critic\" annotation in a document."
---

<p>Perl::Critic::Annotation – A &quot;## no critic&quot; annotation in a document.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Perl::Critic::Annotation;
  $annotation = Perl::Critic::Annotation-&gt;new( -element =&gt; $no_critic_ppi_element );
  $bool = $annotation-&gt;disables_line( $number );
  $bool = $annotation-&gt;disables_policy( $policy_object );
  $bool = $annotation-&gt;disables_all_policies();
  ($start, $end) = $annotation-&gt;effective_range();
  @disabled_policy_names = $annotation-&gt;disabled_policies();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Perl::Critic::Annotation&quot; represents a single &quot;## no critic&quot; annotation in a PPI::Document. The Annotation takes care of parsing the annotation and keeps track of which lines and Policies it affects. It is intended to encapsulate the details of the no-critic annotations, and to provide a way for Policy objects to interact with the annotations (via a Perl::Critic::Document).</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>create_annotations( -doc =&gt; $doc )</dt> 
<dd>Given a Perl::Critic::Document, finds all the &quot;## no critic&quot; annotations and constructs a new &quot;Perl::Critic::Annotation&quot; for each one and returns them. The order of the returned objects is not defined. It is generally expected that clients will use this interface rather than calling the &quot;Perl::Critic::Annotation&quot; constructor directly.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new( -element =&gt; $ppi_annotation_element )&quot;</dt> 
<dd>Returns a reference to a new Annotation object. The <b>-element</b> argument is required and should be a &quot;PPI::Token::Comment&quot; that conforms to the &quot;## no critic&quot; syntax.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>disables_line( $line )</dt> 
<dd>Returns true if this Annotation disables $line for any (or all) Policies.</dd> 
<dt>disables_policy( $policy_object )</dt> 
 
<dt>disables_policy( $policy_name )</dt> 
<dd>Returns true if this Annotation disables $polciy_object or $policy_name at any (or all) lines.</dd> 
<dt>disables_all_policies()</dt> 
<dd>Returns true if this Annotation disables all Policies at any (or all) lines. If this method returns true, &quot;disabled_policies&quot; will return an empty list.</dd> 
<dt>effective_range()</dt> 
<dd>Returns a two-element list, representing the first and last line numbers where this Annotation has effect.</dd> 
<dt>disabled_policies()</dt> 
<dd>Returns a list of the names of the Policies that are affected by this Annotation. If this list is empty, then it means that all Policies are affected by this Annotation, and disables_all_policies() should return true.</dd> 
<dt>element()</dt> 
<dd>Returns the PPI::Element where this annotation started. This is typically an instance of PPI::Token::Comment.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
