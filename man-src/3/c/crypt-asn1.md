---
title: "Crypt::ASN1(3)"
name: "crypt-asn1"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-asn1/"
description: "Crypt::ASN1 – DER ASN.1 parser and encoder based on libtomcrypt"
---

<p>Crypt::ASN1 – DER ASN.1 parser and encoder based on libtomcrypt</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::ASN1 qw(asn1_decode_der asn1_encode_der asn1_to_string);
  # --- decode ---
  my $tree = asn1_decode_der($der_bytes);
  my $tree = asn1_decode_der($der_bytes, { int =&gt; 'hex', bin =&gt; 'hex' });
  # --- inspect ---
  print asn1_to_string($tree);
  # --- encode a decoded tree ---
  my $der2 = asn1_encode_der($tree);
  # --- build from scratch ---
  my $der = asn1_encode_der([{
    type  =&gt; 'SEQUENCE',
    value =&gt; [
      { type =&gt; 'INTEGER',      value =&gt; '42' },
      { type =&gt; 'BOOLEAN',      value =&gt; 1 },
      { type =&gt; 'OID',          value =&gt; '1.2.840.113549.1.1.11' },
      { type =&gt; 'UTF8_STRING',  value =&gt; 'hello' },
      { type =&gt; 'OCTET_STRING', value =&gt; "\x00\x01\x02" },
      { type =&gt; 'BIT_STRING',   value =&gt; "\x03\x02\x01", bits =&gt; 20 },
      { type =&gt; 'NULL' },
      { type =&gt; 'UTCTIME',      value =&gt; '2025-06-15T12:00:00Z' },
      { type =&gt; 'CUSTOM', class =&gt; 'CONTEXT_SPECIFIC',
        constructed =&gt; 1, tag =&gt; 0,
        value =&gt; [{ type =&gt; 'INTEGER', value =&gt; '2' }] },
    ],
  }]);</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.089</i></p>
<p>Parses DER-encoded ASN.1 data into a Perl data structure without requiring any schema, and encodes Perl data structures back to DER. Uses libtomcrypt's &quot;der_decode_sequence_flexi&quot; for decoding.</p>
<p>Both the decoder output and the encoder input use the same <b>node hash</b> structure described below. When given a tree produced by the decoder, the encoder does its best to produce the same ASN.1 that was originally parsed, regardless of what decode options were used.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::ASN1 qw(asn1_decode_der asn1_encode_der);
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::ASN1 ':all';
</pre> <h2>NODE HASH STRUCTURE</h2>
<p>Both the decoder and encoder operate on the same data structure: an <b>arrayref</b> <b>of node hashrefs</b>. Each hashref represents one ASN.1 TLV (Tag-Length-Value) element.</p> <h3>Common keys</h3>
<p>Every node has three keys:</p>
<dl> 
<dt>&quot;type&quot; (string, required)</dt> 
<dd>The ASN.1 type name. Built-in values include:  <pre>  BOOLEAN  INTEGER  NULL  OID
  OCTET_STRING  BIT_STRING  UTF8_STRING
  PRINTABLE_STRING  IA5_STRING  TELETEX_STRING
  UTCTIME  GENERALIZEDTIME
  SEQUENCE  SET  CUSTOM
    </pre> <p>The list above is not exhaustive for decoded input. If the decoder encounters an ASN.1 tag that does not map to one of the built-in type names above, it is returned as &quot;CUSTOM&quot; with the appropriate &quot;class&quot;, &quot;constructed&quot;, and &quot;tag&quot; fields. This includes unsupported universal tags such as &quot;ENUMERATED&quot;, which decode as &quot;CUSTOM&quot; with &quot;class =&gt; &quot;UNIVERSAL&quot;&quot;.</p> </dd> 
