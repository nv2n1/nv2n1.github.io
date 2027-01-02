---
title: "Tie::Array::CSV(3)"
name: "tie-array-csv"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-array-csv/"
description: "Tie::Array::CSV – A tied array which combines the power of Tie::File and Text::CSV"
---

<p>Tie::Array::CSV – A tied array which combines the power of Tie::File and Text::CSV</p> <h2>SYNOPSIS</h2>
<pre><code> use strict; use warnings;
 use Tie::Array::CSV;
 tie my @file, 'Tie::Array::CSV', 'filename';
 print $file[0][2];
 $file[3][5] = "Camel";</code></pre><h2>DESCRIPTION</h2>
<p>This module allows an array to be tied to a CSV file for reading and writing. The array is a standard Perl 2D array (i.e. an array of array references) which gives access to the row and column of the user's choosing. This is done using the well established modules:</p>
<dl> 
<dt>•</dt> 
<dd>Tie::File</dd>
</dl> <ul> <li>arbitrary line access</li> <li>low memory use even for large files</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Text::CSV</dd>
</dl> <ul> <li>row parsing</li> <li>row updating</li> <li>uses the speedy Text::CSV_XS if installed</li>
</ul> 
<p>This module was inspired by Tie::CSV_File which (sadly) hasn't been maintained. It also doesn't attempt to do any of the parsing (as that module did), but rather passes all of the heavy lifting to other modules.</p>
<p>Note that while the Tie::File prevents the need to read in the entire file, while in use, a parsed row IS held in memory.</p> <h2>CONSTRUCTORS</h2>
<p>Since version 0.04 both constructors allow the options that version 0.03 only offered for the &quot;new&quot; constructor. The constructors must be passed a file name, either as the first argument, or as the value to the option key &quot;file&quot;. Options may be passed as key-value pairs or as a hash reference. This yields the many ways of calling the constructors shown below, one for every taste.</p>
<p>N.B. Should a lone argument filename and a &quot;file&quot; option key both be passed to the constructor, the lone argument wins.</p> <h3>&quot;tie&quot; Constructor</h3>
<p>As with any tied array, the construction uses the &quot;tie&quot; function. Basic usage is as follows:</p>

<pre> tie my @file, 'Tie::Array::CSV', 'filename';
</pre>
<p>which would tie the lexically scoped array @file to the file &quot;filename&quot; using this module. Following the first two arguements to &quot;tie&quot;, one may optionally pass a key-value pairs or a hashref containing additional configuration or even file specification.</p>

<pre> tie my @file, 'Tie::Array::CSV', 'filename', { opt_key =&gt; val, ... };
 tie my @file, 'Tie::Array::CSV', 'filename', opt_key =&gt; val, ... ;
 tie my @file, 'Tie::Array::CSV', { file =&gt; 'filename', opt_key =&gt; val, ... };
 tie my @file, 'Tie::Array::CSV', file =&gt; 'filename', opt_key =&gt; val, ... ;
</pre>
<p>Of course, the magical Perl &quot;tie&quot; can be scary for some, for those people there is the ...</p> <h3>&quot;new&quot; Constructor</h3>
<p>[ Added in version 0.03 ]</p>

<pre> my $array = Tie::Array::CSV-&gt;new( 'filename' );
 my $array = Tie::Array::CSV-&gt;new( 'filename', { opt_key =&gt; val, ... });
 my $array = Tie::Array::CSV-&gt;new( 'filename', opt_key =&gt; val, ... );
 my $array = Tie::Array::CSV-&gt;new( file =&gt; 'filename', opt_key =&gt; val, ... );
 my $array = Tie::Array::CSV-&gt;new( { file =&gt; 'filename', opt_key =&gt; val, ... } );
</pre>
<p>It only returns a reference to the &quot;tie&quot;d array due to a limitations in how &quot;tie&quot; magic works.</p> <h3>Options</h3>
<ul> <li>&quot;file&quot; - alternative method for specifing the file to &quot;tie&quot;. This is overridden by a lone filename or handle passed as the first argument to the constructor.</li> <li>&quot;tie_file&quot; - hashref of options which are passed to the Tie::File constructor</li> <li>&quot;text_csv&quot; - either:</li>
</ul> <ul> <li>hashref of options which are passed to the Text::CSV constructor</li> <li>an object which satisfies isa('Text::CSV') (added in version 0.05)</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;sep_char&quot; - for ease of use, a &quot;sep_char&quot; option may be specified, which is passed to the Text::CSV constructor. This option overrides a corresponding entry in the &quot;text_csv&quot; pass-through hash.</dd>
</dl>
<p>Equivalent examples:</p>

<pre> tie my @file, 'Tie::Array::CSV', 'filename', { 
   tie_file =&gt; {}, 
   text_csv =&gt; { sep_char =&gt; ';' },
 };
 tie my @file, 'Tie::Array::CSV', 'filename', sep_char =&gt; ';';
</pre>
<p>Note that as of version 0.05 the functionality from the former &quot;hold_row&quot; option has been separated into its own subclass module Tie::Array::CSV::HoldRow. If deferring row operations is of interest to you, please see that module.</p> <h2>ERRORS</h2>
<p>For simplicity this module &quot;croak&quot;s on all almost all errors, which are trappable using a $SIG{__DIE__} handler. Modifing a severed row object issues a warning.</p> <h2>CAVEATS</h2>
<ul> <li>Much of the functionality of normal arrays is mimicked using Tie::Array. The interaction of this with Tie::File should be mentioned in that certain actions may be very inefficient. For example, &quot;(un)shift&quot;-ing the first row of data will probably involve Tie::Array asking Tie::File to move each row up one line, one-by-one. As a note, the intra-row &quot;(un)shift&quot; does not suffer this problem.</li> <li>At one time, some effort was been made to allow for fields which contain linebreaks. Quickly it became clear that linebreaks would change line numbers used for row access by Tie::File. Attempts to compensate for this, unfortunately, moved the module far from its stated goals, and therefore far less powerful for its intended purposes. The decision has been made (for now) not to support such files.</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Tie::CSV_File - inspiration for this module, but problematic</dd>
</dl> <h2>SOURCE REPOSITORY</h2>
<p>&lt;http://github.com/jberger/Tie-Array-CSV&gt;</p> <h2>AUTHOR</h2>
<p>Joel Berger, &lt;joel.a.berger@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Christian Walde (Mithaldu) Graham Ollis (plicease)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2013 by &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
