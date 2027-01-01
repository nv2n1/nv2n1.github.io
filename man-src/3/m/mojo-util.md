---
title: "Mojo::Util(3)"
name: "mojo-util"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-util/"
description: "Mojo::Util – Portable utility functions"
---

<p>Mojo::Util – Portable utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Util qw(b64_encode url_escape url_unescape);
  my $str = 'test=23';
  my $escaped = url_escape $str;
  say url_unescape $escaped;
  say b64_encode $escaped, '';</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Util provides portable utility functions for Mojo.</p> <h2>FUNCTIONS</h2>
<p>Mojo::Util implements the following functions, which can be imported individually.</p> <h3>b64_decode</h3>
<pre>  my $bytes = b64_decode $b64;
</pre>
<p>Base64 decode bytes with MIME::Base64.</p> <h3>b64_encode</h3>
<pre>  my $b64 = b64_encode $bytes;
  my $b64 = b64_encode $bytes, &quot;\n&quot;;
</pre>
<p>Base64 encode bytes with MIME::Base64, the line ending defaults to a newline.</p> <h3>camelize</h3>
<pre>  my $camelcase = camelize $snakecase;
</pre>
<p>Convert &quot;snake_case&quot; string to &quot;CamelCase&quot; and replace &quot;-&quot; with &quot;::&quot;.</p>

<pre>  # &quot;FooBar&quot;
  camelize 'foo_bar';
  # &quot;FooBar::Baz&quot;
  camelize 'foo_bar-baz';
  # &quot;FooBar::Baz&quot;
  camelize 'FooBar::Baz';
</pre> <h3>class_to_file</h3>
<pre>  my $file = class_to_file 'Foo::Bar';
</pre>
<p>Convert a class name to a file.</p>

<pre>  # &quot;foo_bar&quot;
  class_to_file 'Foo::Bar';
  # &quot;foobar&quot;
  class_to_file 'FOO::Bar';
  # &quot;foo_bar&quot;
  class_to_file 'FooBar';
  # &quot;foobar&quot;
  class_to_file 'FOOBar';
</pre> <h3>class_to_path</h3>
<pre>  my $path = class_to_path 'Foo::Bar';
</pre>
<p>Convert class name to path, as used by %INC.</p>

<pre>  # &quot;Foo/Bar.pm&quot;
  class_to_path 'Foo::Bar';
  # &quot;FooBar.pm&quot;
  class_to_path 'FooBar';
</pre> <h3>decamelize</h3>
<pre>  my $snakecase = decamelize $camelcase;
</pre>
<p>Convert &quot;CamelCase&quot; string to &quot;snake_case&quot; and replace &quot;::&quot; with &quot;-&quot;.</p>

<pre>  # &quot;foo_bar&quot;
  decamelize 'FooBar';
  # &quot;foo_bar-baz&quot;
  decamelize 'FooBar::Baz';
  # &quot;foo_bar-baz&quot;
  decamelize 'foo_bar-baz';
</pre> <h3>decode</h3>
<pre>  my $chars = decode 'UTF-8', $bytes;
</pre>
<p>Decode bytes to characters with Encode, or return &quot;undef&quot; if decoding failed.</p> <h3>decrypt_cookie</h3>
<pre>  my $value = decrypt_cookie $encrypted, 'passw0rd', 'salt';
</pre>
<p>Decrypt cookie value encrypted with &quot;encrypt_cookie&quot;, returns the decrypted value or &quot;undef&quot;.</p> <h3>deprecated</h3>
<pre>  deprecated 'foo is DEPRECATED in favor of bar';
</pre>
<p>Warn about deprecated feature from perspective of caller. You can also set the &quot;MOJO_FATAL_DEPRECATIONS&quot; environment variable to make them die instead with Carp.</p> <h3>dumper</h3>
<pre>  my $perl = dumper {some =&gt; 'data'};
</pre>
<p>Dump a Perl data structure with Data::Dumper.</p> <h3>encode</h3>
<pre>  my $bytes = encode 'UTF-8', $chars;
</pre>
<p>Encode characters to bytes with Encode.</p> <h3>encrypt_cookie</h3>
<pre>  my $encrypted = encrypt_cookie $value, 'passw0rd', 'salt';
</pre>
<p>Encrypt cookie value.</p> <h3>extract_usage</h3>
<pre>  my $usage = extract_usage;
  my $usage = extract_usage '/home/sri/foo.pod';