<dt>&quot;value&quot; (varies, required for most types)</dt> 
<dd>The decoded value. Its Perl type depends on &quot;type&quot; and sometimes on the &quot;format&quot; key -- see &quot;Per-type details&quot; below.</dd> 
<dt>&quot;format&quot; (string, decoder sets it, encoder reads it)</dt> 
<dd>Tells the encoder how the &quot;value&quot; is represented so it can convert it back to DER. Set automatically by the decoder; when building nodes from scratch you may omit it -- the encoder then assumes the default representation for each type.</dd>
</dl> <h3>Per-type details</h3>
<p>Each subsection below documents one &quot;type&quot;. For types where the &quot;value&quot; representation depends on the decode option used, a <b>format table</b> lists every &quot;format&quot;/&quot;value&quot; combination. <b>The encoder accepts every</b> <b>combination shown</b> -- it reads &quot;format&quot; and converts &quot;value&quot; back to DER automatically.</p>
<p><i>BOOLEAN</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;.</p>
<p>&quot;value&quot; is 1 (true) or 0 (false). &quot;format&quot; is always &quot;bool&quot;.</p>

<pre>  { type =&gt; &quot;BOOLEAN&quot;, format =&gt; &quot;bool&quot;, value =&gt; 1 }
</pre>
<p><i>INTEGER</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;.</p>
<p>&quot;value&quot; is an arbitrary-precision signed integer. &quot;format&quot; describes the representation:</p>

<pre>  format    value                        decode option     example
  --------  ---------------------------  ----------------  ---------------
  decimal   decimal string               (default)         &quot;255&quot;
  hex       lowercase hex string         int =&gt; 'hex'      &quot;ff&quot;
  bytes     big-endian binary string     int =&gt; 'bytes'    &quot;\xff&quot;
</pre>
<p>All three forms are accepted by the encoder. When &quot;format&quot; is absent the encoder treats &quot;value&quot; as a decimal string (a Perl integer is fine too).</p>
<p>Negative integers: &quot;decimal&quot; and &quot;hex&quot; carry a leading &quot;-&quot; (e.g. &quot;-5&quot;). &quot;bytes&quot; stores the unsigned magnitude only and is intended for naturally unsigned values such as RSA moduli. When decoding with &quot;int =&gt; 'bytes'&quot;, negative ASN.1 INTEGER values are rejected.</p>
<p><i>NULL</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;.</p>
<p>&quot;value&quot; is always &quot;undef&quot;. &quot;format&quot; is always &quot;null&quot;. The encoder ignores &quot;value&quot;.</p>

<pre>  { type =&gt; &quot;NULL&quot;, format =&gt; &quot;null&quot;, value =&gt; undef }
</pre>
<p><i>OID</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;, and optionally &quot;name&quot;.</p>
<p>&quot;value&quot; is a dotted-decimal OID string (at least two arcs). &quot;format&quot; is always &quot;oid&quot;.</p>

<pre>  { type =&gt; &quot;OID&quot;, format =&gt; &quot;oid&quot;, value =&gt; &quot;1.2.840.113549.1.1.11&quot; }
</pre>
<p>As a convenience, the encoder accepts textual arcs with leading zeros and lets DER encoding canonicalize them. For example, &quot;2.000.1&quot; encodes and decodes back as &quot;2.0.1&quot;.</p>
<p><b>Optional key</b>: &quot;name&quot; -- present only when the &quot;oidmap&quot; decode option is supplied and the OID is found in the map. Ignored by the encoder.</p>

<pre>  { ..., name =&gt; &quot;sha256WithRSAEncryption&quot; }   # when oidmap matches
</pre>
<p><i>OCTET_STRING</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;.</p>
<p>&quot;value&quot; is binary data. &quot;format&quot; describes the representation:</p>

<pre>  format    value                        decode option      example
  --------  ---------------------------  -----------------  --------
  bytes     raw binary string            (default)          &quot;\x04\x01&quot;
  hex       lowercase hex string         bin =&gt; 'hex'       &quot;0401&quot;
  base64    Base64-encoded string        bin =&gt; 'base64'    &quot;BAE=&quot;
