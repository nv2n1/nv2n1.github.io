---
title: "IO::Prompt(3)"
name: "io-prompt"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-prompt/"
description: "IO::Prompt – Interactively prompt for user input"
---

<p>IO::Prompt – Interactively prompt for user input</p> <h2>STATUS</h2>
<p>This module is no longer being maintained.</p>
<p>Use the IO::Prompter module instead.</p> <h2>VERSION</h2>
<p>This document describes IO::Prompt version 0.997004</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Prompt;
    while( prompt "next: " ) {
        print "You said '$_'\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>By default, this module exports a single function &quot;prompt&quot;. It prompts the user to enter some input, and returns an object that represents the user input.</p>
<p>You may specify various flags to the function to affect its behaviour; most notably, it defaults to automatically &quot;chomp&quot; the input, unless the &quot;-line&quot; flag is specified.</p>
<p>Two other functions are exported at request: &quot;hand_print&quot;, which simulates hand-typing to the console; and &quot;get_input&quot;, which is the lower-level function that actually prompts the user for a suitable input.</p>
<p>Note that this is an interim re-release. A full release with better documentation will follow in the near future. Meanwhile, please consult the <i>examples</i> directory from this module's CPAN distribution to better understand how to make use of this module.</p> <h2>INTERFACE</h2> <h3>Arguments to &quot;prompt&quot;</h3>
<p>Any argument not of the following forms is treated as part of the text of the prompt itself.</p>

<pre> Flag   Long form      Arg          Effect
 ----   ---------      ---          ------
                       &lt;str&gt;        Use &lt;str&gt; as prompt
                       &lt;filehandle&gt; Prompt to specified filehandle
                       &lt;hashref&gt;    Flatten hash entries into argument list
                                    (useful for aggregating the options below)
 -p     -prompt        &lt;str&gt;        Specify prompt explicitly
 -s     -speed         &lt;num&gt;        Simulated typing speed (seconds/char)
 -e     -echo          &lt;str&gt;        What to echo for each char typed
 -nl    -newline       &lt;str&gt;        When a newline is typed, echo &lt;str&gt; instead
 -d     -default       &lt;str&gt;        What to return if only &lt;return&gt; pressed
 -r     -require       &lt;hashref&gt;    Each value of each entry must 'smartmatch'
                                    the input else corresponding key is printed
                                    as error message:
                                     - Subs must return true when passed input
                                     - Regexes must pattern match input
                                     - Strings must eq match input
                                     - Arrays are flattened &amp; recursively matched
                                     - Hashes must return true for input as key
 -u     -until         &lt;str|rgx&gt;    Fail if input matches &lt;str|regex&gt;
        -fail_if               
 -w     -while         &lt;str|rgx&gt;    Fail unless input matches &lt;str|regex&gt;
        -okay_if       
 -m     -menu          &lt;list|hash&gt;  Show the data specified as a menu 
                                    and allow one to be selected. Enter
                                    an &lt;ESC&gt; to back up one level.
 -1     -one_char                   Return immediately after first char typed
 -x     -escape                     Pressing &lt;ESC&gt; returns &quot;\e&quot; immediately
 -raw   -raw_input                  Return only the string that was input
                                    (turns off context-sensitive features)
 -c     -clear                      Clear screen before prompt
 -f     -clear_first                Clear screen before first prompt only
 -a     -argv                       Load @ARGV from input if @ARGV empty
 -l     -line                       Don't autochomp
 -t     -tty                        Prompt to terminal no matter what
 -y     -yes                        Return true if [yY] entered, false otherwise
 -yn    -yes_no                     Return true if [yY], false if [nN]
 -Y     -Yes                        Return true if 'Y' entered, false otherwise
 -YN    -Yes_No                     Return true if 'Y', false if 'N'
 -num   -number                     Accept only valid numbers as input
 -i     -integer                    Accept only valid integers as input
</pre>
<p>Note that the underscores between words in flags like &quot;-one_char&quot; and &quot;-yes_no&quot; are optional.</p>
<p>Flags can be &quot;cuddled&quot;. For example:</p>

<pre>     prompt(&quot;next: &quot;, -tyn1s=&gt;0.2)   # -tty, -yes, -no, -one_char, -speed=&gt;0.2
</pre> <h3>&quot;Hand-written&quot; printing via &quot;hand_print()&quot;</h3>
<p>The &quot;hand_print()&quot; subroutine takes a string and prints it out in the stop-and-start manner of hand-typed text.</p> <h3>Low-level input retrieval via &quot;get_input()&quot;</h3>
<p>The &quot;get_input()&quot; subroutine is a low-level utility subroutine that takes an input filehandle, an output filehandle, a reference to a hash of options (as listed for &quot;prompt()&quot;, above) and a single prompt string. It prints the prompt and retreives the input. You almost certainly want to use &quot;prompt()&quot; instead.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Can't write prompt to read-only $_&quot;</dt> 
<dd>You specified a filehandle to which the prompt should be written, but that filehandle was not writeable. Did you pass the wrong filehandle, or open it in the wrong mode?</dd> 
<dt>&quot;Missing argument for %s option&quot;</dt> 
<dd>The flag you specified takes an argument, but you didn't provide that argument.</dd> 
<dt>&quot;Unknown flag ($s) in prompt&quot;</dt> 
<dd>The flag you specified wasn't one of those that &quot;prompt()&quot; understands. Did you misspell it, perhaps?</dd> 
<dt>&quot;Argument to -require must be hash reference&quot;</dt> 
<dd>The &quot;-require&quot; option takes a single argument that is a hash. You tried to pass it something else. Try a hash instead.</dd> 
<dt>&quot;Cannot write to terminal: %s&quot;</dt> 
 
<dt>&quot;Cannot read from terminal: %s&quot;</dt> 
<dd>&quot;prompt()&quot; attempted to access the terminal but couldn't. This may mean your environment has no &quot;/dev/tty&quot; available, in which case there isn't much you can do with this module. Sorry.</dd> 
<dt>&quot;Can't open %s: %s&quot;</dt> 
<dd>&quot;prompt()&quot; tried to read input via *ARGV from a file specified on the command-line, but the file couldn't be opened for the reason shown. This is usually either a permission problem, a non-existent file, or a mistyped filepath.</dd> 
<dt>&quot;Argument to -menu must be hash or array reference&quot;</dt> 
<dd>The &quot;-menu&quot; option requires an argument that is either an array:  <pre>    prompt -menu=&gt;['yes', 'no', 'maybe'];
    </pre> <p>or a hash:</p>  <pre>    prompt -menu=&gt;{yes=&gt;1, no=&gt;0, maybe=&gt;0.5};
    </pre> <p>or a hash of hashes (of hashes (of array))</p> </dd> 
<dt>&quot;Too many -menu items&quot;</dt> 
 
<dt>&quot;Too few -menu items&quot;</dt> 
<dd>A menu can't have fewer than 1 or more than 26 items.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>IO::Prompt requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>IO::Prompt requires the following modules:</p>
<ul> <li>version</li> <li>IO::Handle</li> <li>Term::ReadKey</li>
</ul> <h2>INCOMPATIBILITIES</h2>
<p>The module requires a /dev/tty device be available. It is therefore incompatible with any system that doesn't provide such a device.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-io-prompt@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>FAQ</h2>
<p>This is a collection of things that might help. Please send your questions that are not answered here to Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;</p> <h3>Can I use this module with ActivePerl on Windows?</h3>
<p>Up to now, the answer was 'No', but this has changed.</p>
<p>You still cannot use ActivePerl, but if you use the Cygwin environment (http://sources.redhat.com), which brings its own perl, and have the latest IO::Tty (v0.05 or later) installed, it should work (feedback appreciated).</p> <h2>THANKS</h2>
<p>My deepest gratitude to Autrijus Tang and Brian Ingerson, who have taken care of this module for the past twelve months, while I was off trekking in the highlands of Perl 6. Now it's their turn for some mountain air, I'll be looking after this module again.</p> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2005, Damian Conway &quot;&lt;DCONWAY@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