</pre>
<p>Extract usage message from the SYNOPSIS section of a file containing POD documentation, defaults to using the file this function was called from.</p>

<pre>  # &quot;Usage: APPLICATION test [OPTIONS]\n&quot;
  extract_usage;
  =head1 SYNOPSIS
    Usage: APPLICATION test [OPTIONS]
  =cut
</pre> <h3>generate_secret</h3>
<pre>  my $secret = generate_secret;
</pre>
<p>Generate a random secret with a cryptographically secure random number generator.</p> <h3>getopt</h3>
<pre>  getopt
    'H|headers=s' =&gt; \my @headers,
    't|timeout=i' =&gt; \my $timeout,
    'v|verbose'   =&gt; \my $verbose;
  getopt $array,
    'H|headers=s' =&gt; \my @headers,
    't|timeout=i' =&gt; \my $timeout,
    'v|verbose'   =&gt; \my $verbose;
  getopt $array, ['pass_through'],
    'H|headers=s' =&gt; \my @headers,
    't|timeout=i' =&gt; \my $timeout,
    'v|verbose'   =&gt; \my $verbose;
</pre>
<p>Extract options from an array reference with Getopt::Long, but without changing its global configuration, defaults to using @ARGV. The configuration options &quot;no_auto_abbrev&quot; and &quot;no_ignore_case&quot; are enabled by default.</p>

<pre>  # Extract &quot;charset&quot; option
  getopt ['--charset', 'UTF-8'], 'charset=s' =&gt; \my $charset;
  say $charset;
</pre> <h3>gunzip</h3>
<pre>  my $uncompressed = gunzip $compressed;
</pre>
<p>Uncompress bytes with IO::Compress::Gunzip.</p> <h3>gzip</h3>
<pre>  my $compressed = gzip $uncompressed;
</pre>
<p>Compress bytes with IO::Compress::Gzip.</p> <h3>header_params</h3>
<pre>  my ($params, $remainder) = header_params 'one=foo; two=&quot;bar&quot;, three=baz';
</pre>
<p>Extract HTTP header field parameters until the first comma according to RFC 5987 &lt;http://tools.ietf.org/html/rfc5987&gt;.</p> <h3>hmac_sha1_sum</h3>
<pre>  my $checksum = hmac_sha1_sum $bytes, 'passw0rd';
</pre>
<p>Generate HMAC-SHA1 checksum for bytes with Digest::SHA.</p>

<pre>  # &quot;11cedfd5ec11adc0ec234466d8a0f2a83736aa68&quot;
  hmac_sha1_sum 'foo', 'passw0rd';
</pre> <h3>html_attr_unescape</h3>
<pre>  my $str = html_attr_unescape $escaped;
</pre>
<p>Same as &quot;html_unescape&quot;, but handles special rules from the HTML Living Standard &lt;https://html.spec.whatwg.org&gt; for HTML attributes.</p>

<pre>  # &quot;foo=bar&amp;ltest=baz&quot;
  html_attr_unescape 'foo=bar&amp;ltest=baz';
  # &quot;foo=bar&lt;est=baz&quot;
  html_attr_unescape 'foo=bar&amp;lt;est=baz';
</pre> <h3>html_unescape</h3>
<pre>  my $str = html_unescape $escaped;
</pre>
<p>Unescape all HTML entities in string.</p>

<pre>  # &quot;&lt;div&gt;&quot;
  html_unescape '&amp;lt;div&amp;gt;';
</pre> <h3>humanize_bytes</h3>
<pre>  my $str = humanize_bytes 1234;
</pre>
<p>Turn number of bytes into a simplified human readable format.</p>

<pre>  # &quot;1B&quot;
  humanize_bytes 1;
  # &quot;7.5GiB&quot;
  humanize_bytes 8007188480;
  # &quot;13GiB&quot;
  humanize_bytes 13443399680;
  # &quot;-685MiB&quot;
  humanize_bytes -717946880;
</pre> <h3>md5_bytes</h3>
<pre>  my $checksum = md5_bytes $bytes;
</pre>
<p>Generate binary MD5 checksum for bytes with Digest::MD5.</p> <h3>md5_sum</h3>
<pre>  my $checksum = md5_sum $bytes;
</pre>
<p>Generate MD5 checksum for bytes with Digest::MD5.</p>

