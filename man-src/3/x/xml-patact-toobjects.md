---
title: "XML::PatAct::ToObjects(3)"
name: "xml-patact-toobjects"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-patact-toobjects/"
description: "XML::PatAct::ToObjects – An action module for creating Perl objects"
---

<p>XML::PatAct::ToObjects – An action module for creating Perl objects</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::PatAct::ToObjects;
 my $patterns = [ PATTERN =&gt; [ OPTIONS ],
                  PATTERN =&gt; "PERL-CODE",
                  ... ];
 my $matcher = XML::PatAct::ToObjects-&gt;new( Patterns =&gt; $patterns,
                                            Matcher =&gt; $matcher,
                                            CopyId =&gt; 1,
                                            CopyAttributes =&gt; 1 );</code></pre><h2>DESCRIPTION</h2>
<p>XML::PatAct::ToObjects is a PerlSAX handler for applying pattern-action lists to XML parses or trees. XML::PatAct::ToObjects creates Perl objects of the types and contents of the action items you define.</p>
<p>New XML::PatAct::ToObject instances are creating by calling `<b>new()</b>'. Parameters can be passed as a list of key, value pairs or a hash. `<b>new()</b>' requires the Patterns and Matcher parameters, the rest are optional:</p>
<dl> 
<dt>Patterns</dt> 
<dd>The pattern-action list to apply.</dd> 
<dt>Matcher</dt> 
<dd>An instance of the pattern or query matching module.</dd> 
<dt>CopyId</dt> 
<dd>Causes the `ID' attribute, if any, in a source XML element to be copied to an `ID' attribute in newly created objects. Note that IDs may be lost of no pattern matches that element or an object is not created (&quot;-make&quot;) for that element.</dd> 
<dt>CopyAttributes</dt> 
<dd>Causes all attributes of the element to be copied to the newly created objects.</dd>
</dl>
<p>Each action can either be a list of options defined below or a string containing a fragment of Perl code. If the action is a string of Perl code then simple then some simple substitutions are made as described further below.</p>
<p>Options that can be used in an action item containing an option-list:</p>
<dl> 
<dt><b>-holder</b></dt> 
<dd>Ignore this element, but continue processing it's children (compare to <b>-ignore</b>). &quot;-pcdata&quot; may be used with this option.</dd> 
<dt><b>-ignore</b></dt> 
<dd>Ignore (discard) this element and it's children (compare to <b>-holder</b>).</dd> 
<dt><b>-pcdata</b></dt> 
<dd>Character data in this element should be copied to the &quot;Contents&quot; field.</dd> 
<dt><b>-make</b> <i>PACKAGE</i></dt> 
<dd>Create an object blessed into <i>PACKAGE</i>, and continue processing this element and it's children. <i>PACKAGE</i> may be the type `&quot;HASH&quot;' to simply create an anonyous hash.</dd> 
<dt><b>-args</b> <i>ARGUMENTS</i></dt> 
<dd>Use <i>ARGUMENTS</i> in creating the object specified by <b>-make</b>. This is commonly used to copy element attributes into fields in the newly created object. For example:  <pre>  -make =&gt; 'HASH', -args =&gt; 'URL =&gt; %{href}'
    </pre> <p>would copy the `&quot;href&quot;' attribute in an element to the `&quot;URL&quot;' field of the newly created hash.</p> </dd> 
