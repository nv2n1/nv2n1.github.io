---
title: "HTML::FormatExternal(3)"
name: "html-formatexternal"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formatexternal/"
description: "HTML::FormatExternal – HTML to text formatting using external programs"
---

<p>HTML::FormatExternal – HTML to text formatting using external programs</p> <h2>DESCRIPTION</h2>
<p>This is a collection of formatter modules which turn HTML into plain text by dumping it through the respective external programs.</p>

<pre>    HTML::FormatText::Elinks
    HTML::FormatText::Html2text
    HTML::FormatText::Links
    HTML::FormatText::Lynx
    HTML::FormatText::Netrik
    HTML::FormatText::Vilistextum
    HTML::FormatText::W3m
    HTML::FormatText::Zen
</pre>
<p>The module interfaces are compatible with &quot;HTML::Formatter&quot; modules such as &quot;HTML::FormatText&quot;, but the external programs do all the work.</p>
<p>Common formatting options are used where possible, such as &quot;leftmargin&quot; and &quot;rightmargin&quot;. So just by switching the class you can use a different program (or the plain &quot;HTML::FormatText&quot;) according to personal preference, or strengths and weaknesses, or what you've got.</p>
<p>There's nothing particularly difficult about piping through these programs, but a unified interface hides details like how to set margins and how to force input or output charsets.</p> <h2>FUNCTIONS</h2>
<p>Each of the classes above provide the following functions. The &quot;XXX&quot; in the class names here is a placeholder for any of &quot;Elinks&quot;, &quot;Lynx&quot;, etc as above.</p>
<p>See <i>examples/demo.pl</i> in the HTML-FormatExternal sources for a complete sample program.</p> <h3>Formatter Compatible Functions</h3>
<dl> 
<dt>&quot;$text = HTML::FormatText::XXX-&gt;format_file ($filename, key=&gt;value,...)&quot;</dt> 
 
<dt>&quot;$text = HTML::FormatText::XXX-&gt;format_string ($html_string, key=&gt;value,...)&quot;</dt> 
<dd>Run the formatter program over a file or string with the given options and return the formatted result as a string. See &quot;OPTIONS&quot; below for possible key/value options. For example,  <pre>    $text = HTML::FormatText::Lynx-&gt;format_file ('/my/file.html');
    $text = HTML::FormatText::W3m-&gt;format_string
      ('&lt;html&gt;&lt;body&gt; &lt;p&gt; Hello world! &lt;/p &lt;/body&gt;&lt;/html&gt;');
    </pre> <p>format_file() ensures any $filename is interpreted as a filename (by escaping as necessary against however the programs interpret command line arguments).</p> </dd> 
<dt>&quot;$formatter = HTML::FormatText::XXX-&gt;new (key=&gt;value, ...)&quot;</dt> 
<dd>Create a formatter object with the given options. In the current implementation an object doesn't do much more than remember the options for future use.  <pre>    $formatter = HTML::FormatText::Elinks-&gt;new(rightmargin =&gt; 60);
    </pre> </dd> 
<dt>&quot;$text = $formatter-&gt;format ($tree_or_string)&quot;</dt> 
<dd>Run the $formatter program on a &quot;HTML::TreeBuilder&quot; tree or a string, using the options in $formatter, and return the result as a string. <p>A TreeBuilder argument (ie. a &quot;HTML::Element&quot;) is accepted for compatibility with &quot;HTML::Formatter&quot;. The tree is simply turned into a string with &quot;$tree-&gt;as_HTML&quot; to pass to the program, so if you've got a string already then give that instead of a tree.</p> <p>&quot;HTML::Element&quot; itself has a format() method (see &quot;format&quot; in HTML::Element) which runs a given $formatter. A &quot;HTML::FormatExternal&quot; object can be used for $formatter.</p>  <pre>    $text = $tree-&gt;format($formatter);
    # which dispatches to
    $text = $formatter-&gt;format($tree);
    </pre> </dd>
