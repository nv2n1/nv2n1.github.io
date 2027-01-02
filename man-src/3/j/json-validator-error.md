---
title: "JSON::Validator::Error(3)"
name: "json-validator-error"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-validator-error/"
description: "JSON::Validator::Error – JSON::Validator error object"
---

<p>JSON::Validator::Error – JSON::Validator error object</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Validator::Error;
  my $err = JSON::Validator::Error-&gt;new($path, $message);</code></pre><h2>DESCRIPTION</h2>
<p>JSON::Validator::Error is a class representing validation errors from JSON::Validator.</p> <h2>ATTRIBUTES</h2> <h3>details</h3>
<pre>  my $error     = $error-&gt;details([&quot;generic&quot;, &quot;generic&quot;]);
  my $error     = $error-&gt;details([qw(array type object)]);
  my $error     = $error-&gt;details([qw(format date-time Invalid)]);
  my $array_ref = $error-&gt;details;
</pre>
<p>Details about the error:</p>
<dl> 
<dt>1.</dt> 
<dd>Often the category of tests that was run. Example values: allOf, anyOf, array, const, enum, format, integer, not, null, number, object, oneOf and string.</dd> 
<dt>2.</dt> 
<dd>Often the test that failed. Example values: additionalItems, additionalProperties, const, enum, maxItems, maxLength, maxProperties, maximum, minItems, minLength. minProperties, minimum, multipleOf, not, null, pattern, required, type and uniqueItems,</dd> 
<dt>3.</dt> 
<dd>The rest of the list contains parameters for the test that failed. It can be a plain human-readable string or numbers indicating things such as max/min values.</dd>
</dl> <h3>message</h3>
<pre>  my $str = $error-&gt;message;
</pre>
<p>A human readable description of the error. Defaults to being being constructed from &quot;details&quot;. See the $MESSAGES variable in the source code for more details.</p>
<p>As an EXPERIMENTAL hack you can localize $JSON::Validator::Error::MESSAGES to get i18n support. Example:</p>

<pre>  sub validate_i18n {
    local $JSON::Validator::Error::MESSAGES = {
      allOf =&gt; {type =&gt; '/allOf Forventet %3 - fikk %4.'},
    };
    my @error_norwegian = $jv-&gt;validate({age =&gt; 42});
  }
</pre>
<p>Note that the error messages might contain a mix of English and the local language. Run some tests to see how it looks.</p> <h3>path</h3>
<pre>  my $str = $error-&gt;path;
</pre>
<p>A JSON pointer to where the error occurred. Defaults to &quot;/&quot;.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $error = JSON::Validator::Error-&gt;new(\%attributes);
  my $error = JSON::Validator::Error-&gt;new($path, \@details);
  my $error = JSON::Validator::Error-&gt;new($path, \@details);
</pre>
<p>Object constructor.</p> <h3>to_string</h3>
<pre>  my $str = $error-&gt;to_string;
</pre>
<p>Returns the &quot;path&quot; and &quot;message&quot; part as a string: &quot;$path: $message&quot;.</p> <h2>OPERATORS</h2>
<p>JSON::Validator::Error overloads the following operators:</p> <h3>bool</h3>
<pre>  my $bool = !!$error;
</pre>
<p>Always true.</p> <h3>stringify</h3>
<pre>  my $str = &quot;$error&quot;;
</pre>
<p>Alias for &quot;to_string&quot;.</p> <h2>SEE ALSO</h2>
<p>JSON::Validator.</p>
