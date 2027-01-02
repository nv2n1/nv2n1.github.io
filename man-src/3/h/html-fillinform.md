---
title: "HTML::FillInForm(3)"
name: "html-fillinform"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-fillinform/"
description: "HTML::FillInForm – Populates HTML Forms with data."
---

<p>HTML::FillInForm – Populates HTML Forms with data.</p> <h2>VERSION</h2>
<p>version 2.22</p> <h2>SYNOPSIS</h2>
<p>Fill HTML form with data.</p><pre><code>  $output = HTML::FillInForm-&gt;fill( \$html,   $q );
  $output = HTML::FillInForm-&gt;fill( \@html,   [$q1,$q2] );
  $output = HTML::FillInForm-&gt;fill( \*HTML,   \%data );
  $output = HTML::FillInForm-&gt;fill( 't.html', [\%data1,%data2] );</code></pre><p>The HTML can be provided as a scalarref, arrayref, filehandle or file. The data can come from one or more hashrefs, or objects which support a param() method, like CGI.pm, Apache::Request, etc.</p><h2>DESCRIPTION</h2>
<p>This module fills in an HTML form with data from a Perl data structure, allowing you to keep the HTML and Perl separate.</p>
<p>Here are two common use cases:</p>
<p>1. A user submits an HTML form without filling out a required field. You want to redisplay the form with all the previous data in it, to make it easy for the user to see and correct the error.</p>
<p>2. You have just retrieved a record from a database and need to display it in an HTML form.</p> <h2>fill</h2>
<p>The basic syntax is seen above the Synopsis. There are a few additional options.</p> <h3>Options</h3>
<p><i>target =&gt; 'form1'</i></p>
<p>Suppose you have multiple forms in a html file and only want to fill in one.</p>

<pre>  $output = HTML::FillInForm-&gt;fill(\$html, $q, target =&gt; 'form1');
</pre>
<p>This will fill in only the form inside</p>

<pre>  &lt;FORM name=&quot;form1&quot;&gt; ... &lt;/FORM&gt;
</pre>
<p><i>fill_password =&gt; 0</i></p>
<p>Passwords are filled in by default. To disable:</p>

<pre>  fill_password =&gt; 0
</pre>
<p><i>ignore_fields =&gt; []</i></p>
<p>To disable the filling of some fields:</p>

<pre>    ignore_fields =&gt; ['prev','next']
</pre>
<p><i>disable_fields =&gt; []</i></p>
<p>To disable fields from being edited:</p>

<pre>    disable_fields =&gt; [ 'uid', 'gid' ]
</pre>
<p><i>invalid_fields =&gt; []</i></p>
<p>To mark fields as being invalid (CSS class set to &quot;invalid&quot; or whatever you set invalid_class to):</p>

<pre>    invalid_fields =&gt; [ 'uid', 'gid' ]
</pre>
<p><i>invalid_class =&gt; &quot;invalid&quot;</i></p>
<p>The CSS class which will be used to mark fields invalid. Defaults to &quot;invalid&quot;.</p>
<p><i>clear_absent_checkboxes =&gt; 0</i></p>
<p>Absent fields are not cleared or in any way changed. This is not what you want when you deal with checkboxes which are not sent by browser at all when cleared by user.</p>
<p>To remove &quot;checked&quot; attribute from checkboxes and radio buttons and attribute &quot;selected&quot; from options of select lists for which there's no data:</p>

<pre>    clear_absent_checkboxes =&gt; 1
</pre> <h3>File Upload fields</h3>
<p>File upload fields cannot be supported directly. Workarounds include asking the user to re-attach any file uploads or fancy server-side storage and referencing. You are on your own.</p> <h3>Clearing Fields</h3>
<p>Fields are cleared if you set their value to an empty string or empty arrayref but not undef:</p>

<pre>  # this will leave the form element foo untouched
  HTML::FillInForm-&gt;fill(\$html, { foo =&gt; undef });
  # this will set clear the form element foo
  HTML::FillInForm-&gt;fill(\$html, { foo =&gt; &quot;&quot; });
</pre>
<p>It has been suggested to add a option to change the behavior so that undef values will clear the form elements. Patches welcome.</p>
<p>You can also use &quot;clear_absent_checkboxes&quot; option to clear checkboxes, radio buttons and selects without corresponding keys in the data:</p>

<pre>    # this will set clear the form element foo (and all others except
    # bar)
    HTML::FillInForm-&gt;fill(\$html, { bar =&gt; 123 },
        clear_absent_checkboxes =&gt; 1);
</pre> <h2>Old syntax</h2>
<p>You probably need to read no further. The remaining docs concern the 1.x era syntax, which is still supported.</p> <h3>new</h3>
<p>Call &quot;new()&quot; to create a new FillInForm object:</p>