</dl> <h3>Extra Functions</h3>
<p>The following are extra methods not available in the plain &quot;HTML::FormatText&quot;.</p>
<dl> 
<dt>&quot;HTML::FormatText::XXX-&gt;program_version ()&quot;</dt> 
 
<dt>&quot;HTML::FormatText::XXX-&gt;program_full_version ()&quot;</dt> 
 
<dt>&quot;$formatter-&gt;program_version ()&quot;</dt> 
 
<dt>&quot;$formatter-&gt;program_full_version ()&quot;</dt> 
<dd>Return the version number of the formatter program as reported by its &quot;--version&quot; or similar option. If the formatter program is not available then return &quot;undef&quot;. <p>program_version() is the bare version number, perhaps with &quot;beta&quot; or similar indication. program_full_version() is the entire version output, which may include build options, copyright notice, etc.</p>  <pre>    $str = HTML::FormatText::Lynx-&gt;program_version();
    # eg. &quot;2.8.7dev.10&quot;
    $str = HTML::FormatText::W3m-&gt;program_full_version();
    # eg. &quot;w3m version w3m/0.5.2, options lang=en,m17n,image,...&quot;
    </pre> <p>The version number of the respective Perl module itself is available in the usual way (see &quot;VERSION&quot; in UNIVERSAL).</p>  <pre>    $modulever = HTML::FormatText::Netrik-&gt;VERSION;
    $modulever = $formatter-&gt;VERSION
    </pre> </dd>
</dl> <h2>CHARSETS</h2>
<p>File or byte string input is by default interpreted by the programs in their usual ways. This should mean HTML Latin-1 but user configurations might override that and some programs recognise a &quot;&lt;meta&gt;&quot; charset declaration or a Unicode BOM. The &quot;input_charset&quot; option below can force the input charset.</p>
<p>Perl wide-character input string is encoded and passed to the program in whatever way it best understands. Usually this is UTF-8 but in some cases it is entitized instead. The &quot;input_charset&quot; option can force the input charset to use if for some reason UTF-8 is not best.</p>
<p>The output string is either bytes or wide chars. By default output is the same as input, so wide char string input gives wide output and byte input string or file input gives byte output. The &quot;output_wide&quot; option can force the output type (and is the way to get wide chars back from format_file()).</p>
<p>Byte output is whatever the program produces. Its default might be the locale charset or other user configuration which suits direct display to the user's terminal. The &quot;output_charset&quot; option can force the output to be certain or to be ready for further processing.</p>
<p>Wide char output is done by choosing the best output charset the program can do and decoding its output. Usually this means UTF-8 but some of the programs may only have less. The &quot;output_charset&quot; option can force the charset used and decoded. If it's something less than UTF-8 then some programs might for example give ASCII art approximations of otherwise unrepresentable characters.</p>
<p>Byte input is usual for HTML downloaded from a HTTP server or from a MIME email and the headers have the &quot;input_charset&quot; which applies. Byte output is good to go straight out to a tty or back to more MIME etc. The input and output charsets could differ if a server gives something other than what you want for final output.</p>
<p>Wide chars are most convenient for crunching text within Perl. The default wide input giving wide output is designed to be transparent for this.</p>
<p>For reference, if a &quot;HTML::Element&quot; tree contains wide char strings then its usual as_HTML() method, which is used by format() above, produces wide char HTML so the formatters here give wide char text. Actually as_HTML() produces all ASCII because its default behaviour is to entitize anything &quot;unsafe&quot;, but it's still a wide char string so the formatted output text is wide.</p> <h2>OPTIONS</h2>
<p>The following options can be given to the constructor or to the formatting methods. The defaults are whatever the respective programs do. The programs generally read their config files when dumping so the defaults and formatting details may follow the user's personal preferences. Usually this is a good thing.</p>
<dl> 
<dt>&quot;leftmargin =&gt; INTEGER&quot;</dt> 
 
