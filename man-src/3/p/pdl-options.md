---
title: "PDL::Options(3)"
name: "pdl-options"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-options/"
description: "PDL::Options – simplifies option passing by hash in PerlDL"
---

<p>PDL::Options – simplifies option passing by hash in PerlDL</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDL::Options;
  %hash = parse( \%defaults, \%user_options);
  use PDL::Options ();
  $opt = PDL::Options-&gt;new;
  $opt = PDL::Options-&gt;new( \%defaults );
  $opt-&gt;defaults ( \%defaults );
  $opt-&gt;synonyms ( { 'COLOR' =&gt; 'COLOUR' } );
  $hashref = $opt-&gt;defaults;
  $opt-&gt;options ( \%user_options );
  $hashref = $opt-&gt;options;
  $opt-&gt;incremental(1);
  $opt-&gt;full_options(0);</code></pre><h2>DESCRIPTION</h2>
<p>Object to simplify option passing for PerlDL subroutines. Allows you to merge a user defined options with defaults. A simplified (non-OO) interface is provided.</p> <h2>Utility functions</h2> <h3>ifhref</h3>
<pre>  parse({Ext =&gt; 'TIF', ifhref($opt)});
</pre>
<p>just return the argument if it is a hashref otherwise return an empty hashref. Useful in conjunction with parse to return just the default values if argument is not a hash ref</p> <h2>NON-OO INTERFACE</h2>
<p>A simplified non-object oriented interface is provided. These routines are exported into the callers namespace by default.</p>
<dl> 
<dt>parse( \%defaults, \%user_options)</dt> 
<dd>This will parse user options by using the defaults. The following settings are used for parsing: The options are case-sensitive, a default synonym table is consulted (see &quot;Default Synonyms&quot;), minimum-matching is turned on, and translation of values is not performed. <p>A hash (not hash reference) containing the processed options is returned.</p>  <pre>  %options = parse( { LINE =&gt; 1, COLOUR =&gt; 'red'}, { COLOR =&gt; 'blue'});
    </pre> </dd> 
<dt>iparse( \%defaults, \%user_options)</dt> 
<dd>Same as &quot;parse&quot; but matching is case insensitive</dd>
</dl> <h3>Default Synonyms</h3>
<p>The following default synonyms are available in the non-OO interface:</p>

<pre>  COLOR  =&gt; COLOUR
  COLOUR =&gt; COLOR
  CENTER =&gt; CENTRE
  CENTRE =&gt; CENTER
</pre> <h2>METHODS</h2>
<p>The following methods are available to PDL::Options objects.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd>Constructor. Creates the object. With an optional argument can also set the default options.</dd> 
<dt>extend (\%options)</dt> 
<dd>This will copy the existing options object and extend it with the requested extra options.</dd> 
<dt>defaults( \%defaults )</dt> 
<dd>Method to set or return the current defaults. The argument should be a reference to a hash. The hash reference is returned if no arguments are supplied. <p>The current values are reset whenever the defaults are changed.</p> </dd> 
<dt>add_synonym (\%synonyms)</dt> 
<dd>Method to add another synonym to an option set The argument should be a reference to a hash.</dd> 
<dt>add_translation (\%translation)</dt> 
<dd>Method to add another translation rule to an option set. The argument should be a reference to a hash.</dd> 
<dt>synonyms( \%synonyms )</dt> 
<dd>Method to set or return the current synonyms. The argument should be a reference to a hash. The hash reference is returned if no arguments are supplied. <p>This allows you to provide alternate keywords (such as allowing 'COLOR' as an option when your defaults uses 'COLOUR').</p> </dd> 
<dt>current</dt> 
<dd>Returns the current state of the options. This is returned as a hash reference (although it is not a reference to the actual hash stored in the object). If <b>full_options()</b> is true the full options hash is returned, if <b>full_options()</b> is false only the modified options are returned (as set by the last call to <b>options()</b>).</dd> 
<dt>clear_current</dt> 
<dd>This routine clears the 'state' of the &quot;PDL::Options&quot; object so that the next call to current will return an empty list</dd> 
<dt>translation</dt> 
<dd>Provide translation of options to more specific values that are recognised by the program. This allows, for example, the automatic translation of the string 'red' to '#ff0000'. <p>This method can be used to setup the dictionary and is hash reference with the following structure:</p>  <pre>    OPTIONA =&gt; {
                'string1' =&gt; decode1,
                'string2' =&gt; decode2
                },
    OPTIONB =&gt; {
                's4' =&gt; decodeb1,
               }
    etc....
    </pre> <p>Where OPTION? corresponds to the top level option name as stored in the defaults array (eg LINECOLOR) and the anonymous hashes provide the translation from string1 ('red') to decode1 ('#ff0000').</p> <p>An options string will be translated automatically during the main <b>options()</b> processing if <b>autotrans()</b> is set to true. Else translation can be initiated by the user using the <b>translate()</b> method.</p> </dd> 
