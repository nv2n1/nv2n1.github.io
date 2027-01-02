---
title: "Constant::Generate(3)"
name: "constant-generate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-constant-generate/"
description: "Constant::Generate – Common tasks for symbolic constants"
---

<p>Constant::Generate – Common tasks for symbolic constants</p> <h3>SYNOPSIS</h3>
<p>Simplest use</p>

<pre>  use Constant::Generate [ qw(CONST_FOO CONST_BAR) ];
  printf( &quot;FOO=%d, BAR=%d\n&quot;, CONST_FOO, CONST_BAR );
</pre>
<p>Bitflags:</p>

<pre>  use Constant::Generate [qw(ANNOYING STRONG LAZY)], type =&gt; 'bits';
  my $state = (ANNOYING|LAZY);
  $state &amp; STRONG == 0;
</pre>
<p>With reverse mapping:</p>

<pre>  use Constant::Generate
    [qw(CLIENT_IRSSI CLIENT_XCHAT CLIENT_PURPLE)],
    type =&gt; &quot;bits&quot;,
    mapname =&gt; &quot;client_type_to_str&quot;;
  
  my $client_type = CLIENT_IRSSI | CLIENT_PURPLE;
  
  print client_type_to_str($client_type); #prints 'CLIENT_IRSSI|CLIENT_PURPLE';
</pre>
<p>Generate reverse maps, but do not generate values. also, push to exporter</p>

<pre>  #Must define @EXPORT_OK and tags beforehand
  
  our @EXPORT_OK;
  our %EXPORT_TAGS;
  
  use Constant::Generate {
    O_RDONLY =&gt; 00,
    O_WRONLY =&gt; 01,
    O_RDWR       =&gt; 02,
    O_CREAT  =&gt; 0100
  }, tag =&gt; &quot;openflags&quot;, type =&gt; 'bits';
  
  my $oflags = O_RDWR|O_CREAT;
  print openflags_to_str($oflags); #prints 'O_RDWR|O_CREAT';
</pre>
<p>DWIM Constants</p>

<pre>  use Constant::Generate {
    RDONLY  =&gt; 00,
    WRONLY  =&gt; 01,
    RDWR    =&gt; 02,
    CREAT   =&gt; 0100
  }, prefix =&gt; 'O_', dualvar =&gt; 1;
  
  my $oflags = O_RDWR|O_CREAT;
  O_RDWR eq 'RDWR';
</pre>
<p>Export to other packages</p>

