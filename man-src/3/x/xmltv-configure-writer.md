---
title: "XMLTV::Configure::Writer(3)"
name: "xmltv-configure-writer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-configure-writer/"
description: "XMLTV::Configure::Writer – Configuration file writer for XMLTV grabbers"
---

<p>XMLTV::Configure::Writer – Configuration file writer for XMLTV grabbers</p> <h2>DESCRIPTION</h2>
<p>Utility class that helps grabbers write configuration descriptions.</p> <h2>SYNOPSIS</h2>
<pre><code>  use XMLTV::Configure::Writer;
  my $result;
  my $writer = new XMLTV::Writer::Configure( OUTPUT =&gt; \$result,
                                             encoding =&gt; 'iso-8859-1' );
  $writer-&gt;start( { grabber =&gt; 'tv_grab_xxx' } );
  $writer-&gt;write_string( {
    id =&gt; 'username',
    title =&gt; [ [ 'Username', 'en' ],
               [ 'Användarnamn', 'sv' ] ],
    description =&gt; [ [ 'The username for logging in to DataDirect.', 'en' ],
                     [ 'Användarnamn hos DataDirect', 'sv' ] ],
    } );
  $writer-&gt;start_selectone( {
    id =&gt; 'lineup',
    title =&gt; [ [ 'Lineup', 'en' ],
               [ 'Programpaket', 'sv' ] ],
    description =&gt; [ [ 'The lineup of channels for your region.', 'en' ],
                     [ 'Programpaket för din region', 'sv' ] ],
    } );
  $writer-&gt;write_option( {
    value=&gt;'eastcoast',
    text=&gt; =&gt; [ [ 'East Coast', 'en' ],
                [ 'Östkusten', 'sv' ] ]
  } );
  $writer-&gt;write_option( {
    value=&gt;'westcoast',
    text=&gt; =&gt; [ [ 'West Coast', 'en' ],
                [ 'Västkusten', 'sv' ] ]
  } );
  $writer-&gt;end_selectone();
  $writer-&gt;end();
  print $result;</code></pre><h2>EXPORTED FUNCTIONS</h2>
<p>None.</p> <h2>METHODS</h2>
<dl> 
<dt><b>start()</b></dt> 
<dd>Write the start of the &lt;xmltvconfiguration&gt; element. Parameter is a hashref which gives the attributes of this element.</dd> 
<dt><b>write_string()</b></dt> 
<dd>Write a &lt;string&gt; element. Parameter is a hashref with the data for the element:  <pre>  $writer-&gt;write_string( {
    id =&gt; 'username',
    title =&gt; [ [ 'Username', 'en' ],
               [ 'Användarnamn', 'sv' ] ],
    description =&gt; [ [ 'The username for logging in to DataDirect.', 'en' ],
                     [ 'Användarnamn hos DataDirect', 'sv' ] ],
    default =&gt; &quot;&quot;,
    } );
    </pre> <p>To add a constant use 'constant' key: 	If constant value is empty then revert to 'ask' procedure.</p>  <pre>  $writer-&gt;write_string( {
    id =&gt; 'version',
    title =&gt; [ [ 'Version number', 'en' ] ],
    description =&gt; [ [ 'Automatically added version number - no user input', 'en' ] ],
    constant =&gt; '123',
    } );
    </pre> </dd>
</dl>
