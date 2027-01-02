---
title: "Gedcom::WebServices(3)"
name: "gedcom-webservices"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gedcom-webservices/"
description: "Gedcom::WebServices – Basic web service routines for Gedcom.pm"
---

<p>Gedcom::WebServices – Basic web service routines for Gedcom.pm</p>
<p>Version 1.22 - 15th November 2019</p> <h2>SYNOPSIS</h2>
<pre><code> wget -qO - http://www.example.com/ws/plain/my_family/i9/name</code></pre><h2>DESCRIPTION</h2>
<p>This module provides web service access to a GEDCOM file in conjunction with mod_perl. Using it, A request for information can be made in the form of a URL specifying the GEDCOM file to be used, which information is required and the format in which the information is to be delivered. This information is then returned in the specified format.</p>
<p>There are currently three supported formats:</p>
<ul> <li>plain - no markup</li> <li>XML</li> <li>JSON</li>
</ul> <h3>URLs</h3>
<p>The format of the URLs used to access the web services are:</p>

<pre> $BASEURL/$FORMAT/$GEDCOM/$XREF/requested/information
 $BASEURL/$FORMAT/$GEDCOM?search=search_criteria
</pre>
<dl> 
<dt>BASEURL</dt> 
<dd>The base URL to access the web services.</dd> 
<dt>FORMAT</dt> 
<dd>The format in which to return the results.</dd> 
<dt>GEDCOM</dt> 
<dd>The name of the GEDCOM file to use (the extension .ged is assumed).</dd> 
<dt>XREF</dt> 
<dd>The xref of the record about which information is required. XREFs can be obtained initially from a search, and subsequently from certain queries.</dd> 
<dt>requested/information</dt> 
<dd>The information requested. This is in the same format as that taken by the get_value method.</dd> 
<dt>search_criteria</dt> 
<dd>An individual to search for. This is in the same format as that taken by the get_individual method.</dd>
</dl> <h2>EXAMPLES</h2>
<pre> $ wget -qO - 'http://pjcj.sytes.net:8585/ws/plain/royal92?search=elizabeth_ii'
 /ws/plain/royal92/I52
 $ wget -qO - http://pjcj.sytes.net:8585/ws/plain/royal92/I52
 0 @I52@ INDI
 1   NAME Elizabeth_II Alexandra Mary/Windsor/
 1   TITL Queen of England
 1   SEX F
 1   BIRT
 2     DATE 21 APR 1926
 2     PLAC 17 Bruton St.,London,W1,England
 1   FAMS @F14@
 1   FAMC @F12@
 $ wget -qO - http://pjcj.sytes.net:8585/ws/plain/royal92/I52/name
 Elizabeth_II Alexandra Mary /Windsor/
 $ wget -qO - http://pjcj.sytes.net:8585/ws/plain/royal92/I52/birth/date
 21 APR 1926
 $ wget -qO - http://pjcj.sytes.net:8585/ws/plain/royal92/I52/children
 /ws/plain/royal92/I58
 /ws/plain/royal92/I59
 /ws/plain/royal92/I60
 /ws/plain/royal92/I61
 $ wget -qO - http://pjcj.sytes.net:8585/ws/json/royal92/I52/name
 {&quot;name&quot;:&quot;Elizabeth_II Alexandra Mary /Windsor/&quot;}
 $ wget -qO - http://pjcj.sytes.net:8585/ws/xml/royal92/I52/name
 &lt;NAME&gt;Elizabeth_II Alexandra Mary /Windsor/&lt;/NAME&gt;
 $ wget -qO - http://pjcj.sytes.net:8585/ws/xml/royal92/I52
 &lt;INDI ID=&quot;I52&quot;&gt;
   &lt;NAME&gt;Elizabeth_II Alexandra Mary/Windsor/&lt;/NAME&gt;
   &lt;TITL&gt;Queen of England&lt;/TITL&gt;
   &lt;SEX&gt;F&lt;/SEX&gt;
   &lt;BIRT&gt;
     &lt;DATE&gt;21 APR 1926&lt;/DATE&gt;
     &lt;PLAC&gt;17 Bruton St.,London,W1,England&lt;/PLAC&gt;
   &lt;/BIRT&gt;
   &lt;FAMS REF=&quot;F14&quot;/&gt;
   &lt;FAMC REF=&quot;F12&quot;/&gt;
 &lt;/INDI&gt;
</pre> <h2>CONFIGURATION</h2>
<p>Add a section similar to the following to your mod_perl config:</p>

<pre> PerlWarn On
 PerlTaintCheck On
 PerlPassEnv GEDCOM_TEST
 &lt;IfDefine GEDCOM_TEST&gt;
     &lt;Perl&gt;
         $Gedcom::TEST = 1;
     &lt;/Perl&gt;
 &lt;/IfDefine&gt;
 &lt;Perl&gt;
     use Apache::Status;
     $ENV{PATH} = &quot;/bin:/usr/bin&quot;;
     delete @ENV{&quot;IFS&quot;, &quot;CDPATH&quot;, &quot;ENV&quot;, &quot;BASH_ENV&quot;};
     $Gedcom::DATA = $Gedcom::ROOT;  # location of data stored on server
     use lib &quot;$Gedcom::ROOT/blib/lib&quot;;
     use Gedcom::WebServices;
     my $handlers =
     [ qw
       (
           plain
           xml
           json
       )
     ];
     eval Gedcom::WebServices::_set_handlers($handlers);
     # use Apache::PerlSections; print STDERR Apache::PerlSections-&gt;dump;
 &lt;/Perl&gt;
 PerlTransHandler Gedcom::WebServices::_parse_uri
</pre> <h2>BUGS</h2>
<p>Very probably.</p>
<p>See the BUGS file. And the TODO file.</p> <h2>VERSION</h2>
<p>Version 1.22 - 15th November 2019</p> <h2>LICENCE</h2>
<p>Copyright 2005-2019, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: http://www.pjcj.net</p>
