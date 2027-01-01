---
title: "YAML::PP::Schema::Tie::IxHash(3)"
name: "yaml-pp-schema-tie-ixhash"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-schema-tie-ixhash/"
description: "YAML::PP::Schema::Tie::IxHash – (Deprecated) Schema for serializing ordered hashes"
---

<p>YAML::PP::Schema::Tie::IxHash – (Deprecated) Schema for serializing ordered hashes</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::PP;
    use Tie::IxHash;
    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ + Tie::IxHash /] );
    tie(my %ordered, 'Tie::IxHash');
    %ordered = (
        U =&gt; 2,
        B =&gt; 52,
    );
    my $yaml = $yp-&gt;dump_string(\%ordered);
    # Output:
    ---
    U: 2
    B: 52</code></pre><h2>DESCRIPTION</h2>
<p>This is deprecated. See the new option &quot;preserve&quot; in YAML::PP.</p>
<p>This schema allows you to dump ordered hashes which are tied to Tie::IxHash.</p>
<p>This code is pretty new and experimental.</p>
<p>It is not yet implemented for loading yet, so for now you have to tie the hashes yourself.</p>
<p>Examples:</p>
<dl> 
<dt>order</dt> 
<dd> <pre>        # Code
        tie(my %order, 'Tie::IxHash');
        %order = (
            U =&gt; 2,
            B =&gt; 52,
            c =&gt; 64,
            19 =&gt; 84,
            Disco =&gt; 2000,
            Year =&gt; 2525,
            days_on_earth =&gt; 20_000,
        );
        \%order;
        # YAML
        ---
        U: 2
        B: 52
        c: 64
        19: 84
        Disco: 2000
        Year: 2525
        days_on_earth: 20000
    </pre> </dd> 
<dt>order_blessed</dt> 
<dd> <pre>        # Code
        tie(my %order, 'Tie::IxHash');
        %order = (
            U =&gt; 2,
            B =&gt; 52,
            c =&gt; 64,
            19 =&gt; 84,
            Disco =&gt; 2000,
            Year =&gt; 2525,
            days_on_earth =&gt; 20_000,
        );
        bless \%order, 'Order';
        # YAML
        --- !perl/hash:Order
        U: 2
        B: 52
        c: 64
        19: 84
        Disco: 2000
        Year: 2525
        days_on_earth: 20000
    </pre> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>register</dt> 
<dd>Called by YAML::PP::Schema</dd>
</dl>
