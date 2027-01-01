---
title: "Log::Log4perl::Config::DOMConfigurator(3)"
name: "log-log4perl-config-domconfigurator"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-config-domconfigurator/"
description: "Log::Log4perl::Config::DOMConfigurator – reads xml config files"
---

<p>Log::Log4perl::Config::DOMConfigurator – reads xml config files</p> <h2>SYNOPSIS</h2>
<pre><code>    --------------------------
    --using the log4j DTD--
    --------------------------
    &lt;?xml version="1.0" encoding="UTF-8"?&gt;
    &lt;!DOCTYPE log4j:configuration SYSTEM "log4j.dtd"&gt;
    &lt;log4j:configuration xmlns:log4j="http://jakarta.apache.org/log4j/"&gt;
    &lt;appender name="FileAppndr1" class="org.apache.log4j.FileAppender"&gt;
        &lt;layout class="Log::Log4perl::Layout::PatternLayout"&gt;
                &lt;param name="ConversionPattern"
                       value="%d %4r [%t] %-5p %c %t - %m%n"/&gt;
        &lt;/layout&gt;
        &lt;param name="File" value="t/tmp/DOMtest"/&gt;
        &lt;param name="Append" value="false"/&gt;
    &lt;/appender&gt;
    &lt;category name="a.b.c.d" additivity="false"&gt;
        &lt;level value="warn"/&gt;  &lt;!-- note lowercase! --&gt;
        &lt;appender-ref ref="FileAppndr1"/&gt;
    &lt;/category&gt;
   &lt;root&gt;
        &lt;priority value="warn"/&gt;
        &lt;appender-ref ref="FileAppndr1"/&gt;
   &lt;/root&gt;
   &lt;/log4j:configuration&gt;
   
   
   
   --------------------------
   --using the log4perl DTD--
   --------------------------
   
   &lt;?xml version="1.0" encoding="UTF-8"?&gt;
    &lt;!DOCTYPE log4perl:configuration SYSTEM "log4perl.dtd"&gt;
    &lt;log4perl:configuration xmlns:log4perl="http://log4perl.sourceforge.net/"
        threshold="debug" oneMessagePerAppender="true"&gt;
    &lt;log4perl:appender name="jabbender" class="Log::Dispatch::Jabber"&gt;
            &lt;param-nested name="login"&gt;
                   &lt;param name="hostname" value="a.jabber.server"/&gt;
                   &lt;param name="password" value="12345"/&gt;
                   &lt;param name="port"     value="5222"/&gt;
                   &lt;param name="resource" value="logger"/&gt;
                   &lt;param name="username" value="bobjones"/&gt;
            &lt;/param-nested&gt;
            &lt;param name="to" value="bob@a.jabber.server"/&gt;
            &lt;param-text name="to"&gt;
                  mary@another.jabber.server
            &lt;/param-text&gt;
            &lt;log4perl:layout class="org.apache.log4j.PatternLayout"&gt;
                &lt;param name="ConversionPattern" value = "%K xx %G %U"/&gt;
                &lt;cspec name="K"&gt;
                    sub { return sprintf "%1x", $$}
                &lt;/cspec&gt;
                &lt;cspec name="G"&gt;
                    sub {return 'thisistheGcspec'}
                &lt;/cspec&gt;
            &lt;/log4perl:layout&gt;
    &lt;/log4perl:appender&gt;
    &lt;log4perl:appender name="DBAppndr2" class="Log::Log4perl::Appender::DBI"&gt;
              &lt;param name="warp_message" value="0"/&gt;
              &lt;param name="datasource" value="DBI:CSV:f_dir=t/tmp"/&gt;
              &lt;param name="bufferSize" value="2"/&gt;
              &lt;param name="password" value="sub { $ENV{PWD} }"/&gt;
              &lt;param name="username" value="bobjones"/&gt;
              &lt;param-text name="sql"&gt;
                  INSERT INTO log4perltest
                            (loglevel, message, shortcaller, thingid,
                            category, pkg, runtime1, runtime2)
                  VALUES
                             (?,?,?,?,?,?,?,?)
              &lt;/param-text&gt;
               &lt;param-nested name="params"&gt;
                    &lt;param name="1" value="%p"/&gt;
                    &lt;param name="3" value="%5.5l"/&gt;
                    &lt;param name="5" value="%c"/&gt;
                    &lt;param name="6" value="%C"/&gt;
               &lt;/param-nested&gt;
               &lt;layout class="Log::Log4perl::Layout::NoopLayout"/&gt;
    &lt;/log4perl:appender&gt;
    &lt;category name="animal.dog"&gt;
               &lt;priority value="info"/&gt;
               &lt;appender-ref ref="jabbender"/&gt;
               &lt;appender-ref ref="DBAppndr2"/&gt;
    &lt;/category&gt;
    &lt;category name="plant"&gt;
            &lt;priority value="debug"/&gt;
            &lt;appender-ref ref="DBAppndr2"/&gt;
    &lt;/category&gt;
    &lt;PatternLayout&gt;
        &lt;cspec name="U"&gt;&lt;![CDATA[
            sub {
                return "UID $&lt; GID $(";
            }
        ]]&gt;&lt;/cspec&gt;
    &lt;/PatternLayout&gt;
    &lt;/log4perl:configuration&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements an XML config, complementing the properties-style config described elsewhere.</p> <h2>WHY</h2>
