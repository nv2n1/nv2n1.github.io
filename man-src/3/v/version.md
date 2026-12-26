---
title: "version(3)"
name: "version"
section: "3"
letter: "v"
url: "/docs/linux/man/3-version/"
description: "version – Perl extension for Version Objects"
---

<p>version – Perl extension for Version Objects</p> <h2>SYNOPSIS</h2>
<pre><code>  # Parsing version strings (decimal or dotted-decimal)
  use version 0.77; # get latest bug-fixes and API
  $ver = version-&gt;parse($string)
  # Declaring a dotted-decimal $VERSION (keep on one line!)
  use version; our $VERSION = version-&gt;declare("v1.2.3"); # formal
  use version; our $VERSION = qv("v1.2.3");               # deprecated
  use version; our $VERSION = qv("v1.2_3");               # deprecated
  # Declaring an old-style decimal $VERSION (use quotes!)
  our $VERSION = "1.0203";                                # recommended
  use version; our $VERSION = version-&gt;parse("1.0203");   # formal
  use version; our $VERSION = version-&gt;parse("1.02_03");  # alpha
  # Comparing mixed version styles (decimals, dotted-decimals, objects)
  if ( version-&gt;parse($v1) == version-&gt;parse($v2) ) {
    # do stuff
  }
  # Sorting mixed version styles
  @ordered = sort { version-&gt;parse($a) &lt;=&gt; version-&gt;parse($b) } @list;</code></pre><h2>DESCRIPTION</h2>
<p>Version objects were added to Perl in 5.10. This module implements version objects for older version of Perl and provides the version object API for all versions of Perl. All previous releases before 0.74 are deprecated and should not be used due to incompatible API changes. Version 0.77 introduces the new 'parse' and 'declare' methods to standardize usage. You are strongly urged to set 0.77 as a minimum in your code, e.g.</p>

<pre>  use version 0.77; # even for Perl v.5.10.0
</pre> <h2>TYPES OF VERSION OBJECTS</h2>
<p>There are two different types of version objects, corresponding to the two different styles of versions in use:</p>
<dl> 
<dt>Decimal Versions</dt> 
<dd>The classic floating-point number $VERSION. The advantage to this style is that you don't need to do anything special, just type a number into your source file. Quoting is recommended, as it ensures that trailing zeroes (&quot;1.50&quot;) are preserved in any warnings or other output.</dd> 
<dt>Dotted Decimal Versions</dt> 
<dd>The more modern form of version assignment, with 3 (or potentially more) integers separated by decimal points (e.g. v1.2.3). This is the form that Perl itself has used since 5.6.0 was released. The leading 'v' is now strongly recommended for clarity, and will throw a warning in a future release if omitted. A leading 'v' character is required to pass the &quot;<b>is_strict()</b>&quot; test.</dd>
</dl> <h2>DECLARING VERSIONS</h2>
<p>If you have a module that uses a decimal $VERSION (floating point), and you do not intend to ever change that, this module is not for you. There is nothing that version.pm gains you over a simple $VERSION assignment:</p>

<pre>  our $VERSION = &quot;1.02&quot;;
</pre>
<p>Since Perl v5.10.0 includes the version.pm comparison logic anyways, you don't need to do anything at all.</p> <h3>How to convert a module from decimal to dotted-decimal</h3>
<p>If you have used a decimal $VERSION in the past and wish to switch to a dotted-decimal $VERSION, then you need to make a one-time conversion to the new format.</p>
<p><b>Important Note</b>: you must ensure that your new $VERSION is numerically greater than your current decimal $VERSION; this is not always obvious. First, convert your old decimal version (e.g. 1.02) to a normalized dotted-decimal form:</p>

<pre>  $ perl -Mversion -e 'print version-&gt;parse(&quot;1.02&quot;)-&gt;normal'
  v1.20.0
