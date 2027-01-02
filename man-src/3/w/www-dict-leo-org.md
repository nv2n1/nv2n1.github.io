---
title: "WWW::Dict::Leo::Org(3)"
name: "www-dict-leo-org"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-dict-leo-org/"
description: "WWW::Dict::Leo::Org – Interface module to dictionary dict.leo.org"
---

<p>WWW::Dict::Leo::Org – Interface module to dictionary dict.leo.org</p> <h2>SYNOPSIS</h2>
<pre><code> use WWW::Dict::Leo::Org;
 my $leo = new WWW::Dict::Leo::Org();
 my @matches = $leo-&gt;translate($term);</code></pre><h2>DESCRIPTION</h2>
<p><b>WWW::Dict::Leo::Org</b> is a module which connects to the website <b>dict.leo.org</b> and translates the given term. It returns an array of hashes. Each hash contains a left side and a right side of the result entry.</p> <h2>OPTIONS</h2>
<p><b></b><b>new()</b><b></b> has several parameters, which can be supplied as a hash.</p>
<p>All parameters are optional.</p>
<dl> 
<dt><i>-Host</i></dt> 
<dd>The hostname of the dict website to use. For the moment only dict.leo.org is supported, which is also the default - therefore changing the hostname would not make much sense.</dd> 
<dt><i>-Port</i></dt> 
<dd>The tcp port to use for connecting, the default is 80, you shouldn't change it.</dd> 
<dt><i>-UserAgent</i></dt> 
<dd>The user-agent to send to dict.leo.org site. Currently this is the default:  <pre> Mozilla/5.0 (Windows; U; Windows NT 5.1; de; rv:1.8.1.9) Gecko/20071025 Firefox/2.0.0.9
    </pre> </dd> 
<dt><i>-Proxy</i></dt> 
<dd>Fully qualified proxy server. Specify as you would do in the well known environment variable <b>http_proxy</b>, example:  <pre> -Proxy =&gt; &quot;http://192.168.1.1:3128&quot;
    </pre> </dd> 
<dt><i>-ProxyUser</i> <i>-ProxyPass</i></dt> 
<dd>If your proxy requires authentication, use these parameters to specify the credentials.</dd> 
<dt><i>-Debug</i></dt> 
<dd>If enabled (set to 1), prints a lot of debug information to stderr, normally only required for developers or to report bugs (see below).</dd>
</dl>
<p>Parameters to control behavior of dict.leo.org:</p>
<dl> 
<dt><i>-Language</i></dt> 
<dd>Translation direction. Please note that dict.leo.org always translates either to or from german. <p>The following languages are supported: english, polish, spanish, portuguese russian and chinese.</p> <p>You can specify only the country code, or append <b>de2</b> in order to force translation to german, or preprend <b>de2</b> in order to translate to the other language.</p> <p>Valid examples:</p>  <pre> ru     to or from russian
 de2pl  to polish
 es2de  spanish to german
    </pre> <p>Valid country codes:</p>  <pre> en    english
 es    spanish
 fr    french
 ru    russian
 pt    portuguese
 pl    polish
 ch    chinese
    </pre> <p>Default: <b>en</b>.</p> </dd>
</dl> <h2>METHODS</h2> <h3>translate($term)</h3>
<p>Use this method after initialization to connect to dict.leo.org and translate the given term. It returns an array of hashes containing the actual results.</p>

<pre> use WWW::Dict::Leo::Org;
 use Data::Dumper;
 my $leo = new WWW::Dict::Leo::Org();
 my @matches = $leo-&gt;translate(&quot;test&quot;);
 print Dumper(\@matches);
</pre>
<p>which prints:</p>

<pre> $VAR1 = [
         {
          'data' =&gt; [
                     {
                      'left' =&gt; 'check',
                      'right' =&gt; 'der Test'
                     },
                     {
                      'left' =&gt; 'quiz (Amer.)',
                      'right' =&gt; 'der Test    [Schule]'
                     ],
                     'title' =&gt; 'Unmittelbare Treffer'
                   },
          {
           'data' =&gt; [
                      {
                       'left' =&gt; 'to fail a test',
                       'right' =&gt; 'einen Test nicht bestehen'
                      },
                      {
                       'left' =&gt; 'to test',
                       'right' =&gt; 'Tests macheneinen Test machen'
                      }
                     ],
           'title' =&gt; 'Verben und Verbzusammensetzungen'
          },
          'data' =&gt; [
                     {
                      'left' =&gt; 'testing  adj.',
                      'right' =&gt; 'im Test'
                     }
                    ],
          'title' =&gt; 'Wendungen und Ausdrücke'
         }
        ];
</pre>
<p>You might take a look at the <b>leo</b> script how to process this data.</p> <h3><b>maxsize()</b></h3>
<p>Returns the size of the largest returned term (left side).</p> <h3><b>lines()</b></h3>
<p>Returns the number of translation results.</p> <h3><b>form()</b></h3>
<p>Returns the submitted form uri.</p> <h2>SEE ALSO</h2>
<p>leo</p> <h2>COPYRIGHT</h2>
<p>WWW::Dict::Leo::Org - Copyright (c) 2007-2017 by Thomas v.D.</p>
<p>&lt;http://dict.leo.org/&gt; - Copyright (c) 1995-2016 LEO Dictionary Team.</p> <h2>AUTHOR</h2>
<p>Thomas v.D. &lt;tlinden@cpan.org&gt;</p> <h2>HOW TO REPORT BUGS</h2>
<p>Use rt.cpan.org to report bugs, select the queue for <b>WWW::Dict::Leo::Org</b>.</p>
<p>Please don't forget to add debugging output!</p> <h2>VERSION</h2>
<pre>  2.01
</pre>
