---
title: "CIL::Mixed(3)"
name: "cil-mixed"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cil-mixed/"
description: "Getopt::Mixed – [OBSOLETE] getopt processing with both long and short options"
---

<p>Getopt::Mixed – [OBSOLETE] getopt processing with both long and short options</p> <h2>VERSION</h2>
<p>This document describes version 1.12 of Getopt::Mixed, released February 8, 2014.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Getopt::Mixed;
    Getopt::Mixed::getOptions(...option-descriptions...);
    ...examine $opt_* variables...</code></pre><p>or</p><pre><code>    use Getopt::Mixed "nextOption";
    Getopt::Mixed::init(...option-descriptions...);
    while (($option, $value) = nextOption()) {
        ...process option...
    }
    Getopt::Mixed::cleanup();</code></pre><h2>DESCRIPTION</h2>
<p><b>This module is obsolete.</b></p>
<p>This package was my response to the standard modules Getopt::Std and Getopt::Long. Std doesn't support long options, and Long didn't support short options. I wanted both, since long options are easier to remember and short options are faster to type.</p>
<p>However, years ago Getopt::Long was changed to support short options as well, and it has the huge advantage of being part of the standard Perl distribution. So, Getopt::Mixed is now effectively obsolete. I don't intend to make any more changes, but I'm leaving it available for people who have code that already uses it. For new modules, I recommend using Getopt::Long like this:</p>

<pre>    use Getopt::Long 2.17; # Released with Perl 5.005
    Getopt::Long::Configure(qw(bundling no_getopt_compat));
    GetOptions(...option-descriptions...);
</pre>
<p>This package was intended to be the &quot;Getopt-to-end-all-Getop's&quot;. It combines (I hope) flexibility and simplicity. It supports both short options (introduced by &quot;-&quot;) and long options (introduced by &quot;--&quot;). Short options which do not take an argument can be grouped together. Short options which do take an argument must be the last option in their group, because everything following the option will be considered to be its argument.</p>
<p>There are two methods for using Getopt::Mixed: the simple method and the flexible method. Both methods use the same format for option descriptions.</p> <h3>Option Descriptions</h3>
<p>The option-description arguments required by &quot;init&quot; and &quot;getOptions&quot; are strings composed of individual option descriptions. Several option descriptions can appear in the same string if they are separated by whitespace.</p>
<p>Each description consists of the option name and an optional trailing argument specifier. Option names may consist of any characters but whitespace, &quot;=&quot;, &quot;:&quot;, and &quot;&gt;&quot;.</p>
<p>Values for argument specifiers are:</p>

