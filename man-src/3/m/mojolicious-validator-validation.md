---
title: "Mojolicious::Validator::Validation(3)"
name: "mojolicious-validator-validation"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-validator-validation/"
description: "Mojolicious::Validator::Validation – Perform validations"
---

<p>Mojolicious::Validator::Validation – Perform validations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Validator;
  use Mojolicious::Validator::Validation;
  my $validator = Mojolicious::Validator-&gt;new;
  my $v = Mojolicious::Validator::Validation-&gt;new(validator =&gt; $validator);
  $v-&gt;input({foo =&gt; 'bar'});
  $v-&gt;required('foo')-&gt;in('bar', 'baz');
  say $v-&gt;param('foo');</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Validator::Validation performs Mojolicious::Validator validation checks.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Validator::Validation implements the following attributes.</p> <h3>csrf_token</h3>
<pre>  my $token = $v-&gt;csrf_token;
  $v        = $v-&gt;csrf_token('fa6a08...');
</pre>
<p>CSRF token.</p> <h3>input</h3>
<pre>  my $input = $v-&gt;input;
  $v        = $v-&gt;input({foo =&gt; 'bar', baz =&gt; [123, 'yada']});
</pre>
<p>Data to be validated.</p> <h3>output</h3>
<pre>  my $output = $v-&gt;output;
  $v         = $v-&gt;output({foo =&gt; 'bar', baz =&gt; [123, 'yada']});
</pre>
<p>Validated data.</p> <h3>topic</h3>
<pre>  my $topic = $v-&gt;topic;
  $v        = $v-&gt;topic('foo');
</pre>
<p>Name of field currently being validated.</p> <h3>validator</h3>
<pre>  my $v = $v-&gt;validator;
  $v    = $v-&gt;validator(Mojolicious::Validator-&gt;new);
</pre>
<p>Mojolicious::Validator object this validation belongs to.</p> <h2>METHODS</h2>
<p>Mojolicious::Validator::Validation inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>check</h3>
<pre>  $v = $v-&gt;check('size', 2, 7);
</pre>
<p>Perform validation check on all values of the current &quot;topic&quot;, no more checks will be performed on them after the first one failed. All checks from &quot;CHECKS&quot; in Mojolicious::Validator are supported.</p> <h3>csrf_protect</h3>
<pre>  $v = $v-&gt;csrf_protect;
</pre>
<p>Validate &quot;csrf_token&quot; and protect from cross-site request forgery. Tokens are masked with a random value to protect against BREACH attacks.</p> <h3>error</h3>
<pre>  my $err = $v-&gt;error('foo');
  $v      = $v-&gt;error(foo =&gt; ['custom_check']);
  $v      = $v-&gt;error(foo =&gt; [$check, $result, @args]);
</pre>
<p>Get or set details for failed validation check, at any given time there can only be one per field.</p>

<pre>  # Details about failed validation
  my ($check, $result, @args) = @{$v-&gt;error('foo')};
  # Force validation to fail for a field without performing a check
  $v-&gt;error(foo =&gt; ['some_made_up_check_name']);
</pre> <h3>every_param</h3>
<pre>  my $values = $v-&gt;every_param;
  my $values = $v-&gt;every_param('foo');
</pre>
<p>Similar to &quot;param&quot;, but returns all values sharing the same name as an array reference.</p>

<pre>  # Get first value
  my $first = $v-&gt;every_param('foo')-&gt;[0];
</pre> <h3>failed</h3>
<pre>  my $names = $v-&gt;failed;
</pre>
<p>Return an array reference with all names for values that failed validation.</p>

<pre>  # Names of all values that failed
  say for @{$v-&gt;failed};
</pre> <h3>has_data</h3>
<pre>  my $bool = $v-&gt;has_data;
</pre>
<p>Check if &quot;input&quot; is available for validation.</p> <h3>has_error</h3>
<pre>  my $bool = $v-&gt;has_error;
  my $bool = $v-&gt;has_error('foo');
</pre>
<p>Check if validation resulted in errors, defaults to checking all fields.</p> <h3>is_valid</h3>
<pre>  my $bool = $v-&gt;is_valid;
  my $bool = $v-&gt;is_valid('foo');
</pre>
<p>Check if validation was successful and field has a value, defaults to checking the current &quot;topic&quot;.</p> <h3>optional</h3>
<pre>  $v = $v-&gt;optional('foo');
  $v = $v-&gt;optional('foo', @filters);
</pre>
<p>Change validation &quot;topic&quot; and apply filters. All filters from &quot;FILTERS&quot; in Mojolicious::Validator are supported.</p>

<pre>  # Trim value and check size
  $v-&gt;optional('user', 'trim')-&gt;size(1, 15);
</pre> <h3>param</h3>
<pre>  my $value = $v-&gt;param;
  my $value = $v-&gt;param('foo');
</pre>
<p>Access validated values, defaults to the current &quot;topic&quot;. If there are multiple values sharing the same name, and you want to access more than just the last one, you can use &quot;every_param&quot;.</p>

<pre>  # Get value right away
  my $user = $v-&gt;optional('user')-&gt;size(1, 15)-&gt;param;
</pre> <h3>passed</h3>
<pre>  my $names = $v-&gt;passed;
</pre>
<p>Return an array reference with all names for values that passed validation.</p>

<pre>  # Names of all values that passed
  say for @{$v-&gt;passed};
</pre> <h3>required</h3>
<pre>  $v = $v-&gt;required('foo');
  $v = $v-&gt;required('foo', @filters);
</pre>
<p>Change validation &quot;topic&quot;, apply filters, and make sure a value is present. All filters from &quot;FILTERS&quot; in Mojolicious::Validator are supported.</p>

<pre>  # Trim value and check size
  $v-&gt;required('user', 'trim')-&gt;size(1, 15);
</pre> <h2>CHECKS</h2>
<p>In addition to the &quot;ATTRIBUTES&quot; and &quot;METHODS&quot; above, you can also call validation checks provided by &quot;validator&quot; on Mojolicious::Validator::Validation objects, similar to &quot;check&quot;.</p>

<pre>  # Call validation checks
  $v-&gt;required('foo')-&gt;size(2, 5)-&gt;like(qr/^[A-Z]/);
  $v-&gt;optional('bar')-&gt;equal_to('foo');
  $v-&gt;optional('baz')-&gt;in('test', '123');
  # Longer version
  $v-&gt;required('foo')-&gt;check('size', 2, 5)-&gt;check('like', qr/^[A-Z]/);
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
