---
title: "TAP::Parser::Result(3)"
name: "tap-parser-result"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-parser-result/"
description: "TAP::Parser::Result – Base class for TAP::Parser output objects"
---

<p>TAP::Parser::Result – Base class for TAP::Parser output objects</p> <h2>VERSION</h2>
<p>Version 3.50</p> <h2>SYNOPSIS</h2>
<pre><code>  # abstract class - not meant to be used directly
  # see TAP::Parser::ResultFactory for preferred usage
  # directly:
  use TAP::Parser::Result;
  my $token  = {...};
  my $result = TAP::Parser::Result-&gt;new( $token );</code></pre><h3>DESCRIPTION</h3><p>This is a simple base class used by TAP::Parser to store objects that represent the current bit of test output data from TAP (usually a single line). Unless you're subclassing, you probably won't need to use this module directly.</p><h3>METHODS</h3><p>"new"</p><pre><code>  # see TAP::Parser::ResultFactory for preferred usage
  # to use directly:
  my $result = TAP::Parser::Result-&gt;new($token);</code></pre><p>Returns an instance the appropriate class for the test token passed in.</p><h3>Boolean methods</h3><p>The following methods all return a boolean value and are to be overridden in the appropriate subclass.</p><ul> <li>&quot;is_plan&quot; <p>Indicates whether or not this is the test plan line.</p>  <pre> 1..3
    </pre> </li> <li>&quot;is_pragma&quot; <p>Indicates whether or not this is a pragma line.</p>  <pre> pragma +strict
    </pre> </li> <li>&quot;is_test&quot; <p>Indicates whether or not this is a test line.</p>  <pre> ok 1 Is OK!
    </pre> </li> <li>&quot;is_comment&quot; <p>Indicates whether or not this is a comment.</p>  <pre> # this is a comment
    </pre> </li> <li>&quot;is_bailout&quot; <p>Indicates whether or not this is bailout line.</p>  <pre> Bail out! We're out of dilithium crystals.
    </pre> </li> <li>&quot;is_version&quot; <p>Indicates whether or not this is a TAP version line.</p>  <pre> TAP version 4
    </pre> </li> <li>&quot;is_unknown&quot; <p>Indicates whether or not the current line could be parsed.</p>  <pre> ... this line is junk ...
    </pre> </li> <li>&quot;is_yaml&quot; <p>Indicates whether or not this is a YAML chunk.</p> </li>
</ul><p>"raw"</p><pre><code>  print $result-&gt;raw;</code></pre><p>Returns the original line of text which was parsed.</p><p>"type"</p><pre><code>  my $type = $result-&gt;type;</code></pre><p>Returns the "type" of a token, such as "comment" or "test".</p><p>"as_string"</p><pre><code>  print $result-&gt;as_string;</code></pre><p>Prints a string representation of the token. This might not be the exact output, however. Tests will have test numbers added if not present, TODO and SKIP directives will be capitalized and, in general, things will be cleaned up. If you need the original text for the token, see the "raw" method.</p><p>"is_ok"</p><pre><code>  if ( $result-&gt;is_ok ) { ... }</code></pre><p>Reports whether or not a given result has passed. Anything which is not a test result returns true. This is merely provided as a convenient shortcut.</p><p>"passed"</p><p>Deprecated. Please use "is_ok" instead.</p><p>"has_directive"</p><pre><code>  if ( $result-&gt;has_directive ) {
     ...
  }</code></pre><p>Indicates whether or not the given result has a TODO or SKIP directive.</p><p>"has_todo"</p><pre><code> if ( $result-&gt;has_todo ) {
     ...
 }</code></pre><p>Indicates whether or not the given result has a TODO directive.</p><p>"has_skip"</p><pre><code> if ( $result-&gt;has_skip ) {
     ...
 }</code></pre><p>Indicates whether or not the given result has a SKIP directive.</p><p>"set_directive"</p><p>Set the directive associated with this token. Used internally to fake TODO tests.</p><h2>SUBCLASSING</h2>
<p>Please see &quot;SUBCLASSING&quot; in TAP::Parser for a subclassing overview.</p>
<p>Remember: if you want your subclass to be automatically used by the parser, you'll have to register it with &quot;register_type&quot; in TAP::Parser::ResultFactory.</p>
<p>If you're creating a completely new result <i>type</i>, you'll probably need to subclass TAP::Parser::Grammar too, or else it'll never get used.</p> <h3>Example</h3>
<pre>  package MyResult;
  use strict;
  use base 'TAP::Parser::Result';
  # register with the factory:
  TAP::Parser::ResultFactory-&gt;register_type( 'my_type' =&gt; __PACKAGE__ );
  sub as_string { 'My results all look the same' }
</pre> <h2>SEE ALSO</h2>
<p>TAP::Object, TAP::Parser, TAP::Parser::ResultFactory, TAP::Parser::Result::Bailout, TAP::Parser::Result::Comment, TAP::Parser::Result::Plan, TAP::Parser::Result::Pragma, TAP::Parser::Result::Test, TAP::Parser::Result::Unknown, TAP::Parser::Result::Version, TAP::Parser::Result::YAML,</p>
