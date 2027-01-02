---
title: "Regexp::Debugger(3)"
name: "regexp-debugger"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-debugger/"
description: "Regexp::Debugger – Visually debug regexes in-place"
---

<p>Regexp::Debugger – Visually debug regexes in-place</p> <h2>VERSION</h2>
<p>This document describes Regexp::Debugger version 0.002007</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Debugger;</code></pre><h2>DESCRIPTION</h2>
<p>When you load this module, any regex in the same lexical scope will be visually (and interactively) debugged as it matches.</p> <h2>INTERFACE</h2>
<p>The module itself provides no API. You load it and the debugger is automatically activated in that lexical scope.</p>
<p>The debugger offers the following commands:</p>
<dl> 
<dt>&quot;?&quot;</dt> 
<dd>: Print a help message listing these commands</dd> 
<dt>&quot;s&quot;</dt> 
<dd>: Step forward (stepping into any named subpattern calls)</dd> 
<dt>&quot;n&quot;</dt> 
<dd>: Step forward (stepping <i>over</i> any named subpattern calls)</dd> 
<dt>&quot;-&quot;</dt> 
<dd>: Step backward (stepping into any named subpattern calls)</dd> 
<dt>&quot;p&quot;</dt> 
<dd>: Step backward (stepping <i>over</i> any named subpattern calls)</dd> 
<dt>&quot;r&quot;</dt> 
<dd>: Continue forward until the end of the current (sub)pattern</dd> 
<dt>&quot;m&quot;</dt> 
<dd>: Continue forward to the next regex component that matches</dd> 
<dt>&quot;M&quot;</dt> 
<dd>: Continue forward to the next regex component that matches <br/> in the current (sub)pattern (i.e. silently stepping over <br/> any named subpattern calls)</dd> 
<dt>&quot;f&quot;</dt> 
<dd>: Continue forward to the next regex component that fails <br/> to match something</dd> 
<dt>&quot;F&quot;</dt> 
<dd>: Continue forward to the next regex component that fails <br/> to match something in the current (sub)pattern <br/> (i.e. silently stepping over any named subpattern calls)</dd> 
<dt>&quot;c&quot;</dt> 
<dd>: Continue forward until the entire regex matches <br/> or completely backtracks</dd> 
<dt>&quot;C&quot;</dt> 
<dd>: Continue forward until the entire regex matches <br/> or completely backtracks, silently stepping over <br/> any named subroutine calls</dd> 
<dt>&quot;R&quot;</dt> 
<dd>: Rewind to the start of the entire match</dd> 
<dt>&quot;&lt;RETURN&gt;/&lt;ENTER&gt;&quot;</dt> 
<dd>: Repeat the previous command</dd> 
<dt>&quot;v&quot;</dt> 
<dd>: Switch to regex/string visualization mode</dd> 
<dt>&quot;h&quot;</dt> 
<dd>: Switch to heatmapped visualization mode</dd> 
<dt>&quot;e&quot;</dt> 
<dd>: Switch to the event log</dd> 
<dt>&quot;j&quot;</dt> 
<dd>: Switch to the underlying JSON data</dd> 
<dt>&quot;d&quot;</dt> 
<dd>: Describe each component of the regex in detail</dd> 
<dt>&quot;V&quot;</dt> 
 
<dt>&quot;H&quot;</dt> 
 
<dt>&quot;E&quot;</dt> 
 
<dt>&quot;J&quot;</dt> 
 
<dt>&quot;D&quot;</dt> 
<dd>: Take a snapshot of the corresponding display mode. <p>When prompted for a filename:</p> </dd>
</dl> <dl> 
<dt>&quot;&lt;RET&gt;&quot;</dt> 
<dd>...prints the snapshot to the terminal</dd> 
<dt>&quot;&lt;TAB&gt;&quot;</dt> 
<dd>...prints the snapshot to a file named &quot;./rxrx_<i>DISPLAY_MODE</i>_<i>TIMESTAMP</i>&quot;</dd> 
<dt>Anything else</dt> 
<dd>...prints the snapshot to that file</dd>
</dl> 
<dl> 
<dt>&quot;q&quot;</dt> 
<dd>: Quit the debugger and finish matching this regex <br/> without any further visualization. The program <br/> continues to execute and other regexes may <br/> still be debugged.</dd> 
<dt>&quot;x&quot;</dt> 
<dd>: Exit the debugger and the entire program immediately.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>You can configure the debugger by setting up a <i>.rxrx</i> file in in the current directory or in your home directory. This configuration consists of single-line <i>key</i>:<i>value</i> pairs (everything else in the file is silently ignored).</p> <h3>Display mode configuration</h3>
<p>If the &quot;'display'&quot; key is specified, the debugger starts in that mode. The four available modes are:</p>