<pre>  # &quot;acbd18db4cc2f85cedef654fccc4a4d8&quot;
  md5_sum 'foo';
</pre> <h3>monkey_patch</h3>
<pre>  monkey_patch $package, foo =&gt; sub {...};
  monkey_patch $package, foo =&gt; sub {...}, bar =&gt; sub {...};
</pre>
<p>Monkey patch functions into package.</p>

<pre>  monkey_patch 'MyApp',
    one   =&gt; sub { say 'One!' },
    two   =&gt; sub { say 'Two!' },
    three =&gt; sub { say 'Three!' };
</pre> <h3>network_contains</h3>
<pre>  my $bool = network_contains $network, $address;
</pre>
<p>Check that a given address is contained within a network in CIDR form. If the network is a single address, the addresses must be equivalent.</p>

<pre>  # True
  network_contains('10.0.0.0/8', '10.10.10.10');
  network_contains('10.10.10.10', '10.10.10.10');
  network_contains('fc00::/7', 'fc::c0:ff:ee');
  # False
  network_contains('10.0.0.0/29', '10.10.10.10');
  network_contains('10.10.10.12', '10.10.10.10');
  network_contains('fc00::/7', '::1');
</pre> <h3>punycode_decode</h3>
<pre>  my $str = punycode_decode $punycode;
</pre>
<p>Punycode decode string as described in RFC 3492 &lt;https://tools.ietf.org/html/rfc3492&gt;.</p>

<pre>  # &quot;bücher&quot;
  punycode_decode 'bcher-kva';
</pre> <h3>punycode_encode</h3>
<pre>  my $punycode = punycode_encode $str;
</pre>
<p>Punycode encode string as described in RFC 3492 &lt;https://tools.ietf.org/html/rfc3492&gt;.</p>

<pre>  # &quot;bcher-kva&quot;
  punycode_encode 'bücher';
</pre> <h3>quote</h3>
<pre>  my $quoted = quote $str;
</pre>
<p>Quote string.</p> <h3>random_bytes</h3>
<pre> my $random = random_bytes($bytes);
</pre>
<p>Generate $bytes worth of high entropy randomness.</p> <h3>scope_guard</h3>
<pre>  my $guard = scope_guard sub {...};
</pre>
<p>Create anonymous scope guard object that will execute the passed callback when the object is destroyed.</p>

<pre>  # Execute closure at end of scope
  {
    my $guard = scope_guard sub { say &quot;Mojo!&quot; };
    say &quot;Hello&quot;;
  }
</pre> <h3>secure_compare</h3>
<pre>  my $bool = secure_compare $str1, $str2;
</pre>
<p>Constant time comparison algorithm to prevent timing attacks. The secret string should be the second argument, to avoid leaking information about the length of the string.</p> <h3>sha1_bytes</h3>
<pre>  my $checksum = sha1_bytes $bytes;
</pre>
<p>Generate binary SHA1 checksum for bytes with Digest::SHA.</p> <h3>sha1_sum</h3>
<pre>  my $checksum = sha1_sum $bytes;
</pre>
<p>Generate SHA1 checksum for bytes with Digest::SHA.</p>

<pre>  # &quot;0beec7b5ea3f0fdbc95d0dd47f3c5bc275da8a33&quot;
  sha1_sum 'foo';
</pre> <h3>slugify</h3>
<pre>  my $slug = slugify $string;
  my $slug = slugify $string, $bool;
</pre>
<p>Returns a URL slug generated from the input string. Non-word characters are removed, the string is trimmed and lowercased, and whitespace characters are replaced by a dash. By default, non-ASCII characters are normalized to ASCII word characters or removed, but if a true value is passed as the second parameter, all word characters will be allowed in the result according to unicode semantics.</p>

<pre>  # &quot;joel-is-a-slug&quot;
  slugify 'Joel is a slug';
  # &quot;this-is-my-resume&quot;
  slugify 'This is: my - résumé! ☃ ';
  # &quot;this-is-my-résumé&quot;
  slugify 'This is: my - résumé! ☃ ', 1;
