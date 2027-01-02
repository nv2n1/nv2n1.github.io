---
title: "JSON::Dumper::Compact(3)"
name: "json-dumper-compact"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-dumper-compact/"
description: "JSON::Dumper::Compact – JSON processing with Data::Dumper::Compact aesthetics"
---

<p>JSON::Dumper::Compact – JSON processing with Data::Dumper::Compact aesthetics</p> <h2>SYNOPSIS</h2>
<pre><code>  use JSON::Dumper::Compact 'jdc';
  
  my $json = jdc($data);</code></pre><h2>DESCRIPTION</h2>
<p>JSON::Dumper::Compact is a subclass of Data::Dumper::Compact that turns arrayrefs and hashrefs instead into JSON.</p>
<p>Deep data structures are rendered highly compactly:</p>

<pre>  [
    &quot;1556933590.65383&quot;, &quot;Fri May  3 18:33:10 2019&quot;, 26794, &quot;INFO&quot;, 3,
    [ &quot;SRV:8FB66F32&quot; ], [ [
        &quot;/opt/voice-srvc-native/bin/async-srvc-att-gateway-poller&quot;, 33,
        &quot;NERV::Voice::SRV::Native::AsyncSRVATTGatewayPoller::main&quot;,
    ] ],
    &quot;batch_nena_messages returned&quot;, &quot;OK&quot;, 6, { &quot;FILENAME&quot;: &quot;lqxw020323&quot; },
    1556933584, &quot;lqxw020323&quot;,
  ]
</pre>
<p>To ease debugging, blessed references without a &quot;TO_JSON&quot; method are rendered as an object with a single two-element arrayref value:</p>

<pre>  { &quot;__bless__&quot;: [
    &quot;The::Class&quot;,
    { &quot;the&quot;: &quot;object&quot; },
  ] }
</pre> <h2>METHODS</h2>
<p>In addition to the Data::Dumper::Compact methods, we provide:</p> <h3>encode</h3>
<pre>  JSON::Dumper::Compact-&gt;encode($data, \%opts?);
  $jdc-&gt;encode($data, \%opts?);
</pre>
<p>Operates identically to &quot;dump&quot; in Data::Dumper::Compact but named to be less confusing to code expecting a JSON object.</p> <h3>decode</h3>
<pre>  JSON::Dumper::Compact-&gt;decode($string, \%opts?);
  $jdc-&gt;decode($string, \%opts);
</pre>
<p>Runs the supplied string through an JSON::MaybeXS &quot;decode&quot; with options set to be able to reliably reparse what we can currently format - notably setting &quot;relaxed&quot; to allow for trailing commas and using &quot;filter_json_single_key_object&quot; to re-inflate blessed objects.</p>
<p>Note that using this method on untrusted data is a security risk. While &quot;encode&quot;/&quot;dump&quot; should be usable for JSON formatting, in general, &quot;decode&quot; fully rehydrates for debugging purposes and as such can e.g. cause DESTROY methods to be called unexpectedly, which can allow a malicious user to do things to your perl5 VM. Rather than using debugging specific code on untrusted data, use JSON::MaybeXS or Mojo::JSON directly (if the &quot;encode&quot; output doesn't parse correctly via other libraries, please report that as a bug)..</p>
<p>DO NOT USE THIS METHOD ON UNTRUSTED DATA IT WAS NOT DESIGNED TO BE SECURE.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2019 the &quot;AUTHOR&quot; in Data::Dumper::Compact and &quot;CONTRIBUTORS&quot; in Data::Dumper::Compact as listed in Data::Dumper::Compact.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself. See &lt;https://dev.perl.org/licenses/&gt;.</p>