</pre>
<p>All three forms are accepted by the encoder. When &quot;format&quot; is absent the encoder treats &quot;value&quot; as raw bytes.</p>
<p><i>BIT_STRING</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;, &quot;bits&quot;.</p>
<p>&quot;value&quot; is the packed bit data (MSB-first). &quot;format&quot; follows the same rules as &quot;OCTET_STRING&quot; (&quot;bytes&quot;, &quot;hex&quot;, or &quot;base64&quot;). All three forms are accepted by the encoder.</p>
<p>&quot;bits&quot; is the exact number of significant bits. The quantity &quot;8 * byte_length(value) - bits&quot; gives the number of unused trailing bits in the last byte.</p>
<p>When &quot;format&quot; is absent the encoder treats &quot;value&quot; as raw bytes. When &quot;bits&quot; is absent it defaults to &quot;8 * length(value)&quot; (no unused bits).</p>

<pre>  # default format (raw bytes, 25 significant bits)
  { type =&gt; &quot;BIT_STRING&quot;, format =&gt; &quot;bytes&quot;,
    value =&gt; &quot;\x03\x02\x01\x00&quot;, bits =&gt; 25 }
  # hex format
  { type =&gt; &quot;BIT_STRING&quot;, format =&gt; &quot;hex&quot;,
    value =&gt; &quot;03020100&quot;, bits =&gt; 25 }
</pre>
<p><i>UTF8_STRING</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;.</p>
<p>&quot;value&quot; is a Perl Unicode string (&quot;utf8&quot; flag on). &quot;format&quot; is always &quot;utf8&quot;.</p>

<pre>  { type =&gt; &quot;UTF8_STRING&quot;, format =&gt; &quot;utf8&quot;, value =&gt; &quot;caf\x{e9}&quot; }
</pre>
<p><i>PRINTABLE_STRING, IA5_STRING, TELETEX_STRING</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;.</p>
<p>&quot;value&quot; is a byte string. &quot;format&quot; is always &quot;string&quot; for all three.</p>

<pre>  { type =&gt; &quot;PRINTABLE_STRING&quot;, format =&gt; &quot;string&quot;, value =&gt; &quot;abc&quot; }
  { type =&gt; &quot;IA5_STRING&quot;,       format =&gt; &quot;string&quot;, value =&gt; &quot;ia5&quot; }
  { type =&gt; &quot;TELETEX_STRING&quot;,   format =&gt; &quot;string&quot;, value =&gt; &quot;tele&quot; }
</pre>
<p><i>UTCTIME</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;.</p>
<p>&quot;value&quot; is a timestamp. &quot;format&quot; describes the representation:</p>

<pre>  format    value                          decode option    example
  --------  -----------------------------  ---------------  -----------------------
  rfc3339   RFC 3339 string                (default)        &quot;2024-01-15T10:30:00Z&quot;
  epoch     Unix timestamp (integer)       dt =&gt; 'epoch'    1705314600
</pre>
<p>Both forms are accepted by the encoder. When &quot;format&quot; is absent, the encoder auto-detects: an all-digit value is treated as epoch, a value matching &quot;YYYY-&quot; is treated as RFC 3339.</p>
<p>For &quot;UTCTIME&quot;, encoder input must fall within the UTCTime year window 1950..2049; values outside that range are rejected. Fractional seconds are also rejected for &quot;UTCTIME&quot;.</p>
<p>Time validation in the encoder is currently <b>syntactic</b>, not full calendar validation. The encoder checks the accepted input shape and ASN.1-specific constraints above, but it does not verify that every RFC 3339-looking date and time is semantically valid.</p>
<p>The decoder expands the 2-digit UTCTime year using the RFC 5280 window (YY &gt;= 50 → 19YY, else 20YY). Timezone offsets are preserved (e.g. &quot;2024-01-15T10:30:00+05:30&quot;).</p>
<p><i>GENERALIZEDTIME</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;.</p>
<p>Same &quot;format&quot; rules as &quot;UTCTIME&quot;; both forms are accepted by the encoder. Fractional seconds are preserved (e.g. &quot;2024-01-15T10:30:00.125Z&quot;). Validation is likewise syntactic only; semantically invalid calendar values that match the accepted timestamp syntax are not currently rejected.</p>
<p><i>SEQUENCE</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;.</p>
<p>&quot;value&quot; is an arrayref of child node hashrefs (in order). &quot;format&quot; is always &quot;array&quot;.</p>