<pre>  package My::Constants
  BEGIN { $INC{'My/Constants.pm} = 1; }
  
  use base qw(Exporter);
  our (@EXPORT_OK,@EXPORT,%EXPORT_TAGS);
  
  use Constant::Generate [qw(FOO BAR BAZ)],
        tag =&gt; &quot;my_constants&quot;,
        export_ok =&gt; 1;
  
  package My::User;
  use My::Constants qw(:my_constants);
  FOO == 0 &amp;&amp; BAR == 1 &amp;&amp; BAZ == 2 &amp;&amp;
        my_constants_to_str(FOO eq 'FOO') &amp;&amp; my_constants_to_str(BAR eq 'BAR') &amp;&amp;
        my_constants_to_str(BAZ eq 'BAZ');
</pre> <h3>DESCRIPTION</h3>
<p>&quot;Constant::Generate&quot; provides useful utilities for handling, debugging, and generating opaque, 'magic-cookie' type constants as well as value-significant constants.</p>
<p>Using its simplest interface, it will generate a simple enumeration of names passed to it on import.</p>
<p>Read import options to use.</p> <h3>USAGE</h3>
<p>All options and configuration for this module are specified at import time.</p>
<p>The canonical usage of this module is</p>

<pre>  use Constant::Generate $symspec, %options;
</pre>
<p><i>Symbol Specifications</i></p>
<p>This is passed as the first argument to &quot;import&quot; and can exist as a reference to either a hash or an array. In the case of an array reference, the array will just contain symbol names whose values will be automatically assigned in order, with the first symbol being 0 and each subsequent symbol incrementing on the value of the previous. The default starting value can be modified using the &quot;start_at&quot; option (see &quot;Options&quot;).</p>
<p>If the symbol specification is a hashref, then keys are symbol names and values are the symbol values, similar to what constant uses.</p>
<p>By default, symbols are assumed to correlate to a single independent integer value, and any reverse mapping performed will only ever map a symbol value to a single symbol name.</p>
<p>For bitflags, it is possible to specify &quot;type =&gt; 'bits'&quot; in the &quot;Options&quot; which will modify the auto-generation of the constants as well as provide suitable output for reverse mapping functions.</p>
<p><i>Basic Options</i></p>
<p>The second argument to the import function is a hash of options.</p>
<p>All options may be prefixed by a dash (&quot;-option&quot;) or in their 'bare' form (&quot;option&quot;).</p>
<dl> 
<dt>&quot;type&quot;</dt> 
<dd>This specifies the type of constant used in the enumeration for the first argument as well as the generation of reverse mapping functions. Valid values are ones matching the regular expression &quot;/bit/i&quot; for bitfield values, and ones matching &quot;/int/i&quot; for simple integer values. <p>You can also specify &quot;/str/i&quot; for string constants. When the symbol specification is an array, the value for the string constants will be the strings themselves.</p> <p>If &quot;type&quot; is not specified, it defaults to integer values.</p> </dd> 
<dt>&quot;start_at&quot;</dt> 
<dd>Only valid for auto-generated numeric values. This specifies the starting value for the first constant of the enumeration. If the enumeration is a bitfield, then the value is a factor by which to left-shift 1, thus  <pre>  use Constant::Generate [qw(OPT_FOO OPT_BAR)], type =&gt; &quot;bits&quot;;
  
  OPT_FOO == 1 &lt;&lt; 0;
  OPT_BAR == 1 &lt;&lt; 1;
  #are true
    </pre> <p>and so on.</p> <p>For non-bitfield values, this is simply a counter:</p>  <pre>  use Constant::Generate [qw(CONST_FOO CONST_BAR)], start_at =&gt; 42;
  
  CONST_FOO == 42;
  CONST_BAR == 43;
    </pre> </dd> 
<dt>&quot;tag&quot;</dt> 
<dd>Specify a tag to use for the enumeration. <p>This tag is used to generate the reverse mapping function, and is also the key under which symbols will be exported via %EXPORT_TAGS.</p> </dd> 
<dt>&quot;mapname&quot;</dt> 
<dd>Specify the name of the reverse mapping function for the enumeration. If this is omitted, it will default to the form  <pre>  $tag . &quot;_to_str&quot;;
    </pre> <p>where $tag is the &quot;tag&quot; option passed. If neither are specified, then a reverse mapping function will not be generated.</p> </dd> 
<dt>&quot;export&quot;, &quot;export_ok&quot;, &quot;export_tags&quot;</dt> 
<dd>This group of options specifies the usage and modification of @EXPORT, @EXPORT_OK and %EXPORT_TAGS respectively, which are used by Exporter. <p>Values for these options should either be simple scalar booleans, or reference objects corresponding to the appropriate variables.</p> <p>If references are not used as values for these options, &quot;Constant::Generate&quot; will expect you to have defined these modules already, and otherwise die.</p> </dd> 
<dt>&quot;prefix&quot;</dt> 
<dd>Set this to a string to be prefixed to all constant names declared in the symbol specification; thus the following are equivalent:  <pre>  use Constant::Generate [qw( MY_FOO MY_BAR MY_BAZ )];
    </pre> <p>With auto-prefixing:</p>  <pre>  use Constant::Generate [qw( FOO BAR BAZ )], prefix =&gt; &quot;MY_&quot;;
    </pre> </dd> 
<dt>&quot;show_prefix&quot;</dt> 
<dd>When prefixes are specified, the default is that reverse mapping functions will display only the 'bare', user-specified name. Thus:  <pre>  use Constant::Generate [qw( FOO )], prefix =&gt; &quot;MY_&quot;, mapname =&gt; &quot;const_str&quot;;
  const_str(MY_FOO) eq 'FOO';
    </pre> <p>Setting &quot;show_prefix&quot; to a true value will display the full name.</p> </dd>
</dl>
<p><i>Dual-Var Constants</i></p>
<p>Use of dual variable constants (which return an integer or string value depending on the context) can be enabled by passing &quot;stringy_vars&quot; to &quot;Constant::Generate&quot;, or using &quot;Constant::Generate::Dualvar&quot;:</p>
<dl> 
<dt>&quot;stringy_vars&quot;</dt> 
 
<dt>&quot;dualvar&quot;</dt> 
<dd>This will apply some trickery to the values returned by the constant symbols. <p>Normally, constant symbols will return only their numeric value, and a reverse mapping function is needed to retrieve the original symbolic name.</p> <p>When &quot;dualvar&quot; is set to a true value the values returned by the constant subroutine will do the right thing in string and numeric contexts; thus:</p>  <pre>  use Constant::Generate::Dualvar [qw(FOO BAR)];
  
  FOO eq 'FOO';
  FOO == 0;
    </pre> <p>The &quot;show_prefix&quot; option controls whether the prefix is part of the stringified form.</p> <p>Do not rely too much on &quot;dualvar&quot; to magically convert any number into some meaningful string form. In particular, it will only work on scalars which are directly descended from the constant symbols. Paritcularly, this means that <b>unpack()</b>ing or receiving data from a different process will not result in these special stringy variables.</p> <p>The &quot;stringy_vars&quot; option is an alias for &quot;dualvar&quot;, which is supported for backwards compatibility.</p> </dd>
</dl>
<p><i>Listings</i></p>
<p>The following options enable constant subroutines which return lists of the symbols or their values:</p>

<pre>  use Constant::Generate [qw(
    FOO BAR BAZ
  )],
  allvalues =&gt; &quot;VALS&quot;,
  allsyms =&gt; &quot;SYMS&quot;;
  
  printf &quot;VALUES: %s\n&quot;, join(&quot;, &quot;, VALUES);
  # =&gt; 0, 1, 2 (in no particular order)
  
  printf &quot;SYMBOLS: %s\n&quot;, join(&quot;, &quot;, SYMS);
  # =&gt; FOO, BAR, BAZ (in no particular order)
</pre>
<p>Or something potentially more useful:</p>

<pre>  use Constant::Generate [qw(
    COUGH
    SNEEZE
    HICCUP
    ZOMBIES
    )],
  type =&gt; 'bits',
  allvalues =&gt; 'symptoms',
  mapname =&gt; &quot;symptom_str&quot;;
  
  my $remedies = {
    COUGH, &quot;Take some honey&quot;,
    SNEEZE, &quot;Buy some tissues&quot;,
    HICCUP, &quot;Drink some water&quot;
  };
  
  my $patient = SNEEZE | COUGH | ZOMBIES;
  
  foreach my $symptom (symptoms()) {
    next unless $patient &amp; $symptom;
    my $remedy = $remedies-&gt;{$symptom};
    if(!$remedy) {
      printf &quot;Uh-Oh, we don't have a remedy for %s. Go to a hospital!\n&quot;,
      symptom_str($symptom);
    } else {
      printf &quot;You should: %s\n&quot;, $remedy;
    }
  }
</pre>
<dl> 
<dt>&quot;allvalues&quot;</dt> 
<dd>Sometimes it is convenient to have a list of all the constants defined in the enumeration. Setting &quot;allvalues&quot; will make &quot;Constant::Generate&quot; create a like-named constant subroutine which will return a list of all the <i>values</i> created.</dd> 
<dt>&quot;allsyms&quot;</dt> 
<dd>Like &quot;allvalues&quot;, but will return a list of strings for the constants in the enumeration.</dd>
</dl>
<p><i>EXPORTING</i></p>
<p>This module also allows you to define a 'constants' module of your own, from which you can export constants to other files in your package. Figuring out the right exporter parameters is quite hairy, and the export options can natually be a bit tricky.</p>
<p>In order to successfully export symbols made by this module, you must specify either &quot;export_ok&quot; or &quot;export&quot; as hash options to &quot;import&quot;. These correspond to the like-named variables documented by Exporter.</p>
<p>Additionally, export tags can be specified only if one of the &quot;export&quot; flags is set to true (again, following the behavior of &quot;Exporter&quot;). The auto-export feature is merely one of syntactical convenience, but these three forms are effectively equivalent:</p>
<p>Nicest way:</p>

<pre>  use base qw(Exporter);
  our (@EXPORT, %EXPORT_TAGS);
  use Constant::Generate
    [qw(FOO BAR BAZ)],
    export =&gt; 1,
    tag =&gt; &quot;some_constants&quot;
  ;
</pre>
<p>A bit more explicit:</p>

<pre>  use base qw(Exporter);
  use Constant::Generate
    [qw(FOO BAR BAZ)],
      export =&gt; \our @EXPORT,
      export_tags =&gt; \our %EXPORT_TAGS,
      tag =&gt; &quot;some_constants&quot;,
      mapname =&gt; &quot;some_constants_to_str&quot;,
  ;
</pre>
<p>Or DIY:</p>

<pre>  use base qw(Exporter);
  our @EXPORT;
  my @SYMS;
  BEGIN {
    @SYMS = qw(FOO BAR BAZ);
  }
  
  use Constant::Generate \@SYMS, mapname =&gt; &quot;some_constants_to_str&quot;;
  
  push @EXPORT, @SYMS, &quot;some_constants_to_str&quot;;
  $EXPORT_TAGS{'some_constants'} = [@SYMS, &quot;some_constants_to_str&quot;];
</pre>
<p>Also note that any &quot;allvalues&quot;, &quot;allsyms&quot;, or &quot;mapname&quot; subroutines will be exported according to whatever specifications were configured for the constants themselves.</p> <h3>NOTES</h3>
<p>The &quot;dualvar&quot; or &quot;stringy_var&quot; option can be short-handed by doing the following:</p>

<pre>  use Constant::Generate::Dualvar [qw(
    FOO
    BAR
    BAZ
  )], prefix =&gt; 'MY_';
  MY_FOO eq 'FOO';
</pre>
<p>etc.</p> <h2>BUGS &amp; TODO</h2>
<p>It's somewhat ironic that a module which aims to promote the use of symbolic constants has all of its configuration options determined by hashes and strings.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/mnunberg/Constant-Generate&gt;</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Copyright (c) 2011 by M. Nunberg</p>
<p>You may use and distribute this software under the same terms and conditions as Perl itself, OR under the terms and conditions of the GNU GPL, version 2 or greater.</p>