<dt>incremental</dt> 
<dd>Specifies whether the user defined options will be treated as additions to the current state of the object (1) or modifications to the default values only (0). <p>Can be used to set or return this value. Default is false.</p> </dd> 
<dt>full_options</dt> 
<dd>Governs whether a complete set of options is returned (ie defaults + expanded user options), true, or if just the expanded user options are returned, false (ie the values specified by the user). <p>This can be useful when you are only interested in the changes to the options rather than knowing the full state. (For example, if defaults contains keys for COLOUR and LINESTYLE and the user supplied a key of COL, you may simply be interested in the modification to COLOUR rather than the state of LINESTYLE and COLOUR.)</p> <p>Default is true.</p> </dd> 
<dt>casesens</dt> 
<dd>Specifies whether the user defined options will be processed independent of case (0) or not (1). Default is to be case insensitive. <p>Can be used to set or return this value.</p> </dd> 
<dt>minmatch</dt> 
<dd>Specifies whether the user defined options will be minimum matched with the defaults (1) or whether the user defined options should match the default keys exactly. Defaults is true (1). <p>If a particular key matches exactly (within the constraints imposed bby case sensitivity) this key will always be taken as correct even if others are similar. For example COL would match COL and COLOUR but this implementation will always return COL in this case (note that for CO it will return both COL and COLOUR and pick one at random.</p> <p>Can be used to set or return this value.</p> </dd> 
<dt>autotrans</dt> 
<dd>Specifies whether the user defined options will be processed via the <b>translate()</b> method immediately following the main options parsing. Default is to autotranslate (1). <p>Can be used to set or return this value.</p> </dd> 
<dt>casesenstrans</dt> 
<dd>Specifies whether the keys in the options hash will be matched insensitive of case (0) during <b>translation()</b> or not (1). Default is to be case insensitive. <p>Can be used to set or return this value.</p> </dd> 
<dt>minmatchtrans</dt> 
<dd>Specifies whether the keys in the options hash will be minimum matched during <b>translation()</b>. Default is false (0). <p>If a particular key matches exactly (within the constraints imposed bby case sensitivity) this key will always be taken as correct even if others are similar. For example COL would match COL and COLOUR but this implementation will always return COL in this case (note that for CO it will return both COL and COLOUR and pick one at random.</p> <p>Can be used to set or return this value.</p> </dd> 
<dt>warnonmissing</dt> 
<dd>Turn on or off the warning message printed when an options is not in the options hash. This can be convenient when a user passes a set of options that has to be parsed by several different option objects down the line.</dd> 
<dt>debug</dt> 
<dd>Turn on or off debug messages. Default is off (0). Can be used to set or return this value.</dd> 
<dt>options</dt> 
<dd>Takes a set of user-defined options (as a reference to a hash) and merges them with the current state (or the defaults; depends on the state of <b>incremental()</b>). <p>The user-supplied keys will be compared with the defaults. Case sensitivity and minimum matching can be configured using the <b>mimatch()</b> and <b>casesens()</b> methods.</p> <p>A warning is raised if keys present in the user options are not present in the defaults unless warnonmissing is set.</p> <p>A reference to a hash containing the merged options is returned.</p>  <pre>  $merged = $opt-&gt;options( { COL =&gt; 'red', Width =&gt; 1});
    </pre> <p>The state of the object can be retrieved after this by using the <b>current()</b> method or by using the <b>options()</b> method with no arguments. If <b>full_options()</b> is true, all options are returned (options plus overrides), if <b>full_options()</b> is false then only the modified options are returned.</p> <p>Synonyms are supported if they have been configured via the <b>synonyms()</b> method.</p> </dd> 
<dt>translate</dt> 
<dd>Translate the current option values (eg those set via the <b>options()</b> method) using the provided <b>translation()</b>. <p>This method updates the current state of the object and returns the updated options hash as a reference.</p>  <pre>    $ref = $opt-&gt;translate;
    </pre> </dd>
</dl> <h2>EXAMPLE</h2>
<p>Two examples are shown. The first uses the simplified interface and the second uses the object-oriented interface.</p> <h2>Non-OO</h2>
<pre>   use PDL::Options (':Func');
   %options = parse( {
                   LINE =&gt; 1,
                   COLOUR =&gt; 'red',
                  },
                  {
                   COLOR =&gt; 'blue'
                  }
                );
</pre>
<p>This will return a hash containing</p>

<pre>    %options = (
                 LINE =&gt; 1,
                 COLOUR =&gt; 'blue'
               )
</pre> <h2>Object oriented</h2>
<p>The following example will try to show the main points:</p>

<pre>   use PDL::Options ();
   # Create new object and supply defaults
   $opt = PDL::Options-&gt;new(   { Colour =&gt; 'red',
                                LineStyle =&gt; 'dashed',
                                LineWidth =&gt; 1
                              }
                           );
   # Create synonyms
   $opt-&gt;synonyms( { Color =&gt; 'Colour' } );
   # Create translation dictionary
   $opt-&gt;translation( { Colour =&gt; {
                         'blue' =&gt; '#0000ff',
                         'red'  =&gt; '#ff0000',
                         'green'=&gt; '#00ff00'
                                },
                        LineStyle =&gt; {
                         'solid' =&gt; 1,
                         'dashed' =&gt; 2,
                         'dotted' =&gt; 3
                         }
                      }
                    );
   # Generate and parse test hash
   $options = $opt-&gt;options( { Color =&gt; 'green',
                               lines =&gt; 'solid',
                              }
                           );
</pre>
<p>When this code is run, $options will be the reference to a hash containing the following:</p>

<pre>   Colour =&gt; '#00ff00',
   LineStyle =&gt; 1,
   LineWidth =&gt; 1
</pre>
<p>If <b>full_options()</b> was set to false (0), $options would be a reference to a hash containing:</p>

<pre>   Colour =&gt; '#00ff00',
   LineStyle =&gt; 1
</pre>
<p>Minimum matching and case insensitivity can be configured for both the initial parsing and for the subsequent translating. The translation can be turned off if not desired.</p>
<p>Currently synonyms are not available for the translation although this could be added quite simply.</p> <h2>AUTHOR</h2>
<p>Copyright (C) Tim Jenness 1998 (t.jenness@jach.hawaii.edu). All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
