---
title: "Parse::DebControl(3)"
name: "parse-debcontrol"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-debcontrol/"
description: "Parse::DebControl – Easy OO parsing of debian control-like files"
---

<p>Parse::DebControl – Easy OO parsing of debian control-like files</p> <h2>SYNOPSIS</h2>
<pre><code>        use Parse::DebControl
        $parser = new Parse::DebControl;
        $data = $parser-&gt;parse_mem($control_data, $options);
        $data = $parser-&gt;parse_file('./debian/control', $options);
        $data = $parser-&gt;parse_web($url, $options);
        $writer = new Parse::DebControl;
        $string = $writer-&gt;write_mem($singlestanza);
        $string = $writer-&gt;write_mem([$stanza1, $stanza2]);
        $writer-&gt;write_file($filename, $singlestanza, $options);
        $writer-&gt;write_file($filename, [$stanza1, $stanza2], $options);
        $writer-&gt;write_file($handle, $singlestanza, $options);
        $writer-&gt;write_file($handle, [$stanza1, $stanza2], $options);
        $parser-&gt;DEBUG();</code></pre><h2>DESCRIPTION</h2>
<pre>        Parse::DebControl is an easy OO way to parse debian control files and 
        other colon separated key-value pairs. It's specifically designed
        to handle the format used in Debian control files, template files, and
        the cache files used by dpkg.
        For basic format information see:
        http://www.debian.org/doc/debian-policy/ch-controlfields.html#s-controlsyntax
        This module does not actually do any intelligence with the file content
        (because there are a lot of files in this format), but merely handles
        the format. It can handle simple control files, or files hundreds of lines 
        long efficiently and easily.
</pre> <h3>Class Methods</h3>
<ul> <li>&quot;new()&quot;</li> <li>&quot;new(<i>$debug</i>)&quot; <p>Returns a new Parse::DebControl object. If a true parameter <i></i><i>$debug</i><i></i> is passed in, it turns on debugging, similar to a call to &quot;DEBUG()&quot; (see below);</p> </li> <li>&quot;parse_file($control_filename,<i>$options</i>)&quot; <p>Takes a filename as a scalar and an optional hashref of options (see below). Will parse as much as it can, warning (if &quot;DEBUG&quot;ing is turned on) on parsing errors.</p> <p>Returns an array of hashrefs, containing the data in the control file, split up by stanza. Stanzas are deliniated by newlines, and multi-line fields are expressed as such post-parsing. Single periods are treated as special extra newline deliniators, per convention. Whitespace is also stripped off of lines as to make it less-easy to make mistakes with hand-written conf files).</p> <p>The options hashref can take parameters as follows. Setting the string to true enables the option.</p>  <pre>        useTieIxHash - Instead of an array of regular hashrefs, uses Tie::IxHash-
                based hashrefs
        discardCase  - Remove all case items from keys (not values)             
        stripComments - Remove all commented lines in standard #comment format.
                Literal #'s are represented by ##. For instance
                Hello there #this is a comment
                Hello there, I like ##CCCCCC as a grey.
                The first is a comment, the second is a literal &quot;#&quot;.
        verbMultiLine - Keep the description AS IS, and no not collapse leading
                spaces or dots as newlines. This also keeps whitespace from being
                stripped off the end of lines.
        tryGzip - Attempt to expand the data chunk with gzip first. If the text is
                already expanded (ie: plain text), parsing will continue normally. 
                This could optionally be turned on for all items in the future, but
                it is off by default so we don't have to scrub over all the text for
                performance reasons.
    singleBlock - Only parse the first block of data and return it. This is
        useful when you have possible &quot;junk&quot; data after the metadata.
    strict - Tries to parse obeying the strict rules for real debian control files.
        This will force comment stripping for debian/control (must start line) and for
        other files will check if a field may span multiple lines.
    allowUnknownFields - In strict mode, allow unknown fields.
    type - If the strict option is chosen, then this parameter defines what format
        we have. Available formats is:
            - debian/control
            - DEBIAN/control
            - .dsc
            - .changes
    </pre> </li> <li>&quot;parse_mem($control_data, <i>$options</i>)&quot; <p>Similar to &quot;parse_file&quot;, except takes data as a scalar. Returns the same array of hashrefs as &quot;parse_file&quot;. The options hashref is the same as &quot;parse_file&quot; as well; see above.</p> </li> <li>&quot;parse_web($url, <i>$options</i>)&quot; <p>Similar to the other parse_* functions, this pulls down a control file from the web and attempts to parse it. For options and return values, see &quot;parse_file&quot;, above</p> </li> <li>&quot;write_file($filename, $data, <i>$options</i>)&quot;</li> <li>&quot;write_file($handle, $data)&quot;</li> <li>&quot;write_file($filename, [$data1, $data2, $data3], <i>$options</i>)&quot;</li> <li>&quot;write_file($handle, [$data, $data2, $data3])&quot; <p>This function takes a filename or a handle and writes the data out. The data can be given as a single hashref or as an arrayref of hashrefs. It will then write it out in a format that it can parse. The order is dependent on your hash sorting order. If you care, use Tie::IxHash. Remember for reading back in, the module doesn't care.</p> <p>The <i></i><i>$options</i><i></i> hashref can contain one of the following two items:</p>  <pre>        addNewline - At the end of the last stanza, add an additional newline.
        appendFile  - (default) Write to the end of the file
        clobberFile - Overwrite the file given.
        gzip - Compress the data with gzip before writing
    </pre> <p>Since you determine the mode of your filehandle, passing it along with an options hashref obviously won't do anything; rather, it is ignored.</p> <p>The <i>addNewline</i> option solves a situation where if you are writing stanzas to a file in a loop (such as logging with this module), then the data will be streamed together, and won't parse back in correctly. It is possible that this is the behavior that you want (if you wanted to write one key at a time), so it is optional.</p> <p>This function returns the number of bytes written to the file, undef otherwise.</p> </li> <li>&quot;write_mem($data)&quot;</li> <li>&quot;write_mem([$data1,$data2,$data3])&quot;; <p>This function works similarly to the &quot;write_file&quot; method, except it returns the control structure as a scalar, instead of writing it to a file. There is no <i></i><i>%options</i><i></i> for this file (yet);</p> </li> <li>&quot;DEBUG()&quot; <p>Turns on debugging. Calling it with no parameter or a true parameter turns on verbose &quot;warn()&quot;ings. Calling it with a false parameter turns it off. It is useful for nailing down any format or internal problems.</p> </li>
