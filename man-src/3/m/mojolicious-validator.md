---
title: "Mojolicious::Validator(3)"
name: "mojolicious-validator"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-validator/"
description: "Mojolicious::Validator – Validate values"
---

<p>Mojolicious::Validator – Validate values</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Validator;
  my $validator = Mojolicious::Validator-&gt;new;
  my $v = $validator-&gt;validation;
  $v-&gt;input({foo =&gt; 'bar'});
  $v-&gt;required('foo')-&gt;like(qr/ar$/);
  say $v-&gt;param('foo');</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Validator validates values for Mojolicious.</p> <h2>CHECKS</h2>
<p>These validation checks are available by default.</p> <h3>equal_to</h3>
<pre>  $v = $v-&gt;equal_to('foo');
</pre>
<p>String value needs to be equal to the value of another field.</p> <h3>in</h3>
<pre>  $v = $v-&gt;in('foo', 'bar', 'baz');
</pre>
<p>String value needs to match one of the values in the list.</p> <h3>like</h3>
<pre>  $v = $v-&gt;like(qr/^[A-Z]/);
</pre>
<p>String value needs to match the regular expression.</p> <h3>num</h3>
<pre>  $v = $v-&gt;num;
  $v = $v-&gt;num(2, 5);
  $v = $v-&gt;num(-3, 7);
  $v = $v-&gt;num(2, undef);
  $v = $v-&gt;num(undef, 5);
</pre>
<p>String value needs to be a non-fractional number (positive or negative) and if provided in the given range.</p> <h3>size</h3>
<pre>  $v = $v-&gt;size(2, 5);
  $v = $v-&gt;size(2, undef);
  $v = $v-&gt;size(undef, 5);
</pre>
<p>String value length or size of Mojo::Upload object in bytes needs to be between these two values.</p> <h3>upload</h3>
<pre>  $v = $v-&gt;upload;
</pre>
<p>Value needs to be a Mojo::Upload object, representing a file upload.</p> <h2>FILTERS</h2>
<p>These filters are available by default.</p> <h3>comma_separated</h3>
<pre>  $v = $v-&gt;optional('foo', 'comma_separated');
</pre>
<p>Split string of comma separated values into separate values.</p> <h3>not_empty</h3>
<pre>  $v = $v-&gt;optional('foo', 'not_empty');
</pre>
<p>Remove empty string values and treat them as if they had not been submitted.</p> <h3>trim</h3>
<pre>  $v = $v-&gt;optional('foo', 'trim');
</pre>
<p>Trim whitespace characters from both ends of string value with &quot;trim&quot; in Mojo::Util.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Validator implements the following attributes.</p> <h3>checks</h3>
<pre>  my $checks = $validator-&gt;checks;
  $validator = $validator-&gt;checks({size =&gt; sub ($v, $name, $value, @args) {...}});
</pre>
<p>Registered validation checks, by default only &quot;equal_to&quot;, &quot;in&quot;, &quot;like&quot;, &quot;num&quot;, &quot;size&quot; and &quot;upload&quot; are already defined.</p> <h3>filters</h3>
<pre>  my $filters = $validator-&gt;filters;
  $validator  = $validator-&gt;filters({trim =&gt; sub {...}});
</pre>
<p>Registered filters, by default only &quot;comma_separated&quot;, &quot;not_empty&quot; and &quot;trim&quot; are already defined.</p> <h2>METHODS</h2>
<p>Mojolicious::Validator inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>add_check</h3>
<pre>  $validator = $validator-&gt;add_check(size =&gt; sub ($v, $name, $value, @args) {...});
</pre>
<p>Register a validation check.</p>

<pre>  $validator-&gt;add_check(foo =&gt; sub ($v, $name, $value, @args) {
    ...
    return undef;
  });
</pre> <h3>add_filter</h3>
<pre>  $validator = $validator-&gt;add_filter(trim =&gt; sub ($v, $name, $value) {...});
</pre>
<p>Register a new filter.</p>

<pre>  $validator-&gt;add_filter(foo =&gt; sub ($v, $name, $value) {
    ...
    return $value;
  });
</pre> <h3>new</h3>
<pre>  my $validator = Mojolicious::Validator-&gt;new;
</pre>
<p>Construct a new Mojolicious::Validator object.</p> <h3>validation</h3>
<pre>  my $v = $validator-&gt;validation;
</pre>
<p>Build Mojolicious::Validator::Validation object to perform validations.</p>

<pre>  my $v = $validator-&gt;validation;
  $v-&gt;input({foo =&gt; 'bar'});
  $v-&gt;required('foo')-&gt;size(1, 5);
  say $v-&gt;param('foo');
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