<pre>  { type =&gt; &quot;SEQUENCE&quot;, format =&gt; &quot;array&quot;, value =&gt; [ ...children... ] }
</pre>
<p><i>SET</i></p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;.</p>
<p>Same structure as &quot;SEQUENCE&quot;. &quot;format&quot; is always &quot;array&quot;. Both ASN.1 SET and SET OF are represented as &quot;type =&gt; &quot;SET&quot;&quot; (they share the same DER tag 0x31).</p>
<p><i>CUSTOM</i></p>
<p>Represents any tag that does not map to one of the built-in type names above. This is commonly used for context-specific implicit/explicit tags (&quot;[0]&quot;, &quot;[1]&quot;, ...) found in X.509 certificates and other ASN.1 schemas, but it can also be emitted by the decoder for unsupported universal tags.</p>
<p><b>Keys</b>: &quot;type&quot;, &quot;format&quot;, &quot;value&quot;, &quot;class&quot;, &quot;constructed&quot;, &quot;tag&quot;.</p>
<dl> 
<dt>&quot;class&quot; (string) -- &quot;CONTEXT_SPECIFIC&quot;, &quot;APPLICATION&quot;, &quot;UNIVERSAL&quot;, or &quot;PRIVATE&quot;</dt> 
 
<dt>&quot;constructed&quot; (integer) -- 1 if constructed, 0 if primitive</dt> 
 
<dt>&quot;tag&quot; (integer) -- the tag number (e.g. 0 for &quot;[0]&quot;)</dt> 
<dd>Must be a non-negative integer within the range supported by the current encoder build.</dd>
</dl>
<p><b>Constructed</b> (&quot;constructed =&gt; 1&quot;): &quot;value&quot; is an arrayref of child nodes. &quot;format&quot; is &quot;array&quot;.</p>

<pre>  { type =&gt; &quot;CUSTOM&quot;, format =&gt; &quot;array&quot;,
    class =&gt; &quot;CONTEXT_SPECIFIC&quot;, constructed =&gt; 1, tag =&gt; 0,
    value =&gt; [ { type =&gt; &quot;INTEGER&quot;, ... } ] }
</pre>
<p><b>Primitive</b> (&quot;constructed =&gt; 0&quot;): &quot;value&quot; is raw data. &quot;format&quot; follows the same rules as &quot;OCTET_STRING&quot; (&quot;bytes&quot;, &quot;hex&quot;, or &quot;base64&quot; depending on the &quot;bin&quot; decode option). All three forms are accepted by the encoder. Primitive &quot;CUSTOM&quot; values must not be references.</p>

<pre>  # default format
  { type =&gt; &quot;CUSTOM&quot;, format =&gt; &quot;bytes&quot;,
    class =&gt; &quot;CONTEXT_SPECIFIC&quot;, constructed =&gt; 0, tag =&gt; 1,
    value =&gt; &quot;\xAA\xBB&quot; }
  # hex format (bin =&gt; 'hex')
  { type =&gt; &quot;CUSTOM&quot;, format =&gt; &quot;hex&quot;,
    class =&gt; &quot;CONTEXT_SPECIFIC&quot;, constructed =&gt; 0, tag =&gt; 1,
    value =&gt; &quot;aabb&quot; }
