---
title: "JSON::Validator::Formats(3)"
name: "json-validator-formats"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-validator-formats/"
description: "JSON::Validator::Formats – Functions for validating JSON schema formats"
---

<p>JSON::Validator::Formats – Functions for validating JSON schema formats</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Validator::Formats;
  my $error = JSON::Validator::Formats::check_uri($str);
  die $error if $error;
  my $jv = JSON::Validator-&gt;new;
  $jv-&gt;formats({
    "date-time"     =&gt; JSON::Validator::Formats-&gt;can("check_date_time"),
    "email"         =&gt; JSON::Validator::Formats-&gt;can("check_email"),
    "hostname"      =&gt; JSON::Validator::Formats-&gt;can("check_hostname"),
    "ipv4"          =&gt; JSON::Validator::Formats-&gt;can("check_ipv4"),
    "ipv6"          =&gt; JSON::Validator::Formats-&gt;can("check_ipv6"),
    "regex"         =&gt; JSON::Validator::Formats-&gt;can("check_regex"),
    "uri"           =&gt; JSON::Validator::Formats-&gt;can("check_uri"),
    "uri-reference" =&gt; JSON::Validator::Formats-&gt;can("check_uri_reference"),
  });</code></pre><h2>DESCRIPTION</h2>
<p>JSON::Validator::Formats is a module with utility functions used by &quot;formats&quot; in JSON::Validator to match JSON Schema formats. All functions return &quot;undef&quot; for success or an error message for failure.</p> <h2>FUNCTIONS</h2> <h3>check_byte</h3>
<pre>  my $str_or_undef = check_byte $str;
</pre>
<p>Checks that the string matches byte format.</p> <h3>check_date</h3>
<pre>  my $str_or_undef = check_date $str;
</pre>
<p>Validates the date part of a RFC3339 string.</p> <h3>check_date_time</h3>
<pre>  my $str_or_undef = check_date_time $str;
</pre>
<p>Validated against RFC3339 timestamp in UTC time. This is formatted as &quot;YYYY-MM-DDThh:mm:ss.fffZ&quot;. The milliseconds portion (&quot;.fff&quot;) is optional</p> <h3>check_duration</h3>
<pre>  my $str_or_undef = check_duration $str;
</pre>
<p>Validate a RFC3339 duration string, such as &quot;P3Y6M4DT12H30M5S&quot;.</p> <h3>check_double</h3>
<pre>  my $str_or_undef = check_double $number;
</pre>
<p>Tries to check if the number is a double. Note that this check is not very accurate.</p> <h3>check_email</h3>
<pre>  my $str_or_undef = check_email $str;
</pre>
<p>Validated against the RFC5322 spec.</p> <h3>check_float</h3>
<pre>  my $str_or_undef = check_float $number;
</pre>
<p>Tries to check if the number is a float. Note that this check is not very accurate.</p> <h3>check_hostname</h3>
<pre>  my $str_or_undef = check_hostname $str;
</pre>
<p>Will be validated using &quot;is_hostname&quot; in Data::Validate::Domain, if installed.</p> <h3>check_idn_email</h3>
<pre>  my $str_or_undef = check_idn_email $str;
</pre>
<p>Will validate an email with non-ASCII characters using Net::IDN::Encode if installed.</p> <h3>check_idn_hostname</h3>
<pre>  my $str_or_undef = check_idn_hostname $str;
</pre>
<p>Will validate a hostname with non-ASCII characters using Net::IDN::Encode if installed.</p> <h3>check_int32</h3>
<pre>  my $str_or_undef = check_int32 $number;
</pre>
<p>Tries to check if the number is a int32. Note that this check is not very accurate.</p> <h3>check_int64</h3>
<pre>  my $str_or_undef = check_int64 $number;
</pre>
<p>Tries to check if the number is a int64. Note that this check is not very accurate.</p> <h3>check_ipv4</h3>
<pre>  my $str_or_undef = check_ipv4 $str;
</pre>
<p>Will be validated using &quot;is_ipv4&quot; in Data::Validate::IP, if installed or fall back to a plain IPv4 IP regex.</p> <h3>check_ipv6</h3>
<pre>  my $str_or_undef = check_ipv6 $str;
</pre>
<p>Will be validated using &quot;is_ipv6&quot; in Data::Validate::IP, if installed.</p> <h3>check_iri</h3>
<pre>  my $str_or_undef = check_iri $str;
</pre>
<p>Validate either an absolute IRI containing ASCII or non-ASCII characters, against the RFC3986 spec.</p> <h3>check_iri_reference</h3>
<pre>  my $str_or_undef = check_iri_reference $str;
</pre>
<p>Validate either a relative or absolute IRI containing ASCII or non-ASCII characters, against the RFC3986 spec.</p> <h3>check_json_pointer</h3>
<pre>  my $str_or_undef = check_json_pointer $str;
</pre>
<p>Validates a JSON pointer, such as &quot;/foo/bar/42&quot;.</p> <h3>check_regex</h3>
<pre>  my $str_or_undef = check_regex $str;
</pre>
<p>Will check if the string is a regex, using &quot;qr{...}&quot;.</p> <h3>check_relative_json_pointer</h3>
<pre>  my $str_or_undef = check_relative_json_pointer $str;
</pre>
<p>Validates a relative JSON pointer, such as &quot;0/foo&quot; or &quot;3#&quot;.</p> <h3>check_time</h3>
<pre>  my $str_or_undef = check_time $str;
</pre>
<p>Validates the time and optionally the offset part of a RFC3339 string.</p> <h3>check_uri</h3>
<pre>  my $str_or_undef = check_uri $str;
</pre>
<p>Validate either a relative or absolute URI containing just ASCII characters, against the RFC3986 spec.</p>
<p>Note that this might change in the future to only check absolute URI.</p> <h3>check_uri_reference</h3>
<pre>  my $str_or_undef = check_uri_reference $str;
</pre>
<p>Validate either a relative or absolute URI containing just ASCII characters, against the RFC3986 spec.</p> <h3>check_uri_template</h3>
<pre>  my $str_or_undef = check_uri_reference $str;
</pre>
<p>Validate an absolute URI with template characters.</p> <h3>check_uuid</h3>
<pre>  my $str_or_undef = check_uuid $str;
</pre>
<p>Will check if $str looks like an UUID. Example UUID: &quot;5782165B-6BB6-472F-B3DD-369D707D6C72&quot;.</p> <h2>SEE ALSO</h2>
<p>JSON::Validator.</p>