<pre>    # Show dynamic visualization of matching (the default)...
    display : visual
    # Show dynamic heatmap visualization of matching...
    display : heatmap
    # Show multi-line matching event log...
    display : events
    # Show JSON encoding of matching process...
    display : JSON
</pre> <h3>Whitespace display configuration</h3>
<p>Normally, the debugger compacts whitespaces in the regex down to a single space character, but you can configure that with the &quot;show_ws&quot; key:</p>

<pre>    # Compact whitespace and comments to a single space (the default)...
    show_ws : compact
    # Compact whitespace, but show comments, newlines (\n), and tabs (\t)...
    show_ws : visible
    # Don't compact whitespace, and show newlines and tabs as \n and \t...
    show_ws : original
</pre> <h3>Colour configuration</h3>
<p>The following keys reconfigure the colours with which the debugger displays various information:</p>
<p><i>Colours for debugging information</i></p>
<ul> <li>&quot;try_col&quot; <p>The colour in which attempts to match part of the regex are reported</p> </li> <li>&quot;match_col&quot; <p>The colour in which successful matches of part of the regex are reported</p> </li> <li>&quot;fail_col&quot; <p>The colour in which unsuccessful matches of part of the regex are reported</p> </li> <li>&quot;ws_col&quot; <p>The colour in which special characters (such as &quot;\n&quot;, &quot;\t&quot;, &quot;\e&quot;, etc.) are reported (as single letters: 'n', 't', 'e', etc.)</p> </li> <li>&quot;info_col&quot; <p>The colour in which other information is reported</p> </li>
</ul>
<p><i>Colours for regex descriptions</i></p>
<ul> <li>&quot;desc_regex_col&quot; <p>The colour in which components of the regex are displayed</p> </li> <li>&quot;desc_text_col&quot; <p>The colour in which descriptions of regex components are displayed</p> </li> <li>&quot;desc_sep_col&quot; <p>The colour in which separators between component descriptions are displayed.</p> </li>
</ul>
<p><i>Colours for heatmaps</i></p>
<p>Any key that starts with &quot;heatmap&quot;... is treated as a specifier for an equal part of the total range of each heatmap.</p>
<p>These names are sorted (numerically, if possible; otherwise alphabetically) and the corresponding values are then used to display equal percentiles from the heatmap.</p>
<p>For example (using numeric sorting):</p>

<pre>    heatmap_0_colour      : cyan   on_black   #  0-33rd  percentile
    heatmap_50_colour     : yellow on_black   # 34-66th  percentile
    heatmap_100_colour    : red    on_black   # 67-100th percentile
</pre>
<p>Or, equivalently (using alphabetic sorting):</p>

<pre>    heatmap_infrequent    : cyan   on_black   #  0-33rd  percentile
    heatmap_more_frequent : yellow on_black   # 34-66th  percentile
    heatmap_very_frequent : red    on_black   # 67-100th percentile
</pre>
<p><i>Colour specifications</i></p>
<p>The colour values that may be used in any of the above colour specifications are any combination of the following (i.e. the colour specifiers supported by the Term::ANSIColor module):</p>

<pre>         clear           reset             bold            dark
         faint           underline         underscore      blink
         reverse         concealed
         black           red               green           yellow
         blue            magenta           cyan            white
         bright_black    bright_red        bright_green    bright_yellow
         bright_blue     bright_magenta    bright_cyan     bright_white
         on_black        on_red            on_green        on_yellow
         on_blue         on_magenta        on_cyan         on_white
         on_bright_black on_bright_red     on_bright_green on_bright_yellow
         on_bright_blue  on_bright_magenta on_bright_cyan  on_bright_white
</pre>
<p>The default colour configurations are:</p>

