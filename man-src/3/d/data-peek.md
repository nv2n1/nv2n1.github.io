---
title: "Data::Peek(3)"
name: "data-peek"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-peek/"
description: "Data::Peek – A collection of low-level debug facilities"
---

<p>Data::Peek – A collection of low-level debug facilities</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Peek;
 print DDumper \%hash;    # Same syntax as Data::Dumper
 DTidy { ref =&gt; $ref };
 print DPeek \$var;
 my ($pv, $iv, $nv, $rv, $magic) = DDual ($var [, 1]);
 print DPeek for DDual ($!, 1);
 print DDisplay ("ab\nc\x{20ac}\rdef\n");
 print DHexDump ("ab\nc\x{20ac}\rdef\n");
 my $dump = DDump $var;
 my %hash = DDump \@list;
 DDump \%hash;
 my %hash = DDump (\%hash, 5);  # dig 5 levels deep
 my $dump;
 open my $fh, "&gt;", \$dump;
 DDump_IO ($fh, \%hash, 6);
 close $fh;
 print $dump;
 # Imports
 use Data::Peek qw( :tidy VNR DGrow triplevar );
 my $x = ""; DGrow ($x, 10000);
 my $tv = triplevar ("\N{GREEK SMALL LETTER PI}", 3, "3.1415");
 DDsort ("R");
 DDumper [ $x ]; # use of :tidy makes DDumper behave like DTidy</code></pre><h2>DESCRIPTION</h2>
<p>Data::Peek started off as &quot;DDumper&quot; being a wrapper module over Data::Dumper, but grew out to be a set of low-level data introspection utilities that no other module provided yet, using the lowest level of the perl internals API as possible.</p> <h3>DDumper ($var, ...)</h3>
<p>Not liking the default output of Data::Dumper, and always feeling the need to set &quot;$Data::Dumper::Sortkeys = 1;&quot;, and not liking any of the default layouts, this function is just a wrapper around Data::Dumper::Dumper with everything set as I like it.</p>

<pre>    $Data::Dumper::Sortkeys = 1;
    $Data::Dumper::Indent   = 1;
</pre>
<p>If &quot;Data::Peek&quot; is &quot;use&quot;d with import argument &quot;:tidy&quot;, the result is formatted according to Perl::Tidy, see DTidy below, otherwise the result is further beautified to meet my needs:</p>