<dt>&quot;rightmargin =&gt; INTEGER&quot;</dt> 
<dd>The column numbers for the left and right hand ends of the text. &quot;leftmargin&quot; 0 means no padding on the left. &quot;rightmargin&quot; is the text width, so for instance 60 would mean the longest line is 60 characters (inclusive of any &quot;leftmargin&quot;). These options are compatible with &quot;HTML::FormatText&quot;. <p>&quot;rightmargin&quot; is not necessarily a hard limit. Some of the programs will exceed it in a HTML literal &quot;&lt;pre&gt;&quot;, or a run of &quot;&amp;nbsp;&quot; or similar.</p> </dd> 
<dt>&quot;input_charset =&gt; STRING&quot;</dt> 
<dd>Force the HTML input to be interpreted as bytes of the given charset, irrespective of locale, user configuration, &quot;&lt;meta&gt;&quot; in the HTML, etc.</dd> 
<dt>&quot;output_charset =&gt; STRING&quot;</dt> 
<dd>Force the text output to be encoded as the given charset. The default varies among the programs, but usually defaults to the locale.</dd> 
<dt>&quot;output_wide =&gt; 0,1,&quot;as_input&quot;&quot;</dt> 
<dd>Select output string as wide characters rather than bytes. The default is &quot;as_input&quot; which means a wide char input string results in a wide char output string and a byte input or file input is byte output. See &quot;CHARSETS&quot; above for how wide characters work. <p>Bytes or wide chars output can be forced by 0 or 1 respectively. For example to get wide char output when formatting a file,</p>  <pre>    $wide_char_text = HTML::FormatText::W3m-&gt;format_file
                       ('/my/file.html', output_wide =&gt; 1);
    </pre> </dd> 
<dt>&quot;base =&gt; STRING&quot;</dt> 
<dd>Set the base URL for any relative links within the HTML (similar to &quot;HTML::FormatText::WithLinks&quot;). Usually this should be the location the HTML was downloaded from. <p>If the document contains its own &quot;&lt;base&gt;&quot; setting then currently the document takes precedence. Only Lynx and Elinks display absolutized link targets and the option has no effect on the other programs.</p> </dd>
</dl> <h2>TAINT MODE</h2>
<p>The formatter modules can be used under &quot;perl -T&quot; taint mode. They run external programs so it's necessary to untaint $ENV{PATH} in the usual way per &quot;Cleaning Up Your Path&quot; in perlsec.</p>
<p>The formatted text strings returned are always tainted, on the basis that they use or include data from outside the Perl program. The program_version() and program_full_version() strings are tainted too.</p> <h2>BUGS</h2>
<p>&quot;leftmargin&quot; is implemented by adding spaces to the program output. For byte output it this is ASCII spaces and that will be badly wrong for unusual output like UTF-16 which is not a byte superset of ASCII. For wide char output the margin is applied after decoding to wide chars so is correct. It'd be better to ask the programs to do the margin but their options for that are poor.</p>
<p>There's nothing done with errors or warning messages from the programs. Generally they make a best effort on doubtful HTML, but fatal errors like bad options or missing libraries ought to be somehow trapped.</p> <h2>OTHER POSSIBILITIES</h2>
<p>&quot;elinks&quot; (from Aug 2008 onwards) and &quot;netrik&quot; can produce ANSI escapes for colours, underline, etc, and &quot;html2text&quot; and &quot;lynx&quot; can produce tty style backspace overstriking. This might be good for text destined for a tty or further crunching. Perhaps an &quot;ansi&quot; or &quot;tty&quot; option could enable this, where possible, but for now it's deliberately turned off in those programs to keep the default as plain text.</p> <h2>SEE ALSO</h2>
<p>HTML::FormatText::Elinks, HTML::FormatText::Html2text, HTML::FormatText::Links, HTML::FormatText::Netrik, HTML::FormatText::Lynx, HTML::FormatText::Vilistextum, HTML::FormatText::W3m, HTML::FormatText::Zen</p>
<p>HTML::FormatText, HTML::FormatText::WithLinks, HTML::FormatText::WithLinks::AndTables</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/html-formatexternal/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008, 2009, 2010, 2011, 2012, 2013, 2015 Kevin Ryde</p>
<p>HTML-FormatExternal is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>HTML-FormatExternal is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with HTML-FormatExternal. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
