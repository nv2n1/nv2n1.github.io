---
title: "eperl(1)"
name: "eperl"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eperl/"
description: "ePerl – Embedded Perl 5 Language"
---

<p>ePerl – Embedded Perl 5 Language</p> <h2>SYNOPSIS</h2>
<p>eperl [-d name=value] [-D name=value] [-B begin_delimiter] [-E end_delimiter] [-i] [-m mode] [-o outputfile] [-k] [-I directory] [-P] [-C] [-L] [-x] [-T] [-w] [-c] [inputfile]</p><p>eperl -r|-l|-v|-V</p><h2>DESCRIPTION</h2> <h3>Abstract</h3>
<p>ePerl interprets a text file sprinkled with Perl 5 program statements by evaluating the Perl 5 code while copying the plain text data verbatim. It can operate in various ways: As a stand-alone Unix filter or integrated Perl 5 module for general file generation tasks and as a powerful Webserver scripting language for dynamic HTML page programming.</p> <h3>Introduction</h3>
<p>The <b>eperl</b> program is the <i>Embedded Perl 5 Language</i> interpreter. This really is a full-featured Perl 5 interpreter, but with a different calling environment and source file layout than the default Perl interpreter (<b>perl</b>). It is designed for general text file generation with the philosophy of <i>embedding</i> the Perl 5 program code into the data instead of the usual way where you embed the data into a Perl 5 program (usually by quoting the data and using them via &quot;print&quot; statements). So, instead of writing a plain Perl script like</p>