</pre>
<p>Then increment any of the dotted-decimal components (v1.20.1 or v1.21.0).</p> <h3>How to declare() a dotted-decimal version</h3>
<pre>  use version; our $VERSION = version-&gt;declare(&quot;v1.2.3&quot;);
</pre>
<p>The declare() method always creates dotted-decimal version objects. When used in a module, you <b>must</b> put it on the same line as &quot;use version&quot; to ensure that $VERSION is read correctly by PAUSE and installer tools. You should also add 'version' to the 'configure_requires' section of your module metadata file. See instructions in ExtUtils::MakeMaker or Module::Build for details.</p>
<p><b>Important Note</b>: Even if you pass in what looks like a decimal number (&quot;1.2&quot;), a dotted-decimal will be created (&quot;v1.200.0&quot;). To avoid confusion or unintentional errors on older Perls, follow these guidelines:</p>
<ul> <li>Always use a dotted-decimal with (at least) three components</li> <li>Always use a leading-v</li> <li>Always quote the version</li>
</ul>
<p>If you really insist on using version.pm with an ordinary decimal version, use parse() instead of declare. See the &quot;PARSING AND COMPARING VERSIONS&quot; for details.</p>
<p>See also version::Internals for more on version number conversion, quoting, calculated version numbers and declaring developer or &quot;alpha&quot; version numbers.</p> <h2>PARSING AND COMPARING VERSIONS</h2>
<p>If you need to compare version numbers, but can't be sure whether they are expressed as numbers, strings, v-strings or version objects, then you should use version.pm to parse them all into objects for comparison.</p> <h3>How to parse() a version</h3>
<p>The parse() method takes in anything that might be a version and returns a corresponding version object, doing any necessary conversion along the way.</p>
<ul> <li>Dotted-decimal: bare v-strings (v1.2.3) and strings with more than one decimal point and a leading 'v' (&quot;v1.2.3&quot;); NOTE you can technically use a v-string or strings with a leading-v and only one decimal point (v1.2 or &quot;v1.2&quot;), but you will confuse both yourself and others.</li> <li>Decimal: regular decimal numbers (literal or in a string)</li>
</ul>
<p>Some examples:</p>

<pre>  $variable   version-&gt;parse($variable)
  ---------   -------------------------
  1.23        v1.230.0
  &quot;1.23&quot;      v1.230.0
  v1.23       v1.23.0
  &quot;v1.23&quot;     v1.23.0
  &quot;1.2.3&quot;     v1.2.3
  &quot;v1.2.3&quot;    v1.2.3
</pre>
<p>See version::Internals for more on version number conversion.</p> <h3>How to check for a legal version string</h3>
<p>If you do not want to actually create a full blown version object, but would still like to verify that a given string meets the criteria to be parsed as a version, there are two helper functions that can be employed directly:</p>
<dl> 
<dt>is_lax()</dt> 
<dd>The lax criteria corresponds to what is currently allowed by the version parser. All of the following formats are acceptable for dotted-decimal formats strings:  <pre>    v1.2
    1.2345.6
    v1.23_4
    1.2345
    1.2345_01
    </pre> </dd> 
<dt>is_strict()</dt> 
<dd>If you want to limit yourself to a much more narrow definition of what a version string constitutes, is_strict() is limited to version strings like the following list:  <pre>    v1.234.5
    2.3456
    </pre> </dd>
</dl>
<p>See version::Internals for details of the regular expressions that define the legal version string forms, as well as how to use those regular expressions in your own code if is_lax() and is_strict() are not sufficient for your needs.</p> <h3>How to compare version objects</h3>
<p>Version objects overload the &quot;cmp&quot; and &quot;&lt;=&gt;&quot; operators. Perl automatically generates all of the other comparison operators based on those two so all the normal logical comparisons will work.</p>

<pre>  if ( version-&gt;parse($v1) == version-&gt;parse($v2) ) {
    # do stuff
  }
</pre>
<p>If a version object is compared against a non-version object, the non-object term will be converted to a version object using parse(). This may give surprising results:</p>

<pre>  $v1 = version-&gt;parse(&quot;v0.95.0&quot;);
  $bool = $v1 &lt; 0.94; # TRUE since 0.94 is v0.940.0
</pre>
<p>Always comparing to a version object will help avoid surprises:</p>

<pre>  $bool = $v1 &lt; version-&gt;parse(&quot;v0.94.0&quot;); # FALSE
</pre>
<p>Note that &quot;alpha&quot; version objects (where the version string contains a trailing underscore segment) compare as less than the equivalent version without an underscore:</p>

