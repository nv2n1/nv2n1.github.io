---
title: "Catmandu::Importer::AlephX(3)"
name: "catmandu-importer-alephx"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-alephx/"
description: "Catmandu::Importer::AlephX – Package that imports metadata records from the AlephX service"
---

<p>Catmandu::Importer::AlephX – Package that imports metadata records from the AlephX service</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Importer::AlephX;
    my $importer = Catmandu::Importer::AlephX-&gt;new(
                        url =&gt; 'http://ram19:8995/X' ,
                        query =&gt; 'WRD=(art)' ,
                        base =&gt; 'usm01' ,
                        );
    my $n = $importer-&gt;each(sub {
        my $r = $_[0];
        # ...
        say Dumper($r-&gt;{record});
        say Dumper($r-&gt;{items});
    });</code></pre><h2>METHODS</h2> <h3>new(url =&gt; '...' , base =&gt; '...' , query =&gt; '...')</h3>
<p>Create a new AlephX importer. Required parameters are the url baseUrl of the AlephX service, an Aleph 'base' catalog name and a 'query'.</p>
<p><i>common parameters</i></p>

<pre>    url             base url of alephx service (e.g. &quot;http://ram19:8995/X&quot;)
    include_items   0|1. When set to '1', the items of every bibliographical record  are retrieved
</pre>
<p><i>alephx parameters</i></p>

<pre>    base    name of catalog in Aleph where you want to search
    query   the query of course
</pre>
<p><i>output</i></p>

<pre>  {
    record =&gt; [
      [
        'FMT',
        '',
        '',
        '_',
        'MX'
      ],
      [
        'LDR',
        '',
        '',
        '_',
        '01236npca^22001937|^4500'
      ]
      ..
    ],
    items =&gt; [
      {
        'sub-library' =&gt; 'WID',
        'chronological-k' =&gt; '',
        'chronological-i' =&gt; '',
        'library' =&gt; 'USM50',
        'collection' =&gt; 'HD',
        'call-no-1' =&gt; '$$2ZHCL$$hH 810.80.20',
        'chronological-j' =&gt; '',
        'requested' =&gt; 'N',
        'expected' =&gt; 'N',
        'barcode' =&gt; 'HWM4M4',
        'description' =&gt; '',
        'note' =&gt; '',
        'item-status' =&gt; '01',
        'rec-key' =&gt; '000048762000010',
        'enumeration-a' =&gt; '',
        'call-no-2' =&gt; '',
        'enumeration-b' =&gt; '',
        'enumeration-c' =&gt; '',
        'on-hold' =&gt; 'N'
      }
    ]
  }
</pre> <h3>count</h3> <h3>each(&amp;callback)</h3> <h3>...</h3>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited. The Catmandu::Importer::AlephX methods are not idempotent: Twitter feeds can only be read once.</p> <h2>AUTHOR</h2>
<p>Patrick Hochstenbach &quot;patrick dot hochstenbach at ugent dot be&quot;</p> <h2>SEE ALSO</h2>
<p>Catmandu::Iterable</p>
