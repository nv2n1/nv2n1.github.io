---
title: "Parse::PlainConfig::Settings(3)"
name: "parse-plainconfig-settings"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-plainconfig-settings/"
description: "Parse::PlainConfig::Settings – Settings Class"
---

<p>Parse::PlainConfig::Settings – Settings Class</p> <h2>VERSION</h2>
<p>$Id: lib/Parse/PlainConfig/Settings.pm, 3.07 2024/01/10 13:32:06 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::PlainConfig::Settings;
    my $settings = new Parse::PlainConfig::Settings;
    $ts         = $settings-&gt;tabStop;
    $subindent  = $settings-&gt;subindentation;
    $comment    = $settings-&gt;comment;
    $delim      = $settings-&gt;delimiter;
    $ldelim     = $settings-&gt;listDelimiter;
    $hdelim     = $settings-&gt;hashDelimiter;
    $hdoc       = $settings-&gt;hereDoc;
    %propTypes  = $settings-&gt;propertyTypes;
    %propRegex  = $settings-&gt;propertyRegexes;
    %prototypes = $settings-&gt;prototypes;
    %protoRegex = $settings-&gt;prototypeRegexes;</code></pre><h2>DESCRIPTION</h2>
<p>The settings object is created and initialized automatically by Parse::PlainConfig.</p> <h2>SUBROUTINES/METHODS</h2> <h3>tabStop</h3>
<pre>    $ts         = $settings-&gt;tabStop;
</pre>
<p>Default column width for tab stops.</p> <h3>subindentation</h3>
<pre>    $subindent  = $settings-&gt;subindentation;
</pre>
<p>Default columns for indentation on line continuations.</p> <h3>comment</h3>
<pre>    $comment    = $settings-&gt;comment;
</pre>
<p>Default character sequence for comments.</p> <h3>delimiter</h3>
<pre>    $delim      = $settings-&gt;delimiter;
</pre>
<p>Default character sequence used as the delimiter between the parameter name and the parameter value.</p> <h3>listDelimiter</h3>
<pre>    $ldelim     = $settings-&gt;listDelimiter;
</pre>
<p>Default character sequence used as the delimiter between array elements.</p> <h3>hashDelimiter</h3>
<pre>    $hdelim     = $settings-&gt;hashDelimiter;
</pre>
<p>Default character sequence used as the delimiter between key/value pairs.</p> <h3>hereDoc</h3>
<pre>    $hdoc       = $settings-&gt;hereDoc;
</pre>
<p>Default character sequence used as the token marking the end of here docs.</p> <h3>propertyTypes</h3>
<pre>    %propTypes  = $settings-&gt;propertyTypes;
</pre>
<p>Hash of property names =&gt; data types.</p> <h3>propertyRegexes</h3>
<pre>    %propRegex  = $settings-&gt;propertyRegexes;
</pre>
<p>Hash of property names to regular expression to extract data from the line.</p> <h3>prototypes</h3>
<pre>    %prototypes = $settings-&gt;prototypes;
</pre>
<p>Hash of prototype names =&gt; data types.</p> <h3>prototypeRegexes</h3>
<pre>    %protoRegex = $settings-&gt;prototypeRegexes;
</pre>
<p>Hash of prototype names to regular expression to extract data from the line.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Class::EHierarchy</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Parse::PlainConfig::Constants</dd>
</dl>  <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is licensed under the same terms as Perl, itself. Please see http://dev.perl.org/licenses/ for more information.</p>
<p>(c) 2016, Arthur Corliss (corliss@digitalmages.com)</p>