<pre>    try_col    :  bold magenta  on_black
    match_col  :  bold cyan     on_black
    fail_col   :       yellow   on_red
    ws_col     :  bold blue     underline
    info_col   :       white    on_black
    desc_regex_col  :  white    on_black
    desc_text_col   :  cyan     on_black
    desc_sep_col    :  blue     on_black underline
    heatmap__20th_percentile  :  white   on_black
    heatmap__40th_percentile  :  cyan    on_blue
    heatmap__60th_percentile  :  blue    on_cyan
    heatmap__80th_percentile  :  red     on_yellow
    heatmap_100th_percentile  :  yellow  on_red
</pre> <h3>Output configuration</h3>
<p>Normally Regexp::Debugger sends its visualizations to the terminal and expects input from the same device.</p>
<p>However, you can configure the module to output its information (in standard JSON format) to a nominated file instead, using the 'save_to' option:</p>

<pre>    save_to : filename_to_save_data_to.json
</pre>
<p>Data saved in this way may be re-animated using the &quot;rxrx&quot; utility, or by calling &quot;Regexp::Debugger::rxrx()&quot; directly. (See: &quot;COMMAND-LINE DEBUGGING&quot; for details).</p> <h3>Configuration API</h3>
<p>You can also configure the debugger on a program-by-program basis, by passing any of the above key/value pairs when the module is loaded.</p>
<p>For example:</p>

<pre>    use Regexp::Debugger  fail =&gt; 'bold red',  whitespace =&gt; 'compact';
</pre>
<p>Note that any configuration specified in the user's <i>.rxrx</i> file is overridden by an explicit specification of this type.</p>
<p>The commonest use of this mechanism is to dump regex debugging information from an non-interactive program:</p>

<pre>    use Regexp::Debugger  save_to =&gt; 'regex_debugged.json';
</pre>
<p>Note that, when 'save_to' is specified within a program, the value supplied does not have to be a string specifying the filename. You can also provide an actual filehandle (or equivalent). For example:</p>

<pre>    use Regexp::Debugger save_to =&gt; IO::Socket::INET-&gt;new(
                                        Proto     =&gt; &quot;tcp&quot;,
                                        PeerAddr  =&gt; 'localhost:666',
                                    );
</pre> <h2>COMMAND-LINE DEBUGGING</h2>
<p>The module provides a non-exported subroutine (&quot;rxrx()&quot;) that implements a useful command-line regex debugging utility.</p>
<p>The utility can be invoked with:</p>

<pre>    perl -MRegexp::Debugger -E 'Regexp::Debugger::rxrx\(@ARGV\)'
</pre>
<p>which is usually aliased in the shell to &quot;rxrx&quot; (and will be referred to by that name hereafter).</p> <h3>Regex debugging REPL</h3>
<p>When called without any arguments, &quot;rxrx&quot; initiates a simple REPL that allows the user to type in regexes and strings and debug matches between them:</p>
<ul> <li>Any line starting with a &quot;/&quot; is treated as a new regex to match with. The closing &quot;/&quot; may be omitted. If the closing &quot;/&quot; is supplied, any one or more of the following flags may be specified immediately after it: &quot;x&quot;, &quot;i&quot;, &quot;m&quot;, &quot;s&quot;, &quot;a&quot;, &quot;u&quot;, &quot;d&quot;, &quot;l&quot;.</li> <li>Any line starting with a &quot;+/&quot; is treated as the first line of a new multi- line regex to match with. Subsequent lines are added to the regex until the closing &quot;/&quot; is encountered. Any one or more of the following flags may be specified immediately after the closing &quot;/&quot;: &quot;x&quot;, &quot;i&quot;, &quot;m&quot;, &quot;s&quot;, &quot;a&quot;, &quot;u&quot;, &quot;d&quot;, &quot;l&quot;.</li> <li>Any line starting with a &quot;'&quot; or &quot;&quot;&quot; is treated as a new string to match against. The corresponding closing delimiter may be omitted.</li> <li>Any line beginning with &quot;m&quot; causes the REPL to match the current regex against the current string, visualizing the match in the usual way.</li> <li>Any line beginning with &quot;g&quot; causes the REPL to exhaustively match the current regex against the current string (i.e. as if the regex had a /g flag), visualizing all the matches in the usual way.</li> <li>Any line beginning with &quot;d&quot; causes the REPL to display a detailed decomposition and explanation of the current regex.</li> <li>Any line beginning with &quot;q&quot; or &quot;x&quot; causes the REPL to quit and exit.</li> <li>Any line beginning with &quot;?&quot; invokes the help listing for the REPL.</li>
</ul>
<p>If the IO::Prompter module (version 0.004 or later) is available, the input process remembers its history, which you can recall by typing &quot;CTRL-R&quot;. Repeated &quot;CTRL-R&quot;'s step successively backwards through earlier inputs. &quot;CTRL-N&quot; steps successfully forward again. You can then use &quot;CTRL-B&quot;/&quot;CTRL-F&quot;/&quot;CTRL-A&quot;/&quot;CTRL-E&quot; to move the cursor around the line of recalled input, to delete or insert characters. This is useful for modifying and retrying a recently entered regex or string.</p> <h3>Debugging regexes from a dumped session</h3>
<p>When called with a filename, &quot;rxrx&quot; first checks whether the file contains a JSON dump of a previous debugging, in which case it replays the visualization of that regex match interactively.</p>
<p>This is useful for debugging non-interactive programs where the 'save_to' option was used (see &quot;Output configuration&quot; and &quot;Configuration API&quot;).</p>
<p>In this mode, all the features of the interactive debugger (as listed under &quot;INTERFACE&quot;) are fully available: you can step forwards and backwards through the match, skip to the successful submatch or a breakpoint, swap visualization modes, and take snapshots.</p> <h3>Wrap-around regex debugging</h3>
<p>When called with the name of a file that does <i>not</i> contain a JSON dump, &quot;rxrx&quot; attempts to execute the file as a Perl program, with Regexp::Debugger enabled at the top level. In other words:</p>