</ul> <h2>CHANGES</h2>
<p><b>Version 2.005</b> - January 13th, 2004</p>
<ul> <li>More generic test suite fix for earlier versions of Test::More</li> <li>Updated copyright statement</li>
</ul>
<p><b>Version 2.004</b> - January 12th, 2004</p>
<ul> <li>More documentation formatting and typo fixes</li> <li>CHANGES file now generated automatically</li> <li>Fixes for potential test suite failure in Pod::Coverage run</li> <li>Adds the &quot;addNewline&quot; option to write_file to solve the streaming stanza problem.</li> <li>Adds tests for the addNewline option</li>
</ul>
<p><b>Version 2.003</b> - January 6th, 2004</p>
<ul> <li>Added optional Test::Pod test</li> <li>Skips potential Win32 test failure in the module where it wants to write to /tmp.</li> <li>Added optional Pod::Coverage test</li>
</ul>
<p><b>Version 2.002</b> - October 7th, 2003</p>
<dl> 
<dt>•</dt> 
<dd>No code changes. Fixes to test suite</dd>
</dl>
<p><b>Version 2.001</b> - September 11th, 2003</p>
<ul> <li>Cleaned up more POD errors</li> <li>Added tests for file writing</li> <li>Fixed bug where write_file ignored the gzip parameter</li>
</ul>
<p><b>Version 2.0</b> - September 5th, 2003</p>
<ul> <li>Version increase.</li> <li>Added gzip support (with the tryGzip option), so that compresses control files can be parsed on the fly</li> <li>Added gzip support for writing of control files</li> <li>Added parse_web to snag files right off the web. Useful for things such as apt's Sources.gz and Packages.gz</li>
</ul>
<p><b>Version 1.10b</b> - September 2nd, 2003</p>
<dl> 
<dt>•</dt> 
<dd>Documentation fix for ## vs # in stripComments</dd>
</dl>
<p><b>Version 1.10</b> - September 2nd, 2003</p>
<ul> <li>Documentation fixes, as pointed out by pudge</li> <li>Adds a feature to stripComments where ## will get interpolated as a literal pound sign, as suggested by pudge.</li>
</ul>
<p><b>Version 1.9</b> - July 24th, 2003</p>
<ul> <li>Fix for warning for edge case (uninitialized value in chomp)</li> <li>Tests for CRLF</li>
</ul>
<p><b>Version 1.8</b> - July 11th, 2003</p>
<dl> 
<dt>•</dt> 
<dd>By default, we now strip off whitespace unless verbMultiLine is in place. This makes sense for things like conf files where trailing whitespace has no meaning. Thanks to pudge for reporting this.</dd>
</dl>
<p><b>Version 1.7</b> - June 25th, 2003</p>
<ul> <li>POD documentation error noticed again by Frank Lichtenheld</li> <li>Also by Frank, applied a patch to add a &quot;verbMultiLine&quot; option so that we can hand multiline fields back unparsed.</li> <li>Slightly expanded test suite to cover new features</li>
</ul>
<p><b>Version 1.6.1</b> - June 9th, 2003</p>
<dl> 
<dt>•</dt> 
<dd>POD cleanups noticed by Frank Lichtenheld. Thank you, Frank.</dd>
</dl>
<p><b>Version 1.6</b> - June 2nd, 2003</p>
<ul> <li>Cleaned up some warnings when you pass in empty hashrefs or arrayrefs</li> <li>Added stripComments setting</li> <li>Cleaned up POD errors</li>
</ul>
<p><b>Version 1.5</b> - May 8th, 2003</p>
<ul> <li>Added a line to quash errors with undef hashkeys and writing</li> <li>Fixed the Makefile.PL to straighten up DebControl.pm being in the wrong dir</li>
</ul>
<p><b>Version 1.4</b> - April 30th, 2003</p>
<dl> 
<dt>•</dt> 
<dd>Removed exports as they were unnecessary. Many thanks to pudge, who pointed this out.</dd>
</dl>
<p><b>Version 1.3</b> - April 28th, 2003</p>
<dl> 
<dt>•</dt> 
<dd>Fixed a bug where writing blank stanzas would throw a warning. Fix found and supplied by Nate Oostendorp.</dd>
</dl>
<p><b>Version 1.2b</b> - April 25th, 2003</p>
<p>Fixed:</p>
<dl> 
<dt>•</dt> 
<dd>A bug in the test suite where IxHash was not disabled in 40write.t. Thanks to Jeroen Latour from cpan-testers for the report.</dd>
</dl>
<p><b>Version 1.2</b> - April 24th, 2003</p>
<p>Fixed:</p>
<dl> 
<dt>•</dt> 
<dd>A bug in IxHash support where multiple stanzas might be out of order</dd>
</dl>
<p><b>Version 1.1</b> - April 23rd, 2003</p>
<p>Added:</p>
<ul> <li>Writing support</li> <li>Tie::IxHash support</li> <li>Case insensitive reading support</li>
</ul>
<p><b>Version 1.0</b> - April 23rd, 2003</p>
<dl> 
<dt>•</dt> 
<dd>This is the initial public release for CPAN, so everything is new.</dd>
</dl> <h2>BUGS</h2>
<p>The module will let you parse otherwise illegal key-value pairs and pairs with spaces. Badly formed stanzas will do things like overwrite duplicate keys, etc. This is your problem.</p>
<p>As of 1.10, the module uses advanced regexp's to figure out about comments. If the tests fail, then stripComments won't work on your earlier perl version (should be fine on 5.6.0+)</p> <h2>TODO</h2>
<p>Change the name over to the Debian:: namespace, probably as Debian::ControlFormat. This will happen as soon as the project that uses this module reaches stability, and we can do some minor tweaks.</p> <h2>COPYRIGHT</h2>
<p>Parse::DebControl is copyright 2003,2004 Jay Bonci &lt;jaybonci@cpan.org&gt;. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
