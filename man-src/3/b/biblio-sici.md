---
title: "Biblio::SICI(3)"
name: "biblio-sici"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-sici/"
description: "Biblio::SICI – Provides methods for assembling, parsing, manipulating and serialising SICIs"
---

<p>Biblio::SICI – Provides methods for assembling, parsing, manipulating and serialising SICIs</p> <h2>VERSION</h2>
<p>version 0.04</p> <h2>SYNOPSIS</h2>
<pre><code>  use Biblio::SICI;
  my $sici = Biblio::SICI-&gt;new()-&gt;parse($someSICI);
  # or
  my $sici2 = Biblio::SICI-&gt;new();
  $sici2-&gt;item-&gt;issn('0361-526X');
  # ... setting more data attributes ...
  
  if ( $sici2-&gt;is_valid ) {
      say $sici-&gt;to_string;
  }</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Serial Item and Contribution Identifier&quot; (SICI) is a code (ANSI/NISO standard Z39.56) used to uniquely identify specific volumes, articles or other identifiable parts of a periodical.</p>
<p>This module provides methods for assembling, parsing, manipulating and serialising SICIs.</p>
<p>Both internal implementation and public API are currently considered BETA and may change without warning in a future release. For more information on this have a look at the TODO section below.</p> <h2>WARNING</h2>
<p>This software is currently considered BETA. Things should work as intended and documented but if you use it you should test your own software extensively after any update to a new release of Biblio::SICI since both API and behaviour might have changed.</p> <h2>CONFIGURATION</h2>
<p>You may specify the following option when instantiating a SICI object (i.e., when calling the &quot;<b>new()</b>&quot; constructor):</p>
<dl> 
<dt>&quot;mode&quot;</dt> 
<dd>Can be either &quot;strict&quot; or &quot;lax&quot;. <p>&quot;strict&quot; mode means that any operation that gets called with an invalid (according to the standard) value for an attribute will &quot;die()&quot;.</p> <p>&quot;lax&quot; mode means that any value is accepted and that you can use the &quot;is_valid()&quot; and &quot;list_problems()&quot; methods to analyze the object state.</p> </dd>
</dl> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;item&quot;</dt> 
<dd>An instance of Biblio::SICI::ItemSegment; this segment contains information about the serial item itself.</dd> 
<dt>&quot;contribution&quot;</dt> 
<dd>An instance of Biblio::SICI::ContributionSegment; this segment contains information about an individual contribution to the whole item, e.g. an article in a journal issue.</dd> 
<dt>&quot;control&quot;</dt> 
<dd>An instance of Biblio::SICI::ControlSegment; this segment contains some meta-information about the thing described by the SICI and about the SICI itself.</dd> 
<dt>&quot;mode&quot;</dt> 
<dd>Describes whether the object enforces strict conformance to the standard or not. Can be set to either &quot;strict&quot; or &quot;lax&quot;. This attribute is the only one that can be specified directly in the call of the constructor. <p>Please keep in mind that changing the value does <b>not</b> mean that the attributes already present are re-checked!</p> </dd> 
<dt>&quot;parsedString&quot;</dt> 
<dd>Returns the original string that was passed to the &quot;parse()&quot; method or &quot;undef&quot; if &quot;parse&quot; was not called before.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;parse&quot;( STRING )</dt> 
<dd>Tries to disassemble a string passed to it into the various components of a SICI. <p>If <i>strict</i> mode is enabled, it will &quot;die()&quot; if either the string cannot be parsed or if no valid SICI can be derived from the string.</p> <p>If <i>lax</i> mode is enabled, it returns a list of three values:</p> <p>The first value is &quot;undef&quot; if parsing the string failed, or 0 if the string could be parsed but the SICI is invalid, or 1 if a valid SICI was found.</p> <p>The second value is also &quot;undef&quot; if parsing the string failed, or 0 if the string could be parsed but serializing the SICI does not result in the exact same string or 1 if we get a full round-trip.</p> <p>The third value is a (possibly empty) array ref with a list of problems the parser detected. <b>Please note:</b> these problems are distinct from those reported by the &quot;list_problems&quot; method and can be retrieved again later.</p> </dd> 
<dt>&quot;to_string&quot;</dt> 
<dd>Serializes the object to a string using the separator characters specified in the standard and returns it together with the check character appended. <p>Does <b>not</b> verify if the resulting SICI is valid!</p> </dd> 
<dt>STRING &quot;checkchar&quot;()</dt> 
<dd>Stringifies the object first, then calculates (and returns) the checksum character. Does <b>not</b> check, if the stringified SICI is valid!</dd> 
<dt>&quot;reset&quot;()</dt> 
<dd>Resets all attributes to their default values. <p>Does not modify the &quot;mode&quot; attribute.</p> </dd> 
<dt>BOOL &quot;is_valid&quot;()</dt> 
<dd>Determines if all of the attribute values stored in the object are valid and returns either a <i>true</i> or <i>false</i> value. <p><b>TODO</b> check if any required information is missing!</p> </dd> 
<dt>HASHREF &quot;list_problems&quot;()</dt> 
<dd>Returns either a hash of hashes of arrays containing the problems that were found when setting the various attributes of the SICI segments or &quot;undef&quot; if there are no problems. <p>The first hash level is indexed by the three SICI segments: <i>item</i>, <i>contribution</i>, and/or <i>control</i>.</p> <p>The level below is indexed by the attribute names (cf. the docs of the segment modules).</p> <p>For every attribute the third level contains an array reference with descriptive messages.</p>  <pre>  {
      'contribution' =&gt; {
          'titleCode' =&gt; [
              'contains more than 6 characters',
          ],
      },
  };
    </pre> <p><b>TODO</b> check for meta problems (e.g. missing attributes).</p> </dd>
</dl> <h2>TODO</h2>
<p>The parsing of SICI strings sort-of works but I need to find out more about how the code copes with real world SICIs (i.e. especially those that are slightly malformed or invalid).</p>
<p>It would probably make for a better programming style if I were using real type specifications for the attributes. On the other hand doing so would make the module employ overly strict checks when dealing with imperfect SICIs. Since type checks in Moo (or Moose) know nothing about the object, the only other solution I can think of would be using objects of type &quot;Biblio::SICI&quot; act as frontend for instances of either <i>Biblio::SICI::Strict</i> or <i>Biblio::SICI::Lax</i>. This would require two separate sets of type definitions and make everything more complicated - and I am not sure if would provide us with a better way to handle and report formal problems.</p>
<p>That said, I´m also not particularly happy with how &quot;list_problems()&quot; works right now and I´d be grateful for any suggestions for improvements (or for positive feedback if it works for you).</p>
<p>Also for now only problems with the available data are detected while missing or inconsistend data is not checked for.</p>
<p>And of course we need a more comprehensive test suite.</p> <h2>SEE ALSO</h2>
<p>&lt;https://en.wikipedia.org/wiki/Serial_Item_and_Contribution_Identifier&gt;</p> <h2>AUTHOR</h2>
<p>Heiko Jansen &lt;hjansen@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Heiko Jansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