<pre>  * quotation of hash keys has been removed (with the disadvantage
    that the output might not be parseable again).
  * arrows for hashes are aligned at 16 (longer keys don't align)
  * closing braces and brackets are now correctly aligned
</pre>
<p>In void context, &quot;DDumper&quot; &quot;warn&quot;'s.</p>
<p>Example</p>

<pre>  $ perl -MDP \
    -e'DDumper { ape =&gt; 1, foo =&gt; &quot;egg&quot;, bar =&gt; [ 2, &quot;baz&quot;, undef ]};'
  {   ape              =&gt; 1,
      bar              =&gt; [
          2,
          'baz',
          undef
          ],
      foo              =&gt; 'egg'
      };
</pre> <h3>DTidy ($var, ...)</h3>
<p>&quot;DTidy&quot; is an alternative to &quot;DDumper&quot;, where the output of &quot;DDumper&quot; is formatted using &quot;Perl::Tidy&quot; (if available) according to your &quot;.perltidyrc&quot; instead of the default behavior, maybe somewhat like (YMMV):</p>

<pre>  $ perl -MDP=:tidy \
    -we'DDumper { ape =&gt; 1, foo =&gt; &quot;egg&quot;, bar =&gt; [ 2, &quot;baz&quot;, undef ]};'
  {   'ape' =&gt; 1,
      'bar' =&gt; [2, 'baz', undef],
      'foo' =&gt; 'egg'
      }
</pre>
<p>If &quot;Data::Peek&quot; is &quot;use&quot;d with import argument &quot;:tidy&quot;, this is the default output method for &quot;DDumper&quot;.</p>
<p>If Perl::Tidy is not available, &quot;DTidy&quot; will fallback to &quot;DDumper&quot;.</p>
<p>This idea was shamelessly copied from John McNamara's Data::Dumper::Perltidy.</p> <h3>DDsort ( 0 | 1 | R | N | NR | V | VR | VN | VNR )</h3>
<p>Set the hash sort algorithm for DDumper. The default is to sort by key value.</p>

<pre>  0   - Do not sort
  1   - Sort by key
  R   - Reverse sort by key
  N   - Sort by key numerical
  NR  - Sort by key numerical descending
  V   - Sort by value
  VR  - Reverse sort by value
  VN  - Sort by value numerical
  VNR - Reverse sort by value numerical
</pre>
<p>These can also be passed to import:</p>

<pre>  $ perl -MDP=VNR \
    -we'DDumper { foo =&gt; 1, bar =&gt; 2, zap =&gt; 3, gum =&gt; 13 }'
  {   gum              =&gt; 13,
      zap              =&gt; 3,
      bar              =&gt; 2,
      foo              =&gt; 1
      };
  $ perl -MDP=V \
    -we'DDumper { foo =&gt; 1, bar =&gt; 2, zap =&gt; 3, gum =&gt; 13 }'
  {   foo              =&gt; 1,
      gum              =&gt; 13,
      bar              =&gt; 2,
      zap              =&gt; 3
      };
</pre> <h3>DPeek</h3> <h3>DPeek ($var)</h3>
<p>Playing with &quot;sv_dump&quot;, I found &quot;Perl_sv_peek&quot;, and it might be very useful for simple checks. If $var is omitted, uses $_.</p>
<p>Example</p>

<pre>  print DPeek &quot;abc\x{0a}de\x{20ac}fg&quot;;
  PV(&quot;abc\nde\342\202\254fg&quot;\0) [UTF8 &quot;abc\nde\x{20ac}fg&quot;]
</pre>
<p>In void context, &quot;DPeek&quot; prints to &quot;STDERR&quot; plus a newline.</p> <h3>DDisplay</h3> <h3>DDisplay ($var)</h3>
<p>Show the PV content of a scalar the way perl debugging would have done. UTF-8 detection is on, so this is effectively the same as returning the first part the &quot;DPeek&quot; returns for non-UTF8 PV's or the second part for UTF-8 PV's. &quot;DDisplay&quot; returns the empty string for scalars that no have a valid PV.</p>
<p>Example</p>

<pre>  print DDisplay &quot;abc\x{0a}de\x{20ac}fg&quot;;
  &quot;abc\nde\x{20ac}fg&quot;
</pre>
<p>In void context, &quot;DDisplay&quot; uses &quot;warn&quot; to display the result.</p> <h3>DHexDump</h3> <h3>DHexDump ($var)</h3> <h3>DHexDump ($var, $length)</h3>
<p>Show the (stringified) content of a scalar as a hex-dump. If $var is omitted, $_ is dumped. Returns &quot;undef&quot; or an empty list if $var (or $_) is undefined. If $length is given and is lower than the length of the stringified $var, only &lt;$length&gt; bytes are dumped.</p>
<p>In void context, the dump is done to STDERR. In scalar context, the complete dump is returned as a single string. In list context, the dump is returned as lines.</p>
<p>Example</p>

<pre>  print DHexDump &quot;abc\x{0a}de\x{20ac}fg&quot;;
  0000  61 62 63 0a 64 65 e2 82  ac 66 67                 abc.de...fg
</pre> <h3>my ($pv, $iv, $nv, $rv, $hm) = DDual ($var [, $getmagic])</h3>
<p>DDual will return the basic elements in a variable, guaranteeing that no conversion takes place. This is very useful for dual-var variables, or when checking is a variable has defined entries for a certain type of scalar. For each String (PV), Integer (IV), Double (NV), and Reference (RV), the current value of $var is returned or undef if it is not set (yet). The 5th element is an indicator if $var has magic, which is <b>not</b> invoked in the returned values, unless explicitly asked for with a true optional second argument.</p>
<p>Example</p>

<pre>  print DPeek for DDual ($!, 1);
</pre>
<p>In void context, DDual does the equivalent of</p>

<pre>  { my @d = DDual ($!, 1);
    print STDERR
      DPeek ($!), &quot;\n&quot;,
      &quot;  PV: &quot;, DPeek ($d[0]), &quot;\n&quot;,
      &quot;  IV: &quot;, DPeek ($d[1]), &quot;\n&quot;,
      &quot;  NV: &quot;, DPeek ($d[2]), &quot;\n&quot;,
      &quot;  RV: &quot;, DPeek ($d[3]), &quot;\n&quot;;
    }
</pre> <h3>my $len = DGrow ($pv, $size)</h3>
<p>Fastest way to preallocate space for a PV scalar. Returns the allocated length. If $size is smaller than the already allocated space, it will not shrink.</p>

<pre> cmpthese (-2, {
     pack =&gt; q{my $x = &quot;&quot;; $x = pack &quot;x20000&quot;; $x = &quot;&quot;;},
     op_x =&gt; q{my $x = &quot;&quot;; $x = &quot;x&quot;  x 20000;  $x = &quot;&quot;;},
     grow =&gt; q{my $x = &quot;&quot;; DGrow ($x,  20000); $x = &quot;&quot;;},
     });
           Rate  op_x  pack  grow      5.8.9    5.10.1    5.12.4    5.14.2
 op_x   62127/s    --  -59%  -96%   118606/s  119730/s  352255/s  362605/s
 pack  152046/s  145%    --  -91%   380075/s  355666/s  347247/s  387349/s
 grow 1622943/s 2512%  967%    --  2818380/s 2918783/s 2672340/s 2886787/s
</pre> <h3>my $tp = triplevar ($pv, $iv, $nv)</h3>
<p>When making &quot;DDual&quot; I wondered if it were possible to create triple-val scalar variables. Scalar::Util already gives us &quot;dualvar&quot;, that creates you a scalar with different numeric and string values that return different values in different context. Not that &quot;triplevar&quot; would be very useful, compared to &quot;dualvar&quot;, but at least this shows that it is possible.</p>
<p>&quot;triplevar&quot; is not exported by default.</p>
<p>Example:</p>

<pre>  DDual Data::Peek::triplevar (&quot;\N{GREEK SMALL LETTER PI}&quot;, 3, 3.1415);
  PVNV(&quot;\317\200&quot;\0) [UTF8 &quot;\x{3c0}&quot;]
    PV: PV(&quot;\317\200&quot;\0) [UTF8 &quot;\x{3c0}&quot;]
    IV: IV(3)
    NV: NV(3.1415)
    RV: SV_UNDEF
</pre> <h3>DDump ([$var [, $dig_level]])</h3>
<p>A very useful module when debugging is &quot;Devel::Peek&quot;, but is has one big disadvantage: it only prints to STDERR, which is not very handy when your code wants to inspect variables at a low level.</p>
<p>Perl itself has &quot;sv_dump&quot;, which does something similar, but still prints to STDERR, and only one level deep.</p>
<p>&quot;DDump&quot; is an attempt to make the innards available to the script level with a reasonable level of compatibility. &quot;DDump&quot; is context sensitive.</p>
<p>In void context, it behaves exactly like &quot;Perl_sv_dump&quot;.</p>
<p>In scalar context, it returns what &quot;Perl_sv_dump&quot; would have printed.</p>
<p>The default for the first argument is $_.</p>
<p>In list context, it returns a hash of the variable's properties. In this mode you can pass an optional second argument that determines the depth of digging.</p>
<p>Example</p>

<pre>  print scalar DDump &quot;abc\x{0a}de\x{20ac}fg&quot;
  SV = PV(0x723250) at 0x8432b0
    REFCNT = 1
    FLAGS = (PADBUSY,PADMY,POK,pPOK,UTF8)
    PV = 0x731ac0 &quot;abc\nde\342\202\254fg&quot;\0 [UTF8 &quot;abc\nde\x{20ac}fg&quot;]
    CUR = 11
    LEN = 16
  my %h = DDump &quot;abc\x{0a}de\x{20ac}fg&quot;;
  print DDumper \%h;
  {   CUR              =&gt; '11',
      FLAGS            =&gt; {
          PADBUSY          =&gt; 1,
          PADMY            =&gt; 1,
          POK              =&gt; 1,
          UTF8             =&gt; 1,
          pPOK             =&gt; 1
          },
      LEN              =&gt; '16',
      PV               =&gt; '0x731ac0 &quot;abc\\nde\\342\\202\\254fg&quot;\\0 [UTF8 &quot;abc\\nde\\x{20ac}fg&quot;]',
      REFCNT           =&gt; '1',
      sv               =&gt; 'PV(0x723250) at 0x8432c0'
      };
  my %h = DDump {
      ape =&gt; 1,
      foo =&gt; &quot;egg&quot;,
      bar =&gt; [ 2, &quot;baz&quot;, undef ],
      }, 1;
  print DDumper \%h;
  {   FLAGS            =&gt; {
          PADBUSY          =&gt; 1,
          PADMY            =&gt; 1,
          ROK              =&gt; 1
          },
      REFCNT           =&gt; '1',
      RV               =&gt; {
          PVIV(&quot;ape&quot;)      =&gt; {
              FLAGS            =&gt; {
                  IOK              =&gt; 1,
                  PADBUSY          =&gt; 1,
                  PADMY            =&gt; 1,
                  pIOK             =&gt; 1
                  },
              IV               =&gt; '1',
              REFCNT           =&gt; '1',
              sv               =&gt; 'IV(0x747020) at 0x843a10'
              },
          PVIV(&quot;bar&quot;)      =&gt; {
              CUR              =&gt; '0',
              FLAGS            =&gt; {
                  PADBUSY          =&gt; 1,
                  PADMY            =&gt; 1,
                  ROK              =&gt; 1
                  },
              IV               =&gt; '1',
              LEN              =&gt; '0',
              PV               =&gt; '0x720210 &quot;&quot;',
              REFCNT           =&gt; '1',
              RV               =&gt; '0x720210',
              sv               =&gt; 'PVIV(0x7223e0) at 0x843a10'
              },
          PVIV(&quot;foo&quot;)      =&gt; {
              CUR              =&gt; '3',
              FLAGS            =&gt; {
                  PADBUSY          =&gt; 1,
                  PADMY            =&gt; 1,
                  POK              =&gt; 1,
                  pPOK             =&gt; 1
                  },
              IV               =&gt; '1',
              LEN              =&gt; '8',
              PV               =&gt; '0x7496c0 &quot;egg&quot;\\0',
              REFCNT           =&gt; '1',
              sv               =&gt; 'PVIV(0x7223e0) at 0x843a10'
              }
          },
      sv               =&gt; 'RV(0x79d058) at 0x843310'
      };
</pre> <h3>DDump_IO ($io, $var [, $dig_level])</h3>
<p>A wrapper function around perl's internal &quot;Perl_do_sv_dump&quot;, which makes &quot;Devel::Peek&quot; completely superfluous.</p>
<p>Example</p>

<pre>  my $dump;
  open my $eh, &quot;&gt;&quot;, \$dump;
  DDump_IO ($eh, { 3 =&gt; 4, ape =&gt; [5..8]}, 6);
  close $eh;
  print $dump;
  SV = RV(0x79d9e0) at 0x843f00
    REFCNT = 1
    FLAGS = (TEMP,ROK)
    RV = 0x741090
      SV = PVHV(0x79c948) at 0x741090
        REFCNT = 1
        FLAGS = (SHAREKEYS)
        IV = 2
        NV = 0
        ARRAY = 0x748ff0  (0:7, 2:1)
        hash quality = 62.5%
        KEYS = 2
        FILL = 1
        MAX = 7
        RITER = -1
        EITER = 0x0
          Elt &quot;ape&quot; HASH = 0x97623e03
          SV = RV(0x79d9d8) at 0x8440e0
            REFCNT = 1
            FLAGS = (ROK)
            RV = 0x741470
              SV = PVAV(0x7264b0) at 0x741470
                REFCNT = 2
                FLAGS = ()
                IV = 0
                NV = 0
                ARRAY = 0x822f70
                FILL = 3
                MAX = 3
                ARYLEN = 0x0
                FLAGS = (REAL)
                  Elt No. 0
                  SV = IV(0x7467c8) at 0x7c1aa0
                    REFCNT = 1
                    FLAGS = (IOK,pIOK)
                    IV = 5
                  Elt No. 1
                  SV = IV(0x7467b0) at 0x8440f0
                    REFCNT = 1
                    FLAGS = (IOK,pIOK)
                    IV = 6
                  Elt No. 2
                  SV = IV(0x746810) at 0x75be00
                    REFCNT = 1
                    FLAGS = (IOK,pIOK)
                    IV = 7
                  Elt No. 3
                  SV = IV(0x746d38) at 0x7799d0
                    REFCNT = 1
                    FLAGS = (IOK,pIOK)
                    IV = 8
          Elt &quot;3&quot; HASH = 0xa400c7f3
          SV = IV(0x746fd0) at 0x7200e0
            REFCNT = 1
            FLAGS = (IOK,pIOK)
            IV = 4
</pre> <h2>INTERNALS</h2>
<p>&quot;DDump&quot; uses an XS wrapper around &quot;Perl_sv_dump&quot; where the STDERR is temporarily caught to a pipe. The internal XS helper functions are not meant for user space</p> <h3>DDump_XS (SV *sv)</h3>
<p>Base interface to internals for &quot;DDump&quot;.</p> <h2>BUGS</h2>
<p>Windows and AIX might be using a build where not all symbols that were supposed to be exported in the public API are not. &quot;Perl_pv_peek&quot; is one of them.</p>
<p>Not all types of references are supported.</p>
<p>No idea how far back this goes in perl support, but Devel::PPPort has proven to be a big help.</p> <h2>SEE ALSO</h2>
<p>Devel::Peek, Data::Dumper, Data::Dump, Devel::Dumpvar, Data::Dump::Streamer, Data::Dumper::Perltidy, Perl::Tidy.</p> <h2>AUTHOR</h2>
<p>H.Merijn Brand &lt;hmbrand@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2026 H.Merijn Brand</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
