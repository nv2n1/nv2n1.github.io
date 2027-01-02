---
title: "TAP::Formatter::HTML(3)"
name: "tap-formatter-html"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-formatter-html/"
description: "TAP::Formatter::HTML – TAP Test Harness output delegate for html output"
---

<p>TAP::Formatter::HTML – TAP Test Harness output delegate for html output</p> <h2>SYNOPSIS</h2>
<pre><code> ##
 ## command-line usage (alpha):
 ##
 prove -m -Q -P HTML=outfile:out.html,css_uri:style.css,js_uri:foo.js,force_inline_css:0
 # backwards compat usage:
 prove -m -Q --formatter=TAP::Formatter::HTML &gt;output.html
 # for more detail:
 perldoc App::Prove::Plugin::HTML
 ##
 ## perl usage:
 ##
 use TAP::Harness;
 my @tests = glob( 't/*.t' );
 my $harness = TAP::Harness-&gt;new({ formatter_class =&gt; 'TAP::Formatter::HTML',
                                   merge =&gt; 1 });
 $harness-&gt;runtests( @tests );
 # prints HTML to STDOUT by default
 # or if you really don't want STDERR merged in:
 my $harness = TAP::Harness-&gt;new({ formatter_class =&gt; 'TAP::Formatter::HTML' });
 # to use a custom formatter:
 my $fmt = TAP::Formatter::HTML-&gt;new;
 $fmt-&gt;css_uris([])-&gt;inline_css( $my_css )
     -&gt;js_uris(['http://mysite.com/jquery.js', 'http://mysite.com/custom.js'])
     -&gt;inline_js( '$(div.summary).hide()' );
 my $harness = TAP::Harness-&gt;new({ formatter =&gt; $fmt, merge =&gt; 1 });
 # to output HTML to a file[handle]:
 $fmt-&gt;output_fh( $fh );
 $fmt-&gt;output_file( '/tmp/foo.html' );
 # you can use your own customized templates too:
 $fmt-&gt;template('custom.tt2')
     -&gt;template_processor( Template-&gt;new )
     -&gt;force_inline_css(0)
     -&gt;force_inline_js(0);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides HTML output formatting for TAP::Harness (a replacement for Test::Harness. It is largely based on ideas from TAP::Test::HTMLMatrix (which was built on Test::Harness and thus had a few limitations - hence this module). For sample output, see:</p>
<p>&lt;http://www.spurkis.org/TAP-Formatter-HTML/test-output.html&gt;</p>
<p>This module is targeted at all users of automated test suites. It's meant to make reading test results easier, giving you a visual summary of your test suite and letting you drill down into individual failures (which will hopefully make testing more likely to happen at your organization ;-).</p>
<p>The design goals are:</p>
<ul> <li><i>easy to use</i> <p>Once you've got your test report, it should be obvious how to use it.</p> </li> <li><i>helpful</i> <p>It should be helpful by pointing out <i>where</i> &amp; <i>why</i> your test suite is breaking. If you've written your tests well, it should give you enough info to start tracking down the issue.</p> </li> <li><i>easy to install</i> <p>Eg: should be a clean install from CPAN, and you shouldn't need to modify your existing test suite to get up &amp; running, though <i>you will need to stop using</i> <i>Test::Harness unfortunately</i>.</p> </li> <li><i>work out of the box</i> <p>You shouldn't need to do any custom-coding to get it working - the default configuration &amp; templates should be enough to get started with. Once installed it should be a matter of running:</p>  <pre> % prove -m -Q --formatter=TAP::Formatter::HTML &gt;output.html
    </pre> <p>From your project's home dir, and opening the resulting file.</p> </li> <li><i>easy to configure</i> <p>You should be able to configure &amp; customize it to suit your needs. As such, css, javascript and templates are all configurable.</p> </li>
</ul> <h2>METHODS</h2> <h3>CONSTRUCTOR</h3>
<p><i>new</i></p>

<pre>  my $fmt = $class-&gt;new({ %args });
</pre> <h3>ACCESSORS</h3>
<p>All chaining accessors:</p>
<p><i>verbosity</i></p>

<pre>  $fmt-&gt;verbosity( [ $v ] )
</pre>
<p>Verbosity level, as defined in &quot;new&quot; in TAP::Harness:</p>

<pre>     1   verbose        Print individual test results (and more) to STDOUT.
     0   normal
    -1   quiet          Suppress some test output (eg: test failures).
    -2   really quiet   Suppress everything to STDOUT but the HTML report.
    -3   silent         Suppress all output to STDOUT, including the HTML report.
</pre>
<p>Note that the report is also available via &quot;html&quot;. You can also provide a custom &quot;output_fh&quot; (aka &quot;output_file&quot;) that will be used instead of &quot;stdout&quot;, even if <i>silent</i> is on.</p>
<p><i>stdout</i></p>

<pre>  $fmt-&gt;stdout( [ \*FH ] );
</pre>
<p>An IO::Handle filehandle for catching standard output. Defaults to &quot;STDOUT&quot;.</p>
<p><i>output_fh</i></p>

<pre>  $fmt-&gt;output_fh( [ \*FH ] );
</pre>
<p>An IO::Handle filehandle for printing the HTML report to. Defaults to the same object as &quot;stdout&quot;.</p>
<p><b>Note:</b> If &quot;verbosity&quot; is set to &quot;silent&quot;, printing to &quot;output_fh&quot; will still occur. (that is, assuming you've opened a different file, <b>not</b> &quot;STDOUT&quot;).</p>
<p><i>output_file</i></p>

<pre>  $fmt-&gt;output_file( $file_name )
</pre>
<p>Not strictly an accessor - this is a shortcut for setting &quot;output_fh&quot;, equivalent to:</p>

<pre>  $fmt-&gt;output_fh( IO::File-&gt;new( $file_name, 'w' ) );
</pre>
<p>You can set this with the &quot;TAP_FORMATTER_HTML_OUTFILE=/path/to/file&quot; environment variable</p>
<p><i>escape_output</i></p>

<pre>  $fmt-&gt;escape_output( [ $boolean ] );
</pre>
<p>If set, all output to &quot;stdout&quot; is escaped. This is probably only useful if you're testing the formatter. Defaults to 0.</p>
<p><i>html</i></p>

<pre>  $fmt-&gt;html( [ \$html ] );
</pre>
<p>This is a reference to the scalar containing the html generated on the last test run. Useful if you have &quot;verbosity&quot; set to &quot;silent&quot;, and have not provided a custom &quot;output_fh&quot; to write the report to.</p>
<p><i>tests</i></p>

<pre>  $fmt-&gt;tests( [ \@test_files ] )
</pre>
<p>A list of test files we're running, set by TAP::Parser.</p>
<p><i>session_class</i></p>

<pre>  $fmt-&gt;session_class( [ $class ] )
</pre>
<p>Class to use for TAP::Parser test sessions. You probably won't need to use this unless you're hacking or sub-classing the formatter. Defaults to TAP::Formatter::HTML::Session.</p>
<p><i>sessions</i></p>

<pre>  $fmt-&gt;sessions( [ \@sessions ] )
</pre>
<p>Test sessions added by TAP::Parser. You probably won't need to use this unless you're hacking or sub-classing the formatter.</p>
<p><i>template_processor</i></p>

<pre>  $fmt-&gt;template_processor( [ $processor ] )
</pre>
<p>The template processor to use. Defaults to a TT2 Template processor with the following config:</p>

<pre>  COMPILE_DIR  =&gt; catdir( tempdir(), 'TAP-Formatter-HTML' ),
  COMPILE_EXT  =&gt; '.ttc',
  INCLUDE_PATH =&gt; parent directory TAP::Formatter::HTML was loaded from
</pre>
<p>Note: INCLUDE_PATH used to be set to: &quot;join(':', @INC)&quot; but this was causing issues on systems with &gt; 64 dirs in @INC. See RT #74364 for details.</p>
<p><i>template</i></p>

<pre>  $fmt-&gt;template( [ $file_name ] )
</pre>
<p>The template file to load. Defaults to &quot;TAP/Formatter/HTML/default_report.tt2&quot;.</p>
<p>You can set this with the &quot;TAP_FORMATTER_HTML_TEMPLATE=/path/to.tt&quot; environment variable.</p>
<p><i>css_uris</i></p>

<pre>  $fmt-&gt;css_uris( [ \@uris ] )
</pre>
<p>A list of URIs (or strings) to include as external stylesheets in &lt;style&gt; tags in the head of the document. Defaults to:</p>

<pre>  ['file:TAP/Formatter/HTML/default_report.css'];
</pre>
<p>You can set this with the &quot;TAP_FORMATTER_HTML_CSS_URIS=/path/to.css:/another/path.css&quot; environment variable.</p>
<p>If you're using Win32, please see &quot;WIN32 URIS&quot;.</p>
<p><i>js_uris</i></p>

<pre>  $fmt-&gt;js_uris( [ \@uris ] )
</pre>
<p>A list of URIs (or strings) to include as external stylesheets in &lt;script&gt; tags in the head of the document. Defaults to:</p>

<pre>  ['file:TAP/Formatter/HTML/default_report.js'];
</pre>
<p>You can set this with the &quot;TAP_FORMATTER_HTML_JS_URIS=/path/to.js:/another/path.js&quot; environment variable.</p>
<p>If you're using Win32, please see &quot;WIN32 URIS&quot;.</p>
<p><i>inline_css</i></p>

<pre>  $fmt-&gt;inline_css( [ $css ] )
</pre>
<p>If set, the formatter will include the CSS code in a &lt;style&gt; tag in the head of the document.</p>
<p><i>inline_js</i></p>

<pre>  $fmt-&gt;inline_js( [ $javascript ] )
</pre>
<p>If set, the formatter will include the JavaScript code in a &lt;script&gt; tag in the head of the document.</p>
<p><i>minify</i></p>

<pre>  $fmt-&gt;minify( [ $boolean ] )
</pre>
<p>If set, the formatter will attempt to reduce the size of the generated report, they can get pretty big if you're not careful! Defaults to 1 (true).</p>
<p><b>Note:</b> This currently just means... <i>remove tabs at start of a line</i>. It may be extended in the future.</p>
<p><i>abs_file_paths</i></p>

<pre>  $fmt-&gt;abs_file_paths( [ $ boolean ] )
</pre>
<p>If set, the formatter will attempt to convert any relative <i>file</i> JS &amp; css URI's listed in &quot;css_uris&quot; &amp; &quot;js_uris&quot; to absolute paths. This is handy if you'll be sending moving the HTML output around on your harddisk, (but not so handy if you move it to another machine - see &quot;force_inline_css&quot;). Defaults to <i>1</i>.</p>
<p><i>force_inline_css</i></p>

<pre>  $fmt-&gt;force_inline_css( [ $boolean ] )
</pre>
<p>If set, the formatter will attempt to slurp in any <i>file</i> css URI's listed in &quot;css_uris&quot;, and append them to &quot;inline_css&quot;. This is handy if you'll be sending the output around - that way you don't have to send a CSS file too. Defaults to <i>1</i>.</p>
<p>You can set this with the &quot;TAP_FORMATTER_HTML_FORCE_INLINE_CSS=0|1&quot; environment variable.</p>
<p><i>force_inline_js( [ </i><i>$boolean</i><i> ] )</i></p>
<p>If set, the formatter will attempt to slurp in any <i>file</i> javascript URI's listed in &quot;js_uris&quot;, and append them to &quot;inline_js&quot;. This is handy if you'll be sending the output around - that way you don't have to send javascript files too.</p>
<p>Note that including jquery inline doesn't work with some browsers, haven't investigated why. Defaults to <i>0</i>.</p>
<p>You can set this with the &quot;TAP_FORMATTER_HTML_FORCE_INLINE_JS=0|1&quot; environment variable.</p>
<p><i>color</i></p>
<p>This method is for &quot;TAP::Harness&quot; API compatibility only. It does nothing.</p> <h3>API METHODS</h3>
<p><i>summary</i></p>

<pre>  $html = $fmt-&gt;summary( $aggregator )
</pre>
<p>&quot;summary&quot; produces a summary report after all tests are run. $aggregator should be a TAP::Parser::Aggregator.</p>
<p>This calls:</p>

<pre>  $fmt-&gt;template_processor-&gt;process( $params )
</pre>
<p>Where $params is a data structure containing:</p>

<pre>  report      =&gt; %test_report
  js_uris     =&gt; @js_uris
  css_uris    =&gt; @js_uris
  inline_js   =&gt; $inline_js
  inline_css  =&gt; $inline_css
  formatter   =&gt; %formatter_info
</pre>
<p>The &quot;report&quot; is the most complicated data structure, and will sooner or later be documented in &quot;CUSTOMIZING&quot;.</p> <h2>CUSTOMIZING</h2>
<p>This section is not yet written. Please look through the code if you want to customize the templates, or sub-class.</p>
<p>You can use environment variables to customize the behaviour of TFH:</p>

<pre>  TAP_FORMATTER_HTML_OUTFILE=/path/to/file
  TAP_FORMATTER_HTML_FORCE_INLINE_CSS=0|1
  TAP_FORMATTER_HTML_FORCE_INLINE_JS=0|1
  TAP_FORMATTER_HTML_CSS_URIS=/path/to.css:/another/path.css
  TAP_FORMATTER_HTML_JS_URIS=/path/to.js:/another/path.js
  TAP_FORMATTER_HTML_TEMPLATE=/path/to.tt
</pre>
<p>This should save you from having to write custom code for simple cases.</p> <h2>WIN32 URIS</h2>
<p>This module tries to do the right thing when fed Win32 File <i>paths</i> as File URIs to both &quot;css_uris&quot; and &quot;js_uris&quot;, eg:</p>

<pre>  C:\some\path
  file:///C:\some\path
</pre>
<p>While I could lecture you what a valid file URI is and point you at:</p>
<p>http://blogs.msdn.com/ie/archive/2006/12/06/file-uris-in-windows.aspx</p>
<p>Which basically says the above are invalid URIs, and you should use:</p>

<pre>  file:///C:/some/path
  # ie: no backslashes
</pre>
<p>I also realize it's convenient to chuck in a Win32 file path, as you can on Unix. So if you're running under Win32, &quot;TAP::Formatter::HTML&quot; will look for a signature 'X:\', '\' or 'file:' at the start of each URI to see if you are referring to a file or another type of URI.</p>
<p>Note that you must use '&quot;file:///C:\blah&quot;' with <i>3 slashes</i> otherwise '&quot;C:&quot;' will become your <i>host</i>, which is probably not what you want. See URI::file for more details.</p>
<p>I realize this is a pretty basic algorithm, but it should handle most cases. If it doesn't work for you, you can always construct a valid File URI instead.</p> <h2>BUGS</h2>
<p>Please use http://rt.cpan.org to report any issues. Patches are welcome.</p> <h2>CONTRIBUTING</h2>
<p>Use github:</p>
<p>&lt;https://github.com/spurkis/TAP-Formatter-HTML&gt;</p> <h2>AUTHOR</h2>
<p>Steve Purkis &lt;spurkis@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2012 Steve Purkis &lt;spurkis@cpan.org&gt;, S Purkis Consulting Ltd. All rights reserved.</p>
<p>This module is released under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Examples in the &quot;examples&quot; directory and here:</p>
<p>&lt;http://www.spurkis.org/TAP-Formatter-HTML/test-output.html&gt;, &lt;http://www.spurkis.org/TAP-Formatter-HTML/DBD-SQLite-example.html&gt;, &lt;http://www.spurkis.org/TAP-Formatter-HTML/Template-example.html&gt;</p>
<p>prove - TAP::Harness's new cmdline utility. It's great, use it!</p>
<p>App::Prove::Plugin::HTML - the prove interface for this module.</p>
<p>Test::TAP::HTMLMatrix - the inspiration for this module. Many good ideas were borrowed from it.</p>
<p>TAP::Formatter::Console - the default TAP formatter used by TAP::Harness</p>
