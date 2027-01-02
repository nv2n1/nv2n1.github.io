---
title: "wml_intro(7)"
name: "wml_intro"
section: "7"
letter: "w"
url: "/docs/linux/man/7-wml_intro/"
description: "WML Introduction – An introduction to WML's basic concepts"
---

<p>WML Introduction – An introduction to WML's basic concepts</p> <h2>DESCRIPTION</h2>
<p>WML is a free HTML generation toolkit for Unix, internally consisting of 9 independent languages. The main idea of WML is a sequential filtering scheme where each language provides one of 9 processing passes. So the frontend <i>wml</i> reads <i>inputfile</i> (or from &quot;stdin&quot; if <i>inputfile</i> is a dash or completely missing), applies passes 1-9 (or only the <i>passes</i> specified by <b>-p</b>) and finally produces one or more <i>outputfile</i>s.</p>
<p>WML implements a total of three essential concepts which interact with each other:</p> <h3>CONCEPT 1: SEQUENTIAL FILTERING SCHEME</h3>
<p>This concept implements the various language features by making use of maximum software leverage, i.e. WML is built on top of 9 languages which are run in a well-ordered fashion by the <i>wml</i> frontend.</p>
<dl> 
<dt><b>Pass 1: Source Reading and Include File Expansion</b></dt> 
<dd> <pre> Processing:     explicit
 Implementation: Include Pre-Processor (IPP)
 Author:         Ralf S. Engelschall &lt;rse@engelschall.com&gt;
 See Also:       wml_p1_ipp(3)
    </pre> <p><b>Description:</b></p> <p>This first pass reads <i>inputfile</i> and expands all inlined include file directives by (perhaps recursively) substituting them with the contents of the corresponding file. The file itself will be read from the current working directory or from a list of dedicated include directories (compiled in ones and also given via option <b>-I</b>). When &quot;name=value&quot; pairs are appended to the include directive &quot;$(name)&quot; is expanded to &quot;value&quot; in this particular include file and all its recursively included files. Additionally this Pass provides an End-Of-Line continuation feature and three special strings. ``&quot;__FILE__&quot;'' and ``&quot;__LINE__&quot;'' expand to the current include file and line number while ``&quot;__END__&quot;'' terminates the reading of the current include file.</p> <p><b>Summary Of Essential Features:</b></p>  <pre>  #include 'file.wml' [name[=value] ...]
  #include &quot;file.wml&quot; [name[=value] ...]
  #include &lt;category/file.wml&gt; [name[=value] ...]
  #use wml::category::file [name[=value] ...]
  some text which is \
      continued at this line
  $(name)
  __FILE__, __LINE__
  __END__
    </pre> <p><b>Example:</b></p>  <pre>  #use wml::std::tags
  This FooBar, contained in file __FILE__, line __LINE__.
  __END__
  Documentation of FooBar...
    </pre> </dd> 