<pre>    rxrx prog.pl
</pre>
<p>is a convenient shorthand for:</p>

<pre>    perl -MRegexp::Debugger prog.pl
</pre> <h2>LIMITATIONS</h2> <h3>&quot;/x&quot;-mode comments</h3>
<p>Due to limitations in the Perl &quot;overload::constant()&quot; mechanism, the current implementation cannot always distinguish whether a regex has an external /x modifier (and hence, what whitespace and comment characters mean). Whitespace is handled correctly in almost all cases, but comments are sometimes not.</p>
<p>When processing a &quot;# comment to end of line&quot; within a regex, the module currently assumes a &quot;/x&quot; is in effect at start of the regex (unless that assumption causes the regex to fail to compile). This will sometimes cause erroneous behaviour if an unescaped &quot;#&quot; is used in a non-&quot;/x&quot; regex.</p>
<p>Unfortunately, this limitation is unlikely to be fully removed in a future release, unless an additional flag-detection mechanism is added to &quot;overload::constant()&quot;.</p>
<p>Note, however, that this limitation does not affect the handling of comments in &quot;(?x:...)&quot; blocks or of literal &quot;#&quot; in &quot;(?-x:...)&quot; blocks within a regex. These are always correctly handled, which means that explicitly using either of these blocks is a reliable workaround. Alternatively, there is no problem if you always use the &quot;/x&quot; modifier on every debugged regex (for example, via &quot;use re '/x'&quot;). Nor if you explicitly escape every literal &quot;#&quot; (i.e. write it as &quot;\#&quot;).</p>
<p>As regards whitespace, the one case where the current implementation does not always correctly infer behaviour is where whitespace is used to separate a repetition qualifier from the atom it qualifies in a non-&quot;/x&quot; regex, such as:</p>

<pre>    / x + /
</pre>
<p>Because the module defaults to assuming that regexes always have &quot;/x&quot; applied, this is always interpreted as:</p>

<pre>    /\ x+\ /x
</pre>
<p>rather than what it really is, namely:</p>

<pre>    /\ x\ +\ /
</pre>
<p>The most reliable workaround for the time being is either to always use &quot;/x&quot; on any regex, or never to separate repetition qualifiers from their preceding atoms.</p> <h3>Multiple 'save_to' with the same target</h3>
<p>At present, making the same file the target of two successive &quot;save_to&quot; requests causes the second JSON data structure to overwrite the first.</p>
<p>This limitation will be removed in a subsequent release (but this will certainly involve a small change to the structure of the JSON data that is written, even when only one &quot;save_to&quot; is specified).</p> <h3>Variable interpolations</h3>
<p>The module handles the interpolation of strings correctly, expanding them in-place before debugging begins.</p>
<p>However, it currently does not correctly handle the interpolation of &quot;qr&quot;'d regexes. That is, this:</p>

