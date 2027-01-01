---
title: "Mail::SpamAssassin::Plugin::HashBL(3)"
name: "mail-spamassassin-plugin-hashbl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-plugin-hashbl/"
description: "HashBL – query hashed (and unhashed) DNS blocklists"
---

<p>HashBL – query hashed (and unhashed) DNS blocklists</p> <h2>SYNOPSIS</h2>
<pre><code>  loadplugin Mail::SpamAssassin::Plugin::HashBL
  # NON-WORKING usage examples below, replace xxx.example.invalid with real list
  # See documentation below for detailed usage
  header   HASHBL_EMAIL eval:check_hashbl_emails('ebl.example.invalid')
  describe HASHBL_EMAIL Message contains email address found on EBL
  tflags   HASHBL_EMAIL net
  # rewrite googlemail.com -&gt; gmail.com, applied before acl/welcomelist
  hashbl_email_domain_alias gmail.com googlemail.com
  # only query gmail.com addresses
  hashbl_acl_freemail gmail.com
  header   HASHBL_OSENDR eval:check_hashbl_emails('rbl.example.invalid/A', 'md5/max=10/shuffle', 'X-Original-Sender', '^127\.', 'freemail')
  describe HASHBL_OSENDR Message contains email address found on HASHBL
  tflags   HASHBL_OSENDR net
  body     HASHBL_BTC eval:check_hashbl_bodyre('btcbl.example.invalid', 'sha1/max=10/shuffle', '\b([13][a-km-zA-HJ-NP-Z1-9]{25,34})\b')
  describe HASHBL_BTC Message contains BTC address found on BTCBL
  tflags   HASHBL_BTC net
  header   HASHBL_URI eval:check_hashbl_uris('rbl.example.invalid', 'sha1', '^127\.0\.0\.32$')
  describe HASHBL_URI Message contains uri found on rbl
  tflags   HASHBL_URI net
  body     HASHBL_ATTACHMENT eval:check_hashbl_attachments('attbl.example.invalid', 'sha256')
  describe HASHBL_ATTACHMENT Message contains attachment found on attbl
  tflags   HASHBL_ATTACHMENT net
  # Capture tag using SA 4.0 regex named capture feature
  header   __X_SOME_ID X-Some-ID =~ /^(?&lt;XSOMEID&gt;\d{10,20})$/
  # Query the tag value as is from a DNSBL
  header   HASHBL_TAG eval:check_hashbl_tag('idbl.example.invalid/A', 'raw', 'XSOMEID', '^127\.')
  # Fuzzy body hash lookup
  # Issues exactly 4 DNS TXT lookups.  Each TXT response carries the digest
  # of the indexed string; similarity is verified locally via zorder_compare().
  # sim_threshold sets the required similarity percentage.
  #
  body     HASHBL_FUZZY eval:check_hashbl_bodyfuzzy('fbl.example.invalid/TXT', 'sim_threshold=90')
  describe HASHBL_FUZZY Message body is similar to a known spam template
  tflags   HASHBL_FUZZY net</code></pre><h2>DESCRIPTION</h2>
<p>This plugin supports multiple types of hashed or unhashed DNS blocklist queries.</p>
<dl> 
<dt>Common OPTS that apply to all functions:</dt> 
<dd> <pre>  raw          no hashing, query as is (can break if value is not valid DNS label)
  md5          hash query with MD5
  sha1         hash query with SHA1
  sha256       hash query with Base32 encoded SHA256
  case         keep case before hashing, default is to lowercase
  max=x        maximum number of queries (defaults to 10 if not specified)
  shuffle      if max exceeded, random shuffle queries before truncating to limit
  alldomains   do not ignore domains listed in uridnsbl_skip_domains
    </pre> <p>Multiple options can be separated with slash.</p> <p>When rule OPTS is empty ('') or missing, default is used as documented by each query type. If any options are defined, then all needed options must be explicitly defined.</p> </dd> 