<dt><b>Pass 2: High-Level Macro Construct Expansion</b></dt> 
<dd> <pre> Processing:     explicit
 Implementation: Macro Processor for HTML Documents (mp4h)
 Author:         Denis Barbier &lt;barbier@engelschall.com&gt;
 See Also:       mp4h(1)
                 http://www.engelschall.com/sw/mp4h/
    </pre> <p><b>Description:</b></p> <p>This is the HTML-like macro definition and expansion pass. Here new HTML tags are defined via &quot;&lt;define-tag foo&gt;&quot; and later expanded at the location of their usage (&quot;&lt;foo&gt;&quot;. The goal of this pass is to create new HTML tags which encapsulate either raw text or even programmed functionality of Pass 3 (ePerl).</p> <p><b>Summary Of Essential Features:</b></p>  <pre>  &lt;define-tag foo&gt;
  ...%attributes...
  &lt;/define-tag&gt;
  &lt;define-tag bar endtag=required&gt;
  ...%attributes...%body...
  &lt;/define-tag&gt;
  &lt;foo ...&gt;
  &lt;bar ...&gt;...&lt;/bar&gt;
    </pre> <p><b>Example:</b></p>  <pre>  &lt;define-tag me&gt;RSE&lt;/define-tag&gt;
  This is &lt;me&gt;.
    </pre> </dd> 
<dt><b>Pass 3: Programming Construct Expansion</b></dt> 
<dd> <pre> Processing:     explicit
 Implementation: Embedded Perl 5 Language (ePerl)
 Author:         Ralf S. Engelschall &lt;rse@engelschall.com&gt;
 See Also:       eperl(1)
                 http://www.engelschall.com/sw/eperl/
    </pre> <p><b>Description:</b></p> <p>In this pass the real programming takes place. The used language is Larry Wall's Perl 5 scripting language. The language constructs are bristled into the HTML markup code by the use of begin (&quot;&lt;:&quot;) and end (&quot;:&gt;&quot;) delimiters. Additionally this pass provides some nice shortcut: First a &lt;#if..#elsif..#else..#endif&gt; construct which gets expanded to the corresponding Perl construct, second a shorthand (&quot;&lt;:= ...:&gt;&quot;) for the construct (&quot;&lt;: print ...:&gt;&quot; which is used most of the time. And there is a container tag in <i>wml::std::tags</i> which provides the more high-level container tag &quot;&lt;perl&gt;&quot;.</p> <p><b>Summary Of Essential Features:</b></p>  <pre>  &lt;perl&gt; ...Perl 5 constructs... &lt;/perl&gt;
  &lt;: ...Perl 5 constructs... :&gt;
  &lt;:= ... :&gt;
    </pre> <p><b>Example:</b></p>  <pre>  #use wml::std::tags
  &lt;perl&gt;
  sub isotime {
      my ($time) = @_;
      my ($sec, $min, $hour, $mday, $mon, $year, $wday, $yday, $isdst) =
          localtime($time);
      my ($str) = sprintf(&quot;%04d-%02d-%02d %02d:%02d:%02d&quot;,
           $year+1900, $mon+1, $mday, $hour, $min, $sec);
      return $str;
  }
  &lt;/perl&gt;
  The current date is &lt;:= &amp;isotime(time()) :&gt;.
    </pre> </dd> 
<dt><b>Pass 4: Low-Level Macro Construct Expansion</b></dt> 
<dd> <pre> Processing:     explicit
 Implementation: GNU m4
 Author:         Ren'e Seindal (FSF)
 See Also:       m4(1)
                 http://www.gnu.mit.edu/
    </pre> <p><b>Description:</b></p> <p>In this pass another macro processor run takes place. While in pass 2 a macro processor with a HTML-like syntax was used for high-level macro programming, this pass uses a macro processor for low-level programming. Mainly this pass is intended to provide low-level symbol and function definitions (m4_define(). There is a definition in <i>wml::std::tags</i> which provides a more high-level usage via the &quot;&lt;symbol&gt;&quot; tag.</p> <p><i>Notice:</i> This pass is run under a special environment: First, all m4 builtin macros have to be prefixed with &quot;&quot;m4_&quot;&quot;. Second, all variables which are defined by WML (both internal ones and the ones from the <b>-D</b> option) are directly accessible via symbols prefixed with &quot;m4_&quot;, i.e. variable &quot;NAME&quot; is interpolated when &quot;m4_NAME&quot; occurs. Third, the quoting characters are disabled per default to prevent problems with the generated content. If you need quotes (for instance in include files) you have to enable them via &quot;m4&quot;&quot;_quotes&quot; and disable them later via &quot;m4&quot;&quot;_noquotes&quot;.</p> <p><b>Summary Of Essential Features:</b></p>  <pre>  m4_quotes
  m4_define(`name', `value')
  m4_noquotes
  &lt;symbol name value&gt;
    </pre> <p><b>Example:</b></p>  <pre>  #use wml::std::tags
  &lt;symbol bar BAZ&gt;
  foo bar quux
    </pre> </dd> 
<dt><b>Pass 5: Diversion Filter</b></dt> 
<dd> <pre> Processing:     explicit
 Implementation: Divert
 Author:         Ralf S. Engelschall &lt;rse@engelschall.com&gt;
 See Also:       wml_p5_divert(3)
    </pre> <p><b>Description:</b></p> <p>In this pass a flexible and powerful diversion filter is applied. This is intended to provide a mechanism to change and intermix the order of data blocks. Do not intermix this with neither the general macro mechanisms of pass 2 and 4 nor the less powerful &quot;divert&quot; mechanism of GNU m4. The idea is to define <i>locations</i> (via &quot;{#NAME#}&quot;) at any point and fill such locations later by diverting the data flow to it (via &quot;{#NAME#:&quot; and &quot;:#NAME#}&quot;) at another point. What makes this filter such powerful is the fact that both the definition points and the diversion points can be done in any order and they can even be nested. Again WML provides high-level support tags in <i>wml::std::tags</i> for this functionality.</p> <p><b>Summary Of Essential Features:</b></p>  <pre>  {#NAME#}
  &lt;dump NAME&gt;
  {#NAME#:
  data for location `NAME'
  :##}
  &lt;enter NAME&gt;
  data for location `NAME'
  &lt;leave&gt;
  &lt;divert NAME&gt;
  data for location `NAME'
  &lt;/divert&gt;
    </pre> <p><b>Example:</b></p>  <pre>  &lt;table&gt;
  &lt;tr&gt;
  &lt;td&gt;&lt;dump LBORDER&gt;&lt;/td&gt;
  &lt;td&gt;&lt;dump BODY&gt;&lt;/td&gt;
  &lt;td&gt;&lt;dump RBORDER&gt;&lt;/td&gt;
  &lt;/tr&gt;
  &lt;/table&gt;
  &lt;divert LBORDER&gt;
  Stuff for the left border
  &lt;/divert&gt;
  &lt;divert RBORDER&gt;
  Stuff for the right border
  &lt;/divert&gt;
  &lt;divert BODY&gt;
  The main data
  &lt;/divert&gt;
    </pre> </dd> 
<dt><b>Pass 6: Character and String Substitution</b></dt> 
<dd> <pre> Processing:     explicit
 Implementation: Area Subst (ASubst)
 Author:         Ralf S. Engelschall &lt;rse@engelschall.com&gt;
 See Also:       wml_p6_asubst(3)
    </pre> <p><b>Description:</b></p> <p>In this pass single characters or substrings are substituted within dedicated areas (delimited by &quot;{: ... :}&quot;). The intend is to support ISO-Latin-1 or other special characters which will be entered as 8 Bit character codes and are substituted by their HTML entity-encoding string. Do not intermix this with macro-expansion of Pass 2 or 4. This is generalized regular expression based substitution pass where you can use Perl's &quot;s/../../&quot; and &quot;tr/../../&quot; commands to specify the substitutions. These can be placed anywhere inside the substitution area and just have to be marked by &quot;[[...]]&quot; delimiters. But the commands are always applied to the whole area.</p> <p><b>Summary Of Essential Features:</b></p>  <pre>  {: ...text..[[s/../../flags]]..
     ...text..[[tr/../../flags]].. :}
    </pre> <p><b>Example:</b></p>  <pre>  {: [[s|�|&amp;auml;|]] [[s|�|&amp;uuml;|]]
  Foo Bar Baz Quux with Umlauts � and �
  :}
    </pre> </dd> 
<dt><b>Pass 7: Markup Code Fixup</b></dt> 
<dd> <pre> Processing:     implicit
 Implementation: HTMLfix
 Author:         Ralf S. Engelschall &lt;rse@engelschall.com&gt;
 See Also:       wml_p7_htmlfix(3)
    </pre> <p><b>Description:</b></p> <p>In this pass some commonly known HTML markup code fixups are done. For instance missing &quot;WIDTH&quot; and &quot;HEIGHT&quot; attributes for all &quot;IMG&quot; tags are calculated and added, &quot;ALT&quot; tags are added where missing, missing `&quot;#&quot;' characters in front of hextriple color attributes are added, numeric attribute values are surrounded by quotes, obsolete HTML markup code like the proprietary &quot;&lt;center&gt;&quot; tag is replaced by new standard HTML 3.2 tags (&quot;&lt;div align=center&gt;&quot;), etc. pp.</p> </dd> 
<dt><b>Pass 8: Markup Code Stripping</b></dt> 
<dd> <pre> Processing:     implicit
 Implementation: HTMLstrip
 Author:         Ralf S. Engelschall &lt;rse@engelschall.com&gt;
 See Also:       wml_p8_htmlfix(3)
    </pre> <p><b>Description:</b></p> <p>Because macro definitions add newlines to the output (or you have to always use &quot;&quot;...&quot;&lt;&quot;/define-tag&quot;&gt;&quot;;;;&quot;&quot;, etc), additional comments shell-style would be useful and whitespaces can often be stripped from HTML markup code without changing the result, this special HTML markup code reducement pass is done. The amount of stripping can be controlled by the WML option <b>-O</b>. Default is <b>-O2</b> which does a really good job without destroying anything. There is one special feature one should know: This pass recognizes pre-formatted areas ( &quot;&lt;pre&gt;..&lt;/pre&gt;&quot;) and skips them. Additionally when you want some area of your input file Threaten like pre-formatted, then this Pass also supports its own container tag named &quot;&lt;nostrip&gt;...&lt;/nostrip&gt;&quot;. This has the same effect like &quot;&lt;pre&gt;&quot; but is itself stripped, too.</p> </dd> 
<dt><b>Pass 9: Markup Code Splitting and Output Generation</b></dt> 
<dd> <pre> Processing:     implicit/explicit
 Implementation: Slice
 Author:         Ralf S. Engelschall &lt;rse@engelschall.com&gt;
 See Also:       slice(1)
                 http://www.engelschall.com/sw/slice/
    </pre> <p><b>Description:</b></p> <p>The last and final pass is a really tricky one again, because one feature is still not implemented. We need some way to conditionally create output to different output files. To accomplish this another source file construct (&quot;[NAME:...:NAME]&quot;) is recognized which defines so-called <i>slices</i>. Those slices are (possibly overlapped or nested) named areas of the input file which can be used via WML's <b>-o</b> option. This option can contain a <i>slice-term</i> in front of the filename which selects the slices to be written to the output file. Such slice-terms are actually set theory terms where slices with the same name define a set.</p> <p><b>Summary Of Essential Features:</b></p>  <pre>  [NAME: ... :NAME]
  [NAME: ... :]
    </pre> <p><b>Example:</b></p>  <pre>  [EN:Welcome to:][DE:Willkommen zu:] Foo Bar Baz Quux!
    </pre> </dd>
</dl> <h3>CONCEPT 2: WMLRC FILE HIERARCHY AND WMLOPTS VARIABLE</h3>
<p>The second essential idea of WML is the use of <i>.wmlrc</i> files and a &quot;WMLOPTS&quot; environment variable for additionally command line options. On startup the frontend <i>wml</i> first processes all options found in &quot;WMLOPTS&quot;, then it reads all options from <i>$HOME</i><i>/.wmlrc</i> followed by the options of all <i>.wmlrc</i> files found in all parent directories (i.e. <i>../.wmlrc</i>, <i>../../.wmlrc</i>, etc) of the directory containing input file. And finally it processes all options given on the command line. For instance this feature provides you with the ability to setup defaults via <b>-D</b> options in the <i>.wmlrc</i> file at the top of your Webarea.</p>
<p>And there is one more special case: The option form</p>

<pre>   -DNAME~VALUE
</pre>
<p>is always sticky to its location, i.e. it always gets evaluated for its local directory context instead of the current working directory where <i>wml</i> was started. Use this to easily introduce path or URL variables which adjust automatically to the current context of the generated webpage.</p> <h3>CONCEPT 3: AUTO-ADJUSTED URL AND FILENAME VARIABLES</h3>
<p>The third essential idea of WML is the above shortly described variable adjustment concept which can be used via variable interpolation. The frontend <i>wml</i> provides a <b>-D</b> option for defining variables which get interpolated in each pass:</p>

<pre>  -DNAME=VALUE
  -DNAME~VALUE
</pre>
<p>For both forms the value can be interpolated via &lt;&quot;get-var NAME&quot;&gt; inside Pass 2 and via &quot;&lt;:=$NAME:&gt;&quot; in Pass 3. The difference between the two forms is the tricky part of adjustment here:</p>
<dl> 
<dt>&quot;-D NAME=VALUE&quot;</dt> 
<dd>Here the variable NAME gets statically set to VALUE. Each time you interpolate the variable the result is exactly VALUE.</dd> 
<dt>&quot;-D NAME~VALUE&quot;</dt> 
<dd>Here the variable NAME gets initialized with VALUE and VALUE will be treated as either a (not fully qualified) URL or filename. When you interpolate the variable the result is VALUE if the current working directory is the same as where you used the <b>-D</b> option (either where you run the frontend <i>wml</i> or a <i>.wmlrc</i> file). Else the result is VALUE relative path-adjusted for the current working directory.</dd>
</dl>
<p>On the first look this seems useless, but combined with CONCEPT 2 this provides a very essential feature. Here it provides a powerful mechanism to automatically let URLs or pathnames re-calculated for the local context. For instance when you define &quot;-DROOT~.&quot; in your top-level <i>.wmlrc</i> file then the variable &quot;ROOT&quot; will be interpolated to `&quot;.&quot;' at the top-level, to `&quot;..&quot;' at the first subdir level, to `&quot;../..&quot;' at the second subdir level, etc. Use this for creating navigation bars or URL references across subtrees.</p> <h2>MORE INFORMATION</h2>
<p>Now you've seen the various core languages of WML. For a step-by-step introduction to this functionality and to see real examples, I recommend you to read the WML tutorial in <b>wml_tutorial</b>(7) now.</p>
<p>Additionally can can step through the set of available standard include files WML ships with. Start with the top-level include file <b>wml::all</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>wml_tutorial</b>(7), <b>wml_tags</b>(7).</p>
<p><b>wml_p1_ipp</b>(3), <b>mp4h</b>(1), <b>eperl</b>(1), <b><a href="/docs/linux/man/1-m4/">m4</a></b>(1), <b>wml_p5_divert</b>(3), <b>wml_p6_asubst</b>(3), <b>wml_p7_htmlfix</b>(3), <b>wml_p8_htmlstrip</b>(3), <b>slice</b>(1).</p>
<p><b>wml::all</b>(3)</p>