<pre>  $fif = HTML::FillInForm-&gt;new;
  $fif-&gt;fill(...);
</pre>
<p>In theory, there is a slight performance benefit to calling &quot;new()&quot; before &quot;fill()&quot; if you make multiple calls to &quot;fill()&quot; before you destroy the object. Benchmark before optimizing.</p> <h3>fill ( old syntax )</h3>
<p>Instead of having your HTML and data types auto-detected, you can declare them explicitly in your call to &quot;fill()&quot;:</p>
<p>HTML source options:</p>

<pre>    arrayref  =&gt; @html
    scalarref =&gt; $html
    file      =&gt; \*HTML 
    file      =&gt; 't.html'
</pre>
<p>Fill Data options:</p>

<pre>    fobject   =&gt; $data_obj  # with param() method
    fdat      =&gt; \%data
</pre>
<p>Additional methods are also available:</p>

<pre>    fill_file(\*HTML,...);
    fill_file('t.html',...);
    fill_arrayref(\@html,...);
    fill_scalarref(\$html,...);
</pre> <h2>USING AN ALTERNATE PARSER</h2>
<p>It's possible to use an alternate parser to HTML::Parser if the alternate provides a sufficiently compatible interface. For example, when a Pure Perl implementation of HTML::Parser appears, it could be used for portability. The syntax is simply to provide a &quot;parser_class&quot; to <b>new()</b>;</p>

<pre>   HTML::FillInForm-&gt;new( parser_class =&gt; 'MyAlternate::Parser' );
</pre> <h2>CALLING FROM OTHER MODULES</h2> <h3>Apache::PageKit</h3>
<p>To use HTML::FillInForm in Apache::PageKit is easy. It is automatically called for any page that includes a &lt;form&gt; tag. It can be turned on or off by using the &quot;fill_in_form&quot; configuration option.</p> <h3>Apache::ASP v2.09 and above</h3>
<p>HTML::FillInForm is now integrated with Apache::ASP. To activate, use</p>

<pre>  PerlSetVar FormFill 1
  $Response-&gt;{FormFill} = 1
</pre> <h3>HTML::Mason</h3>
<p>Using HTML::FillInForm from HTML::Mason is covered in the FAQ on the masonhq.com website at &lt;http://www.masonhq.com/?FAQ:HTTPAndHTML#h-how_can_i_populate_form_values_automatically_&gt;</p> <h2>SECURITY</h2>
<p>Note that you might want to think about caching issues if you have password fields on your page. There is a discussion of this issue at</p>
<p>http://www.perlmonks.org/index.pl?node_id=70482</p>
<p>In summary, some browsers will cache the output of CGI scripts, and you can control this by setting the Expires header. For example, use &quot;-expires&quot; in CGI.pm or set &quot;browser_cache&quot; to <i>no</i> in Config.xml file of Apache::PageKit.</p> <h2>TRANSLATION</h2>
<p>Kato Atsushi has translated these docs into Japanese, available from</p>
<p>http://perldoc.jp</p> <h2>BUGS</h2>
<p>Please submit any bug reports to tjmather@maxmind.com.</p> <h2>NOTES</h2>
<p>Requires Perl 5.005 and HTML::Parser version 3.26.</p>
<p>I wrote this module because I wanted to be able to insert CGI data into HTML forms, but without combining the HTML and Perl code. CGI.pm and Embperl allow you so insert CGI data into forms, but require that you mix HTML with Perl.</p>
<p>There is a nice review of the module available here: &lt;http://www.perlmonks.org/index.pl?node_id=274534&gt;</p> <h2>SEE ALSO</h2>
<p>HTML::Parser, Data::FormValidator, HTML::Template, Apache::PageKit</p> <h2>CREDITS</h2>
<p>Fixes, Bug Reports, Docs have been generously provided by:</p>

<pre>  Alex Kapranoff                Miika Pekkarinen
  Michael Fisher                Sam Tregar
  Tatsuhiko Miyagawa            Joseph Yanni
  Boris Zentner                 Philip Mak
  Dave Rolsky                   Jost Krieger
  Patrick Michael Kane          Gabriel Burka
  Ade Olonoh                    Bill Moseley
  Tom Lancaster                 James Tolley
  Martin H Sluka                Dan Kubb
  Mark Stosberg                 Alexander Hartmaier
  Jonathan Swartz               Paul Miller
  Trevor Schellhorn             Anthony Ettinger
  Jim Miner                     Simon P. Ditner
  Paul Lindner                  Michael Peters
  Maurice Aubrey                Trevor Schellhorn
  Andrew Creer
</pre>
<p>Thanks!</p> <h2>AUTHOR</h2>
<p>TJ Mather, tjmather@maxmind.com</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2000 by TJ Mather, tjmather@maxmind.com.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
