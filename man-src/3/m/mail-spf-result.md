---
title: "Mail::SPF::Result(3)"
name: "mail-spf-result"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-result/"
description: "Mail::SPF::Result – SPF result class"
---

<p>Mail::SPF::Result – SPF result class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>SYNOPSIS</h2>
<p>For the general usage of Mail::SPF::Result objects in code that calls Mail::SPF, see Mail::SPF. For the detailed interface of Mail::SPF::Result and its derivatives, see below.</p><h3>Throwing results</h3><pre><code>    package Mail::SPF::Foo;
    use Error ':try';
    use Mail::SPF::Result;
    sub foo {
        if (...) {
            $server-&gt;throw_result('pass', $request)
        }
        else {
            $server-&gt;throw_result('permerror', $request, 'Invalid foo');
        }
    }</code></pre><h3>Catching results</h3><pre><code>    package Mail::SPF::Bar;
    use Error ':try';
    use Mail::SPF::Foo;
    try {
        Mail::SPF::Foo-&gt;foo();
    }
    catch Mail::SPF::Result with {
        my ($result) = @_;
        ...
    };</code></pre><h3>Using results</h3><pre><code>    my $result_name     = $result-&gt;name;
    my $result_code     = $result-&gt;code;
    my $request         = $result-&gt;request;
    my $local_exp       = $result-&gt;local_explanation;
    my $authority_exp   = $result-&gt;authority_explanation
        if $result-&gt;can('authority_explanation');
    my $spf_header      = $result-&gt;received_spf_header;</code></pre><h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::Result</b> represents the result of an SPF request.</p>
<p>There is usually no need to construct an SPF result object directly using the &quot;new&quot; constructor. Instead, use the &quot;throw&quot; class method to signal to the calling code that a definite SPF result has been determined. In other words, use Mail::SPF::Result and its derivatives just like exceptions. See Error or &quot;eval&quot; in perlfunc for how to handle exceptions in Perl.</p> <h3>Constructor</h3>
<p>The following constructor is provided:</p>
<dl> 
<dt><b>new($server, </b><b>$request</b><b>)</b>: returns <i>Mail::SPF::Result</i></dt> 
 
<dt><b>new($server, </b><b>$request</b><b>, </b><b>$text</b><b>)</b>: returns <i>Mail::SPF::Result</i></dt> 
<dd>Creates a new SPF result object and associates the given <i>Mail::SPF::Server</i> and <i>Mail::SPF::Request</i> objects with it. An optional result text may be specified.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>throw($server, </b><b>$request</b><b>)</b>: throws <i>Mail::SPF::Result</i></dt> 
 
<dt><b>throw($server, </b><b>$request</b><b>, </b><b>$text</b><b>)</b>: throws <i>Mail::SPF::Result</i></dt> 
<dd>Throws a new SPF result object, associating the given <i>Mail::SPF::Server</i> and <i>Mail::SPF::Request</i> objects with it. An optional result text may be specified. <p><i>Note</i>: Do not write code invoking &quot;throw&quot; on <i>literal</i> result class names as this would ignore any derivative result classes provided by <b>Mail::SPF</b> extension modules. Invoke the &quot;throw_result&quot; method on a <i>Mail::SPF::Server</i> object instead.</p> </dd> 
<dt><b>name</b>: returns <i>string</i></dt> 
<dd><i>Abstract</i>. Returns the result name of the result class (or object). For classes of the <i>Mail::SPF::Result::*</i> hierarchy, this roughly corresponds to the trailing part of the class name. For example, returns &quot;neutral-by-default&quot; if invoked on <i>Mail::SPF::Result::NeutralByDefault</i>. Also see the &quot;code&quot; method. This method may also be used as an instance method. <p>This method must be implemented by sub-classes of Mail::SPF::Result for which the result <i>name</i> differs from the result <i>code</i>.</p> </dd> 
<dt><b>class</b>: returns <i>class</i></dt> 
 
<dt><b>class($name)</b>: returns <i>class</i></dt> 
<dd>Maps the given result name to the corresponding <i>Mail::SPF::Result::*</i> class, or returns the result base class (the class on which it is invoked) if no result name is given. If an unknown result name is specified, returns <b>undef</b>.</dd> 
<dt><b>isa_by_name($name)</b>: returns <i>boolean</i></dt> 
<dd>If the class (or object) on which this method is invoked represents the given result name (or a derivative name), returns <b>true</b>. Returns <b>false</b> otherwise. This method may also be used as an instance method. <p>For example, &quot;Mail::SPF::Result::NeutralByDefault-&gt;isa_by_name('neutral')&quot; returns <b>true</b>.</p> </dd> 
<dt><b>code</b>: returns <i>string</i></dt> 
<dd><i>Abstract</i>. Returns the basic SPF result code (&quot;pass&quot;, &quot;fail&quot;, &quot;softfail&quot;, &quot;neutral&quot;, &quot;none&quot;, &quot;error&quot;, &quot;permerror&quot;, &quot;temperror&quot;) of the result class on which it is invoked. All valid result codes are valid result names as well, the reverse however does not apply. This method may also be used as an instance method. <p>This method is abstract and must be implemented by sub-classes of Mail::SPF::Result.</p> </dd> 
<dt><b>is_code($code)</b>: returns <i>boolean</i></dt> 
<dd>If the class (or object) on which this method is invoked represents the given result code, returns <b>true</b>. Returns <b>false</b> otherwise. This method may also be used as an instance method. <p><i>Note</i>: The &quot;isa_by_name&quot; method provides a superset of this method's functionality.</p> </dd> 
<dt><b>received_spf_header_name</b>: returns <i>string</i></dt> 
<dd>Returns <b>'Received-SPF'</b> as the field name for &quot;Received-SPF&quot; header fields. This method should be overridden by <b>Mail::SPF</b> extension modules that provide non-standard features (such as local policy) with the capacity to dilute the purity of SPF results, in order not to deceive users of the header field into mistaking it as an indication of a natural SPF result.</dd>
</dl> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>throw</b>: throws <i>Mail::SPF::Result</i></dt> 
 