</pre> <h3>split_cookie_header</h3>
<pre>  my $tree = split_cookie_header 'a=b; expires=Thu, 07 Aug 2008 07:07:59 GMT';
</pre>
<p>Same as &quot;split_header&quot;, but handles &quot;expires&quot; values from RFC 6265 &lt;https://tools.ietf.org/html/rfc6265&gt;.</p> <h3>split_header</h3>
<pre>   my $tree = split_header 'foo=&quot;bar baz&quot;; test=123, yada';
</pre>
<p>Split HTTP header value into key/value pairs, each comma separated part gets its own array reference, and keys without a value get &quot;undef&quot; assigned.</p>

<pre>  # &quot;one&quot;
  split_header('one; two=&quot;three four&quot;, five=six')-&gt;[0][0];
  # &quot;two&quot;
  split_header('one; two=&quot;three four&quot;, five=six')-&gt;[0][2];
  # &quot;three four&quot;
  split_header('one; two=&quot;three four&quot;, five=six')-&gt;[0][3];
  # &quot;five&quot;
  split_header('one; two=&quot;three four&quot;, five=six')-&gt;[1][0];
  # &quot;six&quot;
  split_header('one; two=&quot;three four&quot;, five=six')-&gt;[1][1];
</pre> <h3>steady_time</h3>
<pre>  my $time = steady_time;
</pre>
<p>High resolution time elapsed from an arbitrary fixed point in the past, resilient to time jumps if a monotonic clock is available through Time::HiRes.</p> <h3>tablify</h3>
<pre>  my $table = tablify [['foo', 'bar'], ['baz', 'yada']];
</pre>
<p>Row-oriented generator for text tables.</p>

<pre>  # &quot;foo   bar\nyada  yada\nbaz   yada\n&quot;
  tablify [['foo', 'bar'], ['yada', 'yada'], ['baz', 'yada']];
</pre> <h3>term_escape</h3>
<pre>  my $escaped = term_escape $str;
</pre>
<p>Escape all POSIX control characters except for &quot;\n&quot;.</p>

<pre>  # &quot;foo\\x09bar\\x0d\n&quot;
  term_escape &quot;foo\tbar\r\n&quot;;
</pre> <h3>trim</h3>
<pre>  my $trimmed = trim $str;
</pre>
<p>Trim whitespace characters from both ends of string.</p>

<pre>  # &quot;foo bar&quot;
  trim '  foo bar  ';
</pre> <h3>unindent</h3>
<pre>  my $unindented = unindent $str;
</pre>
<p>Unindent multi-line string.</p>

<pre>  # &quot;foo\nbar\nbaz\n&quot;
  unindent &quot;  foo\n  bar\n  baz\n&quot;;
</pre> <h3>unquote</h3>
<pre>  my $str = unquote $quoted;
</pre>
<p>Unquote string.</p> <h3>url_escape</h3>
<pre>  my $escaped = url_escape $str;
  my $escaped = url_escape $str, '^A-Za-z0-9\-._~';
</pre>
<p>Percent encode unsafe characters in string as described in RFC 3986 &lt;https://tools.ietf.org/html/rfc3986&gt;, the pattern used defaults to &quot;^A-Za-z0-9\-._~&quot;.</p>

<pre>  # &quot;foo%3Bbar&quot;
  url_escape 'foo;bar';
</pre> <h3>url_unescape</h3>
<pre>  my $str = url_unescape $escaped;
</pre>
<p>Decode percent encoded characters in string as described in RFC 3986 &lt;https://tools.ietf.org/html/rfc3986&gt;.</p>

<pre>  # &quot;foo;bar&quot;
  url_unescape 'foo%3Bbar';
</pre> <h3>xml_escape</h3>
<pre>  my $escaped = xml_escape $str;
</pre>
<p>Escape unsafe characters &quot;&amp;&quot;, &quot;&lt;&quot;, &quot;&gt;&quot;, &quot;&quot;&quot; and &quot;'&quot; in string, but do not escape Mojo::ByteStream objects.</p>

<pre>  # &quot;&amp;lt;div&amp;gt;&quot;
  xml_escape '&lt;div&gt;';
  # &quot;&lt;div&gt;&quot;
  use Mojo::ByteStream qw(b);
  xml_escape b('&lt;div&gt;');
</pre> <h3>xor_encode</h3>
<pre>  my $encoded = xor_encode $str, $key;
</pre>
<p>XOR encode string with variable length key.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