<dt><b>-field</b> <i>FIELD</i></dt> 
<dd>Store this element, object, or children of this element in the parent object's field named by <i>FIELD</i>.</dd> 
<dt><b>-push-field</b> <i>FIELD</i></dt> 
<dd>Similar to <b>-field</b>, except that <i>FIELD</i> is an array and the contents are pushed onto that array.</dd> 
<dt><b>-value</b> <i>VALUE</i></dt> 
<dd>Use <i>VALUE</i> as a literal value to store in <i>FIELD</i>, otherwise ignoring this element and it's children. Only valid with <b>-field</b> or <b>-push-field</b>. `&quot;%{<i>ATTRIBUTE</i>}&quot;' notation can be used to substitute the value of an attribute into the literal value.</dd> 
<dt><b>-as-string</b></dt> 
<dd>Convert the contents of this element to a string (as in &quot;XML::Grove::AsString&quot;) and store in <i>FIELD</i>. Only valid with <b>-field</b> or <b>-push-field</b>.</dd> 
<dt><b>-grove</b></dt> 
<dd>Copy this element to <i>FIELD</i> without further processing. The element can then be processed later as the Perl objects are manipulated. Only valid with <b>-field</b> or <b>-push-field</b>. If ToObjects is used with PerlSAX, this will use XML::Grove::Builder to build the grove element.</dd> 
<dt><b>-grove-contents</b></dt> 
<dd>Used with <b>-make</b>, <b>-grove-contents</b> creates an object but then takes all of the content of that element and stores it in Contents.</dd>
</dl>
<p>If an action item is a string, that string is treated as a fragment of Perl code. The following simple substitutions are performed on the fragment to provide easy access to the information being converted:</p>
<dl> 
<dt><b></b><b>@ELEM</b><b>@</b></dt> 
<dd>The object that caused this action to be called. If ToObjects is used with PerlSAX this will be a hash with the element name and attributes, with XML::Grove this will be the element object, with Data::Grove it will be the matching object, and with XML::DOM it will be an XML::DOM::Element.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The example pattern-action list below will convert the following XML representing a Database schema:</p>

<pre>    &lt;schema&gt;
      &lt;table&gt;
        &lt;name&gt;MyTable&lt;/name&gt;
        &lt;summary&gt;A short summary&lt;/summary&gt;
        &lt;description&gt;A long description that may
          contain a subset of HTML&lt;/description&gt;
        &lt;column&gt;
          &lt;name&gt;MyColumn1&lt;/name&gt;
          &lt;summary&gt;A short summary&lt;/summary&gt;
          &lt;description&gt;A long description&lt;/description&gt;
          &lt;unique/&gt;
          &lt;non-null/&gt;
          &lt;default&gt;42&lt;/default&gt;
        &lt;/column&gt;
      &lt;/table&gt;
    &lt;/schema&gt;
</pre>
<p>into Perl objects looking like:</p>

<pre>    [
      { Name =&gt; &quot;MyTable&quot;,
        Summary =&gt; &quot;A short summary&quot;,
        Description =&gt; $grove_object,
        Columns =&gt; [
          { Name =&gt; &quot;MyColumn1&quot;,
            Summary =&gt; &quot;A short summary&quot;,
            Description =&gt; $grove_object,
            Unique =&gt; 1,
            NonNull =&gt; 1,
            Default =&gt; 42
          }
        ]
      }
    ]
</pre>
<p>Here is a Perl script and pattern-action list that will perform the conversion using the simple name matching pattern module XML::PatAct::MatchName. The script accepts a Schema XML file as an argument ($ARGV[0]) to the script. This script creates a grove as one of it's objects, so it requires the XML::Grove module.</p>

<pre>    use XML::Parser::PerlSAX;
    use XML::PatAct::MatchName;
    use XML::PatAct::ToObjects;
    my $patterns = [
      'schema'      =&gt; [ qw{ -holder                                  } ],
      'table'       =&gt; [ qw{ -make Schema::Table                      } ],
      'name'        =&gt; [ qw{ -field Name -as-string                   } ],
      'summary'     =&gt; [ qw{ -field Summary -as-string                } ],
      'description' =&gt; [ qw{ -field Description -grove                } ],
      'column'      =&gt; [ qw{ -make Schema::Column -push-field Columns } ],
      'unique'      =&gt; [ qw{ -field Unique -value 1                   } ],
      'non-null'    =&gt; [ qw{ -field NonNull -value 1                  } ],
      'default'     =&gt; [ qw{ -field Default -as-string                } ],
    ];
    my $matcher = XML::PatAct::MatchName-&gt;new( Patterns =&gt; $patterns );
    my $handler = XML::PatAct::ToObjects-&gt;new( Patterns =&gt; $patterns,
                                               Matcher =&gt; $matcher);
    my $parser = XML::Parser::PerlSAX-&gt;new( Handler =&gt; $handler );
    my $schema = $parser-&gt;parse(Source =&gt; { SystemId =&gt; $ARGV[0] } );
</pre> <h2>TODO</h2>
<ul> <li>It'd be nice if patterns could be applied even in <b>-as-string</b> and <b>-grove</b>.</li> <li>Implement Perl code actions.</li> <li><b>-as-xml</b> to write XML into the field.</li>
</ul> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Data::Grove</b>(3)</p>
<p>``Using PatAct Modules'' and ``Creating PatAct Modules'' in libxml-perl.</p>