<dt><b>throw($server, </b><b>$request</b><b>)</b>: throws <i>Mail::SPF::Result</i></dt> 
 
<dt><b>throw($server, </b><b>$request</b><b>, </b><b>$text</b><b>)</b>: throws <i>Mail::SPF::Result</i></dt> 
<dd>Re-throws an existing SPF result object. If <i>Mail::SPF::Server</i> and <i>Mail::SPF::Request</i> objects are specified, associates them with the result object, replacing the prior server and request objects. If a result text is specified as well, overrides the prior result text.</dd> 
<dt><b>server</b>: returns <i>Mail::SPF::Server</i></dt> 
<dd>Returns the Mail::SPF server object that produced the result at hand.</dd> 
<dt><b>request</b>: returns <i>Mail::SPF::Request</i></dt> 
<dd>Returns the SPF request that led to the result at hand.</dd> 
<dt><b>text</b>: returns <i>string</i></dt> 
<dd>Returns the text message of the result object.</dd> 
<dt><b>stringify</b>: returns <i>string</i></dt> 
<dd>Returns the result's name and text message formatted as a string. You can simply use a Mail::SPF::Result object as a string for the same effect, see &quot;OVERLOADING&quot;.</dd> 
<dt><b>local_explanation</b>: returns <i>string</i>; throws <i>Mail::SPF::EDNSError</i>, <i>Mail::SPF::EInvalidMacroString</i></dt> 
<dd>Returns a locally generated explanation for the result. <p>The local explanation is prefixed with the authority domain whose sender policy is responsible for the result. If the responsible sender policy referred to another domain's policy (using the &quot;include&quot; mechanism or the &quot;redirect&quot; modifier), that other domain which is <i>directly</i> responsible for the result is also included in the local explanation's head. For example:</p>  <pre>    example.com: &lt;local-explanation&gt;
    </pre> <p>The authority domain &quot;example.com&quot;'s sender policy is directly responsible for the result.</p>  <pre>    example.com ... other.example.org: &lt;local-explanation&gt;
    </pre> <p>The authority domain &quot;example.com&quot; (directly or indirectly) referred to the domain &quot;other.example.org&quot;, whose sender policy then led to the result.</p> </dd> 
<dt><b>received_spf_header</b>: returns <i>string</i></dt> 
<dd>Returns a string containing an appropriate &quot;Received-SPF&quot; header field for the result object. The header field is not line-wrapped and contains no trailing newline character.</dd>
</dl> <h2>OVERLOADING</h2>
<p>If a Mail::SPF::Result object is used as a <i>string</i>, the &quot;stringify&quot; method is used to convert the object into a string.</p> <h2>RESULT CLASSES</h2>
<p>The following result classes are provided:</p>
<ul> <li><i>Mail::SPF::Result::Pass</i></li> <li><i>Mail::SPF::Result::Fail</i></li> <li><i>Mail::SPF::Result::SoftFail</i></li> <li><i>Mail::SPF::Result::Neutral</i></li>
</ul> <dl> 
<dt>•</dt> 
<dd><i>Mail::SPF::Result::NeutralByDefault</i> <p>This is a special case of the &quot;neutral&quot; result that is thrown as a default when &quot;falling off&quot; the end of the record during evaluation. See RFC 4408, 4.7.</p> </dd>
</dl> 
<ul> <li><i>Mail::SPF::Result::None</i></li> <li><i>Mail::SPF::Result::Error</i></li>
</ul> <ul> <li><i>Mail::SPF::Result::PermError</i></li> <li><i>Mail::SPF::Result::TempError</i></li>
</ul> 
<p>The following result classes have additional functionality:</p>
<dl> 
<dt><i>Mail::SPF::Result::Fail</i></dt> 
<dd>The following additional instance method is provided:</dd>
</dl> <dl> 
<dt><b>authority_explanation</b>: returns <i>string</i>; throws <i>Mail::SPF::EDNSError</i>, <i>Mail::SPF::EInvalidMacroString</i></dt> 
<dd>Returns the authority domain's explanation for the result. Be aware that the authority domain may be a malicious party and thus the authority explanation should not be trusted blindly. See RFC 4408, 10.5, for a detailed discussion of this issue.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Server, Error, &quot;eval&quot; in perlfunc</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;</p>