<pre>  #!/usr/bin/perl
  print &quot;foo bar\n&quot;;
  print &quot;baz quux\n&quot;;
  for ($i = 0; $i &lt; 10; $i++) { print &quot;foo #${i}\n&quot;; }
  print &quot;foo bar\n&quot;;
  print &quot;baz quux\n&quot;;
</pre>
<p>you can write it now as an ePerl script:</p>

<pre>  #!/usr/bin/eperl
  foo bar
  baz quux
  &lt;: for ($i = 0; $i &lt; 10; $i++) { print &quot;foo #${i}\n&quot;; } :&gt;
  foo bar
  baz quux
</pre>
<p>Although the ePerl variant has a different source file layout, the semantic is the same, i.e. both scripts create exactly the same resulting data on &quot;STDOUT&quot;.</p> <h3>Intent</h3>
<p>ePerl is simply glue code which combines the programming power of the Perl 5 interpreter library with an embedding trick: it converts the source file into a valid Perl script which then gets <i>entirely</i> evaluated by only one internal instance of the Perl 5 interpreter. To achieve this, ePerl translates all plain code into (escaped) Perl 5 strings placed into <i>print</i> constructs while passing through all embedded native Perl 5 code. This amounts to the same operation as one would do when writing a plain Perl generation script.</p>
<p>Due to the nature of such sprinkled code, ePerl is really the better approach when the generated text contains really more static than dynamic data. Or in other words: <i>Use ePerl if you want to keep the most of the generated text</i> <i>data in plain format while just programming some sprinkled stuff.</i> Do not use it when generating pure dynamic data. There it brings no advantage to the ordinary program code of a plain Perl script. So, the static part should be at least 60% or the advantage becomes a disadvantage.</p>
<p>ePerl in its origin was actually designed for an extreme situation: as a webserver scripting-language for on-the-fly HTML page generation. Here you have the typical case that usually 90% of the data consists of pure static HTML tags and plain text while just the remaining 10% are programming constructs which dynamically generate more markup code. This is the reason why ePerl beside its standard Unix filtering runtime-mode also supports the CGI/1.1 and NPH-CGI/1.1 interfaces.</p> <h3>Embedded Perl Syntax</h3>
<p>Practically you can put any valid Perl constructs inside the ePerl blocks the used Perl 5 interpreter library can evaluate. But there are some important points you should always remember and never forget when using ePerl:</p>
<dl> 
<dt><i>1. Delimiters are always discarded.</i></dt> 
<dd>Trivially to say, but should be mentioned at least once. The ePerl block delimiters are always discarded and are only necessary for ePerl to recognize the embedded Perl constructs. They are never copied to the final output.</dd> 
<dt><i>2. Generated content has to go to </i><i>&quot;STDOUT&quot;</i><i>.</i></dt> 
<dd>Although you can define subroutines, calculate some data, etc. inside ePerl blocks, only data which is explicitly written to the &quot;STDOUT&quot; filehandle is expanded. In other words: When an ePerl block does not generate content on &quot;STDOUT&quot;, it is entirely replaced by an empty string in the final output. But when content is generated it is put at the point of the ePerl block in the final output. Usually content is generated via pure &quot;print&quot; constructs which implicitly use &quot;STDOUT&quot; when no filehandle is given.</dd> 
<dt><i>3. Generated content on </i><i>&quot;STDERR&quot;</i><i> always leads to an error.</i></dt> 
<dd>Whenever content is generated on the &quot;STDERR&quot; filehandle, ePerl displays an error (including the STDERR content). Use this to exit on errors while passing errors from ePerl blocks to the calling environment.</dd> 
<dt><i>4. Last semicolon.</i></dt> 
<dd>Because of point 6 (below) and the fact that most of the users don't have the internal ePerl block translations in mind, ePerl is smart about the last semicolon. Usually every Perl block has to end with the semicolon of the last command.  <pre>   &lt;: cmd; ...; cmd; :&gt;
    </pre> <p>But when the last semicolon is missing it is automatically added by ePerl, i.e.</p>  <pre>   &lt;: cmd; ...; cmd :&gt;
    </pre> <p>is also correct syntax. But sometimes it is necessary to force ePerl <i>not</i> to add the semicolon. Then you can add a &quot;_&quot; (underscore) as the last non-whitespace character in the block to force ePerl to leave the final semicolon. Use this for constructs like the following</p>  <pre>   &lt;: if (...) { _:&gt;
   foo
   &lt;: } else { _:&gt;
   bar
   &lt;: } :&gt;
    </pre> <p>where you want to spread a Perl directive over more ePerl blocks.</p> </dd> 
<dt><i>5. Shorthand for </i><i>&quot;print&quot;</i><i>-only blocks.</i></dt> 
<dd>Because most of the time ePerl is used just to interpolate variables, e.g.  <pre>   &lt;: print $VARIABLE; :&gt;
    </pre> <p>it is useful to provide a shortcut for this kind of constructs. So ePerl provides a shortcut via the character &quot;=&quot;. When it immediately (no whitespaces allowed here) follows the begin delimiter of an ePerl block, a &quot;print&quot; statement is implicitly generated, i.e. the above block is equivalent to</p>  <pre>   &lt;:=$VARIABLE:&gt;
    </pre> </dd> 
<dt><i>6. Special end-of-line discard command for ePerl blocks.</i></dt> 
<dd>ePerl provides a special discard command named &quot;//&quot; which discards all data up to and including the following newline character when directly followed an end block delimiter. Usually when you write  <pre>  foo
  &lt;: $x = 1; :&gt;
  quux
    </pre> <p>the result is</p>  <pre>  foo
  quux
    </pre> <p>because ePerl always preserves code around ePerl blocks, even just newlines. But when you write</p>  <pre>  foo
  &lt;: $x = 1; :&gt;//
  quux
    </pre> <p>the result is</p>  <pre>  foo
  quux
    </pre> </dd> 
<dt><i>7. Restrictions in parsing.</i></dt> 
<dd>Perl is a rich language, but a horrible one to parse. Perhaps you've heard &quot;Only <i>perl</i> can parse <i>Perl</i>&quot;. The implication of this is that ePerl never tries to parse the ePerl blocks itself. It entirely relies on the Perl interpreter library, because it is the only instance which can do this without errors. But the problem is that ePerl at least has to recognize the begin and end positions of those ePerl blocks. <p>There are two ways: It can either look for the end delimiter while parsing, but at least recognize quoted strings (where the end delimiter gets treated as pure data). Or it can just move forward to the next end delimiter and say that it can not occur inside Perl constructs. In ePerl 2.0 the latter was used, while in ePerl 2.1 the former was taken because a lot of users wanted it this way while using bad end delimiters like &quot;&gt;&quot;. But actually the author has again revised its opinion in ePerl 2.2 and decided to finally use latter approach. Because while the first one allows more trivial delimiters (which itself is not a really good idea), it fails when constructs like &quot;m|&quot;[^&quot;]+&quot;|&quot; etc. are used inside ePerl blocks. And it is easier to escape end delimiters inside Perl constructs (for instance via backslashes in quoted strings) than rewrite complex Perl constructs to use even numbers of quotes.</p> <p>So, whenever your end delimiter also occurs inside Perl constructs you have to some-how escape it.</p> </dd> 
<dt><i>8. HTML entity conversion.</i></dt> 
<dd>Because one of ePerl's usage is as a server-side scripting-language for HTML pages, there is a common problem in conjunction with HTML editors. They cannot know ePerl blocks, so when you enter those blocks inside the editors they usually encode some characters with the corresponding HTML entities. The problem is that this encoding leads to invalid Perl code. ePerl provides the <b>-C</b> option (q.v.) for decoding these entities to CP-1252, which is automatically turned on in CGI modes.</dd>
</dl> <h3>Runtime Modes</h3>
<p>ePerl can operate in three different runtime modes:</p>
<dl> 
<dt><i>Stand-alone Unix filter mode</i></dt> 
<dd>This is the default operation mode when used as a generation tool from the Unix shell or as a batch-processing tool from within other programs or scripts:  <pre>  $ eperl [options] - &lt; inputfile &gt; outputfile
  $ eperl [options] inputfile &gt; outputfile
  $ eperl [options] -o outputfile - &lt; inputfile
  $ eperl [options] -o outputfile inputfile
    </pre> <p>As you can see, ePerl can be used in any combination of STDIO and external files. Additionally there are two interesting variants of using this mode. First, you can put ePerl in the shebang to implicitly select it as the interpreter for your script, similar to the way you are used to with the plain Perl interpreter:</p>  <pre>  #!/usr/bin/eperl [options]
  foo
  &lt;: print &quot;bar&quot;; :&gt;
  quux
    </pre> <p>Second, you can use ePerl in conjunction with the shell <i>here-document</i> technique from within your shell programs:</p>  <pre>  #!/bin/sh
  ...
  eperl [options] - &lt;&lt;EOS
  foo
  &lt;: print &quot;quux&quot;; :&gt;
  quux
  EOS
  ...
    </pre> <p>If you need to generate shell or other scripts with ePerl, i.e. you need a shebang line in the output of ePerl, you have to add a shebang line containing e.g. &quot;#!/usr/bin/eperl&quot; first, because ePerl will strip the first line from the input if it is a shebang line. For example:</p>  <pre>  #!/usr/bin/eperl
  #!/bin/sh
  echo &lt;: print &quot;quux&quot;; :&gt;
    </pre> <p>will result in the following output:</p>  <pre>  #!/bin/sh
  echo quux
    </pre> <p>Alternatively you can add a preprocessor comment in the first line:</p>  <pre>  #c This is a comment to preserve the shebang line in the following line
  #!/bin/sh
  echo &lt;: print &quot;quux&quot;; :&gt;
    </pre> <p>And finally you can use ePerl directly from within Perl programs by the use of the <b>Parse::ePerl</b>(3) package (assuming that you have installed this also):</p>  <pre>  #!/path/to/perl
  ...
  use Parse::ePerl;
  ...
  $script = &lt;&lt;EOT;
  foo
  &lt;: print &quot;quux&quot;; :&gt;
  quux
  EOT
  ...
  $result = Parse::ePerl::Expand({
      Script =&gt; $script,
      Result =&gt; \$result,
  });
  ...
  print $result;
  ...
    </pre> <p>See <b>Parse::ePerl</b>(3pm) for more details.</p> </dd> 
<dt><i>CGI/1.1 compliant interface mode</i></dt> 
<dd>This is the runtime mode where ePerl uses the CGI/1.1 interface of a webserver when used as a server-side scripting language. ePerl enters this mode automatically when the CGI/1.1 environment variable &quot;PATH_TRANSLATED&quot; is set and its or the scripts filename does <i>not</i> begin with the NPH prefix &quot;<i>nph-</i>&quot;. In this runtime mode it prefixes the resulting data with HTTP/1.0 (default) or HTTP/1.1 (if identified by the webserver) compliant response header lines. <p>ePerl also recognizes HTTP header lines at the beginning of the script's generated data, for instance you can generate your own HTTP headers with</p>  <pre>   &lt;? $url = &quot;..&quot;;
      print &quot;Location: $url\n&quot;;
      print &quot;URI: $url\n\n&quot;; !&gt;
   &lt;html&gt;
   ...
    </pre> <p>But notice that while you can output arbitrary headers, most webservers restrict the headers which are accepted via the CGI/1.1 interface. Usually you can provide only a few specific HTTP headers like &quot;Location&quot; or &quot;Status&quot;. If you need more control you have to use the NPH-CGI/1.1 interface mode.</p> <p>The default HTTP status is &quot;200 OK&quot;. If your script's output starts with an HTTP status line (&quot;HTTP/1.0 123 Description&quot; (or &quot;/1.1&quot;)), that line is used instead.</p> <p>Additionally ePerl provides a useful feature in this mode: It can switch its UID/GID to the owner of the script if the set-UID bit is set (see <i>Security</i>).</p> <p>There are two commonly known ways of using this CGI/1.1 interface mode on the Web. First, you can use it to explicitly transform plain HTML files into CGI/1.1 scripts with a shebang (see above). For an Apache webserver, just put the following line as the first line of the file:</p>  <pre>  #!/usr/bin/eperl -mc
    </pre> <p>Then rename the script from <i>file.html</i> to <i>file.cgi</i> and set mark it executable:</p>  <pre>  $ mv file.html file.cgi
  $ chmod a+rx file.cgi
    </pre> <p>Now make sure that Apache accepts <i>file.cgi</i> as a CGI program by enabling CGI support for the directory where <i>file.cgi</i> resides. For this add the line</p>  <pre>  Options +ExecCGI
    </pre> <p>to the <i>.htaccess</i> file in this directory. Finally make sure that Apache really recognizes the extension <i>.cgi</i>. Perhaps you additionally have to add the following line to your <i>httpd.conf</i> file:</p>  <pre>  AddHandler cgi-script .cgi
    </pre> <p>Now you can use <i>file.cgi</i> instead of <i>file.html</i> and take advantage of the achieved programming capability by bristling <i>file.cgi</i> with your Perl blocks (or the transformation into a CGI script would have been useless).</p> <p>Alternatively (or even additionally) a webmaster can enable ePerl support in a more seamless way by configuring ePerl as a real implicit server-side scripting language. This is done by assigning a MIME-type to the various valid ePerl file extensions and forcing all files with this MIME-type to be internally processed via the ePerl interpreter. You can accomplish this for Apache by adding the following to your <i>httpd.conf</i> file</p>  <pre>  AddType      application/x-httpd-eperl  .phtml .eperl .epl
  Action       application/x-httpd-eperl  /internal/cgi/eperl
  ScriptAlias  /internal/cgi              /path/to/apache/cgi-bin
    </pre> <p>and creating a copy of the <i>eperl</i> program in your CGI-directory:</p>  <pre>  $ cp -p /usr/bin/eperl /path/to/apache/cgi-bin/eperl
    </pre> <p>Now all files with the extensions <i>.phtml</i>, <i>.eperl</i> and <i>.epl</i> are automatically processed by the ePerl interpreter. There is no need for a shebang or any locally-enabled CGI mode.</p> <p>One final hint: When you want to test your scripts offline, just run them with forced CGI/1.1 mode from your shell. But make sure you prepare all environment variables your script depends on, like &quot;QUERY_STRING&quot; or &quot;PATH_INFO&quot;:</p>  <pre>  $ export QUERY_STRING=&quot;key1=value1&amp;key2=value2&quot;
  $ eperl -mc file.phtml
    </pre> </dd> 
<dt><i>NPH-CGI/1.1 compliant interface mode</i></dt> 
<dd>This runtime mode is a special variant of the CGI/1.1 interface mode, because most webservers (e.g. Apache) provide it for special purposes. NPH stands for <i>Non-Parsed-Header</i> and is usually used by the webserver when the filename of the CGI program is prefixed with &quot;nph-&quot;. In this mode the webserver does no processing on the HTTP response headers and no buffering of the resulting data, i.e. the CGI program actually has to provide a complete HTTP response itself. The advantage is that the program can generate arbitrary HTTP headers or MIME-encoded multi-block messages. <p>So, above we have renamed the file to <i>file.cgi</i> which restricted us a little bit. When we alternatively rename <i>file.html</i> to <i>nph-file.cgi</i> and force the NPH-CGI/1.1 interface mode via option <b>-mn</b> then this file becomes a NPH-CGI/1.1 compliant program under Apache and other webservers. Now our script <i>can</i> provide its own HTTP response (it doesn't <i>need</i> to, because ePerl provides a default one if it is absent).</p>  <pre>  #!/path/to/bin/eperl -mn
  &lt;? print &quot;HTTP/1.0 200 Ok\n&quot;;
     print &quot;X-MyHeader: Foo Bar Quux\n&quot;;
     print &quot;Content-type: text/html\n\n&quot;;
  &lt;html&gt;
  ...
    </pre> <p>Expectedly, this can be also used with the implicit Server-Side Scripting Language technique. Put</p>  <pre>  AddType      application/x-httpd-eperl  .phtml .eperl .epl
  Action       application/x-httpd-eperl  /internal/cgi/nph-eperl
  ScriptAlias  /internal/cgi              /path/to/apache/cgi-bin
    </pre> <p>into your <i>httpd.conf</i> and run the command</p>  <pre>  $ cp -p /usr/bin/eperl /path/to/apache/cgi-bin/nph-eperl
    </pre> <p>from your shell. <i>This is the preferred way of using ePerl as a Server-Side</i> <i>Scripting Language, because it provides most flexibility.</i></p> </dd>
</dl> <h3>Security</h3>
<p>When you are installing ePerl as a CGI/1.1 or NPH-CGI/1.1 compliant program (see above for detailed description of these modes) via</p>

<pre>  $ cp -p /usr/bin/eperl /path/to/apache/cgi-bin/eperl
  $ chown root /path/to/apache/cgi-bin/eperl
  $ chmod u+s  /path/to/apache/cgi-bin/eperl
</pre>
<p>or</p>

<pre>  $ cp -p /usr/bin/eperl /path/to/apache/cgi-bin/nph-eperl
  $ chown root /path/to/apache/cgi-bin/nph-eperl
  $ chmod u+s  /path/to/apache/cgi-bin/nph-eperl
</pre>
<p>i.e. with set-UID bit enabled for the <b>root</b> user, ePerl can switch to the UID/GID of the <i>script's owner</i>. Although this is a very useful feature for script programmers (because one no longer need to make auxiliary files world-readable and temporary files world-writable!), it can be to risky for you when you are paranoid about security of set-UID programs. If so, just don't install ePerl set-UID! This is the reason why ePerl is by default only installed as a stand-alone program which never needs this feature.</p>
<p>For those of us who decided that this feature is essential, ePerl tries really hard to make it secure. The following steps have to be successfully passed before ePerl actually switches its UID/GID (in this order):</p>
<dl> 
<dt>1. The script has to match the following extensions: <i>.html</i>, <i>.phtml</i>, <i>.eperl</i>, <i>.ephtml</i>, <i>.epl</i>, <i>.pl</i>, <i>.cgi</i></dt> 
 
<dt>2. The UID of the calling process has to be a valid UID, i.e. it has to be found in <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</dt> 
 
<dt>3. The UID of the calling process has to match the following users: nobody, root, www-data</dt> 
 
<dt>4. The UID of the script owner has to be a valid UID, i.e. it has to be found in <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</dt> 
 
<dt>5. The GID of the script group has to be a valid GID, i.e. it has to be found in <b><a href="/docs/linux/man/5-group/">group</a></b>(5)</dt> 
 
<dt>6. The script has to stay below the owner's home directory</dt> 

</dl>
<p><b><i>IF ANY ONE OF THOSE STEPS FAILS, NO UID/GID SWITCHING TAKES PLACE!</i></b><b></b>. Additionally (if &quot;DO_ON_FAILED_STEP&quot; was defined to &quot;STOP_AND_ERROR&quot; in <i>eperl_security.h</i>, which is not the default) ePerl can totally stop processing and display its error page. This is for the really paranoid webmasters. Per default when any step failed the UID/GID switching is just disabled, but ePerl goes on with processing. Alternatively you can disable some steps at compile time. See <i>eperl_security.h</i>.</p>
<p><i>For security reasons, if the effective UID is that of root, the effectuve UID/GID is </i><b><i>always</i></b><i> reset to the real UID/GID, regardless of the mode.</i></p> <h3>ePerl Preprocessor</h3>
<p>ePerl provides its own preprocessor, similar to the C preprocessor, which is either enabled manually via option <b>-P</b>, or automatically when ePerl runs in (NPH-)CGI mode. The following directives are supported:</p>
<dl> 
<dt>&quot;#include <i>path</i>&quot;</dt> 
<dd>The contents of <i>path</i>, which can be either a relative or absolute path or a fully qualified HTTP URL, are read and preprocessed recursively. <p>An absolute path is opened directly, relative paths are tried in the working directory and then in directories given by <b>-I</b>. An HTTP URL is retrieved via a HTTP/1.0 request on the network, and 301/303 redirects are followed.</p> <p>While ePerl strictly preserves the line numbers when removing sprinklings to yield the plain Perl format, the preprocessor can't do this for this directive. So, line numbers in error messages will be wrong.</p> <p>The security implications are obvious: This can run arbitrary code. You probably shouldn't use this if you don't implicitly trust the reply. &quot;#sinclude&quot; is appropriate then.</p> </dd> 
<dt>&quot;#sinclude <i>path</i>&quot;</dt> 
<dd>This is just like &quot;#include&quot;, but all delimiters are removed. Thus, <i>path</i> is reduced to only data, and no code.</dd> 
<dt>&quot;#if <i>expr</i>&quot;, &quot;#elsif <i>expr</i>&quot;, &quot;#else&quot;, &quot;#endif&quot;</dt> 
<dd>These implement a C-preprocessor-style &quot;#if&quot;/&quot;#else&quot;/&quot;#endif&quot; construct, but <i>expr</i> is a Perl expression evaluated at run-time. These are converted as follows (where <i>BD</i>/<i>ED</i> are the delimiters):  <pre>  #if expr    → BD if (expr) { _ ED//
  #elsif expr → BD } elsif (expr) { _ ED//
  #else       → BD } else { _ ED//
  #endif      → BD } _ ED//
    </pre> </dd> 
<dt>&quot;#c&quot;</dt> 
<dd>Comment, discards everything up to and including the newline.</dd>
</dl> <h3>Provided Functionality</h3>
<p>You can put really <i>any</i> Perl code into the ePerl blocks which are valid to the Perl interpreter ePerl was linked with. ePerl does <i>not</i> provide any special functionality inside these ePerl blocks, because Perl is already sophisticated enough ;-)</p>
<p>Because you can use any valid Perl code you can use all available Perl 5 modules, even those which use shared objects. The Comprehensive Perl Archive Network &lt;http://www.perl.com/perl/CPAN&gt; provides packages for use both from within plain Perl scripts <i>and</i> ePerl scripts. &quot;use name;&quot; works as-expected.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>name</i>=<i>value</i></dt> 
<dd>Sets a Perl variable in the package &quot;main&quot; which can be referenced via $name or more explicitly via $main::name. This is equivalent to adding  <pre>  &lt;? $name = value; !&gt;
    </pre> <p>to the beginning of <i>inputfile</i>. This option can occur more than once.</p> </dd> 
<dt><b>-D</b> <i>name</i>=<i>value</i></dt> 
<dd>Sets environment variable <i>name</i> to <i>value</i>, which can be referenced via $ENV{'<i>NAME</i>'}. This is equivalent to just running  <pre>  $ name=value eperl ...
    </pre> <p>This option can occur more than once.</p> </dd> 
<dt><b>-B</b> <i>begin_delimiter</i> =item <b>-E</b> <i>end_delimiter</i></dt> 
<dd>Set the Perl block begin and end delimiter strings. Default delimiters are &quot;&lt;?&quot; &amp; &quot;!&gt;&quot; for CGI modes and &quot;&lt;:&quot; &amp; &quot;:&gt;&quot; otherwise. <p>These may be of interest:</p> </dd>
</dl> <dl> 
<dt>&quot;&lt;:&quot; &amp; &quot;:&gt;&quot; (the default ePerl stand-alone filtering mode delimiters)</dt> 
 
<dt>&quot;&lt;?&quot; &amp; &quot;!&gt;&quot; (the default ePerl CGI interface mode delimiters)</dt> 
 
<dt>&quot;&lt;script language='ePerl'&gt;&quot; &amp; &quot;&lt;/script&gt;&quot; (standard HTML scripting language style)</dt> 
 
<dt>&quot;&lt;script type=&quot;text/eperl&quot;&gt;&quot; &amp; &quot;&lt;/script&gt;&quot; (forthcoming HTML3.2+ aka Cougar style)</dt> 
 
<dt>&quot;&lt;eperl&gt;&quot; &amp; &quot;&lt;/eperl&gt;&quot; (HTML-like style)</dt> 
 
<dt>&quot;&lt;!--#eperl code='&quot; &amp; &quot;' --&gt;&quot; (NeoScript and SSI style)</dt> 
 
<dt>&quot;&lt;?&quot; &amp; &quot;&gt;&quot; (PHP/FI style; but this no longer recommended because it can lead to parsing problems. Should be used only for backward compatibility to old ePerl versions 1.x).</dt> 

</dl>  
<dl> 
<dt><b>-i</b></dt> 
<dd>Forces the begin and end delimiters to be searched case-insensitively. Use this when you are using delimiters like &quot;&lt;ePerl&gt;&quot;...&quot;&lt;/ePerl&gt;&quot; or other more textual ones.</dd> 
<dt><b>-m</b> <i>mode</i></dt> 
<dd>Forces ePerl to act in a specific runtime mode: stand-alone filter (<b>-mf</b>), the CGI/1.1 interface (<b>-mc</b>), or the NPH-CGI/1.1 interface (<b>-mn</b>).</dd> 
<dt><b>-o</b> <i>outputfile</i></dt> 
<dd>Write to <i>outputfile</i> instead of <i>STDOUT</i> (&quot;-&quot; specifies <i>STDOUT</i> explicitly.) This path is relative to the directory containing <i>inputfile</i> in the CGI modes.</dd> 
<dt><b>-k</b></dt> 
<dd>Don't change the working directory. By default, ePerl will change to the directory containing <i>inputfile</i>.</dd> 
<dt><b>-x</b></dt> 
<dd>Output the internally created Perl script to the console (<i>/dev/tty</i>) before executing it.</dd> 
<dt><b>-I</b> <i>directory</i></dt> 
<dd>Specifies a directory which where &quot;#include&quot; and &quot;#sinclude&quot; files are searched, and which is to be added to Perl @INC. This option can occur more than once.</dd> 
<dt><b>-P</b></dt> 
<dd>Enable the special ePerl Preprocessor (see above). This option is enabled for all CGI modes automatically.</dd> 
<dt><b>-C</b></dt> 
<dd>This enables the HTML entity conversion for ePerl blocks. This option is automatically forced in CGI modes. <p>The solved problem here is the following: When you use ePerl as a server-side-scripting-language for HTML pages and you edit your ePerl source files via a HTML editor, it's likely that it translates some entered characters into HTML entities, like &quot;&lt;&quot; to &quot;&amp;lt;&quot;. This leads to invalid Perl code inside ePerl blocks. Using this option, the ePerl parser automatically converts all entities found inside ePerl blocks back to plain CP-1252 characters, so the Perl interpreter again receives valid code blocks.</p> </dd> 
<dt><b>-L</b></dt> 
<dd>This enables the line continuation character &quot;\&quot; (backslash) outside ePerl blocks. With this option you can spread one-line data over more lines. But use with care: This option changes your data (outside ePerl blocks). Usually ePerl really pass through all surrounding data as raw data. With this option the newlines have new semantics.</dd> 
<dt><b>-T</b></dt> 
<dd>This enabled Perl's <i>Tainting mode</i> where the Perl interpreter takes special precautions called &quot;taint checks&quot; to prevent both obvious and subtle traps. See <b><a href="/docs/linux/man/1-perlsec/">perlsec</a></b>(1) for more details.</dd> 
<dt><b>-w</b></dt> 
<dd>This enables Warnings where the Perl interpreter produces some lovely diagnostics. See <b><a href="/docs/linux/man/1-perldiag/">perldiag</a></b>(1) for more details.</dd> 
<dt><b>-c</b></dt> 
<dd>This only runs a syntax check, like &quot;perl -c&quot;.</dd> 
<dt><b>-r</b></dt> 
<dd>This copies the ePerl README to <i>STDOUT</i>.</dd> 
<dt><b>-l</b></dt> 
<dd>This copies the ePerl licences to <i>STDOUT</i>.</dd> 
<dt><b>-v</b></dt> 
<dd>This shows ePerl version information to <i>STDOUT</i>.</dd> 
<dt><b>-V</b></dt> 
<dd><b>-v</b> + shows the Perl compilation parameters.</dd>
</dl> <h2>ENVIRONMENT</h2> <h3>Used Variables</h3>
<dl> 
<dt>&quot;PATH_TRANSLATED&quot;</dt> 
<dd>This CGI/1.1 variable is used to determine the source file when ePerl operates as a NPH-CGI/1.1 program under the environment of a webserver.</dd>
</dl> <h3>Provided Variables</h3>
<dl> 
<dt>&quot;SCRIPT_SRC_PATH&quot;</dt> 
<dd>The absolute pathname of the script. Use this when you want to directly access the script from within itself, for instance to do <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) and other calls.</dd> 
<dt>&quot;SCRIPT_SRC_PATH_DIR&quot;</dt> 
<dd>The directory part of &quot;SCRIPT_SRC_PATH&quot;. Use this one when you want to directly access other files residing in the same directory as the script, for instance to read config files, etc.</dd> 
<dt>&quot;SCRIPT_SRC_PATH_FILE&quot;</dt> 
<dd>The filename part of &quot;SCRIPT_SRC_PATH&quot;. Use this one when you need the basename of the script, for instance for relative self-references through URLs.</dd> 
<dt>&quot;SCRIPT_SRC_URL&quot;</dt> 
<dd>The fully-qualified URL of the script.</dd> 
<dt>&quot;SCRIPT_SRC_URL_DIR&quot;</dt> 
<dd>The directory part of &quot;SCRIPT_SRC_URL&quot;.</dd> 
<dt>&quot;SCRIPT_SRC_URL_FILE&quot;</dt> 
<dd>The filename part of &quot;SCRIPT_SRC_URL&quot;. Same as &quot;SCRIPT_SRC_PATH_FILE&quot;, but provided for consistency.</dd> 
<dt>&quot;SCRIPT_SRC_SIZE&quot;</dt> 
<dd>The filesize of the script, in bytes.</dd> 
<dt>&quot;SCRIPT_SRC_MODIFIED&quot;</dt> 
<dd>The last modification time of the script, in seconds since epoch.</dd> 
<dt>&quot;SCRIPT_SRC_MODIFIED_CTIME&quot;</dt> 
<dd>The last modification time of the script, in <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) format (<i>WDAY MMM DD</i> <i>HH:MM:SS YYYY</i>).</dd> 
<dt>&quot;SCRIPT_SRC_MODIFIED_ISOTIME&quot;</dt> 
<dd>The last modification time of the script, in German format (<i>DD-MM-YYYY</i> <i>HH:MM</i>).</dd> 
<dt>&quot;SCRIPT_SRC_OWNER&quot;</dt> 
<dd>The username of the script owner or &quot;unknown-uid-<i>123</i>&quot;.</dd> 
<dt>&quot;VERSION_INTERPRETER&quot;</dt> 
<dd>The ePerl identification string.</dd> 
<dt>&quot;VERSION_LANGUAGE&quot;</dt> 
<dd>The identification string of the Perl interpreter.</dd>
</dl> <h3>Provided Built-In Images</h3>
<p>The following built-in images can be accessed via URL &quot;/url/to/nph-eperl/&quot;<i>NAME</i>&quot;.gif&quot;:</p>
<dl> 
<dt>&quot;logo.gif&quot;</dt> 
<dd>The standard ePerl logo. Please do not include this one on your website.</dd> 
<dt>&quot;powered.gif&quot;</dt> 
<dd>The &quot;<i>powered by ePerl 2.2</i>&quot; logo. Feel free to use this on your website.</dd>
</dl> <h2>AUTHOR</h2>
<pre>  Ralf S. Engelschall
  rse@engelschall.com
  www.engelschall.com
</pre> <h2>SEE ALSO</h2>
<p><b>Parse::ePerl</b>(3).</p>
<p>Web-References:</p>

<pre>  Perl:   perl(1),  http://www.perl.com/
  ePerl:  eperl(1), http://sr.ht/~nabijaczleweli/ossp
  Apache: httpd(8), http://www.apache.org/
</pre>
