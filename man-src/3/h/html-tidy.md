---
title: "HTML::Tidy(3)"
name: "html-tidy"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-tidy/"
description: "HTML::Tidy – (X)HTML validation in a Perl object"
---

<p>HTML::Tidy – (X)HTML validation in a Perl object</p> <h2>VERSION</h2>
<p>Version 1.60</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Tidy;
    my $tidy = HTML::Tidy-&gt;new( {config_file =&gt; 'path/to/config'} );
    $tidy-&gt;ignore( type =&gt; TIDY_WARNING, type =&gt; TIDY_INFO );
    $tidy-&gt;parse( "foo.html", $contents_of_foo );
    for my $message ( $tidy-&gt;messages ) {
        print $message-&gt;as_string;
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::Tidy&quot; is an HTML checker in a handy dandy object. It's meant as a replacement for HTML::Lint. If you're currently an HTML::Lint user looking to migrate, see the section &quot;Converting from HTML::Lint&quot;.</p> <h2>EXPORTS</h2>
<p>Message types &quot;TIDY_ERROR&quot;, &quot;TIDY_WARNING&quot; and &quot;TIDY_INFO&quot;.</p>
<p>Everything else is an object method.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Create an HTML::Tidy object.</p>

<pre>    my $tidy = HTML::Tidy-&gt;new();
</pre>
<p>Optionally you can give a hashref of configuration parms.</p>

<pre>    my $tidy = HTML::Tidy-&gt;new( {config_file =&gt; 'path/to/tidy.cfg'} );
</pre>
<p>This configuration file will be read and used when you clean or parse an HTML file.</p>
<p>You can also pass options directly to tidyp.</p>

<pre>    my $tidy = HTML::Tidy-&gt;new( {
                                    output_xhtml =&gt; 1,
                                    tidy_mark =&gt; 0,
                                } );
</pre>
<p>See &quot;tidyp -help-config&quot; for the list of options supported by tidyp.</p>
<p>The following options are not supported by &quot;HTML::Tidy&quot;:</p>
<dl> 
<dt>•</dt> 
<dd>quiet</dd>
</dl> <h3><b>messages()</b></h3>
<p>Returns the messages accumulated.</p> <h3><b>clear_messages()</b></h3>
<p>Clears the list of messages, in case you want to print and clear, print and clear. If you don't clear the messages, then each time you call <b>parse()</b> you'll be accumulating more in the list.</p> <h3>ignore( parm =&gt; value [, parm =&gt; value ] )</h3>
<p>Specify types of messages to ignore. Note that the ignore flags must be set <b>before</b> calling parse(). You can call ignore() as many times as necessary to set up all your restrictions; the options will stack up.</p>
<ul> <li>type =&gt; TIDY_INFO|TIDY_WARNING|TIDY_ERROR <p>Specifies the type of messages you want to ignore, either info or warnings or errors. If you wanted, you could call ignore on all three and get no messages at all.</p>  <pre>    $tidy-&gt;ignore( type =&gt; TIDY_WARNING );
    </pre> </li> <li>text =&gt; qr/regex/</li> <li>text =&gt; [ qr/regex1/, qr/regex2/, ... ] <p>Checks the text of the message against the specified regex or regexes, and ignores the message if there's a match. The value for the <i>text</i> parm may be either a regex, or a reference to a list of regexes.</p>  <pre>    $tidy-&gt;ignore( text =&gt; qr/DOCTYPE/ );
    $tidy-&gt;ignore( text =&gt; [ qr/unsupported/, qr/proprietary/i ] );
    </pre> </li>
</ul> <h3>parse( $filename, $str [, $str...] )</h3>
<p>Parses a string, or list of strings, that make up a single HTML file.</p>
<p>The <i>$filename</i><i></i> parm is only used as an identifier for your use. The file is not actually read and opened.</p>
<p>Returns true if all went OK, or false if there was some problem calling tidy, or parsing tidy's output.</p> <h3>clean( $str [, $str...] )</h3>
<p>Cleans a string, or list of strings, that make up a single HTML file.</p>
<p>Returns the cleaned string as a single string.</p> <h3><b>tidyp_version()</b></h3> <h3><b>libtidyp_version()</b></h3>
<p>Returns the version of the underling tidyp library.</p> <h2>INSTALLING TIDYP</h2>
<p>&quot;HTML::Tidy&quot; requires that &quot;tidyp&quot; be installed on your system. You can obtain tidyp through your distribution's package manager (make sure you install the development package with headers), or from the tidyp Git repository at &lt;http://github.com/petdance/tidyp&gt;.</p> <h2>CONVERTING FROM &quot;HTML::Lint&quot;</h2>
<p>&quot;HTML::Tidy&quot; is different from &quot;HTML::Lint&quot; in a number of crucial ways.</p>
<ul> <li>It's not pure Perl <p>&quot;HTML::Tidy&quot; is mostly a happy wrapper around tidyp.</p> </li> <li>The real work is done by someone else <p>Changes to tidyp may come down the pipe that I don't have control over. That's the price we pay for having it do a darn good job.</p> </li> <li>It's no longer bundled with its &quot;Test::&quot; counterpart <p>HTML::Lint came bundled with &quot;Test::HTML::Lint&quot;, but Test::HTML::Tidy is a separate distribution. This saves the people who don't want the &quot;Test::&quot; framework from pulling it in, and all its prerequisite modules.</p> </li>
</ul> <h2>BUGS &amp; FEEDBACK</h2>
<p>Please report any bugs or feature requests at the issue tracker on github &lt;http://github.com/petdance/html-tidy/issues&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>Please do NOT use &lt;http://rt.cpan.org&gt;.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc HTML::Tidy
</pre>
<p>You can also look for information at:</p>
<ul> <li>HTML::Tidy's issue queue at github <p>&lt;http://github.com/petdance/html-tidy/issues&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/HTML-Tidy&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/HTML-Tidy&gt;</p> </li> <li>search.cpan.org <p>&lt;http://search.cpan.org/dist/HTML-Tidy&gt;</p> </li> <li>Git source code repository <p>&lt;http://github.com/petdance/html-tidy&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Rufus Cable, Jonathan Rockway, and Robert Bachmann for contributions.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;&lt;andy at petdance.com&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2005-2017 by Andy Lester</p>
<p>This library is free software. You mean modify or distribute it under the Artistic License v2.0.</p>