</pre> <h3>Re-encoding Decoded Trees</h3>
<p>The encoder reads &quot;format&quot; and converts &quot;value&quot; back to DER before encoding. When given a tree returned by &quot;asn1_decode_der&quot;, it does its best to produce the same ASN.1 that was originally parsed, regardless of the decode options used:</p>

<pre>  my $tree = asn1_decode_der($der, { int=&gt;'hex', bin=&gt;'base64', dt=&gt;'epoch' });
  my $der2 = asn1_encode_der($tree);
</pre> <h3>Building nodes from scratch</h3>
<p>When constructing nodes by hand you need &quot;type&quot; and &quot;value&quot; (plus the extra keys noted above for &quot;CUSTOM&quot; and &quot;BIT_STRING&quot;). You may omit &quot;format&quot;; the encoder assumes:</p>

<pre>  Type              default value interpretation
  ----------------  ------------------------------------------
  INTEGER           decimal string or Perl integer
  OCTET_STRING      raw bytes
  BIT_STRING        raw packed bytes, bits = length(value) * 8
  UTCTIME           RFC 3339 string (or all-digit epoch)
  GENERALIZEDTIME   RFC 3339 string (or all-digit epoch)
  CUSTOM primitive  raw bytes
</pre>
<p>You may also supply &quot;format&quot; explicitly if you prefer to work with hex or base64 representations:</p>

<pre>  # these two produce identical DER
  { type =&gt; &quot;OCTET_STRING&quot;, value =&gt; &quot;\x04\x01&quot; }
  { type =&gt; &quot;OCTET_STRING&quot;, format =&gt; &quot;hex&quot;, value =&gt; &quot;0401&quot; }
</pre> <h2>FUNCTIONS</h2> <h3>asn1_decode_der</h3>
<pre>  my $tree = asn1_decode_der($der_bytes);
  my $tree = asn1_decode_der($der_bytes, \%opts);
</pre>
<p>Parses $der_bytes and returns an arrayref of top-level node hashrefs. Croaks on parse error.</p>
<p>The optional %opts hashref controls value formatting:</p>
<dl> 
<dt>&quot;int =&gt; 'hex' | 'bytes'&quot;</dt> 
<dd>How to represent &quot;INTEGER&quot; values. Default is a decimal string (&quot;format=&gt;&quot;decimal&quot;&quot;). 'hex' gives a lowercase hex string (&quot;format=&gt;&quot;hex&quot;&quot;). 'bytes' gives a raw big-endian binary string (&quot;format=&gt;&quot;bytes&quot;&quot;) for non-negative INTEGER values only; decoding croaks if the DER INTEGER is negative.</dd> 
<dt>&quot;bin =&gt; 'hex' | 'base64'&quot;</dt> 
<dd>How to represent &quot;OCTET_STRING&quot;, &quot;BIT_STRING&quot;, and primitive &quot;CUSTOM&quot; values. Default is raw binary bytes (&quot;format=&gt;&quot;bytes&quot;&quot;). 'hex' gives a lowercase hex string (&quot;format=&gt;&quot;hex&quot;&quot;). 'base64' gives a Base64-encoded string (&quot;format=&gt;&quot;base64&quot;&quot;).</dd> 
<dt>&quot;dt =&gt; 'epoch'&quot;</dt> 
<dd>How to represent &quot;UTCTIME&quot; and &quot;GENERALIZEDTIME&quot; values. Default is an RFC 3339 string (&quot;format=&gt;&quot;rfc3339&quot;&quot;). 'epoch' gives a Unix timestamp integer (&quot;format=&gt;&quot;epoch&quot;&quot;). This works reliably only on Perls with 64-bit integers; on 32-bit integer Perls, large timestamps may overflow or lose precision.</dd> 
<dt>&quot;oidmap =&gt; \%map&quot;</dt> 
<dd>A hashref mapping dotted OID strings to friendly names. When a decoded &quot;OID&quot; node's value exists as a key in %map, the node gets an additional &quot;name&quot; key with the mapped value. Does not affect encoding.</dd>
</dl> <h3>asn1_decode_pem</h3>
<pre>  my $tree = asn1_decode_pem($pem_string);
  my $tree = asn1_decode_pem($pem_string, \%opts);