<pre>    use Regexp::Debugger;
    my $ident = qr{ [^\W\d]\w* }x;      # a qr'd regex...
    $str =~ m{ ($ident) : (.*) }xms;    # ...interpolated into another regex
</pre>
<p>does not work correctly...and usually will not even compile.</p>
<p>It is expected that this limitation will be removed in a future release, however it may only be possible to fix the problem for more recent versions of Perl (i.e. 5.14 and later) in which the regex engine is re-entrant.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Odd number of configuration args after &quot;use Regexp::Debugger&quot;&quot;</dt> 
<dd>The module expects configuration arguments (see &quot;Configuration API&quot;) to be passed as &quot;key =&gt; value&quot; pairs. You passed something else.</dd> 
<dt>&quot;Unknown 'show_ws' option: %s&quot;</dt> 
<dd>The only valid options for the 'show_ws' configuration option are 'compact', 'visible', or 'original'. You specified something else (or misspelled one of the above).</dd> 
<dt>&quot;Unknown 'display' option: %s&quot;</dt> 
<dd>The only valid options for the 'display' configuration option are 'visual' or 'heatmap' or 'events' or 'JSON'. You specified something else (or misspelled one of the above).</dd> 
<dt>&quot;Invalid 'save_to' option: %s (%s)&quot;</dt> 
<dd>The value associated with the 'save_to' option is expected to be a filehandle opened for writing, or else a string containing the name of a file that can be opened for writing. You either passed an unopened filehandle, an unwritable filename, or something that wasn't a plausible file. Alternatively, if you passed a filepath, was the directory not accessible to, or writeable by, you?</dd> 
<dt>&quot;Possible typo in %s&quot;</dt> 
<dd>Prior to executing each regex, the module checks for common regex problems that can be detected statically. For example, it looks for the two most common typos made when defining and calling independent subpatterns. Namely: writing &quot;(&lt;NAME&gt;...)&quot; instead of &quot;(?&lt;NAME&gt;...)&quot; and &quot;(&amp;SUBPAT)&quot; instead of &quot;(?&amp;SUBPAT)&quot; <p>To silence these warnings, just fix the typos.</p> <p>Or, if the constructs are intentional, change &quot;(&lt;NAME&gt;...)&quot; to &quot;(\&lt;NAME&gt;...)&quot; and &quot;(&amp;SUBPAT)&quot; to &quot;(\&amp;SUBPAT)&quot;</p> </dd>
</dl> <h2>DEPENDENCIES</h2>
<p>This module only works with Perl 5.10.1 and later.</p>
<p>The following modules are used when available:</p>
<dl> 
<dt>Term::ANSIColor</dt> 
<dd>Text colouring only works if this module can be loaded. Otherwise, all output will be monochromatic.</dd> 
<dt>Win32::Console::ANSI</dt> 
<dd>Under Windows, text colouring also requires that this module can be loaded. Otherwise, all output will be monochromatic.</dd> 
<dt>File::HomeDir</dt> 
<dd>If it can't find a useful value for $ENV{HOME}, Regexp::Debugger attempts to use this module to determine the user's home directory, in order to search for a <i>.rxrx</i> config file.</dd> 
<dt>JSON::XS</dt> 
 
<dt>JSON</dt> 
 
<dt>JSON::DWIW</dt> 
 
<dt>JSON::Syck</dt> 
<dd>JSON output (i.e. for the 'save_to' option) is only possible if one of these modules can be loaded. Otherwise, all JSON output will default to an empty &quot;{}&quot;.</dd> 
<dt>Term::ReadKey</dt> 
<dd>Single-character interactions only work if this module can be loaded. Otherwise, all command interactions will require a &quot;&lt;RETURN&gt;&quot; after them.</dd> 
<dt>Time::HiRes</dt> 
<dd>Autogenerated timestamps (e.g. for snapshots) will only be sub-second accurate if this module can be loaded. Otherwise, all timestamps will only be to the nearest second.</dd>
</dl> <h2>INCOMPATIBILITIES</h2>
<p>None reported, but this module will almost certainly not play nicely with any other that modifies regexes using &quot;overload::constant&quot;.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-regexp-debugger@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2011-2012, Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