<p>&quot;Why would I want my config in XML?&quot; you ask. Well, there are a couple reasons you might want to. Maybe you have a personal preference for XML. Maybe you manage your config with other tools that have an affinity for XML, like XML-aware editors or automated config generators. Or maybe (and this is the big one) you don't like having to run your application just to check the syntax of your config file.</p>
<p>By using an XML config and referencing a DTD, you can use a namespace-aware validating parser to see if your XML config at least follows the rules set in the DTD.</p> <h2>HOW</h2>
<p>To reference a DTD, drop this in after the &lt;?xml...&gt; declaration in your config file:</p>

<pre>    &lt;!DOCTYPE log4perl:configuration SYSTEM &quot;log4perl.dtd&quot;&gt;
</pre>
<p>That tells the parser to validate your config against the DTD in &quot;log4perl.dtd&quot;, which is available in the xml/ directory of the log4perl distribution. Note that you'll also need to grab the log4j-1.2.dtd from there as well, since the it's included by log4perl.dtd.</p>
<p>Namespace-aware validating parsers are not the norm in Perl. But the Xerces project (http://xml.apache.org/xerces-c/index.html --lots of binaries available, even rpm's) does provide just such a parser that you can use like this:</p>

<pre>    StdInParse -ns -v &lt; my-log4perl-config.xml
</pre>
<p>This module itself does not use a validating parser, the obvious one XML::DOM::ValParser doesn't seem to handle namespaces.</p> <h2>WHY TWO DTDs</h2>
<p>The log4j DTD is from the log4j project, they designed it to handle their needs. log4perl has added some extensions to the original log4j functionality which needed some extensions to the log4j DTD. If you aren't using these features then you can validate your config against the log4j dtd and know that you're using unadulterated log4j config tags.</p>
<p>The features added by the log4perl dtd are:</p>
<dl> 
<dt>1 oneMessagePerAppender global setting</dt> 
<dd> <pre>    log4perl.oneMessagePerAppender=1
    </pre> </dd> 
<dt>2 globally defined user conversion specifiers</dt> 
<dd> <pre>    log4perl.PatternLayout.cspec.G=sub { return &quot;UID $&lt; GID $(&quot;; }
    </pre> </dd> 
<dt>3 appender-local custom conversion specifiers</dt> 
<dd> <pre>     log4j.appender.appndr1.layout.cspec.K = sub {return sprintf &quot;%1x&quot;, $$ }
    </pre> </dd> 
<dt>4 nested options</dt> 
<dd> <pre>     log4j.appender.jabbender          = Log::Dispatch::Jabber
     #(note how these are nested under 'login')
     log4j.appender.jabbender.login.hostname = a.jabber.server
     log4j.appender.jabbender.login.port     = 5222
     log4j.appender.jabbender.login.username = bobjones
    </pre> </dd> 
<dt>5 the log4perl-specific filters, see Log::Log4perl::Filter, lots of examples in t/044XML-Filter.t, here's a short one:</dt> 
<dd> <pre>  &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt; 
  &lt;!DOCTYPE log4perl:configuration SYSTEM &quot;log4perl.dtd&quot;&gt;
  &lt;log4perl:configuration xmlns:log4perl=&quot;http://log4perl.sourceforge.net/&quot;&gt;
   
  &lt;appender name=&quot;A1&quot; class=&quot;Log::Log4perl::Appender::TestBuffer&quot;&gt;
        &lt;layout class=&quot;Log::Log4perl::Layout::SimpleLayout&quot;/&gt;
        &lt;filter class=&quot;Log::Log4perl::Filter::Boolean&quot;&gt;
            &lt;param name=&quot;logic&quot; value=&quot;!Match3 &amp;amp;&amp;amp; (Match1 || Match2)&quot;/&gt; 
        &lt;/filter&gt;
  &lt;/appender&gt;   
  
  &lt;appender name=&quot;A2&quot; class=&quot;Log::Log4perl::Appender::TestBuffer&quot;&gt;
        &lt;layout class=&quot;Log::Log4perl::Layout::SimpleLayout&quot;/&gt;
        &lt;filter-ref id=&quot;Match1&quot;/&gt;
  &lt;/appender&gt;   
  
  &lt;log4perl:filter name=&quot;Match1&quot; value=&quot;sub { /let this through/ }&quot; /&gt;
  
  &lt;log4perl:filter name=&quot;Match2&quot;&gt;
        sub { 
            /and that, too/ 
        }
   &lt;/log4perl:filter&gt;
  
  &lt;log4perl:filter name=&quot;Match3&quot; class=&quot;Log::Log4perl::Filter::StringMatch&quot;&gt;
    &lt;param name=&quot;StringToMatch&quot; value=&quot;suppress&quot;/&gt;
    &lt;param name=&quot;AcceptOnMatch&quot; value=&quot;true&quot;/&gt;
  &lt;/log4perl:filter&gt;
  
  &lt;log4perl:filter name=&quot;MyBoolean&quot; class=&quot;Log::Log4perl::Filter::Boolean&quot;&gt;
    &lt;param name=&quot;logic&quot; value=&quot;!Match3 &amp;amp;&amp;amp; (Match1 || Match2)&quot;/&gt;
  &lt;/log4perl:filter&gt;
  
   
   &lt;root&gt;
           &lt;priority value=&quot;info&quot;/&gt;
           &lt;appender-ref ref=&quot;A1&quot;/&gt;
   &lt;/root&gt;
   
   &lt;/log4perl:configuration&gt;
    </pre> </dd>
</dl>
<p>So we needed to extend the log4j dtd to cover these additions. Now I could have just taken a 'steal this code' approach and mixed parts of the log4j dtd into a log4perl dtd, but that would be cut-n-paste programming. So I've used namespaces and</p>
<dl> 
<dt>•</dt> 
<dd>replaced three elements:</dd>
</dl> <dl> 
<dt>&lt;log4perl:configuration&gt;</dt> 
<dd>handles #1) and accepts &lt;PatternLayout&gt;</dd> 
<dt>&lt;log4perl:appender&gt;</dt> 
<dd>accepts &lt;param-nested&gt; and &lt;param-text&gt;</dd> 
<dt>&lt;log4perl:layout&gt;</dt> 
<dd>accepts custom cspecs for #3)</dd>
</dl> 
<ul> <li>added a &lt;param-nested&gt; element (complementing the &lt;param&gt; element) <br/> to handle #4)</li> <li>added a root &lt;PatternLayout&gt; element to handle #2)</li> <li>added &lt;param-text&gt; which lets you put things like perl code <br/> into escaped CDATA between the tags, so you don't have to worry <br/> about escaping characters and quotes</li> <li>added &lt;cspec&gt;</li>
</ul>
<p>See the examples up in the &quot;SYNOPSIS&quot; for how all that gets used.</p> <h2>WHY NAMESPACES</h2>
<p>I liked the idea of using the log4j DTD <i>in situ</i>, so I used namespaces to extend it. If you really don't like having to type &lt;log4perl:appender&gt; instead of just &lt;appender&gt;, you can make your own DTD combining the two DTDs and getting rid of the namespace prefixes. Then you can validate against that, and log4perl should accept it just fine.</p> <h2>VARIABLE SUBSTITUTION</h2>
<p>This supports variable substitution like &quot;${foobar}&quot; in text and in attribute values except for appender-ref. If an environment variable is defined for that name, its value is substituted. So you can do stuff like</p>

<pre>        &lt;param name=&quot;${hostname}&quot; value=&quot;${hostnameval}.foo.com&quot;/&gt;
        &lt;param-text name=&quot;to&quot;&gt;${currentsysadmin}@foo.com&lt;/param-text&gt;
</pre> <h2>REQUIRES</h2>
<p>To use this module you need XML::DOM installed.</p>
<p>To use the log4perl.dtd, you'll have to reference it in your XML config, and you'll also need to note that log4perl.dtd references the log4j dtd as &quot;log4j-1.2.dtd&quot;, so your validator needs to be able to find that file as well. If you don't like having to schlep two files around, feel free to dump the contents of &quot;log4j-1.2.dtd&quot; into your &quot;log4perl.dtd&quot; file.</p> <h2>CAVEATS</h2>
<p>You can't mix a multiple param-nesteds with the same name, I'm going to leave that for now, there's presently no need for a list of structs in the config.</p> <h2>CHANGES</h2>
<p>0.03 2/26/2003 Added support for log4perl extensions to the log4j dtd</p> <h2>SEE ALSO</h2>
<p>t/038XML-DOM1.t, t/039XML-DOM2.t for examples</p>
<p>xml/log4perl.dtd, xml/log4j-1.2.dtd</p>
<p>Log::Log4perl::Config</p>
<p>Log::Log4perl::Config::PropertyConfigurator</p>
<p>Log::Log4perl::Config::LDAPConfigurator (coming soon!)</p>
<p>The code is brazenly modeled on log4j's DOMConfigurator class, (by Christopher Taylor, Ceki Gülcü, and Anders Kristensen) and any perceived similarity is not coincidental.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
