---
title: "Catmandu::Validator::Mock(3)"
name: "catmandu-validator-mock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-validator-mock/"
description: "Catmandu::Validator::Mock – Validate items based on a flag"
---

<p>Catmandu::Validator::Mock – Validate items based on a flag</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Validator::Mock;
    my $validator = Catmandu::Validator::Mock-&gt;new(
        message  =&gt; 'item is invalid',
        reject   =&gt; 1,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Validator can be used for testing as it does not actually look at the data to validate. Instead it rejects items if &quot;reject&quot; is set to a true value.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>message</dt> 
<dd>Error message to return for rejected items.</dd> 
<dt>reject</dt> 
<dd>The validator marks all items as invalid as long as this flag is true. Default is false.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See Catmandu::Validator for inherited methods, common configuration options, and usage.</p>