</pre>
<p>Decodes the PEM envelope first (via &quot;pem_to_der&quot; in Crypt::Misc), then parses the resulting DER bytes. Accepts the same %opts as &quot;asn1_decode_der&quot;.</p> <h3>asn1_decode_der_file</h3>
<pre>  my $tree = asn1_decode_der_file($filename);
  my $tree = asn1_decode_der_file($filename, \%opts);
</pre>
<p>Reads $filename as raw binary and parses it as DER.</p> <h3>asn1_decode_pem_file</h3>
<pre>  my $tree = asn1_decode_pem_file($filename);
  my $tree = asn1_decode_pem_file($filename, \%opts);
</pre>
<p>Reads $filename, decodes the PEM envelope, then parses the DER bytes.</p> <h3>asn1_encode_der</h3>
<pre>  my $der_bytes = asn1_encode_der($tree);
</pre>
<p>Encodes $tree (an arrayref of node hashrefs) to DER bytes. The input may be a tree previously returned by &quot;asn1_decode_der&quot; or one built from scratch. Croaks on invalid input.</p>
<p>The encoder normalizes every node before encoding: it reads &quot;format&quot; (if present) to determine how to interpret &quot;value&quot;, converts it to the canonical DER form, and encodes it.</p>
<p>The current low-level encoder supports element content lengths up to 0xffffffff bytes; larger values are rejected.</p> <h3>asn1_encode_pem</h3>
<pre>  my $pem_string = asn1_encode_pem($tree, $header);
</pre>
<p>Encodes $tree to DER, then wraps in a PEM envelope with the given $header (e.g. &quot;CERTIFICATE&quot;, &quot;RSA PRIVATE KEY&quot;). Defaults to &quot;DATA&quot; if $header is omitted.</p> <h3>asn1_encode_der_file</h3>
<pre>  asn1_encode_der_file($tree, $filename);
</pre>
<p>Encodes $tree to DER and writes it to $filename.</p> <h3>asn1_encode_pem_file</h3>
<pre>  asn1_encode_pem_file($tree, $header, $filename);
</pre>
<p>Encodes $tree to PEM and writes it to $filename.</p> <h3>asn1_to_string</h3>
<pre>  my $text = asn1_to_string($tree);
</pre>
<p>Returns a human-readable text representation of $tree (an arrayref of node hashrefs as returned by any &quot;asn1_decode_*&quot; function). Useful for debugging and inspection, similar to &quot;openssl asn1parse&quot; output.</p>

<pre>  print asn1_to_string(asn1_decode_pem_file(&quot;cert.pem&quot;));
</pre>
<p>produces output like:</p>

<pre>  SEQUENCE (3 elem)
    SEQUENCE (8 elem)
      context_specific [0] cons (1 elem)
        INTEGER:2
      INTEGER:17923815188543234454
      SEQUENCE (2 elem)
        OBJECT:1.2.840.113549.1.1.11
        NULL:
      ...
    BIT STRING:3082010a0282010100c242299a49420c21dcf9b957afcdc49... (2160 bit)
</pre>
<p>Binary values (&quot;OCTET_STRING&quot;, &quot;BIT_STRING&quot;, primitive &quot;CUSTOM&quot;) are shown as lowercase hex, truncated to 64 characters with &quot;...&quot; for longer values. &quot;BIT_STRING&quot; additionally shows the bit count in parentheses. &quot;OID&quot; nodes that have a &quot;name&quot; key (via &quot;oidmap&quot;) show the name in parentheses after the dotted value.</p>
<p>The function handles trees decoded with any combination of decode options (&quot;int&quot;, &quot;bin&quot;, &quot;dt&quot;).</p> <h2>SEE ALSO</h2>
<p>CryptX, Crypt::Misc</p>