<dt>header RULE check_hashbl_emails('bl.example.invalid/A', 'OPTS', 'HEADERS', '^127\.')</dt> 
<dd>Check email addresses from DNS list. Note that &quot;body&quot; can be specified along with headers to search message body for emails. Rule type must always be &quot;header&quot;. <p>Optional DNS query type can be appended to list with /A (default) or /TXT.</p> <p>Default OPTS: sha1/notag/noquote/max=10/shuffle</p> <p>Additional supported OPTS:</p>  <pre>  nodot    strip username dots from email
  notag    strip username tags from email
  nouri    ignore emails inside uris
  noquote  ignore emails inside &lt; &gt; or possible quotings
  user     query userpart of email only
  host     query hostpart of email only
  domain   query domain of email only (hostpart+trim_domain)
    </pre> <p>Default HEADERS: ALLFROM/Reply-To/body</p> <p>HEADERS refers to slash separated list of Headers to process:</p>  <pre>  ALL           all headers
  ALLFROM       all From headers as returned by $pms-&gt;all_from_addrs()
  EnvelopeFrom  message envelope from (Return-Path etc)
  &lt;HeaderName&gt;  any header as used with header rules or $pms-&gt;get()
  body          all emails found in message body
    </pre> <p>If HEADERS is empty ('') or missing, default is used.</p> <p>Optional subtest regexp to match DNS answer (default: '^127\.').</p> <p>For existing public email blocklist, see: http://msbl.org/ebl.html</p>  <pre>  # Working example, see https://msbl.org/ebl.html before usage
  header   HASHBL_EMAIL eval:check_hashbl_emails('ebl.msbl.org')
  describe HASHBL_EMAIL Message contains email address found on EBL
  tflags   HASHBL_EMAIL net
    </pre> <p>Default regex for matching and capturing emails can be overridden with &quot;hashbl_email_regex&quot;. Likewise, the default welcomelist can be changed with &quot;hashbl_email_welcomelist&quot;. Only change if you know what you are doing, the default welcomelist includes abuse@, postmaster@, hostmaster@, domainmaster@ and few more; see plugin source code for more info about the defaults. &quot;hashbl_email_regex&quot; example: hashbl_email_regex \S+@\S+.com</p> </dd> 
<dt>header RULE check_hashbl_uris('bl.example.invalid/A', 'OPTS', '^127\.')</dt> 
<dd>Check all URIs parsed from message from DNS list. <p>Optional DNS query type can be appended to list with /A (default) or /TXT.</p> <p>Default OPTS: sha1/max=10/shuffle</p> <p>Optional subtest regexp to match DNS answer (default: '^127\.').</p> </dd> 
<dt>[raw]body RULE check_hashbl_bodyre('bl.example.invalid/A', 'OPTS', '\b(match)\b', '^127\.')</dt> 
<dd>Search body for matching regexp and query the string captured. Regexp must have a single capture ( ) for the string ($1). Rule type must be &quot;body&quot; or &quot;rawbody&quot;. <p>Optional DNS query type can be appended to list with /A (default) or /TXT.</p> <p>Default OPTS: sha1/max=10/shuffle</p> <p>Additional supported OPTS:</p>  <pre>  num      remove the chars from the match that are not numbers
  replace  if a regexp contains replace tags, replace the match of the regexp with the first option
           of the regexp, ex. +1 8O8.l23.4567 will be changed to +1 808.123.4567
           For the subsitution to work, replace tags must contain only single chars.
    </pre> <p>Optional subtest regexp to match DNS answer (default: '^127\.').</p> </dd> 
