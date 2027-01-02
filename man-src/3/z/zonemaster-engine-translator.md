---
title: "Zonemaster::Engine::Translator(3)"
name: "zonemaster-engine-translator"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-engine-translator/"
description: "Zonemaster::Engine::Translator – translation support for Zonemaster"
---

<p>Zonemaster::Engine::Translator – translation support for Zonemaster</p> <h2>SYNOPSIS</h2>
<pre><code>    Zonemaster::Engine::Translator-&gt;initialize( locale =&gt; 'sv_SE.UTF-8' );
    my $trans = Zonemaster::Engine::Translator-&gt;instance;
    say $trans-&gt;to_string($entry);</code></pre><p>This is a singleton class.</p><p>The instance of this class requires exclusive control over $ENV{LC_MESSAGES} and the program's underlying LC_MESSAGES. At times it resets gettext's textdomain. On construction it unsets $ENV{LC_ALL} and from then on it must remain unset.</p><p>On systems that support $ENV{LANGUAGE}, this variable overrides the locale() attribute unless the locale() attribute is set to "C".</p><h2>ATTRIBUTES</h2>
<dl> 
<dt>locale</dt> 
<dd>The locale used for localized messages.  <pre>    say $translator-&gt;locale();
    if ( !$translator-&gt;locale( 'sv_SE.UTF-8' ) ) {
        say &quot;failed to update locale&quot;;
    }
    </pre> <p>The value of this attribute is mirrored in $ENV{LC_MESSAGES}.</p> <p>When writing to this attribute, a request is made to update the program's underlying LC_MESSAGES. If this request fails, the attribute value remains unchanged and an empty list is returned.</p> <p>As a side effect when successfully updating this attribute gettext's textdomain is reset.</p> </dd> 
<dt>data</dt> 
<dd>A reference to a hash with translation data. This is unlikely to be useful to end-users.</dd> 
<dt>all_tag_descriptions</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>initialize(%args)</dt> 
<dd>Provide initial values for the single instance of this class.  <pre>    Zonemaster::Engine::Translator-&gt;initialize( locale =&gt; 'sv_SE.UTF-8' );
    </pre> <p>This method must be called at most once and before the first call to <b>instance()</b>.</p> </dd> 
<dt><b>instance()</b></dt> 
<dd>Returns the single instance of this class.  <pre>    my $translator = Zonemaster::Engine::Translator-&gt;instance;
    </pre> <p>If <b>initialize()</b> has not been called prior to the first call to <b>instance()</b>, it is the same as if <b>initialize()</b> had been called without arguments.</p> </dd> 
<dt>new(%args)</dt> 
<dd>Use of this method is deprecated.</dd>
</dl> <dl> 
<dt>locale</dt> 
<dd>If no initial value is provided to the constructor, one is determined by calling setlocale( LC_MESSAGES, &quot;&quot; ).</dd>
</dl> 
<dl> 
<dt>to_string($entry)</dt> 
<dd>Takes a Zonemaster::Engine::Logger::Entry object as its argument and returns a translated string with the timestamp, level, message and arguments in the entry.</dd> 
<dt>translate_tag($entry)</dt> 
<dd>Takes a Zonemaster::Engine::Logger::Entry object as its argument and returns a translation of its tag and arguments.</dd> 
<dt>test_case_description($testcase)</dt> 
<dd>Takes a string (test case ID) and returns the translated test case description.</dd> 
<dt>BUILD</dt> 
<dd>Internal method that's only mentioned here to placate Pod::Coverage.</dd>
</dl>