<pre>  &lt;none&gt;   option does not take an argument
  =s :s    option takes a mandatory (=) or optional (:) string argument
  =i :i    option takes a mandatory (=) or optional (:) integer argument
  =f :f    option takes a mandatory (=) or optional (:) real number argument
  &gt;new     option is a synonym for option `new'
</pre>
<p>The &quot;&gt;&quot; specifier is not really an argument specifier. It defines an option as being a synonym for another option. For example, &quot;a=i apples&gt;a&quot; would define <b>-a</b> as an option that requires an integer argument and <b>--apples</b> as a synonym for <b>-a</b>. Only one level of synonyms is supported, and the root option must be listed first. For example, &quot;apples&gt;a a=i&quot; and &quot;a=i apples&gt;a oranges&gt;apples&quot; are illegal; use &quot;a=i apples&gt;a oranges&gt;a&quot; if that's what you want.</p>
<p>For example, in the option description: <br/> &quot;a b=i c:s apple baker&gt;b charlie:s&quot; <br/> -a and --apple do not take arguments <br/> -b takes a mandatory integer argument <br/> --baker is a synonym for -b <br/> -c and --charlie take an optional string argument</p>
<p>If the first argument to &quot;init&quot; or &quot;getOptions&quot; is entirely non-alphanumeric characters with no whitespace, it represents the characters which can begin options.</p> <h3>User Interface</h3>
<p>From the user's perspective, short options are introduced by a dash (&quot;-&quot;) and long options are introduced by a double dash (&quot;--&quot;). Short options may be combined (&quot;-a -b&quot; can be written &quot;-ab&quot;), but an option that takes an argument must be the last one in its group, because anything following it is considered part of the argument. A double dash by itself marks the end of the options; all arguments following it are treated as normal arguments, not options. A single dash by itself is treated as a normal argument, <i>not</i> an option.</p>
<p>Long options may be abbreviated. An option <b>--all-the-time</b> could be abbreviated <b>--all</b>, <b>--a--tim</b>, or even <b>--a</b>. Note that <b>--time</b> would not work; the abbreviation must start at the beginning of the option name. If an abbreviation is ambiguous, an error message will be printed.</p>
<p>In the following examples, <b>-i</b> and <b>--int</b> take integer arguments, <b>-f</b> and <b>--float</b> take floating point arguments, and <b>-s</b> and <b>--string</b> take string arguments. All other options do not take an argument.</p>

<pre>  -i24            -f24.5               -sHello
  -i=24 --int=-27 -f=24.5 --float=0.27 -s=Hello --string=Hello
</pre>
<p>If the argument is required, it can also be separated by whitespace:</p>

<pre>  -i 24 --int -27 -f 24.5 --float 0.27 -s Hello --string Hello
</pre>
<p>Note that if the option is followed by &quot;=&quot;, whatever follows the &quot;=&quot; <i>is</i> the argument, even if it's the null string. In the example</p>

<pre>  -i= 24 -f= 24.5 -s= Hello
</pre>
<p><b>-i</b> and <b>-f</b> will cause an error, because the null string is not a number, but <b>-s</b> is perfectly legal; its argument is the null string, not &quot;Hello&quot;.</p>
<p>Remember that optional arguments <i>cannot</i> be separated from the option by whitespace.</p> <h3>The Simple Method</h3>
<p>The simple method is</p>

<pre>    use Getopt::Mixed;
    Getopt::Mixed::getOptions(...option-descriptions...);
</pre>
<p>You then examine the &quot;$opt_*&quot; variables to find out what options were specified and the @ARGV array to see what arguments are left.</p>
<p>If <b>-a</b> is an option that doesn't take an argument, then $opt_a will be set to 1 if the option is present, or left undefined if the option is not present.</p>
<p>If <b>-b</b> is an option that takes an argument, then $opt_b will be set to the value of the argument if the option is present, or left undefined if the option is not present. If the argument is optional but not supplied, $opt_b will be set to the null string.</p>
<p>Note that even if you specify that an option <i>requires</i> a string argument, you can still get the null string (if the user specifically enters it). If the option requires a numeric argument, you will never get the null string (because it isn't a number).</p>
<p>When converting the option name to a Perl identifier, any non-word characters in the name will be converted to underscores (&quot;_&quot;).</p>
<p>If the same option occurs more than once, only the last occurrence will be recorded. If that's not acceptable, you'll have to use the flexible method instead.</p> <h3>The Flexible Method</h3>
<p>The flexible method is</p>

<pre>    use Getopt::Mixed &quot;nextOption&quot;;
    Getopt::Mixed::init(...option-descriptions...);
    while (($option, $value, $pretty) = nextOption()) {
        ...process option...
    }
    Getopt::Mixed::cleanup();
</pre>
<p>This lets you process arguments one at a time. You can then handle repeated options any way you want to. It also lets you see option names with non-alphanumeric characters without any translation. This is also the only method that lets you find out what order the options and other arguments were in.</p>
<p>First, you call Getopt::Mixed::init with the option descriptions. Then, you keep calling nextOption until it returns an empty list. Finally, you call Getopt::Mixed::cleanup when you're done. The remaining (non-option) arguments will be found in @ARGV.</p>
<p>Each call to nextOption returns a list of the next option, its value, and the option as the user typed it. The value will be undefined if the option does not take an argument. The option is stripped of its starter (e.g., you get &quot;a&quot; and &quot;foo&quot;, not &quot;-a&quot; or &quot;--foo&quot;). If you want to print an error message, use the third element, which does include the option starter.</p> <h2>OTHER FUNCTIONS</h2>
<p>Getopt::Mixed provides one other function you can use. &quot;abortMsg&quot; prints its arguments on STDERR, plus your program's name and a newline. It then exits with status 1. For example, if <i>foo.pl</i> calls &quot;abortMsg&quot; like this:</p>

<pre>  Getopt::Mixed::abortMsg(&quot;Error&quot;);
</pre>
<p>The output will be:</p>

<pre>  foo.pl: Error
</pre> <h2>CUSTOMIZATION</h2>
<p>There are several customization variables you can set. All of these variables should be set <i>after</i> calling Getopt::Mixed::init and <i>before</i> calling nextOption.</p>
<p>If you set any of these variables, you <i>must</i> check the version number first. The easiest way to do this is like this:</p>

<pre>    use Getopt::Mixed 1.006;
</pre>
<p>If you are using the simple method, and you want to set these variables, you'll need to call init before calling getOptions, like this:</p>

<pre>    use Getopt::Mixed 1.006;
    Getopt::Mixed::init(...option-descriptions...);
    ...set configuration variables...
    Getopt::Mixed::getOptions();      # IMPORTANT: no parameters
</pre>
<dl> 
<dt>$order</dt> 
<dd>$order can be set to $REQUIRE_ORDER, $PERMUTE, or $RETURN_IN_ORDER. The default is $REQUIRE_ORDER if the environment variable POSIXLY_CORRECT has been set, $PERMUTE otherwise. <p>$REQUIRE_ORDER means that no options can follow the first argument which isn't an option.</p> <p>$PERMUTE means that all options are treated as if they preceded all other arguments.</p> <p>$RETURN_IN_ORDER means that all arguments maintain their ordering. When nextOption is called, and the next argument is not an option, it returns the null string as the option and the argument as the value. nextOption never returns the null list until all the arguments have been processed.</p> </dd> 
<dt>$ignoreCase</dt> 
<dd>Ignore case when matching options. Default is 1 unless the option descriptions contain an upper-case letter.</dd> 
<dt>$optionStart</dt> 
<dd>A string of characters that can start options. Default is &quot;-&quot;.</dd> 
<dt>$badOption</dt> 
<dd>A reference to a function that is called when an unrecognized option is encountered. The function receives three arguments. $_[0] is the position in @ARGV where the option came from. $_[1] is the option as the user typed it (including the option start character). $_[2] is either undef or a string describing the reason the option was not recognized (Currently, the only possible value is 'ambiguous', for a long option with several possible matches). The option has already been removed from @ARGV. To put it back, you can say:  <pre>    splice(@ARGV,$_[0],0,$_[1]);
    </pre> <p>The function can do anything you want to @ARGV. It should return whatever you want nextOption to return.</p> <p>The default is a function that prints an error message and exits the program.</p> </dd> 
<dt>$checkArg</dt> 
<dd>A reference to a function that is called to make sure the argument type is correct. The function receives four arguments. $_[0] is the position in @ARGV where the option came from. $_[1] is the text following the option, or undefined if there was no text following the option. $_[2] is the name of the option as the user typed it (including the option start character), suitable for error messages. $_[3] is the argument type specifier. <p>The function can do anything you want to @ARGV. It should return the value for this option.</p> <p>The default is a function that prints an error message and exits the program if the argument is not the right type for the option. You can also adjust the behavior of the default function by changing $intRegexp or $floatRegexp.</p> </dd> 
<dt>$intRegexp</dt> 
<dd>A regular expression that matches an integer. Default is '^[-+]?\d+$', which matches a string of digits preceded by an optional sign. Unlike the other configuration variables, this cannot be changed after nextOption is called, because the pattern is compiled only once.</dd> 
<dt>$floatRegexp</dt> 
<dd>A regular expression that matches a floating point number. Default is '^[-+]?(\d*\.?\d+|\d+\.)$', which matches the following formats: &quot;123&quot;, &quot;123.&quot;, &quot;123.45&quot;, and &quot;.123&quot; (plus an optional sign). It does not match exponential notation. Unlike the other configuration variables, this cannot be changed after nextOption is called, because the pattern is compiled only once.</dd> 
<dt>$typeChars</dt> 
<dd>A string of the characters which are legal argument types. The default is 'sif', for String, Integer, and Floating point arguments. The string should consist only of letters. Upper case letters are discouraged, since this will hamper the case-folding of options. If you change this, you should set $checkType to a function that will check arguments of your new type. Unlike the other configuration variables, this must be set <i>before</i> calling <b>init()</b>, and cannot be changed afterwards.</dd> 
<dt>$checkType</dt> 
<dd>If you add new types to $typeChars, you should set this to a function which will check arguments of the new types.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Getopt::Long</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Getopt::Mixed requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>This document should be expanded.</li> <li>A long option must be at least two characters long. Sorry.</li> <li>The &quot;!&quot; argument specifier of Getopt::Long is not supported, but you could have options <b>--foo</b> and <b>--nofoo</b> and then do something like:  <pre>    $opt_foo = 0 if $opt_nofoo;
    </pre> </li> <li>The &quot;@&quot; argument specifier of Getopt::Long is not supported. If you want your values pushed into an array, you'll have to use nextOption and do it yourself.</li>
</ul> <h2>AUTHOR</h2>
<p>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Getopt-Mixed AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Getopt-Mixed&gt;.</p>
<p>You can follow or contribute to Getopt::Mixed's development at &lt;http://github.com/madsen/getopt-mixed&gt;.</p>
<p>Thanks are also due to Andreas Koenig for helping Getopt::Mixed conform to the standards for Perl modules and for answering a bunch of questions. Any remaining deficiencies are my fault.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 1995 by Christopher J. Madsen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
