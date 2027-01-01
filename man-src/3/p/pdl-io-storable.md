---
title: "PDL::IO::Storable(3)"
name: "pdl-io-storable"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-io-storable/"
description: "PDL::IO::Storable – helper functions to make PDL usable with serialisation packages"
---

<p>PDL::IO::Storable – helper functions to make PDL usable with serialisation packages</p> <h2>SYNOPSIS</h2>
<pre><code>  use Storable;
  use PDL::IO::Storable;
  $hash = {
            'foo' =&gt; 42,
            'bar' =&gt; zeroes(23,45),
          };
  store $hash, 'perlhash.dat';
  use JSON::MaybeXS;
  $encoder = JSON::MaybeXS-&gt;new(allow_tags =&gt; 1);
  my $ndarray = xvals (5,2);
  my $encoded_json = $encoder-&gt;encode ($ndarray);
  my $decoded_ndarray = $encoder-&gt;decode ($encoded_json);</code></pre><h2>DESCRIPTION</h2>
<p>Serialisation packages such as &quot;Storable&quot;, &quot;Sereal&quot;, &quot;JSON::MaybeXS&quot; and &quot;CBOR::XS&quot; implement object persistence for Perl data structures that can contain arbitrary Perl objects. This module implements the relevant methods to be able to store and retrieve ndarrays via &quot;Storable&quot; as well as packages that support the Types::Serialiser protocol (currently Sereal, CBOR::XS and JSON packages).</p>
<p>Note that packages supporting the &quot;Types::Serialiser&quot; protocol need to have their respective flags enabled so that the FREEZE and THAW callbacks are used.</p>
<p>Note also that while JSON::MaybeXS is supported, if it has to fall back to JSON::PP, it will fail. JSON::XS treats the data it gets back from &quot;FREEZE&quot; as items to encode, while JSON::PP treats the list it gets as strings already encoded. They are fundamentally incompatible, so this module supports the JSON::XS option.</p>
<p>Finally, data flow is not preserved. If a data structure containing ndarrays connected by data flow is serialised then this will need to be explicitly reinstated on deserialisation.</p> <h2>FUNCTIONS</h2> <h3>store</h3>
<p>store an ndarray using Storable</p>

<pre>  $x = random 12,10;
  $x-&gt;store('myfile');
</pre> <h3>freeze</h3>
<p>freeze an ndarray using Storable</p>

<pre>  $x = random 12,10;
  $frozen = $x-&gt;freeze;
</pre> <h2>AUTHOR</h2>
<p>Copyright (C) 2013 Dima Kogan &lt;dima@secretsauce.net&gt; Copyright (C) 2002 Christian Soeller &lt;c.soeller@auckland.ac.nz&gt; All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
