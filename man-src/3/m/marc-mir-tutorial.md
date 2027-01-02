---
title: "MARC::MIR::Tutorial(3)"
name: "marc-mir-tutorial"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-mir-tutorial/"
description: "MARC::MIR::Tutorial – Tutorial for MARC::MIR DSL"
---

<p>MARC::MIR::Tutorial – Tutorial for MARC::MIR DSL</p> <h3>the DSL</h3>
<p>to make things more readable and less error prone, we also add a DSL. Every keywords of this DSL works the same way. FIXME : explain.</p>
<p>also, iso2709_records_of is an helper that stream the records of an ISO2709 formatted file.</p> <h3>some examples</h3>
<p>the perfect boilerplate</p>

<pre>    use autodie;
    use Modern::Perl;
    use Perlude;
    use MARC::MIR;
</pre>
<p>print all the ids of the records (assuming the id is in 001, the common case)</p>

<pre>    now    { say record_id from_iso2709 } iso2709_records_of &quot;biblio.marc&quot;;
</pre>
<p>or</p>

<pre>    marawk { say $ID } &quot;biblio.marc&quot;;
</pre>
<p>remove every 9.. fields</p>

<pre>    now {
        $_ = from_iso2709;
        with_fields { @$_ = grep { (tag) !~ /^9/ } @$_ };
        print to_iso2709;
    } iso2709_records_of &quot;biblio.marc&quot;;
</pre>
<p>every 856$q must be jpeg</p>

<pre>    now {
        $_ = from_iso2709;
        map_fields {
            tag eq '856' and map_subfields {
                (tag) eq 'z' and with_value { $_ = 'jpeg' }
            }
        }
        with_fields { @$_ = grep_fields { (tag) !~ /^9/ } @$_ };
    } iso2709_records_of &quot;biblio.marc&quot;;
</pre>
<p>or</p>

<pre>    marawk { map_values { $_ = 'jpeg' } [qw&lt; 856 z &gt;] } &quot;biblio.marc&quot;
</pre>
<p>collect every 856$z by id</p>

<pre>    use Modern::Perl;
    use YAML;
    use MARC::MIR;
    my %seen;
    marawk {
        map_values { push @{ $seen{$ID} }, $_ } [qw&lt; 856 z &gt;]
    } &quot;data/*.RAW&quot;;
    say YAML::Dump \%seen;
</pre> <h3>marawk</h3>
<p># TODO:</p>
