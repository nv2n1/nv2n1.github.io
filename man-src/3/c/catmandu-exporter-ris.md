---
title: "Catmandu::Exporter::RIS(3)"
name: "catmandu-exporter-ris"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-ris/"
description: "Catmandu::Exporter::RIS – a RIS exporter"
---

<p>Catmandu::Exporter::RIS – a RIS exporter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Exporter::RIS;
    my $exporter = Catmandu::Exporter::RIS-&gt;new(fix =&gt; 'myfix.txt');
    $exporter-&gt;add_many($arrayref);
    $exporter-&gt;add_many($iterator);
    $exporter-&gt;add_many(sub { });
    $exporter-&gt;add($hashref);
    $exporter-&gt;add({
     TI   =&gt; 'the Zen of CSS design',
     AU   =&gt; ['Dave Shea','Molley E. Holzschlag'],
     IS   =&gt; '0-321-30347-4'
    });
    printf "exported %d objects\n" , $exporter-&gt;count;</code></pre><h2>DESCRIPTION</h2>
<p>The RIS exporter requires as input a Perl hash (or a fix) containing RIS fields and values as a string or array reference.</p> <h2>SUPPORTED FIELDS</h2>
<pre>  TY ID T1 TI CT T2 BT T3 A1 AU A2 ED A3 Y1 PY Y2 N1 AB N2 KW RP
  JF JO JA J1 J2 VL IS CP SP EP CY PB SN AD AV M1 M2 M3 U1 U2 U3 U4 U5
  UR L1 L2 L3 L4
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Exporter</p>