<dt>header RULE check_hashbl_tag('bl.example.invalid/A', 'OPTS', 'TAGNAME', '^127\.')</dt> 
<dd>Query value of SpamAssassin tag _TAGNAME_ from DNS list. <p>Optional DNS query type can be appended to list with /A (default) or /TXT.</p> <p>Default OPTS: sha1/max=10/shuffle</p> <p>Additional supported OPTS:</p>  <pre>  ip        only query if value is valid IPv4/IPv6 address
  ipv4      only query if value is valid IPv4 address
  ipv6      only query if value is valid IPv6 address
  revip     reverse IP before query
  fqdn      only query if value is valid FQDN (is_fqdn_valid)
  tld       only query if value has valid TLD (is_domain_valid)
  trim      trim name from hostname to domain (trim_domain)
  If both ip/ipv4/ipv6 and fqdn/tld are enabled, only either of them is
  required to match.  Both fqdn and tld are needed for complete FQDN+TLD
  check.
    </pre> <p>Optional subtest regexp to match DNS answer (default: '^127\.').</p> </dd> 
<dt>header RULE check_hashbl_attachments('bl.example.invalid/A', 'OPTS', '^127\.')</dt> 
<dd>Check all all message attachments (mimeparts) from DNS list. <p>Optional DNS query type can be appended to list with /A (default) or /TXT.</p> <p>Default OPTS: sha1/max=10/shuffle</p> <p>Additional supported OPTS:</p>  <pre>  minsize=x  skip any parts smaller than x bytes
  maxsize=x  skip any parts larger than x bytes
    </pre> <p>Optional subtest regexp to match DNS answer (default: '^127\.').</p> <p>Specific attachment filenames can be skipped with &quot;hashbl_ignore&quot;. For example &quot;hashbl_ignore safe.pdf&quot;.</p> <p>Specific mime types can be skipped with &quot;hashbl_ignore&quot;. For example &quot;hashbl_ignore text/plain&quot;.</p> </dd> 
<dt>body RULE check_hashbl_bodyfuzzy('bl.example.invalid/TXT', 'OPTS')</dt> 
<dd>Computes a 32-bit MinHash signature of the full message body, splits it into 4 LSH bands of 8 bits each, and issues exactly <b>4 DNS TXT lookups</b> of the form:  <pre>  fz2BVV.&lt;list&gt;  IN  TXT  &quot;&lt;8-char-digest&gt;&quot;
    </pre> <p>where &quot;fz2&quot; is the algorithm+version prefix, &quot;B&quot; is the band index (0-3), and &quot;VV&quot; is the 8-bit band value in hex.</p> <p>Each TXT response carries the 8-char hex digest of the indexed string. The rule fires when &quot;zorder_compare(query_digest, stored_digest)&quot; meets the configured &quot;sim_threshold&quot;.</p> <p>Supported OPTS:</p>  <pre>  sim_threshold=N      integer 50-100, similarity % required to fire (default: 95)
    </pre> <p>Example rules at different thresholds:</p>  <pre>  # Near-identical bodies only
  body FUZZ_100 eval:check_hashbl_bodyfuzzy('fbl.example.invalid/TXT', 'sim_threshold=100')
  # Near-duplicates (~90%+ token overlap)
  body FUZZ_90  eval:check_hashbl_bodyfuzzy('fbl.example.invalid/TXT', 'sim_threshold=90')
    </pre> </dd> 
<dt>hashbl_ignore value [value...]</dt> 
<dd>Skip any type of query, if either the hash or original value (email for example) matches. Multiple values can be defined, separated by whitespace. Matching is case-insensitive. <p>Any host or its domain part matching uridnsbl_skip_domains is also ignored by default.</p> </dd>
</dl> <h3>check_hashbl_bodyfuzzy($list, $opts_str, $subtest)</h3>
<p>Issues exactly <b>4</b> async DNS TXT lookups for the message body using the ZOrder MinHash+LSH scheme (4 bands x 8 bits, 32-bit digest).</p>
<p>Each TXT response carries the 8-char hex digest of the indexed string. Similarity is verified locally: &quot;zorder_compare(query_digest, stored_digest)&quot; must be &gt;= &quot;sim_threshold&quot; for the rule to fire.</p>