<pre>  $bool = version-&gt;parse(&quot;1.23_45&quot;) &lt; version-&gt;parse(&quot;1.2345&quot;); # TRUE
</pre>
<p>See version::Internals for more details on &quot;alpha&quot; versions.</p> <h2>OBJECT METHODS</h2> <h3><b>is_alpha()</b></h3>
<p>True if and only if the version object was created with a underscore, e.g.</p>

<pre>  version-&gt;parse('1.002_03')-&gt;is_alpha;  # TRUE
  version-&gt;declare('1.2.3_4')-&gt;is_alpha; # TRUE
</pre> <h3><b>is_qv()</b></h3>
<p>True only if the version object is a dotted-decimal version, e.g.</p>

<pre>  version-&gt;parse('v1.2.0')-&gt;is_qv;       # TRUE
  version-&gt;declare('v1.2')-&gt;is_qv;       # TRUE
  qv('1.2')-&gt;is_qv;                      # TRUE
  version-&gt;parse('1.2')-&gt;is_qv;          # FALSE
</pre> <h3><b>normal()</b></h3>
<p>Returns a string with a standard 'normalized' dotted-decimal form with a leading-v and at least 3 components.</p>

<pre> version-&gt;declare('v1.2')-&gt;normal;  # v1.2.0
 version-&gt;parse('1.2')-&gt;normal;     # v1.200.0
</pre> <h3><b>numify()</b></h3>
<p>Returns a value representing the object in a pure decimal.</p>

<pre> version-&gt;declare('v1.2')-&gt;numify;  # 1.002000
 version-&gt;parse('1.2')-&gt;numify;     # 1.200
</pre> <h3>to_decimal</h3>
<p>This returns a new version object for the numified version, much like &quot;version-&gt;parse($v-&gt;numify)&quot; would.</p>

<pre> version-&gt;parse('v1.2')-&gt;to_decimal; # 1.002000
</pre> <h3>to_dotted_decimal</h3>
<p>This returns a new version object for the normalized version, much like &quot;version-&gt;parse($v-&gt;normal)&quot; would.</p>

<pre> version-&gt;parse('1.002')-&gt;to_dotted_decimal; # v1.2.0
</pre> <h3><b>tuple()</b></h3>
<p>This turns the components of the version into a list. E.g.</p>

<pre> version-&gt;parse('1.2.3')-&gt;tuple; # (1, 2, 3)
</pre> <h3>from_tuple(...)</h3>
<p>This takes a list of components and creates a dotted decimal version out of it. E.g.</p>

<pre> version-&gt;from_tuple(1, 2, 3) # v1.2.3
</pre> <h3><b>stringify()</b></h3>
<p>Returns a string that is as close to the original representation as possible. If the original representation was a numeric literal, it will be returned the way perl would normally represent it in a string. This method is used whenever a version object is interpolated into a string.</p>

<pre> version-&gt;declare('v1.2')-&gt;stringify;    # v1.2
 version-&gt;parse('1.200')-&gt;stringify;     # 1.2
 version-&gt;parse(1.02_30)-&gt;stringify;     # 1.023
</pre> <h3>tuple</h3>
<p>Returns an array of non-negative integers that is used for comparison purposes with other version objects.</p> <h2>EXPORTED FUNCTIONS</h2> <h3><b>qv()</b></h3>
<p>This function is no longer recommended for use, but is maintained for compatibility with existing code. If you do not want to have it exported to your namespace, use this form:</p>

<pre>  use version 0.77 ();
</pre> <h3><b>is_lax()</b></h3>
<p>(Not exported by default)</p>
<p>This function takes a scalar argument and returns a boolean value indicating whether the argument meets the &quot;lax&quot; rules for a version number. Leading and trailing spaces are not allowed.</p> <h3><b>is_strict()</b></h3>
<p>(Not exported by default)</p>
<p>This function takes a scalar argument and returns a boolean value indicating whether the argument meets the &quot;strict&quot; rules for a version number. Leading and trailing spaces are not allowed.</p> <h2>AUTHOR</h2>
<p>John Peacock &lt;jpeacock@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>version::Internals.</p>
<p>perl.</p>
